# ================================================
#   ScanPort — ui/settings_page.py
# ================================================
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QFrame, QLineEdit, QPushButton, QScrollArea, QComboBox)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont


class SettingsPage(QWidget):
    def __init__(self):
        super().__init__()
        self._build()

    def _build(self):
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("QScrollArea{border:none;background:transparent;}")

        inner = QWidget()
        vb = QVBoxLayout(inner)
        vb.setContentsMargins(14, 14, 14, 14)
        vb.setSpacing(10)
        vb.setAlignment(Qt.AlignmentFlag.AlignTop)

        vb.addWidget(self._section("🔧 إعدادات المعالجة", [
            self._toggle_row("حفظ الصور المؤقتة",    "يحفظ نسخ المعالجة على الديسك", False),
            self._toggle_row("المعالجة التلقائية",    "يبدأ المسح فور اختيار الصورة",  True),
            self._combo_row("عدد مراحل المعالجة",     ["7 مراحل (افتراضي)","5 مراحل","3 مراحل"]),
        ]))

        vb.addWidget(self._section("🗄️ قاعدة البيانات", [
            self._input_row("مسار قاعدة البيانات",   "data/scanport.db"),
            self._toggle_row("نسخ احتياطي تلقائي",   "يحفظ نسخة يومية", True),
        ]))

        vb.addWidget(self._section("🔒 الأمان", [
            self._input_row("كلمة مرور الدخول",      "", password=True),
            self._toggle_row("تسجيل الدخول التلقائي","",False),
        ]))

        vb.addWidget(self._section("ℹ️ عن البرنامج", [
            self._info_row("الإصدار",   "ScanPort v1.0.0"),
            self._info_row("المطور",    "Hamzeh — University of Jordan"),
        ]))

        scroll.setWidget(inner)
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0,0,0,0)
        outer.addWidget(scroll)

    def _section(self, title, rows):
        card = QFrame()
        card.setObjectName("guest_card")
        vb = QVBoxLayout(card)
        vb.setContentsMargins(14, 12, 14, 12)
        vb.setSpacing(8)
        t = QLabel(title)
        t.setStyleSheet("font-size:10px;font-weight:700;color:#5a7a9a;border-bottom:1px solid rgba(255,255,255,0.05);padding-bottom:6px;")
        vb.addWidget(t)
        for r in rows: vb.addWidget(r)
        return card

    def _toggle_row(self, label, sub, on=True):
        row = QWidget()
        hb = QHBoxLayout(row)
        hb.setContentsMargins(0,0,0,0)
        info = QWidget()
        iv = QVBoxLayout(info)
        iv.setContentsMargins(0,0,0,0)
        iv.setSpacing(1)
        iv.addWidget(QLabel(label))
        if sub:
            s = QLabel(sub)
            s.setStyleSheet("font-size:9px;color:#2a4060;")
            iv.addWidget(s)
        hb.addWidget(info, stretch=1)
        btn = QPushButton("ON" if on else "OFF")
        btn.setObjectName("toggle_on" if on else "toggle_off")
        btn.setCheckable(True)
        btn.setChecked(on)
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.clicked.connect(lambda c, b=btn: (
            b.setText("ON" if c else "OFF"),
            b.setObjectName("toggle_on" if c else "toggle_off"),
            b.setStyle(b.style())
        ))
        hb.addWidget(btn)
        return row

    def _combo_row(self, label, items):
        row = QWidget()
        hb = QHBoxLayout(row)
        hb.setContentsMargins(0,0,0,0)
        hb.addWidget(QLabel(label), stretch=1)
        cb = QComboBox()
        cb.addItems(items)
        cb.setFixedWidth(160)
        hb.addWidget(cb)
        return row

    def _input_row(self, label, val, password=False):
        row = QWidget()
        hb = QHBoxLayout(row)
        hb.setContentsMargins(0,0,0,0)
        hb.addWidget(QLabel(label), stretch=1)
        inp = QLineEdit(val)
        if password: inp.setEchoMode(QLineEdit.EchoMode.Password)
        inp.setFixedWidth(160)
        hb.addWidget(inp)
        return row

    def _info_row(self, label, val):
        row = QWidget()
        hb = QHBoxLayout(row)
        hb.setContentsMargins(0,0,0,0)
        hb.addWidget(QLabel(label), stretch=1)
        v = QLabel(val)
        v.setStyleSheet("color:#3a5a7a;font-size:10px;")
        hb.addWidget(v)
        return row