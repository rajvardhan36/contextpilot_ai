"""Lightweight intent routing to local tools."""
from modules import work_manager, meeting_assistant, memory

INTENTS = [
    ("pending_tasks", ["pending task", "what tasks", "to do", "todo"]),
    ("priority", ["highest priority", "most important task"]),
    ("agenda", ["meeting agenda", "prepare agenda", "create agenda"]),
    ("summary", ["summarize", "summary of", "meeting summary"]),
    ("remember", ["remember that", "remember:"]),
]


def detect_intent(text: str) -> str:
    t = text.lower()
    for name, keys in INTENTS:
        for k in keys:
            if k in t:
                return name
    return "chat"


def handle_tool(intent: str, text: str):
    if intent == "pending_tasks":
        return work_manager.pending_summary()
    if intent == "priority":
        return work_manager.highest_priority()
    if intent == "agenda":
        return meeting_assistant.make_agenda(text)
    if intent == "summary":
        return meeting_assistant.summarize_notes(text)
    if intent == "remember":
        body = text.split("remember", 1)[-1].lstrip(" :")
        key, _, val = body.partition(" that ")
        if not val:
            key, _, val = body.partition(":")
        memory.remember(key.strip() or "note", val.strip() or body.strip())
        return f"Saved to memory: {key.strip() or 'note'} → {val.strip() or body.strip()}"
    return None