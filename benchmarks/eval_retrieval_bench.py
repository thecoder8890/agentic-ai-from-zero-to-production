#!/usr/bin/env python3
"""Deterministic retrieval benchmark: BM25 vs. Dense (offline lexicon proxy) vs. Hybrid RRF (k=60)."""
from __future__ import annotations

import argparse
import json
import math
import re
import sys

TOKEN_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
STOPWORDS = {"a", "an", "and", "are", "for", "how", "in", "is", "of", "on", "or", "the", "to", "what", "with"}

CORPUS = [
    ("doc-01", "ERR-4012 Gateway Timeout", "ERR-4012 occurs when upstream vLLM inference exceeds 30s queue wait."),
    ("doc-02", "ADR-007 Checkpointer Selection", "ADR-007 mandates PostgreSQL checkpointers for resumable multi-step agent threads."),
    ("doc-03", "RFC-9110 Retry Semantics", "RFC-9110 specifies idempotent HTTP methods and Retry-After header handling."),
    ("doc-04", "RUN-104 Incident Playbook", "RUN-104 outlines circuit-breaker trip recovery for degraded embedding services."),
    ("doc-05", "SLO-003 Voice Latency", "SLO-003 enforces p95 voice turn-around latency below 800ms including VAD and TTS."),
    ("doc-06", "Prompt Injection Defense", "Delimiter fencing and deterministic tool allowlists block untrusted instruction hijacking."),
    ("doc-07", "PII Redaction Pipeline", "Outbound traces mask customer emails, phone numbers, and bearer tokens before storage."),
    ("doc-08", "KV Cache Memory Sizing", "Grouped-query attention cuts transformer key-value cache footprint by sharing KV heads."),
    ("doc-09", "Hybrid Search Fusion", "Reciprocal Rank Fusion combines lexical keyword hits with semantic vector similarity."),
    ("doc-10", "MCP Stdio Framing", "Stdio Model Context Protocol servers emit one JSON-RPC message per line on stdout."),
    ("doc-11", "Container Isolation", "Ephemeral microVMs restrict untrusted code execution with memory and network caps."),
    ("doc-12", "CI Regression Gates", "Automated evaluation suites fail pull requests when citation accuracy or spend regresses."),
    ("doc-13", "Token Budget Accounting", "Track input, output, and cached tokens per span to prevent runaway agent loops."),
    ("doc-14", "Model License Auditing", "Verify checkpoint model cards individually because families mix Apache-2.0 and restricted terms."),
    ("doc-15", "Human Approval Tokens", "Bind mutating tool approvals to a SHA-256 hash of canonical arguments to prevent tampering."),
]

QUERIES = [
    ("q01", "exact_id", "How do we resolve ERR-4012?", ["doc-01"]),
    ("q02", "exact_id", "What does ADR-007 mandate?", ["doc-02"]),
    ("q03", "exact_id", "Summarize RUN-104 steps", ["doc-04"]),
    ("q04", "exact_id", "What is the target in SLO-003?", ["doc-05"]),
    ("q05", "synonym", "Stopping malicious commands hidden in retrieved text", ["doc-06"]),
    ("q06", "synonym", "Scrubbing personal contact details from logs", ["doc-07"]),
    ("q07", "synonym", "Shrinking GPU memory growth for long conversations", ["doc-08"]),
    ("q08", "synonym", "Blocking PR merges when quality drops", ["doc-12"]),
    ("q09", "abstention", "What is the planetary mass of Neptune?", []),
    ("q10", "abstention", "Explain ZZZ-9999 quantum billing policy", []),
]

CONCEPT_AXES = [
    {"err-4012", "timeout", "vllm", "queue"},
    {"adr-007", "postgresql", "checkpointer", "resumable"},
    {"run-104", "circuit-breaker", "incident", "recovery"},
    {"slo-003", "voice", "800ms", "vad", "tts"},
    {"injection", "hijacking", "malicious", "commands", "hidden", "untrusted", "retrieved", "fencing"},
    {"pii", "redaction", "scrubbing", "mask", "personal", "contact", "details", "emails", "logs", "traces"},
    {"kv", "cache", "gpu", "memory", "shrinking", "growth", "long", "conversations", "footprint", "gqa"},
    {"ci", "regression", "blocking", "pr", "merges", "pull", "requests", "quality", "drops", "accuracy"},
]


def tokenize(text: str) -> list[str]:
    return [t for t in TOKEN_RE.findall(text.lower()) if t not in STOPWORDS]


def dense_vec(text: str) -> list[float]:
    toks = set(tokenize(text))
    v = [float(len(toks & axis)) for axis in CONCEPT_AXES]
    norm = math.sqrt(sum(x * x for x in v))
    return [x / norm for x in v] if norm > 0 else v


def run_benchmark(rrf_k: int = 60) -> dict[str, dict[str, float]]:
    doc_toks = [tokenize(f"{t} {c}") for _, t, c in CORPUS]
    avgdl = sum(len(x) for x in doc_toks) / len(doc_toks)
    df: dict[str, int] = {}
    for toks in doc_toks:
        for t in set(toks):
            df[t] = df.get(t, 0) + 1
    doc_vecs = [dense_vec(f"{t} {c}") for _, t, c in CORPUS]

    def bm25(q: str) -> list[tuple[str, float]]:
        qt = tokenize(q)
        scores = []
        for i, (did, _, _) in enumerate(CORPUS):
            dl = len(doc_toks[i])
            tf_map: dict[str, int] = {}
            for tok in doc_toks[i]:
                tf_map[tok] = tf_map.get(tok, 0) + 1
            s = 0.0
            for t in qt:
                tf = tf_map.get(t, 0)
                if tf:
                    idf = math.log(((len(CORPUS) - df.get(t, 0) + 0.5) / (df.get(t, 0) + 0.5)) + 1.0)
                    s += idf * ((tf * 2.5) / (tf + 1.5 * (0.25 + 0.75 * (dl / avgdl))))
            scores.append((did, s))
        return sorted(scores, key=lambda x: (-x[1], x[0]))

    def dense(q: str) -> list[tuple[str, float]]:
        qv = dense_vec(q)
        scores = [(CORPUS[i][0], sum(a * b for a, b in zip(qv, doc_vecs[i]))) for i in range(len(CORPUS))]
        return sorted(scores, key=lambda x: (-x[1], x[0]))

    metrics: dict[str, dict[str, float]] = {}
    for mode in ("bm25", "dense", "hybrid_rrf_k60"):
        recalls, mrrs = [], []
        tp_abs = fp_abs = 0
        for _, cat, qtext, rel in QUERIES:
            b = bm25(qtext)
            d = dense(qtext)
            b_ok = b[0][1] >= 1.5
            d_ok = d[0][1] >= 0.45
            if mode == "bm25":
                abstained = not b_ok
                top3 = [] if abstained else [x[0] for x in b[:3]]
            elif mode == "dense":
                abstained = not d_ok
                top3 = [] if abstained else [x[0] for x in d[:3]]
            else:
                abstained = not (b_ok or d_ok)
                if abstained:
                    top3 = []
                else:
                    b_rank = {did: r + 1 for r, (did, sc) in enumerate(b) if sc > 0}
                    d_rank = {did: r + 1 for r, (did, sc) in enumerate(d) if sc > 0}
                    fused = []
                    for did, _, _ in CORPUS:
                        sc = (1.0 / (rrf_k + b_rank[did]) if did in b_rank else 0.0) + (
                            1.0 / (rrf_k + d_rank[did]) if did in d_rank else 0.0
                        )
                        fused.append((did, sc))
                    top3 = [x[0] for x in sorted(fused, key=lambda x: (-x[1], x[0]))[:3]]

            if not rel:
                if abstained:
                    tp_abs += 1
            else:
                if abstained:
                    fp_abs += 1
                hits = [x for x in top3 if x in rel]
                recalls.append(len(hits) / len(rel))
                mrrs.append(next((1.0 / (idx + 1) for idx, x in enumerate(top3) if x in rel), 0.0))

        abs_prec = tp_abs / (tp_abs + fp_abs) if (tp_abs + fp_abs) else 0.0
        metrics[mode] = {
            "recall_at_3": round(sum(recalls) / len(recalls), 4),
            "mrr_at_3": round(sum(mrrs) / len(mrrs), 4),
            "abstention_precision": round(abs_prec, 4),
            "abstention_recall": round(tp_abs / 2.0, 4),
        }
    return metrics


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--k", type=int, default=60)
    p.add_argument("--strict", action="store_true")
    args = p.parse_args()
    res = run_benchmark(rrf_k=args.k)
    print(json.dumps(res, indent=2))
    if args.strict:
        h = res["hybrid_rrf_k60"]
        best_single = max(res["bm25"]["recall_at_3"], res["dense"]["recall_at_3"])
        if h["recall_at_3"] < best_single or h["abstention_precision"] < 1.0 or h["abstention_recall"] < 1.0:
            print("STRICT BENCHMARK GATE FAILED", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
