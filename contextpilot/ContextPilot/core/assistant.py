"""High-level assistant orchestration."""
from core import ollama_client, prompt_manager, tool_manager
from database import sqlite_db


def ask(user_msg: str, model: str, history: list[dict] | None = None, use_rag: bool = True) -> str:
    intent = tool_manager.detect_intent(user_msg)
    if intent != "chat":
        tool_result = tool_manager.handle_tool(intent, user_msg)
        if tool_result is not None:
            reply = tool_result
            sqlite_db.save_message("user", user_msg)
            sqlite_db.save_message("assistant", reply)
            return reply

    system = prompt_manager.build_system_prompt()
    user_prompt = prompt_manager.build_user_prompt(user_msg, use_rag=use_rag)

    # prepend history
    messages = []
    for h in (history or [])[-10:]:
        messages.append({"role": h["role"], "content": h["content"]})
    messages.append({"role": "user", "content": user_prompt})

    reply = ollama_client.chat(messages, system=system, model=model)
    sqlite_db.save_message("user", user_msg)
    sqlite_db.save_message("assistant", reply)
    return reply