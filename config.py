# ================================================
#   ScanPort — config.py
#   الألوان والثيم والإعدادات العامة
# ================================================

import os

# ── المسارات ──────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")
DB_PATH  = os.path.join(DATA_DIR, "scanport.db")

os.makedirs(DATA_DIR, exist_ok=True)

# ── الألوان ────────────────────────────────────
BG      = "#0f1923"   # خلفية داكنة
PANEL   = "#162232"   # لون البانل
CARD    = "#1e3048"   # لون الكارد
ACCENT  = "#00aaff"   # أزرق فاتح
ACCENT2 = "#00e676"   # أخضر للنجاح
WARN    = "#ff5252"   # أحمر للتحذير
TEXT    = "#e8f0fe"   # أبيض ناعم
SUBTEXT = "#7a9cbf"   # رمادي فاتح
BORDER  = "#2a4a6b"   # حدود

# ── الخطوط ────────────────────────────────────
FONT_TITLE  = ("Segoe UI", 18, "bold")
FONT_HEADER = ("Segoe UI", 13, "bold")
FONT_BODY   = ("Segoe UI", 11)
FONT_SMALL  = ("Segoe UI", 9)
FONT_MONO   = ("Consolas", 11)

# ── أعلام الجنسيات ────────────────────────────
NAT_FLAGS = {
    "JOR": "🇯🇴", "EGY": "🇪🇬", "ARE": "🇦🇪", "SAU": "🇸🇦",
    "KWT": "🇰🇼", "QAT": "🇶🇦", "USA": "🇺🇸", "GBR": "🇬🇧",
    "DEU": "🇩🇪", "FRA": "🇫🇷", "TUR": "🇹🇷", "SYR": "🇸🇾",
    "LBN": "🇱🇧", "PSE": "🇵🇸", "IRQ": "🇮🇶", "CAN": "🇨🇦",
    "AUS": "🇦🇺", "ITA": "🇮🇹", "ESP": "🇪🇸", "CHE": "🇨🇭",
}

# ── ترجمة الجنس ───────────────────────────────
SEX_LABELS = {
    "M": "ذكر  ♂",
    "F": "أنثى ♀",
    "—": "—",
}

# ── اسم التطبيق ───────────────────────────────
APP_NAME    = "ScanPort"
APP_VERSION = "1.0.0"
APP_TITLE   = f"🛂  {APP_NAME} — نظام قراءة جوازات السفر  v{APP_VERSION}"