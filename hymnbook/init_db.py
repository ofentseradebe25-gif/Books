"""Create the SQLite database and load hymns from data/hymns.json.

Safe to run repeatedly: existing hymns are updated, new ones are added.
"""
import json
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "hymns.json")

SCHEMA = """
CREATE TABLE IF NOT EXISTS hymns (
    number     INTEGER PRIMARY KEY,
    title      TEXT NOT NULL,
    first_line TEXT NOT NULL,
    author     TEXT,
    lyrics     TEXT NOT NULL
);
"""


def db_path():
    return os.environ.get("HYMNBOOK_DB", os.path.join(BASE_DIR, "hymns.db"))


def main():
    with open(DATA_PATH, encoding="utf-8") as f:
        hymns = json.load(f)
    conn = sqlite3.connect(db_path())
    conn.executescript(SCHEMA)
    conn.executemany(
        "INSERT OR REPLACE INTO hymns (number, title, first_line, author, lyrics) "
        "VALUES (:number, :title, :first_line, :author, :lyrics)",
        hymns,
    )
    conn.commit()
    conn.close()
    print(f"Loaded {len(hymns)} hymns into {db_path()}")


if __name__ == "__main__":
    main()
