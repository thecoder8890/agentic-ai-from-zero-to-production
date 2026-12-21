# Portfolio Project Specifications (14 Core + 4 Enterprise Extensions)

Every project below is an independently authored engineering specification. Implementation status is labeled explicitly (`runnable`, `prototype`, or `design-specification`) — we never present unimplemented designs as finished codebases.

## Core 14 Portfolio Projects

| # | Project | Level | Est. Effort | Status | Primary Layers |
|---|---|---|---|---|---|
| 1 | **Resume-to-Job Skill Matcher** | Beginner | 1 week | `design-specification` | Parsing, Retrieval, Structured Output, UI |
| 2 | **Course Notes Citation RAG Assistant** | Beginner | 5 days | `runnable` (core engine in `examples/04-citation-grounded-rag/`) | Parsing, Hybrid RAG, Citations |
| 3 | **Personal Read-Only MCP Server** | Beginner | 3 days | `runnable` (reference in `examples/03-mcp-server-and-client/`) | MCP, SQLite, Schema Validation |
| 4 | **Messaging Study Coach (Webhook Bot)** | Intermediate | 1 week | `design-specification` | State Persistence, Scheduling, Guardrails |
| 5 | **Multi-Agent Research Analyst** | Intermediate | 2 weeks | `design-specification` | Planner/Worker/Reviewer, Citations, Tracing |
| 6 | **Real-Time Voice Interview Coach** | Intermediate | 2 weeks | `design-specification` | VAD, Streaming ASR/TTS, Latency Tracing |
| 7 | **Codebase Onboarding & First-PR Assistant** | Intermediate | 2 weeks | `design-specification` | Repo Map, Sandboxed Tests, Diff Approval |
| 8 | **Multilingual Invoice & Expense Extractor** | Intermediate | 2 weeks | `design-specification` | OCR/Layout Parsing, Typed JSON, Human Review |
| 9 | **Self-Hosted Multi-Tenant Agent Platform** | Advanced | 4 weeks | `design-specification` | Tenant Isolation, MCP Registry, Observability |
| 10 | **Verified Browser Form Automation Agent** | Advanced | 3 weeks | `design-specification` | DOM Automation, Screenshot Checkpoints, Sandbox |
| 11 | **CI Agent Evaluation & Regression Harness** | Advanced | 2 weeks | `runnable` (reference in `examples/06-agent-evals-and-tracing/`) | Fixtures, Scoring, Tracing, CI Gate |
| 12 | **Fine-Tuned Small Tool-Calling Model** | Advanced | 3 weeks | `design-specification` | Trace Curation, QLoRA, Held-Out Eval, vLLM |
| 13 | **GraphRAG Over Corporate Filings** | Advanced | 3 weeks | `design-specification` | Entity Extraction, Graph Store, Global Queries |
| 14 | **Local-First Private Offline Agent** | Advanced | 2 weeks | `runnable` (adapter in `examples/02-local-llm-agent/`) | Ollama/llama.cpp, Local Retrieval, Zero Egress |

## Standard Engineering Blueprint Applied to All 14 Projects

For any specification above you choose to build, enforce these production habits from commit 1:
1. **Explicit Non-Goals**: Scope out payment processing, unconstrained shell access, and real private user data during initial development.
2. **Synthetic / Permissive Test Data**: Ship anonymized or synthetic JSON/Markdown fixtures in `sample_data/` so contributors can run tests offline.
3. **Contract-First Tools**: Define typed input/output schemas for every tool and validate arguments deterministically.
4. **Acceptance Criteria**: Include at least 10 deterministic unit tests (happy paths, malformed inputs, timeout/error handling, and refusal on missing evidence).
5. **Security & Privacy**: Redact secrets/PII from logs, pin dependencies, and require explicit opt-in (`--live`) for paid external API calls.

## 4 Optional Enterprise Backend Extensions

These original backend designs extend the core portfolio for senior Java/Python/TypeScript platform engineers:

1. **Enterprise Support Knowledge Agent**: Multi-tenant RAG over internal runbooks with JWT tenant filtering, citation verification, and automatic escalation to human agents when confidence is low.
2. **Compliance Document Review Assistant with Human Approval**: Stateful checkpointed workflow (`examples/05-stateful-approval-workflow/`) that flags policy clauses and pauses for compliance officer sign-off before emitting an audit record.
3. **Event-Driven Agent Work Queue**: Kafka/Redis consumer group processing inbound tickets with token-bucket rate limiting, idempotency keys, and a dead-letter queue for poison messages.
4. **Private On-Premise Java/Spring Boot Agent Gateway**: Spring Boot 3 service (`examples/07-java-spring-agent-api/`) fronting an internal vLLM/Ollama endpoint with timeouts, bounded retries, circuit breaking, and OpenTelemetry spans.
