# Seven Practical AI Agent Stack Recipes

These seven reference stacks cover the full progression from a zero-cost laptop learning setup to private on-premise and enterprise deployments. Cost figures are planning estimates only; always verify live cloud, API, and hardware pricing from official providers.

## Stack Selection Matrix

| # | Stack Recipe | Target User | Budget Assumption (Planning Estimate, Dec 2026) | Deployment Boundary |
|---|---|---|---|---|
| 1 | [Learning Stack](#1-learning-stack) | Students & engineers building first agents | ₹0 / \$0 (existing laptop) | Local laptop |
| 2 | [Student Portfolio Stack](#2-student-portfolio-stack) | Job seekers shipping public demos | ~₹500–₹1,000/mo (\$6–\$12/mo) VPS + free tiers | Single small VPS |
| 3 | [Startup MVP Stack](#3-startup-mvp-stack) | Small product teams shipping to early users | ~₹10,000–₹50,000/mo (\$120–\$600/mo) usage-dependent | Managed containers + APIs |
| 4 | [Enterprise Stack](#4-enterprise-stack) | Regulated or high-scale platform teams | Committed cloud/on-prem infra | Kubernetes + Temporal |
| 5 | [Fully Private Stack](#5-fully-private-stack) | Air-gapped or strict data-residency teams | Owned GPU hardware + power | On-premise Docker Compose |
| 6 | [Voice Agent Stack](#6-voice-agent-stack) | Real-time conversational audio products | Usage-based (ASR/LLM/TTS + edge compute) | Low-latency regional cluster |
| 7 | [Coding Agent Stack](#7-coding-agent-stack) | Engineering teams automating PRs & refactors | Usage-based frontier + optional local GPU | Ephemeral CI sandboxes |

---

## 1. Learning Stack

- **Target user & workload**: Developers learning tool calling, RAG, and agent loops offline without paid API keys.
- **Layered stack**:
  - **Orchestration**: Plain Python loop (`examples/01-agent-from-scratch/`) -> Pydantic AI or Smolagents
  - **Model layer**: Ollama (`ollama`) serving a 4B–8B quantized open-weight model (e.g., Qwen3 4B)
  - **Retrieval**: Embedded Chroma or `sqlite-vec`
  - **Memory**: Local JSON/SQLite checkpoint file
  - **Observability**: Structured JSONL traces (`examples/06-agent-evals-and-tracing/`) -> Arize Phoenix
  - **Deployment**: Local laptop (no external server)
- **Request flow**:
```mermaid
flowchart LR
  CLI["Local CLI"] --> Loop["Bounded Agent Loop"]
  Loop --> Ollama["Ollama (localhost:11434)"]
  Loop --> Store["Local Chroma / SQLite"]
  Loop --> Log["JSONL Trace Log"]
```
- **Alternatives**: TypeScript (Vercel AI SDK + Ollama); Java (Spring Boot + `HttpClient` calling Ollama's OpenAI-compatible endpoint).
- **Failure modes & upgrade signal**: Slow token generation on 8 GB CPU-only laptops; upgrade to Stack 2 when you need public URLs or multi-user persistence.

## 2. Student Portfolio Stack

- **Target user & workload**: Engineers shipping a live portfolio demo (RAG assistant, MCP server, or study bot) with bounded spend.
- **Budget & exclusions**: ~₹500–₹1,000/month for a 2–4 vCPU VPS (excludes domain registration, taxes, and burst API overages).
- **Layered stack**:
  - **Orchestration**: LangGraph (`langgraph`)
  - **Model layer**: Hosted open-weight free/low-cost API tier with strict daily token cap
  - **Retrieval**: Qdrant (`qdrant`) self-hosted or free tier + multilingual embeddings
  - **Memory**: PostgreSQL with `pgvector`
  - **Observability**: Self-hosted Langfuse (`langfuse`)
  - **Deployment**: Docker Compose / Coolify on a single VPS
- **Privacy & auth**: Never store real user secrets in demo DBs; enforce per-IP rate limiting to prevent API bill abuse.
- **When simpler is better**: If your project only needs a static demo, deploy with offline synthetic fixtures first.

## 3. Startup MVP Stack

- **Target user & workload**: Early-stage B2B/B2C product teams serving 100–10,000 active users.
- **Budget & exclusions**: ~₹10,000–₹50,000/month depending heavily on token volume and model tier (excludes engineering salaries and enterprise compliance audits).
- **Layered stack**:
  - **Orchestration**: LangGraph + FastAPI (or Spring Boot for Java teams)
  - **Model layer**: LiteLLM (`litellm`) gateway routing simple tasks to small models and complex reasoning to frontier APIs
  - **Retrieval**: Qdrant + cross-encoder reranker
  - **Memory**: PostgreSQL + structured user-fact store (e.g., Mem0)
  - **Observability**: Langfuse + OpenTelemetry spans
  - **Deployment**: Managed container platform + managed Postgres/Auth
- **Failure modes & fallbacks**: Provider HTTP 429/5xx -> LiteLLM fallback model; runaway agent loops -> hard `max_steps=8` and per-request dollar cap.
- **Upgrade signal**: Move to Stack 4 when multi-tenant compliance, durable multi-hour workflows, or >50M tokens/month justify self-hosted GPUs.

## 4. Enterprise Stack

- **Target user & workload**: Large organizations with multi-tenant isolation, audit trails, RBAC, and SLA commitments.
- **Layered stack**:
  - **Orchestration**: Microsoft Agent Framework (`microsoft-agent-framework`) or LangGraph
  - **Model layer**: Hybrid — self-hosted vLLM (`vllm`) for sensitive data + commercial API fallback through LiteLLM
  - **Retrieval**: Milvus or Elasticsearch hybrid search with mandatory tenant ACL filtering
  - **Memory**: PostgreSQL + bi-temporal graph memory (e.g., Graphiti) with retention/deletion policies
  - **Observability**: OpenTelemetry collector -> Langfuse / MLflow / existing enterprise APM
  - **Deployment**: Kubernetes + Helm + Temporal for durable long-running execution
- **Java/TypeScript path**: Java/Spring Boot gateway services handling AuthZ, Kafka event ingestion, and Temporal activities calling Python/vLLM inference workers.

## 5. Fully Private Stack

- **Target user & workload**: Healthcare, finance, legal, or defense teams requiring zero external network egress.
- **Layered stack**:
  - **Orchestration**: LangGraph or plain Python/Java service
  - **Model layer**: vLLM (`vllm`) serving verified open-weight models on internal GPUs (e.g., 24–80 GB VRAM)
  - **Retrieval**: Self-hosted Qdrant + local Docling (`docling`) ingestion
  - **Memory**: Internal PostgreSQL + Redis
  - **Observability**: Self-hosted Langfuse inside private VPC
  - **Deployment**: Air-gapped Docker Compose behind corporate firewall
- **Security & fallback**: Block outbound egress at the firewall; pin model weights by SHA-256 hash; maintain an internal model artifact registry.

## 6. Voice Agent Stack

- **Target user & workload**: Interactive phone or WebRTC voice assistants requiring sub-second turn-taking and barge-in.
- **Layered stack**:
  - **Orchestration**: Pipecat (`pipecat`) or LiveKit Agents
  - **Audio pipeline**: Silero VAD + streaming ASR (`faster-whisper` or hosted low-latency ASR) + streaming TTS
  - **Model layer**: Low-latency small/mid-size model with concise conversational system prompt
  - **Retrieval & Memory**: Qdrant for fast FAQ lookup + Redis for active call session state
  - **Observability**: Langfuse tracking per-turn VAD/ASR/LLM/TTS latency breakdown
  - **Deployment**: Regional Kubernetes cluster deployed close to caller geography
- **Failure modes**: High network jitter degrades turn-taking; always implement barge-in cancellation and explicit audio recording consent.

## 7. Coding Agent Stack

- **Target user & workload**: Engineering teams automating issue triage, test generation, and scoped pull requests.
- **Layered stack**:
  - **Orchestration**: OpenHands or CLI coding agents (Aider / Cline for interactive developer loops)
  - **Model layer**: Frontier reasoning model for planning + self-hosted coder model (e.g., Qwen3-Coder via vLLM) for bulk edits
  - **Retrieval**: Tree-sitter repository map + symbol/embedding search
  - **Memory**: Git worktree + structured workspace scratchpad
  - **Observability & Security**: Full diff traces + Semgrep/static analysis + unit test gate
  - **Deployment**: Ephemeral Docker/microVM CI sandboxes with no production credentials
- **Upgrade signal**: Add policy-as-code approval gates before allowing automated PR merges.
