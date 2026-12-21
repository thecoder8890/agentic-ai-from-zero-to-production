# 04 — Citation-Grounded RAG with Refusal Path

Demonstrates structure-aware chunk retrieval over synthetic policy documents with inline `[doc_id#chunk]` citations and a deterministic `"INSUFFICIENT_EVIDENCE"` refusal when no chunk meets the evidence threshold.

## Run

```bash
python3 examples/04-citation-grounded-rag/rag.py "What is the refund window?"
python3 examples/04-citation-grounded-rag/rag.py "What is the CEO's home address?"
```
