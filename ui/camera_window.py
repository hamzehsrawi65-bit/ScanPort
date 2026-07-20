# ================================================
#   ScanPort — ui/camera_window.py
#   PyQt6 — نافذة الكاميرا المباشرة
# ================================================

import cv2
import numpy as np
from datetime import datetime

from PyQt6.QtWidgets import QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QMessageBox
from PyQt6.QtCore import Qt, QTimer, pyqtSignal
from PyQt6.QtGui import QImage, QPixmap, QFont


class CameraWindow(QDialog):
    captured = pyqtSignal(str)   # يبعث مسار الصورة الملتقطة

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("📷  الكاميرا المباشرة")
        self.setFixedSize(700, 560)
        self.setStyleSheet("""
            QDialog { background: #060d14; }
            QLabel  { color: #e8f0fe; }
        """)
        self._cap     = None
        self._frame   = None
        self._timer   = QTimer()
        self._build()
        self._start()

    def _build(self):
        vb = QVBoxLayout(self)
        vb.setContentsMargins(14, 14, 14, 14)
        vb.setSpacing(10)

        title = QLabel("📷  الكاميرا المباشرة")
        title.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        title.setStyleSheet("color:#00aaff;")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vb.addWidget(title)

        # شاشة الكاميرا
        self._view = QLabel()
        self._view.setFixedSize(660, 460)
        self._view.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._view.setStyleSheet("background:#000;border-radius:8px;")
        vb.addWidget(self._view, alignment=Qt.AlignmentFlag.AlignCenter)

        # أزرار
        bf = QHBoxLayout()
        bf.setSpacing(10)
        bf.addStretch()

        cap_btn = QPushButton("📸  التقط الصورة")
        cap_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cap_btn.setStyleSheet("""
            QPushButton {
                background: #00e67622; border: 1px solid #00e67666;
                border-radius: 9px; padding: 9px 20px;
                font-size: 12px; font-weight: 600; color: #00e676;
            }
            QPushButton:hover { background: #00e67644; }
        """)
        cap_btn.clicked.connect(self._capture)
        bf.addWidget(cap_btn)

        close_btn = QPushButton("✖  إغلاق")
        close_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        close_btn.setStyleSheet("""
            QPushButton {
                background: #ff525222; border: 1px solid #ff525266;
                border-radius: 9px; padding: 9px 20px;
                font-size: 12px; font-weight: 600; color: #ff5252;
            }
            QPushButton:hover { background: #ff525244; }
        """)
        close_btn.clicked.connect(self._close)
        bf.addWidget(close_btn)

        bf.addStretch()
        vb.addLayout(bf)

    def _start(self):
        self._cap = cv2.VideoCapture(0)
        if not self._cap.isOpened():
            QMessageBox.critical(self, "خطأ", "لا توجد كاميرا متصلة!")
            self.reject()
            return
        self._timer.timeout.connect(self._update)
        self._timer.start(30)

    def _update(self):
        ret, frame = self._cap.read()
        if not ret:
            return
        self._frame = frame.copy()
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb.shape
        img = QImage(rgb.data, w, h, ch * w, QImage.Format.Format_RGB888)
        pix = QPixmap.fromImage(img).scaled(
            660, 460,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )
        self._view.setPixmap(pix)

    def _capture(self):
        if self._frame is None:
            return
        path = f"capture_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        cv2.imwrite(path, self._frame)
        self._close()
        self.captured.emit(path)

    def _close(self):
        self._timer.stop()
        if self._cap:
            self._cap.release()
        self.reject()

    def closeEvent(self, event):
        self._timer.stop()
        if self._cap:
            self._cap.release()
        super().closeEvent(event)