#!/usr/bin/env python3
"""Pure-Python citation-grounded RAG with explicit insufficient-evidence refusal."""
from __future__ import annotations

import json
import math
import re
import sys
from collections import Counter
from pathlib import Path

STOPWORDS = {"what", "is", "the", "a", "an", "of", "to", "in", "for", "and", "or", "on", "with"}
DATA_PATH = Path(__file__).resolve().parent / "sample_data" / "policies.json"


def tokenize(text: str) -> list[str]:
    return [t.rstrip("s") if len(t) > 3 else t for t in re.findall(r"[a-z0-9]+", text.lower()) if t not in STOPWORDS]


class CitationRAG:
    def __init__(self, chunks: list[dict], min_score: float = 0.15):
        self.chunks = chunks
        self.min_score = min_score
        self._chunk_tokens = [Counter(tokenize(c["text"])) for c in chunks]

    def retrieve(self, query: str, top_k: int = 2) -> list[tuple[float, dict]]:
        q_counts = Counter(tokenize(query))
        if not q_counts:
            return []
        q_norm = math.sqrt(sum(v * v for v in q_counts.values()))
        scored = []
        for chunk, c_counts in zip(self.chunks, self._chunk_tokens):
            dot = sum(q_counts[t] * c_counts[t] for t in q_counts)
            c_norm = math.sqrt(sum(v * v for v in c_counts.values())) or 1.0
            score = dot / (q_norm * c_norm)
            if score > 0:
                scored.append((score, chunk))
        scored.sort(key=lambda x: x[0], reverse=True)
        return scored[:top_k]

    def answer(self, query: str) -> dict:
        hits = self.retrieve(query, top_k=2)
        if not hits or hits[0][0] < self.min_score:
            return {
                "status": "INSUFFICIENT_EVIDENCE",
                "answer": "Insufficient evidence in indexed documents to answer this question reliably.",
                "citations": [],
            }
        top_score, chunk = hits[0]
        cite = f"{chunk['doc_id']}#{chunk['chunk_id']}"
        return {
            "status": "ANSWERED",
            "answer": f"{chunk['text']} [{cite}]",
            "citations": [cite],
            "score": round(top_score, 3),
        }


def load_default_rag() -> CitationRAG:
    return CitationRAG(json.loads(DATA_PATH.read_text(encoding="utf-8")))


if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or "What is the refund window?"
    print(json.dumps(load_default_rag().answer(q), indent=2))
