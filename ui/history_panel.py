# ================================================
#   ScanPort — ui/history_panel.py
#   لوحة السجل التاريخي مع البحث
# ================================================

import tkinter as tk
from tkinter import ttk
from config import *
from core.database import fetch_history, search_db


class HistoryPanel(tk.Frame):
    """لوحة السجل على اليمين مع بحث فوري"""

    def __init__(self, parent):
        super().__init__(parent, bg=PANEL)
        self._build()

    def _build(self):
        # ── Header
        hdr = tk.Frame(self, bg=PANEL)
        hdr.pack(fill="x", padx=10, pady=(12, 4))

        tk.Label(hdr, text="📋  السجل", font=FONT_HEADER,
                 bg=PANEL, fg=ACCENT).pack(side="left")

        tk.Button(hdr, text="🔄", font=FONT_SMALL,
                  bg=PANEL, fg=SUBTEXT, relief="flat",
                  cursor="hand2", command=self.refresh).pack(side="right")

        # ── Search
        sf = tk.Frame(self, bg=PANEL)
        sf.pack(fill="x", padx=10, pady=4)

        tk.Label(sf, text="🔍  بحث:", font=FONT_SMALL,
                 bg=PANEL, fg=SUBTEXT).pack(anchor="w")

        self.search_var = tk.StringVar()
        self.search_var.trace_add("write", lambda *_: self._do_search())

        tk.Entry(sf, textvariable=self.search_var,
                 font=FONT_SMALL, bg=CARD, fg=TEXT,
                 insertbackground=TEXT, relief="flat"
                 ).pack(fill="x", ipady=5, pady=2)

        # ── Treeview
        self._style_tree()

        cols = ("الوقت", "الاسم", "الجواز", "الجنسية")
        self.tree = ttk.Treeview(self, columns=cols, show="headings",
                                  style="SP.Treeview", height=22)

        widths = {"الوقت": 100, "الاسم": 140, "الجواز": 90, "الجنسية": 70}
        for c in cols:
            self.tree.heading(c, text=c)
            self.tree.column(c, width=widths.get(c, 90), anchor="center")

        sb = ttk.Scrollbar(self, orient="vertical",
                            command=self.tree.yview)
        self.tree.configure(yscroll=sb.set)

        self.tree.pack(side="left", fill="both",
                       expand=True, padx=(10, 0), pady=4)
        sb.pack(side="right", fill="y", pady=4, padx=(0, 4))

        self.refresh()

    def _style_tree(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("SP.Treeview",
                        background=CARD, foreground=TEXT,
                        fieldbackground=CARD, rowheight=26,
                        font=FONT_SMALL)
        style.configure("SP.Treeview.Heading",
                        background=PANEL, foreground=ACCENT,
                        font=FONT_SMALL)
        style.map("SP.Treeview",
                  background=[("selected", ACCENT)],
                  foreground=[("selected", "white")])

    def _load(self, rows):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for row in rows:
            _, t, name, passport, nat = row
            self.tree.insert("", "end",
                             values=(t[:16], name, passport, nat))

    def refresh(self):
        self._load(fetch_history())

    def _do_search(self):
        q = self.search_var.get().strip()
        self._load(search_db(q) if q else fetch_history())