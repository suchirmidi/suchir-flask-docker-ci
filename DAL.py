
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("projects.db")

def _conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with _conn() as c:
        c.execute('''CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Title TEXT NOT NULL,
            Description TEXT NOT NULL,
            ImageFileName TEXT NOT NULL
        );''')
        c.commit()

def all_projects():
    with _conn() as c:
        cur = c.execute("SELECT Title, Description, ImageFileName FROM projects ORDER BY id DESC")
        return [dict(r) for r in cur.fetchall()]

def add_project(title, description, image_filename):
    with _conn() as c:
        c.execute("INSERT INTO projects (Title, Description, ImageFileName) VALUES (?, ?, ?)", (title, description, image_filename))
        c.commit()
