# ================================================
#   ScanPort — core/database.py
#   قاعدة البيانات SQLite
# ================================================

import sqlite3
from datetime import datetime
from config import DB_PATH


def init_db():
    """إنشاء الجداول إذا ما كانت موجودة"""
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS scans (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            scan_time   TEXT,
            name        TEXT,
            passport_no TEXT,
            dob         TEXT,
            nationality TEXT,
            sex         TEXT,
            image_path  TEXT,
            strategy    TEXT
        )
    """)
    con.commit()
    con.close()


def save_scan(data: dict, image_path: str, strategy: str):
    """حفظ نتيجة المسح في قاعدة البيانات"""
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("""
        INSERT INTO scans
            (scan_time, name, passport_no, dob, nationality, sex, image_path, strategy)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        data.get("Name", ""),
        data.get("Passport Number", ""),
        data.get("Date of Birth", ""),
        data.get("Nationality", ""),
        data.get("Sex", ""),
        image_path or "",
        strategy or "",
    ))
    con.commit()
    con.close()


def fetch_history(limit: int = 50):
    """جلب آخر السجلات"""
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("""
        SELECT id, scan_time, name, passport_no, nationality
        FROM scans
        ORDER BY id DESC
        LIMIT ?
    """, (limit,))
    rows = cur.fetchall()
    con.close()
    return rows


def search_db(query: str):
    """بحث بالاسم أو رقم الجواز أو الجنسية"""
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    q = f"%{query}%"
    cur.execute("""
        SELECT id, scan_time, name, passport_no, nationality
        FROM scans
        WHERE name LIKE ? OR passport_no LIKE ? OR nationality LIKE ?
        ORDER BY id DESC
    """, (q, q, q))
    rows = cur.fetchall()
    con.close()
    return rows


def delete_scan(scan_id: int):
    """حذف سجل معين"""
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("DELETE FROM scans WHERE id = ?", (scan_id,))
    con.commit()
    con.close()


def get_stats():
    """إحصائيات سريعة"""
    con = sqlite3.connect(DB_PATH)
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM scans")
    total = cur.fetchone()[0]
    cur.execute("SELECT COUNT(DISTINCT nationality) FROM scans")
    nations = cur.fetchone()[0]
    cur.execute("SELECT scan_time FROM scans ORDER BY id DESC LIMIT 1")
    last = cur.fetchone()
    con.close()
    return {
        "total":   total,
        "nations": nations,
        "last":    last[0] if last else "—",
    }