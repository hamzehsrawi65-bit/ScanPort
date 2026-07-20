# ================================================
#   ScanPort — core/image_processor.py
#   pipeline معالجة الصور وقراءة MRZ
#   ✅ الصور تُعالج في الذاكرة — ما تُحفظ إلا لو طُلب
# ================================================

import os
import cv2
import numpy as np
import tempfile
from passporteye import read_mrz
from core.mrz_parser import post_ocr_corrections, extract_fields


# ── خطوات المعالجة ────────────────────────────

def resize_if_small(img, min_width: int = 1400):
    h, w = img.shape[:2]
    if w < min_width:
        scale = min_width / float(w)
        img   = cv2.resize(img, (int(w * scale), int(h * scale)),
                           interpolation=cv2.INTER_CUBIC)
    return img

def to_gray(img):
    return cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

def apply_clahe(g):
    return cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(g)

def denoise(g):
    return cv2.bilateralFilter(g, 9, 40, 40)

def sharpen(g):
    blur = cv2.GaussianBlur(g, (0, 0), 1.2)
    s    = cv2.addWeighted(g, 1.6, blur, -0.6, 0)
    return np.clip(s, 0, 255).astype(np.uint8)

def gamma_correct(g, gamma: float = 1.3):
    table = np.array([
        ((i / 255.0) ** (1.0 / gamma)) * 255
        for i in range(256)
    ]).astype("uint8")
    return cv2.LUT(g, table)

def deskew(g):
    edges = cv2.Canny(g, 60, 180)
    lines = cv2.HoughLines(edges, 1, np.pi / 180, 120)
    angle = 0.0
    if lines is not None:
        angles = []
        for r, t in lines[:, 0]:
            d = t * 180 / np.pi
            if d < 20 or d > 160:
                if d > 90: d -= 180
                angles.append(d)
        if angles:
            angle = float(np.median(angles))
    if abs(angle) < 0.3:
        return g
    h, w = g.shape
    M = cv2.getRotationMatrix2D((w // 2, h // 2), angle, 1.0)
    return cv2.warpAffine(g, M, (w, h),
                          flags=cv2.INTER_LINEAR,
                          borderMode=cv2.BORDER_REPLICATE)

def otsu_thresh(g):
    return cv2.threshold(g, 0, 255,
                         cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]

def adaptive_thresh(g):
    return cv2.adaptiveThreshold(
        g, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY, 31, 8
    )


# ── بناء النسخ في الذاكرة ─────────────────────

def build_all_variants(src_path: str):
    """
    يبني كل النسخ في الذاكرة (numpy arrays).
    ما يحفظ أي ملف على الديسك.
    يرجع: (قائمة arrays, قائمة أسماء المراحل)
    """
    img = cv2.imread(src_path)
    if img is None:
        return [], []

    variants = []

    # 0. original
    variants.append(("original", img.copy()))

    # 1. gray
    g0 = to_gray(resize_if_small(img))
    variants.append(("gray", g0))

    # 2. gamma
    g1 = gamma_correct(g0)
    variants.append(("gamma", g1))

    # 3. clahe + denoise
    g2 = denoise(apply_clahe(g0))
    variants.append(("clahe", g2))

    # 4. sharpen
    g3 = sharpen(g2)
    variants.append(("enhance", g3))

    # 5. deskew
    g4 = deskew(g3)
    variants.append(("deskew", g4))

    # 6. otsu
    g5 = otsu_thresh(g4)
    variants.append(("otsu", g5))

    # 7. adaptive
    g6 = adaptive_thresh(g4)
    variants.append(("adaptive", g6))

    return variants   # list of (tag, numpy_array)


# ── تجربة كل النسخ بدون حفظ ──────────────────

PRIORITY = ["original", "gray", "gamma", "clahe",
            "enhance", "deskew", "otsu", "adaptive"]


def _try_mrz_on_array(arr: np.ndarray) -> object:
    """
    يكتب الصورة في ملف مؤقت، يجرب القراءة، وبعدين يحذفه فوراً.
    """
    suffix = ".png"
    with tempfile.NamedTemporaryFile(suffix=suffix, delete=False) as tmp:
        tmp_path = tmp.name

    try:
        cv2.imwrite(tmp_path, arr)
        result = read_mrz(tmp_path)
    finally:
        # ✅ دايماً يحذف الملف المؤقت بعد الاستخدام
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

    return result


def try_mrz_all(variants: list):
    """
    يجرب قراءة MRZ على كل النسخ بالترتيب الأفضل.
    يرجع (data_dict, tag)  — بدون أي path لأنه ما حفظ شي.
    """
    ordered = sorted(variants,
                     key=lambda t: PRIORITY.index(t[0]) if t[0] in PRIORITY else 999)

    for tag, arr in ordered:
        m = _try_mrz_on_array(arr)
        if m:
            d   = m.to_dict()
            raw = getattr(m, "mrz_text", "") or getattr(m, "mrz_string", "")
            d   = post_ocr_corrections(d)
            return extract_fields(d, raw), tag

    return None, None


# ── حفظ نسخة معينة عند الطلب فقط ─────────────

def save_variant(variants: list, tag: str, out_dir: str) -> str:
    """
    يحفظ نسخة محددة بالاسم على الديسك — بس لما المستخدم يطلب.
    يرجع مسار الملف المحفوظ.
    """
    os.makedirs(out_dir, exist_ok=True)
    for t, arr in variants:
        if t == tag:
            path = os.path.join(out_dir, f"scanport_{tag}.png")
            cv2.imwrite(path, arr)
            return path
    raise ValueError(f"ما وُجدت نسخة باسم: {tag}")


def save_all_variants(variants: list, out_dir: str) -> list:
    """
    يحفظ كل النسخ دفعة وحدة — بس لما المستخدم يطلب.
    يرجع قائمة المسارات.
    """
    os.makedirs(out_dir, exist_ok=True)
    saved = []
    for tag, arr in variants:
        path = os.path.join(out_dir, f"scanport_{tag}.png")
        cv2.imwrite(path, arr)
        saved.append((tag, path))
    return saved