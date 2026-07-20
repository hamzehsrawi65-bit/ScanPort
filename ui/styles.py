# ================================================
#   ScanPort — ui/styles.py
#   الثيم الكامل — Dark Glass
# ================================================

STYLE = """
/* ── Global ── */
* {
    font-family: 'Segoe UI', sans-serif;
    color: #e8f0fe;
}

QWidget#root {
    background: #060d14;
}

/* ── Sidebar ── */
QFrame#sidebar {
    background: #06101e;
    border-right: 1px solid rgba(0,170,255,0.1);
}

QLabel#logo {
    color: #00aaff;
    background: qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 #0077c8,stop:1 #7c4dff);
    border-radius: 9px;
    padding: 4px;
}

QLabel#online_dot {
    color: #00e676;
    font-size: 10px;
}

/* Sidebar nav buttons */
QPushButton[checkable="true"] {
    background: transparent;
    border: none;
    border-radius: 9px;
    font-size: 18px;
    color: #2a4565;
}
QPushButton[checkable="true"]:hover {
    background: rgba(0,170,255,0.1);
    color: #7ab8e0;
}
QPushButton[checkable="true"]:checked {
    background: rgba(0,170,255,0.18);
    color: #00aaff;
    border-left: 3px solid #00aaff;
}

/* ── Topbar ── */
QFrame#topbar {
    background: rgba(6,13,20,0.97);
    border-bottom: 1px solid rgba(0,170,255,0.12);
}

QLabel#page_title {
    font-size: 14px;
    font-weight: 700;
    color: #e8f0fe;
}

QLabel#page_sub {
    font-size: 10px;
    color: #2a4565;
    margin-left: 6px;
}

QLabel#clock {
    font-family: Consolas;
    font-size: 10px;
    color: #3a5a7a;
    margin-right: 10px;
}

QLabel#online_badge {
    color: #00e676;
    font-size: 10px;
    background: rgba(0,230,118,0.07);
    border: 1px solid rgba(0,230,118,0.2);
    border-radius: 10px;
    padding: 3px 10px;
}

/* ── Main Pages Area ── */
QFrame#main_area {
    background: #060d14;
}

QStackedWidget#pages {
    background: #060d14;
}

/* ── Action Buttons ── */
QPushButton#btn_primary {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #0077c8,stop:1 #00aaff);
    border: none;
    border-radius: 9px;
    padding: 9px 16px;
    font-size: 11px;
    font-weight: 600;
    color: white;
}
QPushButton#btn_primary:hover {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #0088dd,stop:1 #22bbff);
}
QPushButton#btn_primary:pressed { padding-top: 11px; }

QPushButton#btn_purple {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #5230cc,stop:1 #7c4dff);
    border: none; border-radius: 9px;
    padding: 9px 16px; font-size: 11px; font-weight: 600; color: white;
}
QPushButton#btn_purple:hover { filter: brightness(1.15); }

QPushButton#btn_orange {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #c06000,stop:1 #ff9800);
    border: none; border-radius: 9px;
    padding: 9px 16px; font-size: 11px; font-weight: 600; color: white;
}

QPushButton#btn_ghost {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 9px;
    padding: 9px 16px; font-size: 11px; font-weight: 600; color: #7a9cbf;
}
QPushButton#btn_ghost:hover { background: rgba(255,255,255,0.09); }

QPushButton#btn_danger {
    background: qlineargradient(x1:0,y1:0,x2:1,y2:0,stop:0 #a01010,stop:1 #ff3333);
    border: none; border-radius: 9px;
    padding: 9px 16px; font-size: 11px; font-weight: 600; color: white;
}

/* ── Cards ── */
QFrame#guest_card {
    background: rgba(10,22,40,0.9);
    border: 1px solid rgba(0,170,255,0.18);
    border-radius: 14px;
}

QFrame#status_bar_success {
    background: rgba(0,230,118,0.06);
    border: 1px solid rgba(0,230,118,0.2);
    border-radius: 10px;
}
QFrame#status_bar_processing {
    background: rgba(0,170,255,0.06);
    border: 1px solid rgba(0,170,255,0.2);
    border-radius: 10px;
}
QFrame#status_bar_failed {
    background: rgba(255,82,82,0.06);
    border: 1px solid rgba(255,82,82,0.2);
    border-radius: 10px;
}

/* ── Field Labels ── */
QLabel#field_key {
    font-size: 9px;
    color: #3a5a7a;
}
QLabel#field_val {
    font-size: 12px;
    font-weight: 600;
    color: #00e676;
}

/* ── History Table ── */
QTableWidget {
    background: rgba(8,18,32,0.8);
    border: 1px solid rgba(0,170,255,0.1);
    border-radius: 10px;
    gridline-color: rgba(255,255,255,0.03);
    selection-background-color: rgba(0,170,255,0.15);
    font-size: 10px;
}
QTableWidget::item {
    padding: 6px 8px;
    color: #c8d8e8;
    border-bottom: 1px solid rgba(255,255,255,0.03);
}
QTableWidget::item:selected {
    background: rgba(0,170,255,0.12);
    color: #e8f0fe;
    border-left: 2px solid #00aaff;
}
QHeaderView::section {
    background: rgba(0,170,255,0.07);
    color: #2a5a8a;
    font-size: 9px;
    font-weight: 700;
    padding: 8px;
    border: none;
    border-bottom: 1px solid rgba(0,170,255,0.15);
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* ── Search Box ── */
QLineEdit#search_box {
    background: rgba(10,22,40,0.9);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 8px;
    padding: 7px 12px;
    font-size: 11px;
    color: #e8f0fe;
}
QLineEdit#search_box:focus {
    border-color: rgba(0,170,255,0.45);
}

/* ── Stat Cards ── */
QFrame#stat_card {
    background: rgba(10,22,40,0.9);
    border: 1px solid rgba(255,255,255,0.06);
    border-radius: 10px;
}
QLabel#stat_num {
    font-size: 22px;
    font-weight: 700;
    color: #00aaff;
}
QLabel#stat_label {
    font-size: 9px;
    color: #2a4060;
}
QLabel#stat_trend {
    font-size: 8px;
    color: #00e676;
}

/* ── Scrollbar ── */
QScrollBar:vertical {
    background: transparent;
    width: 4px;
}
QScrollBar::handle:vertical {
    background: #1a3050;
    border-radius: 2px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0;
}

/* ── Settings ── */
QFrame#settings_section {
    background: rgba(10,22,40,0.9);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 12px;
    padding: 10px;
}
QLabel#settings_section_title {
    font-size: 10px;
    font-weight: 700;
    color: #5a7a9a;
}

/* ── ComboBox / DateEdit ── */
QComboBox, QDateEdit, QLineEdit {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 6px;
    padding: 5px 8px;
    font-size: 10px;
    color: #e8f0fe;
}
QComboBox:focus, QDateEdit:focus, QLineEdit:focus {
    border-color: rgba(0,170,255,0.4);
}
QComboBox QAbstractItemView {
    background: #0f1f36;
    border: 1px solid rgba(0,170,255,0.2);
    selection-background-color: rgba(0,170,255,0.2);
    color: #e8f0fe;
}

/* ── Toggle Switch (using QPushButton) ── */
QPushButton#toggle_on {
    background: rgba(0,170,255,0.5);
    border: none;
    border-radius: 10px;
    min-width: 36px; max-width: 36px;
    min-height: 20px; max-height: 20px;
    color: white; font-size: 8px;
}
QPushButton#toggle_off {
    background: rgba(255,255,255,0.1);
    border: none;
    border-radius: 10px;
    min-width: 36px; max-width: 36px;
    min-height: 20px; max-height: 20px;
    color: #3a5a7a; font-size: 8px;
}

/* ── Export Button ── */
QPushButton#btn_export {
    background: rgba(0,230,118,0.08);
    border: 1px solid rgba(0,230,118,0.22);
    border-radius: 8px;
    padding: 7px 14px;
    font-size: 10px;
    font-weight: 600;
    color: #00e676;
}
QPushButton#btn_export:hover {
    background: rgba(0,230,118,0.15);
}

/* ── Mini Buttons ── */
QPushButton#mini_btn {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 5px;
    padding: 3px 9px;
    font-size: 9px;
    color: #6a8aaa;
}
QPushButton#mini_btn:hover {
    border-color: #00aaff;
    color: #00aaff;
}

QPushButton#mini_btn_del {
    background: rgba(255,82,82,0.04);
    border: 1px solid rgba(255,82,82,0.18);
    border-radius: 5px;
    padding: 3px 9px;
    font-size: 9px;
    color: #ff5252;
}
QPushButton#mini_btn_del:hover {
    background: rgba(255,82,82,0.1);
}
"""