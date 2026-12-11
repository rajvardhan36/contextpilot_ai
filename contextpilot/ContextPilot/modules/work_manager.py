"""Task and note management."""
from database import sqlite_db as db


def create_task(title, description="", priority="Medium", deadline=""):
    db.add_task(title, description, priority, deadline)


def get_tasks(status=None):
    return db.list_tasks(status)


def set_status(task_id, status):
    db.update_task_status(task_id, status)


def remove(task_id):
    db.delete_task(task_id)


def create_note(title, content):
    db.add_note(title, content)


def get_notes():
    return db.list_notes()


def pending_summary() -> str:
    tasks = get_tasks("Pending")
    if not tasks:
        return "No pending tasks."
    lines = [f"- [{t['priority']}] {t['title']} (deadline: {t['deadline'] or 'none'})" for t in tasks]
    return "Pending tasks:\n" + "\n".join(lines)


def highest_priority() -> str:
    tasks = [t for t in get_tasks("Pending")]
    if not tasks:
        return "No pending tasks."
    order = {"High": 0, "Medium": 1, "Low": 2}
    tasks.sort(key=lambda t: order.get(t["priority"], 3))
    t = tasks[0]
    return f"Highest priority: [{t['priority']}] {t['title']} — deadline: {t['deadline'] or 'none'}"