import sqlite3
from pathlib import Path
from datetime import datetime, timezone

DB_PATH = Path(__file__).resolve().parent.parent / "resqai.db"

def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS reports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                category TEXT,
                urgency TEXT,
                location TEXT,
                description TEXT,
                summary TEXT
            )
        """)
        conn.commit()

def save_report(result, description, location):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """INSERT INTO reports (created_at, category, urgency, location, description, summary)
               VALUES (?, ?, ?, ?, ?, ?)""",
            (
                datetime.now(timezone.utc).isoformat(),
                result.get("category", "Other"),
                result.get("urgency", "MEDIUM"),
                location,
                description[:3000],
                result.get("summary", "")
            )
        )
        conn.commit()
