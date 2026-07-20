# ================================================
#   ScanPort — ui/app.py
#   النافذة الرئيسية — PyQt6
# ================================================

import threading
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QFileDialog, QLabel,
    QStackedWidget, QFrame
)
from PyQt6.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt6.QtGui import QFont, QIcon

from datetime import datetime
import sys

from core.database        import init_db, save_scan
from core.image_processor import build_all_variants, try_mrz_all
from core.mrz_parser      import parse_manual_mrz

from ui.styles        import STYLE
from ui.scan_page     import ScanPage
from ui.history_page  import HistoryPage
from ui.stats_page    import StatsPage
from ui.settings_page import SettingsPage
from ui.camera_window import CameraWindow
from ui.dialogs       import ManualMRZDialog


# ── Worker Thread ──────────────────────────────
class ScanWorker(QThread):
    done    = pyqtSignal(dict, str, str)   # data, img_path, strategy
    failed  = pyqtSignal()
    error   = pyqtSignal(str)

    def __init__(self, path):
        super().__init__()
        self.path = path

    def run(self):
        try:
            variants = build_all_variants(self.path)
            data, strategy = try_mrz_all(variants)
            if data:
                self.done.emit(data, self.path, strategy or "")
            else:
                self.failed.emit()
        except Exception as e:
            self.error.emit(str(e))


# ── Sidebar Button ─────────────────────────────
class SideBtn(QPushButton):
    def __init__(self, icon, tooltip, parent=None):
        super().__init__(icon, parent)
        self.setFixedSize(46, 46)
        self.setToolTip(tooltip)
        self.setCheckable(True)
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self.setFont(QFont("Segoe UI Emoji", 18))


# ── Main Window ────────────────────────────────
class ScanPortApp(QMainWindow):
    def __init__(self):
        super().__init__()
        init_db()
        self.setWindowTitle("🛂 ScanPort — نظام قراءة جوازات السفر")
        self.resize(1200, 720)
        self.setStyleSheet(STYLE)
        self._worker = None
        self._build_ui()
        self._start_clock()

    # ── UI ────────────────────────────────────
    def _build_ui(self):
        root = QWidget()
        root.setObjectName("root")
        self.setCentralWidget(root)

        layout = QHBoxLayout(root)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        layout.addWidget(self._build_sidebar())
        layout.addWidget(self._build_main())

    def _build_sidebar(self):
        sb = QFrame()
        sb.setObjectName("sidebar")
        sb.setFixedWidth(58)
        vb = QVBoxLayout(sb)
        vb.setContentsMargins(6, 10, 6, 10)
        vb.setSpacing(4)
        vb.setAlignment(Qt.AlignmentFlag.AlignTop)

        # Logo
        logo = QLabel("🛂")
        logo.setFont(QFont("Segoe UI Emoji", 18))
        logo.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo.setObjectName("logo")
        logo.setFixedHeight(40)
        vb.addWidget(logo)
        vb.addSpacing(8)

        # Nav buttons
        self._nav_btns = []
        items = [("📡", "المسح"), ("📋", "السجل"),
                 ("📊", "الإحصائيات"), ("⚙️", "الإعدادات")]

        for i, (icon, tip) in enumerate(items):
            btn = SideBtn(icon, tip)
            btn.clicked.connect(lambda _, idx=i: self._nav(idx))
            vb.addWidget(btn)
            self._nav_btns.append(btn)

        vb.addStretch()

        # Online dot
        dot = QLabel("●")
        dot.setObjectName("online_dot")
        dot.setAlignment(Qt.AlignmentFlag.AlignCenter)
        vb.addWidget(dot)

        self._nav_btns[0].setChecked(True)
        return sb

    def _build_main(self):
        main = QFrame()
        main.setObjectName("main_area")
        vb = QVBoxLayout(main)
        vb.setContentsMargins(0, 0, 0, 0)
        vb.setSpacing(0)

        vb.addWidget(self._build_topbar())

        # Pages
        self._pages = QStackedWidget()
        self._pages.setObjectName("pages")

        self._scan_page     = ScanPage(self)
        self._history_page  = HistoryPage()
        self._stats_page    = StatsPage()
        self._settings_page = SettingsPage()

        self._pages.addWidget(self._scan_page)
        self._pages.addWidget(self._history_page)
        self._pages.addWidget(self._stats_page)
        self._pages.addWidget(self._settings_page)

        vb.addWidget(self._pages)
        return main

    def _build_topbar(self):
        bar = QFrame()
        bar.setObjectName("topbar")
        bar.setFixedHeight(50)

        hb = QHBoxLayout(bar)
        hb.setContentsMargins(16, 0, 16, 0)

        self._page_title = QLabel("📡 المسح")
        self._page_title.setObjectName("page_title")
        hb.addWidget(self._page_title)

        sub = QLabel("ScanPort v1.0")
        sub.setObjectName("page_sub")
        hb.addWidget(sub)

        hb.addStretch()

        self._clock = QLabel()
        self._clock.setObjectName("clock")
        hb.addWidget(self._clock)

        online = QLabel("● متصل")
        online.setObjectName("online_badge")
        hb.addWidget(online)

        return bar

    # ── Navigation ────────────────────────────
    PAGE_TITLES = ["📡 المسح", "📋 السجل", "📊 الإحصائيات", "⚙️ الإعدادات"]

    def _nav(self, idx):
        for i, btn in enumerate(self._nav_btns):
            btn.setChecked(i == idx)
        self._pages.setCurrentIndex(idx)
        self._page_title.setText(self.PAGE_TITLES[idx])
        if idx == 1:
            self._history_page.refresh()
        if idx == 2:
            self._stats_page.refresh()

    # ── Clock ─────────────────────────────────
    def _start_clock(self):
        self._timer = QTimer()
        self._timer.timeout.connect(self._tick)
        self._timer.start(1000)
        self._tick()

    def _tick(self):
        self._clock.setText(datetime.now().strftime("%Y-%m-%d  %H:%M:%S"))

    # ── Public Actions (called from ScanPage) ──
    def scan_file(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "اختر صورة الجواز", "",
            "Images (*.jpg *.jpeg *.png *.tif *.tiff *.bmp)"
        )
        if path:
            self._run_scan(path)

    def scan_camera(self):
        cam = CameraWindow(self)
        cam.captured.connect(self._run_scan)
        cam.exec()

    def manual_mrz(self):
        dlg = ManualMRZDialog(self)
        dlg.result_ready.connect(
            lambda d: self._on_result(d, None, "manual")
        )
        dlg.exec()

    def clear_scan(self):
        self._scan_page.clear()

    # ── Scan Pipeline ─────────────────────────
    def _run_scan(self, path: str):
        self._scan_page.set_status("processing")
        self._worker = ScanWorker(path)
        self._worker.done.connect(self._on_result)
        self._worker.failed.connect(self._on_failed)
        self._worker.error.connect(self._on_error)
        self._worker.start()

    def _on_result(self, data: dict, img_path: str, strategy: str):
        self._scan_page.set_status("success")
        self._scan_page.display(data, img_path, strategy)
        if img_path:
            save_scan(data, img_path, strategy)
        self._history_page.refresh()

    def _on_failed(self):
        self._scan_page.set_status("failed")

    def _on_error(self, msg: str):
        self._scan_page.set_status("error", msg)


# ── Entry ──────────────────────────────────────
def run():
    app = QApplication(sys.argv)
    app.setFont(QFont("Segoe UI", 10))
    win = ScanPortApp()
    win.show()
    sys.exit(app.exec())