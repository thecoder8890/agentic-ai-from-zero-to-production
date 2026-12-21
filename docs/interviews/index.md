# AI Agent Engineering Interview Handbook (40 Core Topics)

All 40 question topics below are independently written with concise answers, engineering depth, common pitfalls, and follow-up probes. These represent core industry concepts rather than claimed proprietary employer questions.

## Study Tracks

- **Entry-Level / Fresher**: Focus on Questions 1–12.
- **Experienced Backend Engineer**: Focus on Questions 13–25 plus Questions 27, 28, 30, 34, 38.
- **Senior AI Architect**: Master Questions 26–40 plus the System Design Case Studies at the bottom.

---

## Fundamentals & Reliability (Q1–Q12)

1. **Workflow vs. Agent**: A workflow executes predetermined control flow written in code; an agent lets an LLM dynamically choose the next tool or branch at runtime. *Pitfall*: Using an agent where a deterministic `if/else` workflow is cheaper and more reliable.
2. **Think-Act-Observe Loop**: The runtime sends goal + history + tool schemas to the model, executes any requested tool deterministically, appends the observation, and repeats until a stop condition or `max_steps` is reached.
3. **How Function Calling Works**: You pass JSON schemas describing allowed tools; the model emits structured tool-name + argument JSON (not executable code); your application validates and executes the function and returns the result as a tool message.
4. **ReAct Pattern**: Interleaving reasoning steps with external tool actions reduces hallucination by grounding intermediate conclusions in real observations (Yao et al., 2022).
5. **Why Multi-Step Agents Fail More Often**: Per-step errors compound exponentially ($p^n$). At 95% per-step reliability, a 20-step chain succeeds only ~35.8% of the time. Keep loops short and validate each step.
6. **What Is RAG and When You Do Not Need It**: Retrieval-Augmented Generation fetches relevant external passages at query time. Skip RAG when your knowledge fits cleanly in a cached prompt or when the task is pure formatting/code transformation.
7. **Chunking & Why Chunk Size Matters**: Too small loses surrounding context; too large dilutes embeddings and wastes context tokens. Use structure-aware chunking (headings, tables, sections) with metadata.
8. **What Is an Embedding**: A dense numeric vector representing semantic meaning so similar concepts lie close together under cosine or dot-product similarity.
9. **Vector Database vs. Relational Database**: Relational DBs optimize exact ACID queries and joins; vector DBs optimize approximate nearest neighbor (ANN) search (e.g., HNSW). Extensions like `pgvector` bridge both at moderate scale.
10. **What Is Prompt Injection**: Untrusted user input or retrieved content crafted to hijack model instructions or trigger unauthorized tool calls. Mitigation requires runtime authorization and data/instruction separation, never prompt wording alone.
11. **What Is MCP (Model Context Protocol)**: An open client-server protocol standardizing how agents discover and invoke external tools, resources, and prompts over JSON-RPC transports instead of custom per-app glue code.
12. **Temperature & When to Set It to Zero**: Temperature scales token sampling randomness. Set to `0` (or near-zero) for tool calling, structured JSON extraction, routing, and reproducible evaluations.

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

## Advanced Production Architecture, Serving & Security (Q26–Q40)

26. **Excessive Agency & How to Limit It**: Granting an agent broad write/delete/external permissions. Mitigate with least-privilege read-only defaults, tool allowlists, parameter bounds, and mandatory human approval for destructive or financial actions.
27. **Designing a 10M-User Support Agent**: Stateless API gateway + JWT tenant isolation -> async queue/SSE streaming -> deterministic FAQ/routing layer -> hybrid RAG with tenant ACLs -> bounded agent fallback -> human handoff + Langfuse/OTel telemetry + strict token/rate limits.
28. **Debugging Dev-Works / Prod-Fails Agents**: Inspect full production traces (not just final output), diff prompt/model/retriever versions, replay failing traces locally against golden fixtures, and check for context truncation, rate-limit retries, or messy real-world documents.
29. **What Is Context Engineering**: Systematically curating what enters the finite context window at every step — tool definitions, retrieved evidence, memory summaries, and pruned history — to maximize signal-to-noise ratio.
30. **vLLM vs. Ollama**: Ollama optimizes single-user local ergonomics (GGUF, CLI); vLLM optimizes multi-user GPU server throughput via PagedAttention, continuous batching, and tensor parallelism.
31. **Calculating VRAM Requirements**: $\text{Total VRAM} \approx \text{Weight Memory} + \text{KV Cache} + \text{Activation/CUDA Overhead}$. For 4-bit weights, weights take roughly $0.55\text{–}0.65\text{ GB}$ per billion parameters; add ~20–30% headroom plus per-concurrent-sequence KV cache.
32. **Speculative Decoding**: Using a small fast draft model to propose multiple tokens that a larger target model verifies in parallel, reducing generation latency without altering output distribution.
33. **Why Prefix Caching Matters for Agents**: Multi-step agent loops resend the same long system prompt, tool schemas, and early conversation turns repeatedly; caching KV states for shared prefixes cuts time-to-first-token and compute cost dramatically.
34. **Versioning Prompts and Agents**: Treat system prompts, tool schemas, model IDs, and retriever configs as versioned immutable artifacts in Git/registry, gated by automated eval suites before rollout.
35. **What Is GRPO**: Group Relative Policy Optimization — a reinforcement learning post-training method that scores groups of sampled completions against verifiable rewards without requiring a separate value/critic network, lowering memory overhead.
36. **Building a Golden Dataset from Scratch**: Start with 30–50 realistic synthetic and domain-expert-written cases covering happy paths, edge cases, adversarial prompts, and unanswerable queries; expand continuously from real anonymized production failures.
37. **A2A vs. MCP**: MCP standardizes how an agent connects to tools and data sources (agent-to-tool); A2A (Agent-to-Agent) protocols standardize capability discovery, task delegation, and state exchange between independent agents across service boundaries.
38. **Failure Modes of Multi-Agent Systems**: Context loss across handoffs, infinite critic/writer ping-pong loops, conflicting tool mutations, multiplied token latency/cost, and unclear error attribution.
39. **Build vs. Buy an Agent Platform**: Buy when speed-to-market and standard SaaS connectors outweigh customization; build over open-source primitives when data residency, unit economics, custom workflows, or deep backend integration are core differentiators.
40. **Key Shifts in Agent Engineering (2024–2026)**: Shift from brittle monolithic prompt chains to typed graphs and bounded workflows, standardization of tool integration via MCP, stronger small open-weight models, prefix caching, and treating evals + tracing as first-class CI gates.

---

## System Design Case Studies (Rubric)

1. **FinTech Compliance Document Triage**: Evaluate tenant isolation, immutable audit trails, citation verification, human-in-the-loop pause/resume, and PII redaction.
2. **High-Throughput Async Support Queue**: Evaluate Kafka/Redis backpressure, model rate-limit smoothing, idempotent ticket updates, circuit breakers, and cost-per-resolution telemetry.
