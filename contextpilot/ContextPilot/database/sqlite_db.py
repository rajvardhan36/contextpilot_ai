"""SQLite layer for tasks, notes, memory, and settings."""
import sqlite3
import json
from datetime import datetime
from pathlib import Path
from config import SQLITE_PATH


def _conn():
    conn = sqlite3.connect(SQLITE_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with _conn() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT DEFAULT 'Medium',
            status TEXT DEFAULT 'Pending',
            deadline TEXT,
            created_at TEXT
        );
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            content TEXT,
            created_at TEXT
        );
        CREATE TABLE IF NOT EXISTS memory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            key TEXT,
            value TEXT,
            created_at TEXT
        );
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            role TEXT,
            content TEXT,
            created_at TEXT
        );
        CREATE TABLE IF NOT EXISTS settings (
            key TEXT PRIMARY KEY,
            value TEXT
        );
        """)


def _now():
    return datetime.utcnow().isoformat()


# ---------- Tasks ----------
def add_task(title, description="", priority="Medium", deadline=""):
    with _conn() as c:
        c.execute(
            "INSERT INTO tasks (title,description,priority,deadline,created_at) VALUES (?,?,?,?,?)",
            (title, description, priority, deadline, _now()),
        )


def list_tasks(status=None):
    q = "SELECT * FROM tasks"
    params = ()
    if status:
        q += " WHERE status=?"
        params = (status,)
    q += " ORDER BY CASE priority WHEN 'High' THEN 1 WHEN 'Medium' THEN 2 ELSE 3 END, id DESC"
    with _conn() as c:
        return [dict(r) for r in c.execute(q, params).fetchall()]


def update_task_status(task_id, status):
    with _conn() as c:
        c.execute("UPDATE tasks SET status=? WHERE id=?", (status, task_id))


def delete_task(task_id):
    with _conn() as c:
        c.execute("DELETE FROM tasks WHERE id=?", (task_id,))


# ---------- Notes ----------
def add_note(title, content):
    with _conn() as c:
        c.execute("INSERT INTO notes (title,content,created_at) VALUES (?,?,?)",
                  (title, content, _now()))


def list_notes():
    with _conn() as c:
        return [dict(r) for r in c.execute("SELECT * FROM notes ORDER BY id DESC").fetchall()]


# ---------- Memory ----------
def add_memory(key, value):
    with _conn() as c:
        c.execute("INSERT INTO memory (key,value,created_at) VALUES (?,?,?)",
                  (key, value, _now()))


def list_memory():
    with _conn() as c:
        return [dict(r) for r in c.execute("SELECT * FROM memory ORDER BY id DESC").fetchall()]


def delete_memory(mid):
    with _conn() as c:
        c.execute("DELETE FROM memory WHERE id=?", (mid,))


# ---------- Chat History ----------
def save_message(role, content):
    with _conn() as c:
        c.execute("INSERT INTO chat_history (role,content,created_at) VALUES (?,?,?)",
                  (role, content, _now()))


def get_chat_history(limit=50):
    with _conn() as c:
        rows = c.execute(
            "SELECT * FROM chat_history ORDER BY id DESC LIMIT ?", (limit,)
        ).fetchall()
        return [dict(r) for r in reversed(rows)]


def clear_chat():
    with _conn() as c:
        c.execute("DELETE FROM chat_history")


# ---------- Settings ----------
def get_setting(key, default=None):
    with _conn() as c:
        r = c.execute("SELECT value FROM settings WHERE key=?", (key,)).fetchone()
        return r["value"] if r else default


def set_setting(key, value):
    with _conn() as c:
        c.execute("INSERT OR REPLACE INTO settings (key,value) VALUES (?,?)",
                  (key, str(value)))