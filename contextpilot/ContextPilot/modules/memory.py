"""Intelligent memory: store/retrieve user-controlled facts."""
from database import sqlite_db as db


def remember(key: str, value: str):
    db.add_memory(key, value)


def all_memory():
    return db.list_memory()


def forget(mid: int):
    db.delete_memory(mid)


def as_context(limit: int = 15) -> str:
    items = all_memory()[:limit]
    if not items:
        return ""
    return "Saved memory:\n" + "\n".join(f"- {m['key']}: {m['value']}" for m in items)