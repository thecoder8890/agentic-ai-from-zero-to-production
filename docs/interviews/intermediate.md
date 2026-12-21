# Interview Track: Intermediate Engineering, Retrieval, Memory & Evals (Q13–Q25)

## Intermediate Engineering, Retrieval, Memory & Evals (Q13–Q25)

13. **Preventing Infinite Loops**: Enforce hard `max_steps`, wall-clock timeouts, token budgets, and duplicate-tool-call detection (abort or escalate if the agent repeats the same failing call twice).
14. **How to Evaluate an Agent**: Combine deterministic unit tests (schema validity, tool-call accuracy, citation presence, refusal behavior) with curated golden fixtures and calibrated rubric/human review.
15. **Why Hybrid Search Beats Pure Vector Search**: Dense embeddings capture paraphrases but miss exact IDs, SKUs, and error codes; combining BM25 lexical search with dense retrieval via Reciprocal Rank Fusion fixes both.
16. **What a Reranker Does**: A cross-encoder jointly reads `(query, candidate_chunk)` pairs on the top 20–50 retrieved candidates to re-score true relevance before passing the top 3–8 chunks to the LLM.
17. **Designing Agent Memory**: Separate short-term thread checkpoints (Postgres/SQLite), structured long-term user/entity facts (with TTL and deletion APIs), and read-only knowledge retrieval; never store secrets or raw unconsented PII.
18. **Single Agent vs. Multi-Agent**: Start with one well-scoped agent. Split into multiple agents only when distinct roles require separate tool permissions, different model tiers, or isolated context windows.
19. **Cutting Production Agent Costs**: Route simple classification/extraction to small models, enable prompt/prefix caching, cap context length via compaction, shorten loops, and evaluate self-hosted open weights above ~20–50M tokens/month.
20. **Guaranteeing Structured Output**: Use constrained decoding / JSON-schema response formats at the model layer plus strict runtime validation (Pydantic / Jackson) with bounded repair retries.
21. **LoRA vs. QLoRA**: LoRA trains small low-rank adapter matrices while freezing base weights; QLoRA additionally quantizes the frozen base model (e.g., 4-bit NF4) to fit fine-tuning onto consumer GPUs.
22. **When to Fine-Tune vs. Prompt**: Prompt and use RAG first. Fine-tune only when evals show consistent formatting, style, latency, or cost gaps that a smaller specialized model can close with verified training data.
23. **Handling Tool Failures**: Classify errors into retryable (timeouts, 429, 503 -> bounded exponential backoff) vs. non-retryable (400 validation, 403 auth -> return structured error to the model or abort cleanly).
24. **What to Log in Production**: Trace ID, tenant/user hash, step sequence, tool names/latencies/status codes, prompt/model version, input/output token counts, and redacted payloads (never raw secrets or unmasked PII).
25. **Sandboxing Agent-Generated Code**: Run code inside ephemeral containers or microVMs with non-root user, read-only rootfs, no outbound network by default, and strict CPU/memory/time limits.
