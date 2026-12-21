"""Zero-dependency OpenTelemetry GenAI span emitter & CI regression gate.

Uses `gen_ai.provider.name` (replacing deprecated `gen_ai.system`) per 2026
OpenTelemetry GenAI semantic conventions.
"""
from __future__ import annotations

import json
import math
import secrets
import time
from pathlib import Path
from typing import Any


def emit_genai_span(
    trace_file: Path,
    *,
    operation: str,
    provider: str,
    model: str,
    input_tokens: int,
    output_tokens: int,
    duration_ms: float,
    case_id: str,
    passed: bool,
) -> dict[str, Any]:
    now_ns = time.time_ns()
    span = {
        "trace_id": secrets.token_hex(16),
        "span_id": secrets.token_hex(8),
        "name": f"{operation} {model}",
        "kind": "CLIENT",
        "start_time_unix_nano": now_ns - int(duration_ms * 1e6),
        "end_time_unix_nano": now_ns,
        "duration_ms": round(duration_ms, 3),
        "status": {"code": "OK"},
        "attributes": {
            "gen_ai.operation.name": operation,
            "gen_ai.provider.name": provider,
            "gen_ai.request.model": model,
            "gen_ai.usage.input_tokens": input_tokens,
            "gen_ai.usage.output_tokens": output_tokens,
            "gen_ai.evaluation.score.value": 1.0 if passed else 0.0,
            "app.eval.case_id": case_id,
        },
    }
    with trace_file.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(span) + "\n")
    return span


def evaluate_ci_gate(
    trace_file: Path,
    pricing_per_1m: dict[str, tuple[float, float]],
    *,
    min_accuracy: float = 0.90,
    max_p95_latency_ms: float = 500.0,
    max_run_cost_usd: float = 0.05,
) -> dict[str, Any]:
    spans = [json.loads(line) for line in trace_file.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not spans:
        return {"gate_passed": False, "error": "empty_trace_file"}

    scores = [float(s["attributes"]["gen_ai.evaluation.score.value"]) for s in spans]
    latencies = sorted(float(s["duration_ms"]) for s in spans)
    p95_idx = max(0, math.ceil(0.95 * len(latencies)) - 1)
    p95_latency = latencies[p95_idx]

    total_cost = 0.0
    for s in spans:
        attrs = s["attributes"]
        model = attrs["gen_ai.request.model"]
        if model not in pricing_per_1m:
            return {"gate_passed": False, "error": f"unpriced_model:{model}"}
        in_rate, out_rate = pricing_per_1m[model]
        total_cost += (attrs["gen_ai.usage.input_tokens"] * in_rate + attrs["gen_ai.usage.output_tokens"] * out_rate) / 1e6

    accuracy = sum(scores) / len(scores)
    failures = []
    if accuracy < min_accuracy:
        failures.append(f"accuracy {accuracy:.3f} < {min_accuracy}")
    if p95_latency > max_p95_latency_ms:
        failures.append(f"p95_latency_ms {p95_latency:.1f} > {max_p95_latency_ms}")
    if total_cost > max_run_cost_usd:
        failures.append(f"run_cost_usd {total_cost:.5f} > {max_run_cost_usd}")

    return {
        "gate_passed": len(failures) == 0,
        "cases": len(spans),
        "accuracy": round(accuracy, 4),
        "p95_latency_ms": round(p95_latency, 2),
        "run_cost_usd": round(total_cost, 6),
        "failures": failures,
    }
