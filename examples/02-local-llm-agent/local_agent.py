#!/usr/bin/env python3
"""Local LLM structured triage agent with offline fake and opt-in Ollama adapter."""
from __future__ import annotations

import argparse
import json
import os
import urllib.request
from typing import Protocol


class LocalModelAdapter(Protocol):
    def chat_json(self, system_prompt: str, user_prompt: str) -> dict: ...


class FakeOllamaAdapter:
    """Deterministic offline adapter for testing and CI without a running GPU/Ollama server."""

    def chat_json(self, system_prompt: str, user_prompt: str) -> dict:
        low = user_prompt.lower()
        if "503" in low or "outage" in low or "down" in low:
            return {"severity": "high", "category": "availability", "next_step": "Page on-call SRE and inspect upstream gateway."}
        if "latency" in low or "slow" in low:
            return {"severity": "medium", "category": "performance", "next_step": "Check trace spans and model queue depth."}
        return {"severity": "low", "category": "general", "next_step": "Log ticket for routine triage."}


class OllamaAdapter:
    """Opt-in live adapter calling a local Ollama HTTP server."""

    def __init__(self, base_url: str | None = None, model: str | None = None, timeout: float = 20.0):
        self.base_url = (base_url or os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")).rstrip("/")
        self.model = model or os.getenv("OLLAMA_MODEL", "qwen3:4b")
        self.timeout = timeout

    def chat_json(self, system_prompt: str, user_prompt: str) -> dict:
        payload = json.dumps({
            "model": self.model,
            "stream": False,
            "format": "json",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }).encode("utf-8")
        req = urllib.request.Request(
            f"{self.base_url}/api/chat",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=self.timeout) as resp:
            body = json.loads(resp.read().decode("utf-8"))
        return json.loads(body["message"]["content"])


def triage_incident(text: str, adapter: LocalModelAdapter) -> dict:
    system = "Return JSON with keys: severity (low|medium|high), category, next_step."
    result = adapter.chat_json(system, text)
    for required in ("severity", "category", "next_step"):
        if required not in result:
            raise ValueError(f"Model response missing required key {required!r}")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("prompt", nargs="?", default="Classify incident: API returning HTTP 503")
    parser.add_argument("--live", action="store_true", help="Call local Ollama server instead of offline mock")
    parser.add_argument("--model", default=None)
    args = parser.parse_args()
    adapter: LocalModelAdapter = OllamaAdapter(model=args.model) if args.live else FakeOllamaAdapter()
    print(json.dumps(triage_incident(args.prompt, adapter), indent=2))
