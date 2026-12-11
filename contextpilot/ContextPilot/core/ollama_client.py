"""Wrapper around Ollama for local LLM inference."""
import ollama
from config import OLLAMA_HOST, DEFAULT_MODEL, FALLBACK_MODELS


def _client():
    return ollama.Client(host=OLLAMA_HOST)


def is_available() -> bool:
    try:
        _client().list()
        return True
    except Exception:
        return False


def list_models() -> list[str]:
    try:
        resp = _client().list()
        models = resp.get("models", []) if isinstance(resp, dict) else getattr(resp, "models", [])
        out = []
        for m in models:
            name = m.get("name") if isinstance(m, dict) else getattr(m, "model", None) or getattr(m, "name", None)
            if name:
                out.append(name)
        return out
    except Exception:
        return []


def resolve_model(model: str = None) -> str:
    available = list_models()
    if model and model in available:
        return model
    for candidate in FALLBACK_MODELS:
        if candidate in available:
            return candidate
    return available[0] if available else (model or DEFAULT_MODEL)


def generate(prompt: str, system: str = "", model: str = None, stream: bool = False):
    model = resolve_model(model)
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    try:
        resp = _client().chat(model=model, messages=messages, stream=stream)
        if stream:
            return resp
        return resp["message"]["content"] if isinstance(resp, dict) else resp.message.content
    except Exception as e:
        return f"[Ollama error] {e}\n\nIs Ollama running? Try: `ollama serve`"


def chat(messages: list[dict], system: str = "", model: str = None):
    model = resolve_model(model)
    full = []
    if system:
        full.append({"role": "system", "content": system})
    full.extend(messages)
    try:
        resp = _client().chat(model=model, messages=full)
        return resp["message"]["content"] if isinstance(resp, dict) else resp.message.content
    except Exception as e:
        return f"[Ollama error] {e}"