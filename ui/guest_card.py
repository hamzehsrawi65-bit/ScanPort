# ================================================
#   ScanPort — ui/guest_card.py
#   بطاقة عرض بيانات الضيف
# ================================================

import os
import tkinter as tk
from datetime import datetime
from PIL import Image, ImageTk
from config import *


class GuestCard(tk.Frame):
    """بطاقة احترافية تعرض بيانات الجواز المستخرجة"""

    FIELDS = [
        ("👤  الاسم الكامل",   "Name"),
        ("🛂  رقم الجواز",     "Passport Number"),
        ("🎂  تاريخ الميلاد",  "Date of Birth"),
        ("🌍  الجنسية",        "Nationality"),
        ("⚧   الجنس",          "Sex"),
    ]

    def __init__(self, parent):
        super().__init__(parent, bg=CARD, bd=0)
        self._tk_img = None
        self._build()
        self.clear()

    def _build(self):
        # شريط علوي ملون
        tk.Frame(self, bg=ACCENT, height=4).pack(fill="x")

        # ── Header
        hdr = tk.Frame(self, bg=CARD, pady=10)
        hdr.pack(fill="x", padx=16)

        tk.Label(hdr, text="بيانات الجواز",
                 font=FONT_HEADER, bg=CARD, fg=ACCENT).pack(side="left")

        self.lbl_time = tk.Label(hdr, text="",
                                  font=FONT_SMALL, bg=CARD, fg=SUBTEXT)
        self.lbl_time.pack(side="right")

        # ── Body: صورة + حقول
        body = tk.Frame(self, bg=CARD)
        body.pack(fill="both", expand=True, padx=16, pady=4)

        # صورة الجواز
        self.img_frame = tk.Frame(body, bg=BORDER, width=140, height=180)
        self.img_frame.pack(side="left", padx=(0, 16))
        self.img_frame.pack_propagate(False)

        self.img_label = tk.Label(self.img_frame,
                                   text="🖼\nلا توجد\nصورة",
                                   font=FONT_SMALL, bg=BORDER,
                                   fg=SUBTEXT, justify="center")
        self.img_label.pack(expand=True)

        # الحقول
        fields_frame = tk.Frame(body, bg=CARD)
        fields_frame.pack(side="left", fill="both", expand=True)

        self.value_labels = {}
        for label_text, key in self.FIELDS:
            row = tk.Frame(fields_frame, bg=CARD, pady=6)
            row.pack(fill="x")

            tk.Label(row, text=label_text, font=FONT_SMALL,
                     bg=CARD, fg=SUBTEXT, width=18, anchor="w").pack(side="left")

            val = tk.Label(row, text="—", font=FONT_BODY,
                           bg=CARD, fg=TEXT, anchor="w")
            val.pack(side="left", fill="x", expand=True)
            self.value_labels[key] = val

        # ── شارة الـ strategy
        self.badge = tk.Label(self, text="", font=FONT_SMALL,
                               bg=CARD, fg=SUBTEXT)
        self.badge.pack(anchor="e", padx=16, pady=4)

        # خط سفلي
        tk.Frame(self, bg=BORDER, height=1).pack(fill="x", padx=16)

    def display(self, data: dict, img_path: str = None, strategy: str = ""):
        """يعبّي الكارد بالبيانات"""

        for key, lbl in self.value_labels.items():
            val = data.get(key, "—") or "—"

            if key == "Sex":
                val = SEX_LABELS.get(val, val)

            if key == "Nationality":
                flag = NAT_FLAGS.get(val, "🌍")
                val  = f"{flag}  {val}"

            color = ACCENT2 if val not in ("—", "") else SUBTEXT
            lbl.config(text=val, fg=color)

        # الوقت
        self.lbl_time.config(
            text=datetime.now().strftime("🕐  %Y-%m-%d  %H:%M:%S")
        )

        # الصورة
        if img_path and os.path.exists(img_path):
            try:
                im = Image.open(img_path)
                im.thumbnail((138, 178))
                self._tk_img = ImageTk.PhotoImage(im)
                self.img_label.config(image=self._tk_img, text="")
            except Exception:
                pass

        # الشارة
        self.badge.config(
            text=f"✅  Strategy: {strategy}" if strategy else "",
            fg=ACCENT2
        )

    def clear(self):
        """يمسح الكارد ويرجعه للحالة الافتراضية"""
        for lbl in self.value_labels.values():
            lbl.config(text="—", fg=SUBTEXT)
        self.img_label.config(image="", text="🖼\nلا توجد\nصورة")
        self._tk_img = None
        self.lbl_time.config(text="")
        self.badge.config(text="")