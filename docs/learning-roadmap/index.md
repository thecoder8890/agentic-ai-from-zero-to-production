# Twelve-Week AI Agent Engineering Roadmap

An original, hands-on 12-week curriculum designed for backend and software engineers with basic Python (plus optional Java/TypeScript extensions). Estimated effort: 10–14 hours/week (planning estimate). All foundational labs support deterministic offline mock execution so paid API keys are never required to learn.

## Track Navigation

- **Beginner Track**: Follow Weeks 1–6 sequentially, then build two portfolio projects.
- **Backend Engineer Track (Python / Java / TS)**: Skim Week 1; focus deeply on Weeks 2, 4, 5, 7, 8, 9, and 11 (plus `examples/07-java-spring-agent-api/`).
- **Production Architect Track**: Focus on Weeks 5–11 alongside [Production Architectures](../architectures/index.md) and [7 Stack Recipes](../stacks/index.md).

---

## Week-by-Week Curriculum

### Week 1 — LLM Fundamentals & Tool Schemas (10–12 hrs)
- **Objectives**: Understand tokenization, context windows, temperature, system/user/tool message roles, JSON schema tool definitions, and token cost math.
- **Runnable Lab**: Run `examples/02-local-llm-agent/` in offline mock mode, then inspect its JSON request/response payloads.
- **Assignment**: Build a CLI tool that validates model JSON output against a strict schema and computes estimated token cost per 1,000 requests.
- **Proof of Work**: Public repo with unit tests and a concise README diagramming a tool-call round trip.

### Week 2 — The Agent Loop by Hand (12–14 hrs)
- **Objectives**: Implement the Think -> Act -> Observe loop in plain Python without frameworks; enforce `max_steps`, timeouts, and structured error handling.
- **Runnable Lab**: Study and extend `examples/01-agent-from-scratch/`.
- **Assignment**: Add a fourth read-only tool with argument validation and write a test proving an infinite-loop prompt terminates cleanly at `max_steps`.
- **Proof of Work**: Technical walkthrough explaining why bounded loops prevent runaway API bills.

### Week 3 — Orchestration Frameworks Compared (12–14 hrs)
- **Objectives**: Compare graph-based orchestration (LangGraph), typed SDKs (Pydantic AI), and multi-agent frameworks (CrewAI) on identical requirements.
- **Assignment**: Re-implement your Week 2 agent in one graph framework and benchmark lines of code, latency overhead, and state inspection clarity.
- **Proof of Work**: Constraint-based comparison table grounded in your measured runs.

### Week 4 — Tools & Model Context Protocol (MCP) (10–12 hrs)
- **Objectives**: Understand MCP client/server roles, JSON-RPC transports, tools vs. resources vs. prompts, and strict server-side input validation.
- **Runnable Lab**: Run `examples/03-mcp-server-and-client/` and add a new read-only lookup tool.
- **Assignment**: Expose a local SQLite study/task database over a read-only MCP server with bounded result limits.
- **Proof of Work**: Installable local MCP server with unit tests and schema docs.

### Week 5 — Retrieval, Parsing & Grounded RAG (12–14 hrs)
- **Objectives**: Master layout-aware parsing (Docling), structure-aware chunking, hybrid BM25 + dense retrieval, reranking, and citation verification.
- **Runnable Lab**: Run `examples/04-citation-grounded-rag/` and inspect both cited answers and refusal behavior.
- **Assignment**: Ingest 20+ synthetic or public PDFs with tables and measure retrieval recall@5 with and without hybrid search.
- **Proof of Work**: Citation-grounded RAG demo that explicitly refuses unsupported questions.

### Week 6 — Agent Memory & Context Engineering (10–12 hrs)
- **Objectives**: Separate short-term thread checkpoints from long-term semantic/episodic memory; implement context compaction and PII/secret redaction.
- **Runnable Lab**: Run `examples/05-stateful-approval-workflow/` to inspect SQLite checkpoint persistence and crash recovery.
- **Assignment**: Add a retention TTL and user-data deletion endpoint to a stateful agent thread store.
- **Proof of Work**: Demo showing pause/resume across process restart and clean deletion of user memory.

### Week 7 — Evaluation Harnesses & Regression Gates (12–14 hrs)
- **Objectives**: Build labeled golden fixtures, separate deterministic assertions from rubric/LLM-as-a-judge checks, and wire evals into GitHub Actions.
- **Runnable Lab**: Run `examples/06-agent-evals-and-tracing/` and add 10 new edge-case fixtures.
- **Assignment**: Configure a CI job that fails a pull request if citation accuracy or tool-call validity drops below threshold.
- **Proof of Work**: Passing CI workflow showing automated eval metrics on every commit.

### Week 8 — Observability & Cost Accounting (10–12 hrs)
- **Objectives**: Emit structured traces and spans (OpenTelemetry / Langfuse), measure per-step latency, and attribute token costs to features/tenants.
- **Assignment**: Instrument your Week 5 RAG agent to log retrieval latency, generation latency, and token counts per trace ID.
- **Proof of Work**: Trace breakdown identifying the slowest step and a concrete latency optimization.

### Week 9 — Guardrails, Security & Sandboxing (12–14 hrs)
- **Objectives**: Defend against direct and indirect prompt injection, excessive agency, PII leakage, and unsafe code execution (OWASP LLM Top 10).
- **Assignment**: Build a safe synthetic red-team test suite verifying that untrusted retrieved text cannot trigger disallowed tool calls.
- **Proof of Work**: Threat model + passing security regression tests.

### Week 10 — Open-Weight Models & Self-Hosted Serving (12–14 hrs)
- **Objectives**: Calculate VRAM and KV-cache budgets, compare Q4/Q8/FP16 quantization, and understand Ollama vs. vLLM continuous batching.
- **Assignment**: Run a local quantized model via Ollama or llama.cpp and document tokens/sec, RAM/VRAM usage, and tool-calling accuracy on your Week 7 fixtures.
- **Proof of Work**: Transparent hardware benchmark report with exact model/quantization metadata.

### Week 11 — Production Deployment & Durability (12–14 hrs)
- **Objectives**: Package agent services with Docker Compose, implement timeouts, circuit breakers, idempotency keys, and async queues.
- **Runnable Lab**: Review `examples/07-java-spring-agent-api/` for backend timeout, retry, and circuit-breaker design.
- **Assignment**: Containerize an agent API + worker + SQLite/Postgres checkpoint store with health checks and graceful shutdown.
- **Proof of Work**: Reproducible `docker-compose.yml` deployment with load/failure notes.

### Week 12 — Ship a Vertical Agent Product (14–16 hrs)
- **Objectives**: Pick one narrow domain workflow, build an end-to-end vertical agent with evals, guardrails, and clear UX, and gather real user feedback.
- **Assignment**: Complete one full project from [Portfolio Projects](../projects/index.md) with README, tests, architecture diagram, and recorded demo.
- **Proof of Work**: Versioned release (`v0.1.0`) with honest limitations and test results.

---

## Quick Self-Check Quiz

1. Why does a 20-step autonomous loop with 95% per-step accuracy fail most of the time?
2. Why should tool authorization live in deterministic runtime code rather than the system prompt?
3. When should you prefer hybrid retrieval (BM25 + dense) over dense-only vector search?
4. What is the difference between MCP and direct in-process function calling?
5. Why is fine-tuning usually the wrong first tool for injecting frequently changing company facts?

<details>
<summary>Answer Key</summary>

1. Step errors compound multiplicatively ($0.95^{20} \approx 35.8\%$ end-to-end success).
2. Prompt injection from user input or retrieved documents can override system-prompt instructions; runtime code enforces hard boundaries.
3. Whenever queries contain exact IDs, acronyms, error codes, or domain jargon that dense embeddings compress or blur.
4. Direct function calling runs in-process with minimal overhead; MCP standardizes client/server tool discovery and execution across separate processes and hosts.
5. Weights are expensive to update and cannot reliably guarantee verbatim citations; RAG updates immediately and enables source attribution.

</details>
