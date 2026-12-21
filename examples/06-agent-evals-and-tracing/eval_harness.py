#!/usr/bin/env python3
"""Deterministic agent evaluation harness with structured span tracing."""
from __future__ import annotations

import importlib.util
import json
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
RAG_MODULE_PATH = HERE.parent / "04-citation-grounded-rag" / "rag.py"
FIXTURES_PATH = HERE / "fixtures.json"


def load_rag():
    spec = importlib.util.spec_from_file_location("rag_module", RAG_MODULE_PATH)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod.load_default_rag()


def run_eval_suite(threshold: float = 1.0) -> dict:
    rag = load_rag()
    fixtures = json.loads(FIXTURES_PATH.read_text(encoding="utf-8"))
    spans = []
    passed = 0

    for fx in fixtures:
        t0 = time.perf_counter()
        out = rag.answer(fx["query"])
        elapsed_ms = round((time.perf_counter() - t0) * 1000, 3)

        status_ok = out["status"] == fx["expected_status"]
        cite_ok = (
            (fx["expected_citation"] is None and not out["citations"])
            or (fx["expected_citation"] in out["citations"])
        )
        ok = status_ok and cite_ok
        if ok:
            passed += 1
        spans.append({
            "fixture_id": fx["id"],
            "latency_ms": elapsed_ms,
            "passed": ok,
            "observed_status": out["status"],
            "observed_citations": out["citations"],
        })

    pass_rate = passed / len(fixtures) if fixtures else 0.0
    return {
        "total": len(fixtures),
        "passed": passed,
        "pass_rate": round(pass_rate, 3),
        "gate_passed": pass_rate >= threshold,
        "spans": spans,
    }


if __name__ == "__main__":
    report = run_eval_suite()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["gate_passed"] else 1)
