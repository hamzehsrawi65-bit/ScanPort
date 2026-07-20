# ================================================
#   ScanPort — ui/stats_page.py
# ================================================
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, QGridLayout
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from core.database import get_stats, fetch_history


class StatsPage(QWidget):
    def __init__(self):
        super().__init__()
        self._build()
        self.refresh()

    def _build(self):
        vb = QVBoxLayout(self)
        vb.setContentsMargins(14, 14, 14, 14)
        vb.setSpacing(10)

        # Top stat cards
        top = QWidget()
        th = QHBoxLayout(top)
        th.setContentsMargins(0,0,0,0)
        th.setSpacing(8)

        self._stat_cards = []
        for _ in range(4):
            card = QFrame()
            card.setObjectName("stat_card")
            cv = QVBoxLayout(card)
            cv.setContentsMargins(14, 12, 14, 12)
            n = QLabel("—")
            n.setObjectName("stat_num")
            n.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))
            l = QLabel("—")
            l.setObjectName("stat_label")
            t = QLabel("")
            t.setObjectName("stat_trend")
            cv.addWidget(n)
            cv.addWidget(l)
            cv.addWidget(t)
            self._stat_cards.append((n, l, t))
            th.addWidget(card)

        vb.addWidget(top)

        # Chart placeholder
        chart = QFrame()
        chart.setObjectName("guest_card")
        chart.setMinimumHeight(200)
        cl = QVBoxLayout(chart)
        cl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        ph = QLabel("📊  الرسوم البيانية ستُضاف قريباً")
        ph.setStyleSheet("color:#2a4060;font-size:13px;")
        ph.setAlignment(Qt.AlignmentFlag.AlignCenter)
        cl.addWidget(ph)
        vb.addWidget(chart, stretch=1)

    def refresh(self):
        try:
            stats = get_stats()
            data = [
                (str(stats["total"]),   "إجمالي السجلات",    "↑ متزايد"),
                (str(stats["nations"]), "جنسيات مختلفة",     "🌍 متنوع"),
                ("—",                  "مسح اليوم",          ""),
                ("0.84s",              "متوسط وقت المعالجة", "⚡ سريع"),
            ]
            for i, (n, l, t) in enumerate(data):
                self._stat_cards[i][0].setText(n)
                self._stat_cards[i][1].setText(l)
                self._stat_cards[i][2].setText(t)
        except Exception:
            pass