"""
db.py — Trend Log Storage

SQLite storage for BMS reading history — every simulated reading round is
logged with a timestamp, enabling a trend view (the "T" in BMS trend/alarm
monitoring) rather than just showing live values with no history.
"""
import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).parent / "trend_log.db"

SCHEMA = """
CREATE TABLE IF NOT EXISTS readings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    point_id TEXT NOT NULL,
    label TEXT NOT NULL,
    equipment_group TEXT,
    point_type TEXT NOT NULL,
    value TEXT NOT NULL,
    unit TEXT,
    alarm_status TEXT NOT NULL,
    recorded_at TEXT NOT NULL
);
"""

MAX_LOG_ROWS = 500  # trim old rows beyond this to keep the db small


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_conn()
    conn.execute(SCHEMA)
    conn.commit()
    conn.close()


def log_readings(readings: list):
    conn = get_conn()
    now = datetime.now().isoformat(timespec="seconds")
    conn.executemany(
        """INSERT INTO readings (point_id, label, equipment_group, point_type, value, unit, alarm_status, recorded_at)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        [(r["point_id"], r["label"], r["group"], r["type"], str(r["value"]), r["unit"], r["alarm_status"], now)
         for r in readings]
    )
    conn.commit()

    # Trim old rows to keep db small
    count = conn.execute("SELECT COUNT(*) AS c FROM readings").fetchone()["c"]
    if count > MAX_LOG_ROWS:
        excess = count - MAX_LOG_ROWS
        conn.execute(
            "DELETE FROM readings WHERE id IN (SELECT id FROM readings ORDER BY id ASC LIMIT ?)",
            (excess,)
        )
        conn.commit()
    conn.close()


def get_recent_log(limit: int = 20) -> list:
    conn = get_conn()
    rows = conn.execute(
        "SELECT * FROM readings ORDER BY id DESC LIMIT ?", (limit,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]


def get_trend_for_point(point_id: str, limit: int = 15) -> list:
    conn = get_conn()
    rows = conn.execute(
        "SELECT value, recorded_at FROM readings WHERE point_id = ? ORDER BY id DESC LIMIT ?",
        (point_id, limit)
    ).fetchall()
    conn.close()
    return list(reversed([dict(r) for r in rows]))
