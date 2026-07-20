# ================================================
#   ScanPort — ui/scan_page.py
#   صفحة المسح الرئيسية — PyQt6
# ================================================

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton,
    QLabel, QFrame, QSizePolicy, QProgressBar
)
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QFont, QPixmap
from datetime import datetime
import os


class ScanPage(QWidget):
    def __init__(self, app_ref):
        super().__init__()
        self.app = app_ref
        self._build()

    def _build(self):
        main = QHBoxLayout(self)
        main.setContentsMargins(12, 12, 12, 12)
        main.setSpacing(10)

        main.addWidget(self._build_left(), stretch=1)

    # ── Left ──────────────────────────────────
    def _build_left(self):
        w = QWidget()
        vb = QVBoxLayout(w)
        vb.setContentsMargins(0, 0, 0, 0)
        vb.setSpacing(10)

        vb.addWidget(self._build_btnrow())
        vb.addWidget(self._build_statusbar())
        vb.addWidget(self._build_guest_card(), stretch=1)

        return w

    def _build_btnrow(self):
        row = QWidget()
        hb = QHBoxLayout(row)
        hb.setContentsMargins(0, 0, 0, 0)
        hb.setSpacing(7)

        btns = [
            ("🖼  اختر صورة", "btn_primary",  self.app.scan_file),
            ("📷  الكاميرا",  "btn_purple",   self.app.scan_camera),
            ("✍  MRZ يدوي",  "btn_orange",   self.app.manual_mrz),
            ("🔬  معاينة",    "btn_ghost",    self._show_preview),
        ]
        for txt, obj, cmd in btns:
            b = QPushButton(txt)
            b.setObjectName(obj)
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            b.clicked.connect(cmd)
            hb.addWidget(b)

        hb.addStretch()

        clear = QPushButton("🗑  مسح")
        clear.setObjectName("btn_danger")
        clear.setCursor(Qt.CursorShape.PointingHandCursor)
        clear.clicked.connect(self.app.clear_scan)
        hb.addWidget(clear)

        return row

    def _build_statusbar(self):
        self._status_frame = QFrame()
        self._status_frame.setObjectName("status_bar_success")
        self._status_frame.setFixedHeight(52)

        hb = QHBoxLayout(self._status_frame)
        hb.setContentsMargins(14, 8, 14, 8)
        hb.setSpacing(10)

        self._status_icon = QLabel("⏳")
        self._status_icon.setFont(QFont("Segoe UI Emoji", 16))
        hb.addWidget(self._status_icon)

        info = QWidget()
        iv = QVBoxLayout(info)
        iv.setContentsMargins(0, 0, 0, 0)
        iv.setSpacing(1)

        self._status_main = QLabel("جاهز — اختر صورة أو شغّل الكاميرا")
        self._status_main.setObjectName("field_val")
        iv.addWidget(self._status_main)

        self._status_sub = QLabel("")
        self._status_sub.setObjectName("field_key")
        iv.addWidget(self._status_sub)

        hb.addWidget(info, stretch=1)

        self._status_time = QLabel("")
        self._status_time.setFont(QFont("Consolas", 12, QFont.Weight.Bold))
        self._status_time.setStyleSheet("color:#00aaff")
        hb.addWidget(self._status_time)

        return self._status_frame

    def _build_guest_card(self):
        self._card = QFrame()
        self._card.setObjectName("guest_card")

        vb = QVBoxLayout(self._card)
        vb.setContentsMargins(0, 0, 0, 0)
        vb.setSpacing(0)

        # شريط ملون فوق
        bar = QFrame()
        bar.setFixedHeight(3)
        bar.setStyleSheet("background: qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #00aaff,stop:0.5 #7c4dff,stop:1 #00e676);")
        vb.addWidget(bar)

        # Body
        body = QWidget()
        hb = QHBoxLayout(body)
        hb.setContentsMargins(0, 0, 0, 0)
        hb.setSpacing(0)

        hb.addWidget(self._build_passport_col())
        hb.addWidget(self._build_fields_col(), stretch=1)

        vb.addWidget(body, stretch=1)
        vb.addWidget(self._build_card_footer())

        return self._card

    def _build_passport_col(self):
        col = QFrame()
        col.setFixedWidth(120)
        col.setStyleSheet("background:rgba(0,0,0,0.3);border-right:1px solid rgba(255,255,255,0.04);")

        vb = QVBoxLayout(col)
        vb.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vb.setSpacing(10)

        # إطار الصورة
        frame = QFrame()
        frame.setFixedSize(92, 120)
        frame.setStyleSheet("""
            background:rgba(0,170,255,0.04);
            border:1px solid rgba(0,170,255,0.25);
            border-radius:8px;
        """)

        fl = QVBoxLayout(frame)
        fl.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self._pp_img = QLabel("🛂")
        self._pp_img.setFont(QFont("Segoe UI Emoji", 24))
        self._pp_img.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._pp_img.setStyleSheet("opacity:0.2; color:rgba(255,255,255,0.2);")
        fl.addWidget(self._pp_img)

        vb.addWidget(frame, alignment=Qt.AlignmentFlag.AlignCenter)

        # MRZ
        self._mrz_label = QLabel("P<JOR...\nA123456...")
        self._mrz_label.setFont(QFont("Consolas", 5))
        self._mrz_label.setStyleSheet("color:#1a3850;background:rgba(0,0,0,0.5);border-radius:4px;padding:3px;")
        self._mrz_label.setFixedWidth(92)
        self._mrz_label.setWordWrap(True)
        vb.addWidget(frame, alignment=Qt.AlignmentFlag.AlignCenter)
        vb.addWidget(self._mrz_label, alignment=Qt.AlignmentFlag.AlignCenter)

        return col

    def _build_fields_col(self):
        col = QWidget()
        vb = QVBoxLayout(col)
        vb.setContentsMargins(16, 12, 16, 8)
        vb.setSpacing(0)

        # Header
        hdr = QWidget()
        hh = QHBoxLayout(hdr)
        hh.setContentsMargins(0, 0, 0, 8)

        title = QLabel("بيانات الجواز")
        title.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        title.setStyleSheet("color:#e8f0fe;")
        hh.addWidget(title)

        hh.addStretch()

        self._card_ts = QLabel("")
        self._card_ts.setStyleSheet("color:#2a4060;font-size:9px;")
        hh.addWidget(self._card_ts)

        vb.addWidget(hdr)

        # Fields
        self._field_labels = {}
        fields = [
            ("👤  الاسم الكامل",   "Name"),
            ("🛂  رقم الجواز",     "Passport Number"),
            ("🎂  تاريخ الميلاد",  "Date of Birth"),
            ("🌍  الجنسية",        "Nationality"),
            ("⚧   الجنس",          "Sex"),
        ]

        for label_txt, key in fields:
            row = QWidget()
            rh = QHBoxLayout(row)
            rh.setContentsMargins(0, 0, 0, 0)

            sep = QFrame()
            sep.setFrameShape(QFrame.Shape.HLine)
            sep.setStyleSheet("color:rgba(255,255,255,0.04);")
            vb.addWidget(sep)

            k = QLabel(label_txt)
            k.setObjectName("field_key")
            k.setFixedWidth(115)
            rh.addWidget(k)

            v = QLabel("—")
            v.setObjectName("field_val")
            v.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
            rh.addWidget(v, stretch=1)

            vb.addWidget(row)
            self._field_labels[key] = v

        vb.addStretch()
        return col

    def _build_card_footer(self):
        foot = QFrame()
        foot.setFixedHeight(38)
        foot.setStyleSheet("border-top:1px solid rgba(255,255,255,0.05);")

        hb = QHBoxLayout(foot)
        hb.setContentsMargins(16, 0, 16, 0)
        hb.setSpacing(6)

        self._strategy_label = QLabel("")
        self._strategy_label.setStyleSheet("""
            color:#00e676;font-size:9px;
            background:rgba(0,230,118,0.07);
            border:1px solid rgba(0,230,118,0.18);
            border-radius:10px;padding:2px 10px;
        """)
        hb.addWidget(self._strategy_label)
        hb.addStretch()

        for txt in ["📋  نسخ", "🖨  طباعة", "💾  حفظ"]:
            b = QPushButton(txt)
            b.setObjectName("mini_btn")
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            hb.addWidget(b)

        return foot

    # ── Right ─────────────────────────────────
    def _build_right(self):
        w = QWidget()
        w.setFixedWidth(252)
        vb = QVBoxLayout(w)
        vb.setContentsMargins(0, 0, 0, 0)
        vb.setSpacing(10)

        vb.addWidget(self._build_mini_stats())
        

        return w

    def _build_mini_stats(self):
        grid = QWidget()
        gl = QHBoxLayout(grid)
        gl.setContentsMargins(0, 0, 0, 0)
        gl.setSpacing(6)

        self._stat_widgets = {}
        stats = [("24","إجمالي"),("5","اليوم"),("7","جنسيات"),("0.84s","متوسط")]
        for num, lbl in stats:
            card = QFrame()
            card.setObjectName("stat_card")
            cv = QVBoxLayout(card)
            cv.setContentsMargins(6, 8, 6, 8)
            cv.setAlignment(Qt.AlignmentFlag.AlignCenter)
            n = QLabel(num)
            n.setObjectName("stat_num")
            n.setAlignment(Qt.AlignmentFlag.AlignCenter)
            n.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
            l = QLabel(lbl)
            l.setObjectName("stat_label")
            l.setAlignment(Qt.AlignmentFlag.AlignCenter)
            cv.addWidget(n)
            cv.addWidget(l)
            gl.addWidget(card)

        return grid

    def _build_recent(self):
        card = QFrame()
        card.setObjectName("guest_card")
        vb = QVBoxLayout(card)
        vb.setContentsMargins(0, 0, 0, 0)
        vb.setSpacing(0)

        hdr = QLabel("🕐  آخر المسحات")
        hdr.setStyleSheet("font-size:11px;font-weight:700;color:#7a9cbf;padding:10px 12px 6px;border-bottom:1px solid rgba(255,255,255,0.05);")
        vb.addWidget(hdr)

        self._recent_rows = []
        recent = [
            ("🇯🇴","HAMZEH ALI MOHAMMAD","A12345678","16:40"),
            ("🇪🇬","SARA AHMED HASSAN","B98765432","15:22"),
            ("🇸🇦","OMAR KHALIL","C11223344","14:55"),
            ("🇬🇧","LENA SMITH","D55667788","13:10"),
            ("🇮🇶","ALI HASSAN","E99001122","12:30"),
        ]
        for flag, name, passport, time in recent:
            row = QWidget()
            rh = QHBoxLayout(row)
            rh.setContentsMargins(12, 6, 12, 6)
            rh.setSpacing(8)

            fl = QLabel(flag)
            fl.setFont(QFont("Segoe UI Emoji", 14))
            rh.addWidget(fl)

            info = QWidget()
            iv = QVBoxLayout(info)
            iv.setContentsMargins(0, 0, 0, 0)
            iv.setSpacing(1)
            nm = QLabel(name)
            nm.setStyleSheet("font-size:10px;font-weight:600;color:#c8d8e8;")
            ps = QLabel(passport)
            ps.setStyleSheet("font-size:8px;color:#3a5a7a;font-family:Consolas;")
            iv.addWidget(nm)
            iv.addWidget(ps)
            rh.addWidget(info, stretch=1)

            tm = QLabel(time)
            tm.setStyleSheet("font-size:8px;color:#2a4060;")
            rh.addWidget(tm)

            row.setStyleSheet("QWidget:hover{background:rgba(0,170,255,0.06);border-radius:6px;}")
            vb.addWidget(row)

        vb.addStretch()
        return card

    # ── Public Methods ─────────────────────────
    def display(self, data: dict, img_path: str, strategy: str):
        NAT_FLAGS = {
            "JOR":"🇯🇴","EGY":"🇪🇬","ARE":"🇦🇪","SAU":"🇸🇦","KWT":"🇰🇼",
            "QAT":"🇶🇦","USA":"🇺🇸","GBR":"🇬🇧","DEU":"🇩🇪","FRA":"🇫🇷",
            "TUR":"🇹🇷","SYR":"🇸🇾","LBN":"🇱🇧","PSE":"🇵🇸","IRQ":"🇮🇶",
        }
        SEX = {"M":"ذكر ♂","F":"أنثى ♀"}

        for key, lbl in self._field_labels.items():
            val = data.get(key, "—") or "—"
            if key == "Nationality":
                flag = NAT_FLAGS.get(val, "🌍")
                val  = f"{flag}  {val}"
            if key == "Sex":
                val = SEX.get(val, val)
            lbl.setText(val)
            lbl.setStyleSheet("font-size:16px;font-weight:700;color:#00e676;" if val != "—" else "font-size:12px;color:#2a4060;")

        self._card_ts.setText(f"🕐  {datetime.now().strftime('%Y-%m-%d  %H:%M:%S')}")
        self._strategy_label.setText(f"✅  Strategy: {strategy}")

        if img_path and os.path.exists(img_path):
            pix = QPixmap(img_path).scaled(
                90, 118,
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation
            )
            self._pp_img.setPixmap(pix)
            self._pp_img.setText("")

    def set_status(self, state: str, msg: str = ""):
        states = {
            "success":    ("✅", "تم الاستخراج بنجاح", "status_bar_success", "#00e676"),
            "processing": ("⏳", "جاري معالجة الصورة...", "status_bar_processing", "#00aaff"),
            "failed":     ("❌", "لم يتم قراءة MRZ — جرّب صورة أوضح", "status_bar_failed", "#ff5252"),
            "error":      ("⚠️", f"خطأ: {msg}", "status_bar_failed", "#ff5252"),
        }
        icon, text, obj, color = states.get(state, ("⏳","جاهز","status_bar_success","#e8f0fe"))
        self._status_icon.setText(icon)
        self._status_main.setText(text)
        self._status_main.setStyleSheet(f"font-size:12px;font-weight:600;color:{color};")
        self._status_frame.setObjectName(obj)
        self._status_frame.setStyle(self._status_frame.style())

    def clear(self):
        for lbl in self._field_labels.values():
            lbl.setText("—")
            lbl.setStyleSheet("font-size:12px;color:#2a4060;")
        self._card_ts.setText("")
        self._strategy_label.setText("")
        self._pp_img.setText("🛂")
        self._pp_img.setPixmap(QPixmap())
        self.set_status("success")
        self._status_main.setText("جاهز — اختر صورة أو شغّل الكاميرا")
        self._status_main.setStyleSheet("font-size:12px;font-weight:600;color:#7a9cbf;")

    def _show_preview(self):
        pass  # رح نضيفها لاحقاً