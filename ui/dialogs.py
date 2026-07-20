# ================================================
#   ScanPort — ui/dialogs.py
#   PyQt6 — Manual MRZ Dialog + Preprocess Preview
# ================================================

from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QTextEdit, QApplication, QMessageBox
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QFont

from core.mrz_parser import parse_manual_mrz


class ManualMRZDialog(QDialog):
    result_ready = pyqtSignal(dict)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("✍  إدخال MRZ يدوي")
        self.setFixedSize(580, 280)
        self.setStyleSheet("""
            QDialog { background: #0f1923; }
            QLabel  { color: #e8f0fe; font-size: 12px; }
            QTextEdit {
                background: #1e3048; color: #e8f0fe;
                border: 1px solid rgba(0,170,255,0.2);
                border-radius: 8px; padding: 8px;
                font-family: Consolas; font-size: 12px;
            }
            QTextEdit:focus { border-color: rgba(0,170,255,0.5); }
        """)
        self._build()

    def _build(self):
        vb = QVBoxLayout(self)
        vb.setContentsMargins(18, 16, 18, 16)
        vb.setSpacing(10)

        title = QLabel("✍  إدخال MRZ يدوي")
        title.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        title.setStyleSheet("color:#00aaff;")
        vb.addWidget(title)

        sub = QLabel("الصق السطرين هنا (كل سطر 44 خانة بالضبط):")
        sub.setStyleSheet("color:#7a9cbf;font-size:10px;")
        vb.addWidget(sub)

        self._txt = QTextEdit()
        self._txt.setFixedHeight(90)
        self._txt.setPlaceholderText(
            "P<JORALI<<HAMZEH<<<<<<<<<<<<<<<<<<<<<<<<\n"
            "A1234567<8JOR9501011M2501010<<<<<<<<<<<<<<<6"
        )
        vb.addWidget(self._txt)

        # Buttons
        bf = QHBoxLayout()
        bf.setSpacing(8)

        paste_btn = self._btn("📋  لصق من الحافظة", "#00aaff")
        paste_btn.clicked.connect(self._paste)
        bf.addWidget(paste_btn)

        ok_btn = self._btn("✅  استخراج", "#00e676")
        ok_btn.clicked.connect(self._process)
        bf.addWidget(ok_btn)

        bf.addStretch()

        cancel_btn = self._btn("✖  إلغاء", "#ff5252")
        cancel_btn.clicked.connect(self.reject)
        bf.addWidget(cancel_btn)

        vb.addLayout(bf)

    def _btn(self, text, color):
        b = QPushButton(text)
        b.setCursor(Qt.CursorShape.PointingHandCursor)
        b.setStyleSheet(f"""
            QPushButton {{
                background: {color}22;
                border: 1px solid {color}66;
                border-radius: 8px;
                padding: 8px 16px;
                font-size: 11px;
                font-weight: 600;
                color: {color};
            }}
            QPushButton:hover {{ background: {color}44; }}
            QPushButton:pressed {{ background: {color}66; }}
        """)
        return b

    def _paste(self):
        clip = QApplication.clipboard().text()
        if clip:
            self._txt.setPlainText(clip)
        else:
            QMessageBox.warning(self, "تنبيه", "الحافظة فارغة")

    def _process(self):
        text = self._txt.toPlainText().strip()
        try:
            data = parse_manual_mrz(text)
            self.result_ready.emit(data)
            self.accept()
        except Exception as e:
            QMessageBox.critical(self, "خطأ", str(e))