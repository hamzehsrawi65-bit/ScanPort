# ================================================
#   ScanPort — core/mrz_parser.py
#   منطق تحليل وتصحيح MRZ
# ================================================

import re
from datetime import datetime


# ── تصحيح أخطاء OCR ───────────────────────────

def fix_digits(s: str) -> str:
    """يصحح الحروف اللي بتشبه أرقام"""
    rep = {"O":"0","Q":"0","D":"0","I":"1","L":"1",
           "Z":"2","S":"5","B":"8","G":"6","T":"7"}
    return "".join(rep.get(c, c) for c in s.upper())


def fix_letters(s: str, length: int = 3) -> str:
    """يصحح الأرقام اللي بتشبه حروف"""
    rep = {"0":"O","1":"I","2":"Z","5":"S"}
    out = "".join(rep.get(c, c) for c in s.upper())
    return re.sub(r"[^A-Z]", "", out)[:length]


def try_fix_dob(raw6: str):
    """يحوّل تاريخ ميلاد MRZ لصيغة ISO"""
    s = fix_digits(raw6)
    if len(s) != 6:
        return None
    yy, mm, dd = int(s[:2]), int(s[2:4]), int(s[4:])
    if not (1 <= mm <= 12 and 1 <= dd <= 31):
        return None
    cur  = datetime.utcnow().year % 100
    year = (1900 if yy > cur else 2000) + yy
    return f"{year:04d}-{mm:02d}-{dd:02d}"


def post_ocr_corrections(d: dict) -> dict:
    """يطبّق كل التصحيحات على القاموس المستخرج"""
    # رقم الجواز
    d["number"] = fix_digits((d.get("number") or "").replace("<", ""))

    # الجنسية
    nat = fix_letters(d.get("nationality") or d.get("country") or "")
    if len(nat) == 3:
        d["nationality"] = nat

    # تاريخ الميلاد
    dob = d.get("date_of_birth")
    if dob:
        fixed = try_fix_dob(dob)
        if fixed:
            d["_dob_iso"] = fixed

    return d


# ── تنظيف الاسم ───────────────────────────────

def clean_name(txt: str) -> str:
    txt = (txt or "").replace("<", " ")
    txt = re.sub(r'[^A-Z\s]', '', txt.upper())
    return re.sub(r'\s+', ' ', txt).strip()


# ── استخراج الحقول النهائية ───────────────────

def extract_fields(d: dict, raw: str) -> dict:
    """يحوّل قاموس passporteye لحقول نظيفة وجاهزة"""

    # استخراج الاسم من السطر الأول
    try:
        line   = [l for l in (raw or "").splitlines() if l.strip()][0]
        after  = line.split("P<")[1][3:]
        s, n   = after.split("<<", 1)
        surname, names = clean_name(s), clean_name(n)
    except Exception:
        surname = clean_name(d.get("surname", ""))
        names   = clean_name(d.get("names",   ""))

    # تجميع الاسم الكامل
    full  = f"{names} {surname}".strip()
    parts = full.split()
    if   len(parts) >= 4: full = f"{parts[0]} {parts[1]} {parts[2]} {parts[-1]}"
    elif len(parts) == 3: full = " ".join(parts)

    # تاريخ الميلاد
    if d.get("_dob_iso"):
        dob_out = d["_dob_iso"]
    else:
        dob = d.get("date_of_birth", "")
        if dob and dob.isdigit() and len(dob) == 6:
            yy, mm, dd = int(dob[:2]), int(dob[2:4]), int(dob[4:])
            cur  = datetime.utcnow().year % 100
            year = (1900 if yy > cur else 2000) + yy
            dob_out = f"{year:04d}-{mm:02d}-{dd:02d}"
        else:
            dob_out = dob or "—"

    return {
        "Name":            full,
        "Passport Number": d.get("number", "").upper(),
        "Date of Birth":   dob_out,
        "Nationality":     (d.get("nationality") or "").upper(),
        "Sex":             d.get("sex") if d.get("sex") in ["M", "F"] else "—",
    }


# ── تحليل MRZ يدوي ────────────────────────────

def parse_manual_mrz(text: str) -> dict:
    """يحلل سطرَي MRZ مدخلَين يدوياً"""
    lines = [l.strip() for l in text.splitlines() if l.strip()]

    if len(lines) != 2:
        raise ValueError("يجب إدخال سطرين MRZ بالضبط")

    l1, l2 = lines

    if len(l1) != 44 or len(l2) != 44:
        raise ValueError(f"كل سطر يجب أن يكون 44 خانة — السطر 1: {len(l1)} | السطر 2: {len(l2)}")

    parts = l1[5:].split("<<", 1)
    d = {
        "surname":       parts[0].replace("<", " "),
        "names":         parts[1].replace("<", " ") if len(parts) > 1 else "",
        "number":        l2[0:9],
        "nationality":   l2[10:13],
        "date_of_birth": l2[13:19],
        "sex":           l2[20],
    }

    raw = l1 + "\n" + l2
    d   = post_ocr_corrections(d)
    return extract_fields(d, raw)