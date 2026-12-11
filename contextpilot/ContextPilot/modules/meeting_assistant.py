"""Meeting utilities built on top of the local LLM."""
from core import ollama_client
from config import SYSTEM_PROMPT


def make_agenda(topic: str, notes: str = "") -> str:
    prompt = (
        f"Create a clear, structured meeting agenda for the topic below.\n"
        f"Use time blocks and clear items.\n\nTopic: {topic}\n"
        f"Context/notes:\n{notes or '(none)'}"
    )
    return ollama_client.generate(prompt, system=SYSTEM_PROMPT)


def summarize_notes(notes: str) -> str:
    prompt = (
        "Summarize these meeting notes into:\n"
        "1) Key discussion points\n2) Decisions made\n3) Action items (with owners)\n\n"
        f"Notes:\n{notes}"
    )
    return ollama_client.generate(prompt, system=SYSTEM_PROMPT)