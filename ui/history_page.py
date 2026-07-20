# ================================================
#   ScanPort — ui/history_page.py
#   صفحة السجل — PyQt6
# ================================================

from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QFrame, QTableWidget, QTableWidgetItem,
    QLineEdit, QPushButton, QDateEdit, QComboBox,
    QHeaderView, QAbstractItemView, QSizePolicy
)
from PyQt6.QtCore import Qt, QDate
from PyQt6.QtGui import QFont, QColor

from core.database import fetch_history, search_db, get_stats


class HistoryPage(QWidget):
    def __init__(self):
        super().__init__()
        self._selected = None
        self._build()
        self.refresh()

    def _build(self):
        main = QHBoxLayout(self)
        main.setContentsMargins(12, 12, 12, 12)
        main.setSpacing(10)

        main.addWidget(self._build_filters(), stretch=0)
        main.addWidget(self._build_table(), stretch=1)
        main.addWidget(self._build_detail(), stretch=0)

    # ── Filters ───────────────────────────────
    def _build_filters(self):
        w = QWidget()
        w.setFixedWidth(192)
        vb = QVBoxLayout(w)
        vb.setContentsMargins(0, 0, 0, 0)
        vb.setSpacing(8)

        # Filter card
        fc = QFrame()
        fc.setObjectName("guest_card")
        fv = QVBoxLayout(fc)
        fv.setContentsMargins(11, 11, 11, 11)
        fv.setSpacing(7)

        title = QLabel("🔽  فلتر")
        title.setStyleSheet("font-size:10px;font-weight:700;color:#5a7a9a;")
        fv.addWidget(title)

        fv.addWidget(QLabel("من تاريخ:").setObjectName("field_key") or self._lbl("من تاريخ:"))
        self._date_from = QDateEdit(QDate(2026, 1, 1))
        self._date_from.setCalendarPopup(True)
        self._date_from.setDisplayFormat("yyyy-MM-dd")
        fv.addWidget(self._date_from)

        fv.addWidget(self._lbl("إلى تاريخ:"))
        self._date_to = QDateEdit(QDate.currentDate())
        self._date_to.setCalendarPopup(True)
        self._date_to.setDisplayFormat("yyyy-MM-dd")
        fv.addWidget(self._date_to)

        fv.addWidget(self._lbl("الجنسية:"))
        self._nat_combo = QComboBox()
        self._nat_combo.addItems(["الكل","JOR","EGY","SAU","GBR","USA","TUR","LBN","SYR","IRQ"])
        fv.addWidget(self._nat_combo)

        fv.addWidget(self._lbl("الجنس:"))
        self._sex_combo = QComboBox()
        self._sex_combo.addItems(["الكل","ذكر ♂","أنثى ♀"])
        fv.addWidget(self._sex_combo)

        apply_btn = QPushButton("تطبيق الفلتر")
        apply_btn.setObjectName("btn_primary")
        apply_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        apply_btn.clicked.connect(self.refresh)
        fv.addWidget(apply_btn)

        vb.addWidget(fc)

        # Nat breakdown
        self._nat_card = QFrame()
        self._nat_card.setObjectName("guest_card")
        self._nat_vb = QVBoxLayout(self._nat_card)
        self._nat_vb.setContentsMargins(11, 11, 11, 11)
        self._nat_vb.setSpacing(6)
        nc_title = QLabel("🌍  توزيع الجنسيات")
        nc_title.setStyleSheet("font-size:10px;font-weight:700;color:#5a7a9a;")
        self._nat_vb.addWidget(nc_title)

        vb.addWidget(self._nat_card, stretch=1)
        return w

    def _lbl(self, txt):
        l = QLabel(txt)
        l.setStyleSheet("font-size:9px;color:#2a4060;")
        return l

    # ── Table ─────────────────────────────────
    def _build_table(self):
        w = QWidget()
        vb = QVBoxLayout(w)
        vb.setContentsMargins(0, 0, 0, 0)
        vb.setSpacing(8)

        # Top bar
        top = QWidget()
        th = QHBoxLayout(top)
        th.setContentsMargins(0, 0, 0, 0)
        th.setSpacing(8)

        title = QLabel("📋  سجل الزوار")
        title.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        th.addWidget(title)

        self._count_badge = QLabel("0 سجل")
        self._count_badge.setStyleSheet("color:#00aaff;font-size:9px;background:rgba(0,170,255,0.1);border:1px solid rgba(0,170,255,0.2);border-radius:10px;padding:2px 9px;")
        th.addWidget(self._count_badge)

        self._search = QLineEdit()
        self._search.setObjectName("search_box")
        self._search.setPlaceholderText("🔍  بحث بالاسم أو رقم الجواز أو الجنسية...")
        self._search.textChanged.connect(self._do_search)
        th.addWidget(self._search, stretch=1)

        exp = QPushButton("📥  تصدير CSV")
        exp.setObjectName("btn_export")
        exp.setCursor(Qt.CursorShape.PointingHandCursor)
        exp.clicked.connect(self._export_csv)
        th.addWidget(exp)

        vb.addWidget(top)

        # Table
        self._table = QTableWidget()
        self._table.setObjectName("history_table")
        cols = ["التاريخ","الوقت","الاسم الكامل","رقم الجواز","تاريخ الميلاد","الجنسية","الجنس","Strategy"]
        self._table.setColumnCount(len(cols))
        self._table.setHorizontalHeaderLabels(cols)
        self._table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        self._table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self._table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self._table.verticalHeader().setVisible(False)
        self._table.setShowGrid(False)
        self._table.setAlternatingRowColors(False)
        self._table.itemSelectionChanged.connect(self._on_select)

        col_widths = [86,80,0,90,82,70,56,76]
        for i, w2 in enumerate(col_widths):
            if w2 > 0:
                self._table.setColumnWidth(i, w2)

        vb.addWidget(self._table, stretch=1)
        return w

    # ── Detail ────────────────────────────────
    def _build_detail(self):
        self._detail = QFrame()
        self._detail.setObjectName("guest_card")
        self._detail.setFixedWidth(222)
        vb = QVBoxLayout(self._detail)
        vb.setContentsMargins(0, 0, 0, 0)
        vb.setSpacing(0)

        # Bar
        bar = QFrame()
        bar.setFixedHeight(3)
        bar.setStyleSheet("background:qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #00aaff,stop:0.5 #7c4dff,stop:1 #00e676);")
        vb.addWidget(bar)

        # Header
        hdr = QWidget()
        hh = QHBoxLayout(hdr)
        hh.setContentsMargins(13, 10, 13, 6)
        title = QLabel("تفاصيل")
        title.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        hh.addWidget(title)
        hh.addStretch()
        self._detail_ts = QLabel("")
        self._detail_ts.setStyleSheet("font-size:8px;color:#2a4060;font-family:Consolas;")
        hh.addWidget(self._detail_ts)
        vb.addWidget(hdr)

        # Passport img
        pp = QFrame()
        pp.setFixedHeight(112)
        pp.setStyleSheet("background:rgba(0,170,255,0.03);border:1px solid rgba(0,170,255,0.15);border-radius:8px;margin:0 13px 10px;")
        pl = QVBoxLayout(pp)
        pl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pp_ico = QLabel("🛂")
        pp_ico.setFont(QFont("Segoe UI Emoji", 28))
        pp_ico.setAlignment(Qt.AlignmentFlag.AlignCenter)
        pp_ico.setStyleSheet("opacity:0.15;color:rgba(255,255,255,0.15);")
        pl.addWidget(pp_ico)
        vb.addWidget(pp)

        # Fields
        self._detail_fields = {}
        fields = [
            ("👤  الاسم",    "name"),
            ("🛂  الجواز",  "pass"),
            ("🎂  الميلاد", "dob"),
            ("🌍  الجنسية", "nat"),
            ("⚧   الجنس",   "sex"),
            ("📅  التاريخ", "date"),
            ("🕐  الوقت",   "time"),
            ("⚙️  Strategy","strat"),
        ]
        fields_w = QWidget()
        fv = QVBoxLayout(fields_w)
        fv.setContentsMargins(13, 0, 13, 0)
        fv.setSpacing(0)

        for lbl, key in fields:
            row = QWidget()
            rh = QHBoxLayout(row)
            rh.setContentsMargins(0, 0, 0, 0)
            sep = QFrame()
            sep.setFrameShape(QFrame.Shape.HLine)
            sep.setStyleSheet("color:rgba(255,255,255,0.04);")
            fv.addWidget(sep)
            k = QLabel(lbl)
            k.setStyleSheet("font-size:8px;color:#2a4565;")
            rh.addWidget(k)
            rh.addStretch()
            v = QLabel("—")
            v.setStyleSheet("font-size:10px;font-weight:600;color:#00e676;")
            v.setAlignment(Qt.AlignmentFlag.AlignRight)
            rh.addWidget(v)
            fv.addWidget(row)
            self._detail_fields[key] = v

        vb.addWidget(fields_w, stretch=1)

        # Footer btns
        foot = QWidget()
        foot.setFixedHeight(40)
        fh = QHBoxLayout(foot)
        fh.setContentsMargins(13, 0, 13, 0)
        fh.setSpacing(5)
        for txt in ["📋","🖨"]:
            b = QPushButton(txt)
            b.setObjectName("mini_btn")
            b.setCursor(Qt.CursorShape.PointingHandCursor)
            fh.addWidget(b)
        d = QPushButton("🗑")
        d.setObjectName("mini_btn_del")
        d.setCursor(Qt.CursorShape.PointingHandCursor)
        fh.addWidget(d)
        vb.addWidget(foot)

        return self._detail

    # ── Logic ─────────────────────────────────
    def refresh(self):
        rows = fetch_history(100)
        self._load_rows(rows)
        self._update_nat_chart(rows)

    def _do_search(self, q: str):
        rows = search_db(q) if q.strip() else fetch_history(100)
        self._load_rows(rows)

    def _load_rows(self, rows):
        self._table.setRowCount(0)
        self._count_badge.setText(f"{len(rows)} سجل")

        for row in rows:
            rid, scan_time, name, passport, nationality = row
            date_part = scan_time[:10] if scan_time else "—"
            time_part = scan_time[11:19] if len(scan_time) > 10 else "—"

            r = self._table.rowCount()
            self._table.insertRow(r)
            self._table.setRowHeight(r, 32)

            vals = [date_part, time_part, name, passport, "—", nationality, "—", "—"]
            for c, val in enumerate(vals):
                item = QTableWidgetItem(str(val) if val else "—")
                item.setTextAlignment(Qt.AlignmentFlag.AlignVCenter | Qt.AlignmentFlag.AlignLeft)
                if c == 1:
                    item.setForeground(QColor("#00aaff"))
                elif c == 2:
                    item.setForeground(QColor("#d8e8f8"))
                elif c == 3:
                    item.setForeground(QColor("#00aaff"))
                self._table.setItem(r, c, item)

    def _on_select(self):
        row = self._table.currentRow()
        if row < 0: return
        def get(col): return self._table.item(row, col).text() if self._table.item(row, col) else "—"

        self._detail_fields["name"].setText(get(2))
        self._detail_fields["pass"].setText(get(3))
        self._detail_fields["dob"].setText(get(4))
        self._detail_fields["nat"].setText(get(5))
        self._detail_fields["sex"].setText(get(6))
        self._detail_fields["date"].setText(get(0))
        self._detail_fields["time"].setText(get(1))
        self._detail_fields["strat"].setText(get(7))
        self._detail_ts.setText(f"{get(0)} {get(1)}")

    def _update_nat_chart(self, rows):
        # حذف الصفوف القديمة غير العنوان
        while self._nat_vb.count() > 1:
            item = self._nat_vb.takeAt(1)
            if item.widget():
                item.widget().deleteLater()

        # إحصاء الجنسيات
        counts = {}
        for _, _, _, _, nat in rows:
            counts[nat] = counts.get(nat, 0) + 1

        total = max(sum(counts.values()), 1)
        flags = {"JOR":"🇯🇴","EGY":"🇪🇬","SAU":"🇸🇦","GBR":"🇬🇧","USA":"🇺🇸",
                 "LBN":"🇱🇧","DEU":"🇩🇪","TUR":"🇹🇷","SYR":"🇸🇾","IRQ":"🇮🇶"}

        for nat, count in sorted(counts.items(), key=lambda x: -x[1])[:7]:
            row = QWidget()
            rh = QHBoxLayout(row)
            rh.setContentsMargins(0, 2, 0, 2)
            rh.setSpacing(5)

            fl = QLabel(flags.get(nat, "🌍"))
            fl.setFont(QFont("Segoe UI Emoji", 12))
            fl.setFixedWidth(20)
            rh.addWidget(fl)

            bar_bg = QFrame()
            bar_bg.setFixedHeight(4)
            bar_bg.setStyleSheet("background:rgba(255,255,255,0.05);border-radius:2px;")
            bar_fill = QFrame(bar_bg)
            pct = int((count / total) * 100)
            bar_fill.setStyleSheet("background:qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #00aaff,stop:1 #7c4dff);border-radius:2px;")
            bar_fill.setGeometry(0, 0, pct, 4)
            rh.addWidget(bar_bg, stretch=1)

            n = QLabel(str(count))
            n.setStyleSheet("font-size:8px;color:#3a5a7a;font-weight:600;")
            n.setFixedWidth(16)
            n.setAlignment(Qt.AlignmentFlag.AlignRight)
            rh.addWidget(n)

            self._nat_vb.addWidget(row)

        self._nat_vb.addStretch()

    def _export_csv(self):
        from PyQt6.QtWidgets import QFileDialog
        import csv
        path, _ = QFileDialog.getSaveFileName(self, "تصدير CSV", "scanport_export.csv", "CSV (*.csv)")
        if not path: return
        rows = fetch_history(9999)
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.writer(f)
            w.writerow(["التاريخ","الاسم","رقم الجواز","الجنسية"])
            for _, t, name, passport, nat in rows:
                w.writerow([t, name, passport, nat])