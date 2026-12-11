"""Builds prompts with RAG context + memory + history."""
from config import SYSTEM_PROMPT
from modules import knowledge, memory, work_manager


def build_system_prompt() -> str:
    parts = [SYSTEM_PROMPT]
    mem = memory.as_context()
    if mem:
        parts.append(mem)
    return "\n\n".join(parts)


def build_user_prompt(user_msg: str, use_rag: bool = True) -> str:
    context_parts = []
    if use_rag:
        hits = knowledge.search(user_msg)
        ctx = knowledge.build_context(hits)
        if ctx:
            context_parts.append("Relevant document excerpts:\n" + ctx)
    context_parts.append(work_manager.pending_summary())
    return "\n\n".join(context_parts) + f"\n\nUser question: {user_msg}"