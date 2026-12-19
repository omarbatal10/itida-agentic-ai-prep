"""يوم 2 — تطبيق SQLite. كمّل الـ TODOs الخمسة بنفسك وشغّل الملف مرتين."""
import sqlite3

DB_PATH = "weather.db"

# صفوف تجريبية على نفس شكل rows من مشروع امبارح: (time, temp, humidity)
SAMPLE_ROWS = [
    ("2026-12-17T06:00", 14.2, 62),
    ("2026-12-17T09:00", 18.5, 48),
    ("2026-12-17T12:00", 23.1, 35),
    ("2026-12-17T15:00", 24.0, 31),
]


def init_db(conn):
    # TODO 1: أنشئ جدول weather لو مش موجود:
    #   time TEXT UNIQUE, temp REAL, humidity INTEGER
    # تلميح: CREATE TABLE IF NOT EXISTS ...
    pass


def insert_rows(conn, rows):
    # TODO 2: أدخل كل الصفوف مرة واحدة بـ executemany
    # TODO 5: خلّي الإدخال يتجاهل المكرر (INSERT OR IGNORE)
    # ما تنساش commit
    pass


def all_rows(conn):
    # TODO 3: ارجع بكل الصفوف مرتبة بالوقت (SELECT ... ORDER BY time)
    return []


def hot_rows(conn, min_temp):
    # TODO 4: ارجع بالصفوف اللي حرارتها أكبر من min_temp
    # استخدم ? ومرّر القيمة لوحدها — ممنوع f-string في الـ SQL
    return []


def main():
    conn = sqlite3.connect(DB_PATH)
    init_db(conn)
    insert_rows(conn, SAMPLE_ROWS)

    rows = all_rows(conn)
    print(f"عدد الصفوف: {len(rows)}")
    for row in rows:
        print(row)

    print("الصفوف الحارة (>20):", hot_rows(conn, 20))
    conn.close()
    print("شغّل الملف تاني: العدد المفروض يفضل زي ما هو.")


if __name__ == "__main__":
    main()
