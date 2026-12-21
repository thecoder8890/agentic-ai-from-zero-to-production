# Eleven Practical Architectural Comparisons

Every comparison below is constraint-driven. There is no universal winner — choose the simplest option that satisfies your latency, budget, compliance, and team-skill constraints.

## 1. Agent from Scratch vs. Agent Framework vs. Deterministic Workflow

| Dimension | Deterministic Workflow | Agent from Scratch (Plain Code) | Agent Framework (e.g., LangGraph) |
|---|---|---|---|
| **Control flow** | Fixed in code | Simple `while` loop + tool dispatch | Explicit graph, checkpoints, interrupts |
| **Debuggability** | Highest | High (full visibility into prompts) | Medium (requires trace tooling) |
| **Best for** | Known business processes | 1–5 tools, strict latency/dependency caps | Long-running stateful workflows, approvals |
| **Avoid when** | Task requires dynamic tool selection | You need durable pause/resume across restarts | A 60-line script already solves the task |

## 2. Graph Workflows vs. Multi-Agent Delegation vs. Typed Tool Libraries

- **Graph workflows (LangGraph / MAF)**: Best when transitions, retries, and human approval gates must be auditable and deterministic.
- **Multi-agent delegation (CrewAI / AutoGen)**: Useful for cleanly separated specialist roles (planner/researcher/critic), but adds token overhead and handoff failure modes; avoid unless single-agent context is genuinely overloaded.
- **Typed tool libraries (Pydantic AI / Instructor / Vercel AI SDK)**: Best for backend APIs needing validated structured outputs with minimal orchestration overhead.

## 3. Local Inference vs. Hosted API vs. Hybrid Routing

- **Local inference (Ollama / vLLM)**: Wins on data residency, offline access, and predictable marginal cost above roughly 20–50M tokens/month (hardware-dependent). Requires GPU ops and quantization testing.
- **Hosted API**: Wins on frontier reasoning quality, zero GPU ops, and fast prototyping. Risks vendor lock-in, rate limits, and data egress constraints.
- **Hybrid routing (LiteLLM)**: Routes PII-bearing or high-volume classification/extraction locally while escalating complex planning to hosted models.

## 4. Dedicated Vector Database vs. Relational DB with Vector Extension (`pgvector`)

- **Use `pgvector`** when you already operate PostgreSQL, have under ~5M vectors, and need ACID joins between user permissions/business rows and embeddings.
- **Use Qdrant / Milvus / Weaviate** when you need built-in hybrid sparse+dense indexes, payload quantization, horizontal sharding, or isolated search scaling.

## 5. Basic RAG vs. Hybrid RAG vs. Graph-Assisted Retrieval (GraphRAG)

- **Basic dense RAG**: Fast to build, but misses exact identifiers, SKUs, and error codes.
- **Hybrid RAG (BM25 + dense + reranker)**: Recommended production baseline for most enterprise document corpora.
- **Graph-assisted retrieval**: Justified for global multi-hop queries across linked entities (e.g., corporate filings, org hierarchies); avoid for simple FAQ lookup due to high indexing cost.

## 6. Memory in Relational DB vs. External Memory Service

- **Relational DB (Postgres/SQLite)**: Full SQL control, simple compliance deletion (GDPR/DPDP), zero extra vendor service. Ideal default for structured preferences and audit logs.
- **External memory service (Mem0 / Graphiti / Letta)**: Useful when you need automated fact extraction, conflict resolution, or bi-temporal graph tracking across long histories.

## 7. Direct Function Calling vs. Model Context Protocol (MCP)

- **Direct function calling**: Lowest latency and zero extra protocol layer when tools live inside the same application process.
- **MCP**: Wins when multiple agent clients, IDEs, or teams share reusable tool servers behind a standard JSON-RPC contract and permission boundary.

## 8. Self-Hosted Tracing vs. Managed Observability

- **Self-hosted (Langfuse / Phoenix / OTel)**: Keeps sensitive prompts and retrieved documents inside your VPC; requires maintaining storage (Postgres/ClickHouse).
- **Managed SaaS**: Zero ops overhead for startups, but verify data retention, PII redaction, and DPA compliance before sending production traces.

## 9. Synchronous REST vs. Async Event-Driven Agent Tasks

- **Synchronous REST / SSE**: Best for interactive sub-10-second queries and streaming chat UX.
- **Async event-driven (Kafka / Redis Queue / Temporal)**: Required for multi-step research, batch document processing, and human-approval flows that outlive HTTP request timeouts.

## 10. Fine-Tuning vs. RAG vs. Prompt/Context Engineering

- **Prompt & context engineering**: Always try first — fastest iteration loop, zero training infra.
- **RAG**: Always use for changing, private, or citation-bound facts.
- **Fine-tuning (LoRA/QLoRA)**: Use only after evals prove a persistent format, latency, or unit-cost gap that a smaller specialized model can close.

## 11. Standalone Agent Service vs. Distributed Orchestration

- **Standalone service**: Single FastAPI/Spring Boot container with bounded worker threads; ideal up to moderate concurrency.
- **Distributed orchestration (Temporal / Ray / Kubernetes)**: Needed when agent runs must survive worker crashes, span hours, or fan out thousands of parallel sub-tasks.
