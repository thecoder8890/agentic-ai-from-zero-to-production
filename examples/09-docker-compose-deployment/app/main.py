"""Zero-dependency HTTP + SQLite agent service (drop-in FastAPI/Postgres/Ollama adapter)."""
from __future__ import annotations

import json
import os
import sqlite3
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer


def init_db(db_path: str) -> None:
    with sqlite3.connect(db_path) as conn:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS runs (id INTEGER PRIMARY KEY AUTOINCREMENT, provider TEXT, prompt TEXT, response TEXT, created_at TEXT)"
        )


def call_backend(prompt: str, provider: str = "mock") -> str:
    if provider == "ollama":
        base = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434").rstrip("/")
        model = os.getenv("OLLAMA_MODEL", "llama3.2")
        payload = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode("utf-8")
        req = urllib.request.Request(f"{base}/api/generate", data=payload, headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            return json.loads(resp.read().decode("utf-8")).get("response", "")
    return f"[mock-agent] Processed request safely: {prompt.strip()}"


def execute_run(prompt: str, db_path: str, provider: str = "mock") -> dict[str, object]:
    init_db(db_path)
    reply = call_backend(prompt, provider=provider)
    ts = datetime.now(timezone.utc).isoformat()
    with sqlite3.connect(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO runs (provider, prompt, response, created_at) VALUES (?, ?, ?, ?)",
            (provider, prompt, reply, ts),
        )
        run_id = cur.lastrowid
    return {"run_id": run_id, "provider": provider, "response": reply, "created_at": ts}


def make_handler(db_path: str, provider: str):
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            if self.path == "/healthz":
                body = json.dumps({"status": "ok", "provider": provider}).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(body)
                return
            self.send_error(404)

        def do_POST(self) -> None:
            if self.path == "/v1/agent/run":
                length = int(self.headers.get("Content-Length", "0"))
                data = json.loads(self.rfile.read(length).decode("utf-8") or "{}")
                result = execute_run(str(data.get("prompt", "")), db_path=db_path, provider=provider)
                body = json.dumps(result).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(body)
                return
            self.send_error(404)

        def log_message(self, format: str, *args: object) -> None:
            return

    return Handler


if __name__ == "__main__":
    db = os.getenv("SQLITE_PATH", "/data/agent_runs.db")
    prov = os.getenv("LLM_PROVIDER", "mock")
    init_db(db)
    HTTPServer(("0.0.0.0", 8080), make_handler(db, prov)).serve_forever()
