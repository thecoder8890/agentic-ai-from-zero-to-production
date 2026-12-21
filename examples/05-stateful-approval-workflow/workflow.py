#!/usr/bin/env python3
"""Durable stateful workflow with SQLite checkpoints, human approval, and idempotency."""
from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path


class ApprovalWorkflowEngine:
    def __init__(self, db_path: str | Path = ":memory:"):
        self.conn = sqlite3.connect(str(db_path))
        self.conn.execute(
            """CREATE TABLE IF NOT EXISTS runs (
                run_id TEXT PRIMARY KEY,
                action TEXT NOT NULL,
                status TEXT NOT NULL,
                idempotency_key TEXT NOT NULL,
                result TEXT
            )"""
        )
        self.conn.commit()

    def start(self, run_id: str, action: str) -> dict:
        idem = hashlib.sha256(f"{run_id}:{action}".encode("utf-8")).hexdigest()[:16]
        self.conn.execute(
            "INSERT OR IGNORE INTO runs (run_id, action, status, idempotency_key, result) VALUES (?, ?, ?, ?, ?)",
            (run_id, action, "AWAITING_APPROVAL", idem, None),
        )
        self.conn.commit()
        return self.get(run_id)

    def decide(self, run_id: str, approved: bool) -> dict:
        state = self.get(run_id)
        if state["status"] in ("COMPLETED", "REJECTED"):
            # Idempotent replay: do not re-execute side effect
            return state
        if not approved:
            self.conn.execute("UPDATE runs SET status = ?, result = ? WHERE run_id = ?", ("REJECTED", "Denied by human reviewer", run_id))
            self.conn.commit()
            return self.get(run_id)
        result = f"Executed '{state['action']}' safely with idempotency_key={state['idempotency_key']}"
        self.conn.execute("UPDATE runs SET status = ?, result = ? WHERE run_id = ?", ("COMPLETED", result, run_id))
        self.conn.commit()
        return self.get(run_id)

    def get(self, run_id: str) -> dict:
        row = self.conn.execute(
            "SELECT run_id, action, status, idempotency_key, result FROM runs WHERE run_id = ?",
            (run_id,),
        ).fetchone()
        if not row:
            raise KeyError(f"Unknown run_id {run_id!r}")
        return {
            "run_id": row[0],
            "action": row[1],
            "status": row[2],
            "idempotency_key": row[3],
            "result": row[4],
        }


if __name__ == "__main__":
    engine = ApprovalWorkflowEngine()
    print("1. Start:", json.dumps(engine.start("run-001", "issue_refund:order-42"), indent=2))
    print("2. Approve:", json.dumps(engine.decide("run-001", approved=True), indent=2))
    print("3. Idempotent Replay:", json.dumps(engine.decide("run-001", approved=True), indent=2))
