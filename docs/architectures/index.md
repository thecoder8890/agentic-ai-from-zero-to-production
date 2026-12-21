# Production Engineering Architectures

Eight original system-design blueprints illustrating how catalog components fit together under real-world latency, security, reliability, and cost budgets.

## 1. Deterministic Workflow with Optional Agent Decision Node

```mermaid
flowchart LR
  Req["API Request"] --> Valid["Schema Validation"]
  Valid --> Rules["Deterministic Business Rules"]
  Rules -->|Known Path| Fast["Direct Service Call"]
  Rules -->|Ambiguous Case| Agent["Bounded Agent Node (max_steps=3)"]
  Agent --> Audit["Audit Log + Response"]
  Fast --> Audit
```
- **When to use**: 80% of enterprise automation where most cases follow fixed rules and only edge cases need LLM classification or synthesis.
- **Failure mode & guard**: If the agent node times out or exceeds token budget, fall back to a human triage queue rather than blocking the request.

## 2. Tool-Calling Agent with Policy Enforcement & Bounded Execution

```mermaid
flowchart LR
  In["User Prompt"] --> Scan["Input Scanner"]
  Scan --> Loop["Agent Loop (max_steps=6, timeout=20s)"]
  Loop --> Policy["Deterministic Policy Engine (Allowlist + RBAC)"]
  Policy -->|Allowed| Tool["Typed Tool Adapter"]
  Policy -->|Denied| Err["Structured Denial Message"]
  Tool --> Loop
  Err --> Loop
```
- **Security boundary**: The LLM never receives raw database credentials or unrestricted shell access; the policy engine validates every tool name, argument schema, and user scope before execution.

## 3. Citation-Grounded RAG Service with Ingestion & Eval Pipeline

```mermaid
flowchart LR
  Files["Source Docs"] --> Parse["Docling / OCR"]
  Parse --> Chunk["Chunker + Page/Section Metadata"]
  Chunk --> Store["Hybrid Index (BM25 + Qdrant)"]
  Query["User Query"] --> Store
  Store --> Rerank["Reranker"]
  Rerank --> Gate{"Evidence Score >= Threshold?"}
  Gate -->|No| Refuse["Insufficient Evidence Refusal"]
  Gate -->|Yes| Synth["Answer + Verbatim Citation Check"]
```
- **Worked example**: See `examples/04-citation-grounded-rag/` for a complete offline-tested implementation with citation verification and refusal handling.

## 4. Multi-Agent Planner / Worker / Reviewer Workflow

```mermaid
flowchart LR
  Goal["Scoped Objective"] --> Planner["Planner (Creates Task List)"]
  Planner --> Workers["Parallel Scoped Workers (Read-Only)"]
  Workers --> Reviewer["Reviewer (Checks Citations & Constraints)"]
  Reviewer -->|Pass| Final["Final Report"]
  Reviewer -->|Revise (max 2 loops)| Planner
```
- **Stop condition**: Hard cap of 2 revision cycles; if the reviewer still rejects, return partial findings with explicit unresolved gaps.

## 5. Durable Background Agent with Idempotency & Recovery

```mermaid
flowchart LR
  Client["Client"] -->|Idempotency-Key| API["Ingestion API"]
  API --> DB["Checkpoint Store (Postgres / SQLite)"]
  API --> Queue["Durable Queue / Temporal"]
  Queue --> Worker["Idempotent Agent Worker"]
  Worker --> DB
  Worker -->|Needs Approval| Pause["Paused State"]
  Pause -->|Resume Webhook| Queue
```
- **Reliability guarantee**: Every mutating tool call carries a deterministic `idempotency_key = sha256(run_id + step_id + action)` so retries after worker crashes never duplicate side effects. See `examples/05-stateful-approval-workflow/`.

## 6. Local-First Private Deployment

```mermaid
flowchart LR
  LAN["Internal Users"] --> UI["Self-Hosted UI / API"]
  UI --> Agent["Agent Service (CPU Container)"]
  Agent --> vLLM["Local vLLM / Ollama (Internal GPU)"]
  Agent --> Qdrant["Local Qdrant"]
  Agent --> Langfuse["Local Langfuse"]
```
- **Security boundary**: Zero outbound internet egress from runtime containers; model weights and container images are mirrored to an internal artifact registry.

## 7. Enterprise Multi-Tenant Service with Approval & Observability

- **Isolation**: Every request carries a verified JWT `tenant_id` propagated into vector metadata filters, memory queries, tool RBAC checks, and OpenTelemetry trace attributes.
- **Secrets**: Stored in an enterprise secrets manager (Vault / KMS), never in prompts, logs, or checkpoint tables.
- **Human approval**: High-impact actions (financial transfers, external emails, record deletions) pause execution and emit an approval ticket with full diff preview.

## 8. Event-Driven Agent System with Queue & Backpressure

```mermaid
flowchart LR
  Events["Kafka / Event Bus"] --> Consumer["Bounded Consumer Group"]
  Consumer --> Limiter["Token & Concurrency Rate Limiter"]
  Limiter --> Workers["Stateless Agent Workers"]
  Workers -->|Success| OutTopic["Output Event Topic"]
  Workers -->|Poison / Max Retries| DLQ["Dead-Letter Queue + Alert"]
```
- **Capacity planning note**: Size worker concurrency based on downstream LLM rate limits (RPM/TPM) rather than CPU alone. Never claim a target TPS without load-testing your exact model, prompt length, and tool latency distribution.

## Production Readiness Checklist

- [ ] Hard limits configured: `max_steps`, per-step timeout, total wall-clock timeout, and max token/cost budget.
- [ ] Every mutating tool enforces deterministic RBAC, schema validation, and idempotency keys.
- [ ] Prompt injection defenses treat retrieved documents and tool outputs as untrusted data.
- [ ] OpenTelemetry / Langfuse traces capture run ID, step count, latency, token count, and error class without logging raw secrets/PII.
- [ ] Automated CI regression suite runs deterministic fixture tests on every pull request.
- [ ] Circuit breaker and fallback path verified for model API timeouts and HTTP 429/5xx errors.
