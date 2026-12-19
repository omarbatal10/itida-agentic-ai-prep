"""Day 3 practice: wrap yesterday's SQLite code in a class (OOP review).

Complete the four TODOs yourself. Success check: run this file twice;
the row count must not grow on the second run, and hottest() must
return the correct maximum temperature.
"""

import sqlite3


class WeatherStore:
    def __init__(self, db_path="day3_weather.db"):
        # TODO 1: open the connection, create table weather
        # (time TEXT UNIQUE, temp REAL, humidity INTEGER), commit.
        pass

    def save(self, rows):
        # TODO 2: rows is a list of (time, temp, humidity) tuples.
        # Insert with executemany + INSERT OR IGNORE, then commit.
        pass

    def hottest(self):
        # TODO 3: return MAX(temp) from the weather table.
        pass

    def count(self):
        cur = self.conn.execute("SELECT COUNT(*) FROM weather")
        return cur.fetchone()[0]

    def close(self):
        # TODO 4: close the connection.
        pass


if __name__ == "__main__":
    sample = [
        ("2026-12-18T06:00", 14.5, 60),
        ("2026-12-18T09:00", 18.0, 55),
        ("2026-12-18T12:00", 21.5, 48),
    ]
    store = WeatherStore()
    store.save(sample)
    print("rows:", store.count())       # expect 3, even on a second run
    print("hottest:", store.hottest())  # expect 21.5
    store.close()
