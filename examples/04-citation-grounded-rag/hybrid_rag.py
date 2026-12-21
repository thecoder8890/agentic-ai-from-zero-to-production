"""Citation-grounded Hybrid RAG: Okapi BM25 + Dense Cosine + Reciprocal Rank Fusion (RRF).

Abstention is gated on underlying raw BM25 term coverage and dense cosine similarity
(NOT raw RRF rank scores, which stay non-zero even for completely irrelevant queries).
"""
from __future__ import annotations

import hashlib
import math
import re
from dataclasses import dataclass
from typing import Callable, Sequence

TOKEN_RE = re.compile(r"[a-z0-9]+")
STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from", "how",
    "in", "is", "it", "of", "on", "or", "that", "the", "this", "to", "what",
    "when", "where", "which", "who", "with",
}


def tokenize(text: str) -> list[str]:
    tokens = [t for t in TOKEN_RE.findall(text.lower()) if t not in STOPWORDS]
    return [t[:-1] if len(t) > 3 and t.endswith("s") else t for t in tokens]


def hashed_embedding(text: str, dim: int = 128) -> list[float]:
    """Deterministic local dense embedding fallback (character 3-grams + tokens)."""
    vec = [0.0] * dim
    tokens = tokenize(text)
    features = list(tokens)
    for tok in tokens:
        if len(tok) >= 3:
            for i in range(len(tok) - 2):
                features.append(tok[i : i + 3])
    for feat in features:
        h = int(hashlib.blake2b(feat.encode("utf-8"), digest_size=8).hexdigest(), 16)
        idx = h % dim
        sign = 1.0 if ((h >> 8) & 1) == 0 else -1.0
        vec[idx] += sign
    norm = math.sqrt(sum(v * v for v in vec))
    return [v / norm for v in vec] if norm > 0 else vec


def cosine_similarity(a: Sequence[float], b: Sequence[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0.0 or nb == 0.0:
        return 0.0
    return dot / (na * nb)


@dataclass(frozen=True)
class Document:
    doc_id: str
    title: str
    content: str


@dataclass(frozen=True)
class HybridHit:
    doc: Document
    bm25_score: float
    dense_score: float
    rrf_score: float
    term_coverage: float


class HybridRAGIndex:
    def __init__(
        self,
        docs: Sequence[Document],
        embed_fn: Callable[[str], list[float]] = hashed_embedding,
        k1: float = 1.5,
        b: float = 0.75,
        rrf_k: int = 60,
    ) -> None:
        self.docs = list(docs)
        self.embed_fn = embed_fn
        self.k1 = k1
        self.b = b
        self.rrf_k = rrf_k
        self._doc_tokens = [tokenize(f"{d.title} {d.content}") for d in self.docs]
        self._doc_lens = [len(toks) for toks in self._doc_tokens]
        self._avgdl = (sum(self._doc_lens) / len(self._doc_lens)) if self._doc_lens else 0.0
        self._df: dict[str, int] = {}
        for toks in self._doc_tokens:
            for term in set(toks):
                self._df[term] = self._df.get(term, 0) + 1
        self._vectors = [self.embed_fn(f"{d.title} {d.content}") for d in self.docs]

    def _idf(self, term: str) -> float:
        n = len(self.docs)
        df = self._df.get(term, 0)
        return math.log(((n - df + 0.5) / (df + 0.5)) + 1.0)

    def _bm25_score(self, query_tokens: Sequence[str], doc_idx: int) -> float:
        if not self.docs or self._avgdl == 0.0 or self._doc_lens[doc_idx] == 0:
            return 0.0
        toks = self._doc_tokens[doc_idx]
        tf_map: dict[str, int] = {}
        for t in toks:
            tf_map[t] = tf_map.get(t, 0) + 1
        dl = self._doc_lens[doc_idx]
        score = 0.0
        for q in query_tokens:
            tf = tf_map.get(q, 0)
            if tf == 0:
                continue
            idf = self._idf(q)
            denom = tf + self.k1 * (1.0 - self.b + self.b * (dl / self._avgdl))
            score += idf * ((tf * (self.k1 + 1.0)) / denom)
        return score

    def search(
        self,
        query: str,
        top_k: int = 3,
        min_bm25: float = 0.25,
        min_dense: float = 0.22,
    ) -> list[HybridHit]:
        if not self.docs:
            return []
        q_tokens = tokenize(query)
        q_set = set(q_tokens)
        q_vec = self.embed_fn(query)

        bm25_scores = [self._bm25_score(q_tokens, i) for i in range(len(self.docs))]
        dense_scores = [cosine_similarity(q_vec, v) for v in self._vectors]

        bm25_order = sorted(range(len(self.docs)), key=lambda i: bm25_scores[i], reverse=True)
        dense_order = sorted(range(len(self.docs)), key=lambda i: dense_scores[i], reverse=True)

        bm25_rank = {idx: rank + 1 for rank, idx in enumerate(bm25_order)}
        dense_rank = {idx: rank + 1 for rank, idx in enumerate(dense_order)}

        hits: list[HybridHit] = []
        for i, doc in enumerate(self.docs):
            rrf = (1.0 / (self.rrf_k + bm25_rank[i])) + (1.0 / (self.rrf_k + dense_rank[i]))
            doc_set = set(self._doc_tokens[i])
            coverage = (len(q_set & doc_set) / len(q_set)) if q_set else 0.0
            # Calibrated abstention gate: require real lexical OR dense semantic signal
            if bm25_scores[i] >= min_bm25 or dense_scores[i] >= min_dense:
                hits.append(
                    HybridHit(
                        doc=doc,
                        bm25_score=round(bm25_scores[i], 4),
                        dense_score=round(dense_scores[i], 4),
                        rrf_score=round(rrf, 6),
                        term_coverage=round(coverage, 4),
                    )
                )

        hits.sort(key=lambda h: (h.rrf_score, h.bm25_score, h.dense_score), reverse=True)
        return hits[:top_k]

    def answer(self, query: str, top_k: int = 2) -> dict[str, object]:
        hits = self.search(query, top_k=top_k)
        if not hits:
            return {
                "abstained": True,
                "answer": "Insufficient grounded evidence in the indexed corpus to answer this query.",
                "citations": [],
                "hits": [],
            }
        lead = hits[0]
        citations = [h.doc.doc_id for h in hits]
        return {
            "abstained": False,
            "answer": f"{lead.doc.content} [{lead.doc.doc_id}]",
            "citations": citations,
            "hits": [
                {
                    "doc_id": h.doc.doc_id,
                    "bm25": h.bm25_score,
                    "dense": h.dense_score,
                    "rrf": h.rrf_score,
                }
                for h in hits
            ],
        }
