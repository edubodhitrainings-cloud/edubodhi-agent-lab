"""Connects the agent to an AI model. You don't need to change this file.

- GeminiLLM uses your own free Gemini API key (set GEMINI_API_KEY as a Codespaces secret).
- ScriptedLLM replays fixed replies. The tests use it, so the automatic checks never need an API key.
"""
import os


class GeminiLLM:
    def __init__(self, model: str | None = None):
        from google import genai  # installed from requirements.txt
        key = os.environ.get("GEMINI_API_KEY")
        if not key:
            raise RuntimeError("Set GEMINI_API_KEY first (Codespaces secret or: export GEMINI_API_KEY=...)")
        self.client = genai.Client(api_key=key)
        # Model names change over time: pick a current free-tier "Flash" model in Google AI Studio.
        self.model = model or os.environ.get("GEMINI_MODEL", "gemini-flash-latest")

    def chat(self, messages: list) -> str:
        system = "\n".join(m["content"] for m in messages if m["role"] == "system")
        convo = "\n\n".join(f'{m["role"].upper()}: {m["content"]}' for m in messages if m["role"] != "system")
        resp = self.client.models.generate_content(
            model=self.model, contents=convo, config={"system_instruction": system, "temperature": 0})
        return resp.text or ""


class ScriptedLLM:
    """Returns the given replies in order and remembers what it was sent."""

    def __init__(self, replies: list):
        self.replies = list(replies)
        self.calls = []

    def chat(self, messages: list) -> str:
        self.calls.append([dict(m) for m in messages])
        return self.replies.pop(0) if self.replies else '{"final": "(no more scripted replies)"}'
