# Awesome AI Agent Engineering

Open-source tools, practical architectures, runnable examples, and a 12-week learning roadmap for building reliable AI agents (**2026 Edition**).

![Awesome AI Agent Engineering — Layered Stack Architecture](assets/social-preview.png)

**Code License**: [MIT](LICENSE) · **Docs & Metadata License**: [CC BY 4.0](NOTICE.md) · **Contributions**: [Guide](CONTRIBUTING.md) · [Good First Issues](docs/contributing/good-first-issues.md) · **Release**: `v1.0.0`

## Quick Start (Offline — Zero API Keys Required)

```bash
# 1. Validate the machine-readable catalog and run all offline tests
python3 scripts/validate_catalog.py
python3 -m unittest discover -s tests -v

# 2. Run a flagship example offline with deterministic mocks
python3 examples/01-agent-from-scratch/agent.py "Compute (18 * 4) + 7 and check return policy"
python3 examples/04-citation-grounded-rag/rag.py "What is the refund window?"
```

## Choose Your Path

| Goal | Start Here | Hands-On Next Step |
|---|---|---|
| **Beginner — build my first agent** | [Start Here](START-HERE.md) & [12-Week Roadmap](docs/learning-roadmap/index.md) | [01 Agent from Scratch](examples/01-agent-from-scratch/README.md) |
| **Backend engineer — integrate into services** | [Production Architectures](docs/architectures/index.md) | [05 Approval Workflow](examples/05-stateful-approval-workflow/README.md) & [07 Java Spring API](examples/07-java-spring-agent-api/README.md) |
| **Researcher — explore frameworks & evals** | [Catalog Overview](docs/catalog/index.md) & [Methodology](docs/methodology/index.md) | [06 Evals & Tracing](examples/06-agent-evals-and-tracing/README.md) |
| **Architect — compare production stacks** | [7 Stack Recipes](docs/stacks/index.md) | [11 Architectural Comparisons](docs/comparisons/index.md) |
| **Local / open-weight user — zero external APIs** | [Hardware & Cost Guide](docs/hardware-and-cost/index.md) | [02 Local LLM Agent](examples/02-local-llm-agent/README.md) |
| **Interview candidate — practice & portfolio** | [40-Question Interview Handbook](docs/interviews/index.md) | [14 Portfolio Project Specs](docs/projects/index.md) |

## Choose Your Stack (Decision Tree)

```mermaid
flowchart TD
  Start["What are you shipping?"] --> Q1{"Need private / local weights?"}
  Q1 -->|Laptop 8-16 GB| Local["Ollama + Qwen/Llama Q4 + sqlite-vec"]
  Q1 -->|Dedicated GPU| GPU["vLLM / SGLang + Qdrant + LiteLLM"]
  Q1 -->|Hosted APIs OK| API["LiteLLM Gateway + Postgres pgvector"]
  Local --> Q2{"Multi-step state & approvals?"}
  GPU --> Q2
  API --> Q2
  Q2 -->|Simple 1-3 tools| Plain["Bounded Loop (Example 01)"]
  Q2 -->|Durable HITL / graphs| Graph["LangGraph / Temporal (Example 05)"]
  Plain --> Ops["Guardrail Firewall (Ex 10) + OTel Eval Gate (Ex 11)"]
  Graph --> Ops
```

## Layered Agent Stack Architecture

```mermaid
flowchart TB
  UI["Interface & Protocols: Agent UI · Voice · MCP Servers"]
  Orch["Orchestration: Bounded Loops · Graphs · Approvals · Coding/CUA"]
  Ctx["Context & Retrieval: Hybrid Vectors · Docling/RAG · Durable Memory"]
  Mod["Models & Serving: Open-Weight Models · Ollama · vLLM · LiteLLM"]
  Ops["Safety & Production Ops: Guardrails · Evals · Tracing · Docker/K8s"]
  UI --> Orch --> Ctx --> Mod --> Ops
```

## 14-Layer Open-Source Catalog (285 Unique Entries — 100% Verified)

> Counts below are generated directly from [`data/catalog-index.json`](data/catalog-index.json) and [`data/catalog.csv`](data/catalog.csv). All **285/285** entries have been independently audited against upstream license files and lifecycle status.

| Category | Unique Entries | Verified | Pending |
|---|---:|---:|---:|
| [01 Agent Frameworks](docs/catalog/01-agent-frameworks.md) | 31 | 31 | 0 |
| [02 Coding and Computer-Use Agents](docs/catalog/02-coding-and-cua-agents.md) | 22 | 22 | 0 |
| [03 Inference and Serving](docs/catalog/03-inference-and-serving.md) | 19 | 19 | 0 |
| [04 Open Weight Models](docs/catalog/04-open-weight-models.md) | 25 | 25 | 0 |
| [05 Vector and Retrieval](docs/catalog/05-vector-and-retrieval.md) | 19 | 19 | 0 |
| [06 RAG and Data Pipelines](docs/catalog/06-rag-and-data-pipelines.md) | 22 | 22 | 0 |
| [07 Memory and Context](docs/catalog/07-memory-and-context.md) | 12 | 12 | 0 |
| [08 Tools, MCP, and Sandboxes](docs/catalog/08-tools-mcp-and-sandboxes.md) | 18 | 18 | 0 |
| [09 Observability and Evaluation](docs/catalog/09-observability-and-evaluation.md) | 20 | 20 | 0 |
| [10 Guardrails and Security](docs/catalog/10-guardrails-and-security.md) | 20 | 20 | 0 |
| [11 Fine-Tuning and RL](docs/catalog/11-fine-tuning-and-rl.md) | 20 | 20 | 0 |
| [12 Agent UI and Low-Code](docs/catalog/12-agent-ui-and-low-code.md) | 16 | 16 | 0 |
| [13 Voice and Multimodal](docs/catalog/13-voice-and-multimodal.md) | 19 | 19 | 0 |
| [14 Deployment and Infrastructure](docs/catalog/14-deployment-and-infrastructure.md) | 22 | 22 | 0 |

## Cross-Category Engineering Guides

- [7 Practical Stack Recipes](docs/stacks/index.md) — from ₹0 laptop learning to private GPU and enterprise stacks
- [11 Architectural Comparisons](docs/comparisons/index.md) — frameworks vs. plain code, `pgvector` vs. Qdrant, MCP vs. function calling, RAG vs. fine-tuning
- [8 Production Architectures & Readiness Checklist](docs/architectures/index.md) — policy enforcement, durable approvals, Kafka backpressure, tenant isolation
- [12-Week Learning Roadmap](docs/learning-roadmap/index.md) — weekly labs, assignments, proof-of-work milestones, and self-check quiz
- [14 Portfolio Project Specifications + 4 Enterprise Extensions](docs/projects/index.md)
- [40-Question Interview Handbook](docs/interviews/index.md)
- [Hardware & Cost Planning Guide](docs/hardware-and-cost/index.md)
- [32 Curated Resources & Foundational Bibliography](docs/resources/index.md)

## Flagship Runnable Examples

| Example | Pattern Demonstrated | Runtime | Offline Mode |
|---|---|---|---|
| [`01-agent-from-scratch`](examples/01-agent-from-scratch/README.md) | Bounded Think-Act-Observe loop, safe AST math, `max_steps` cap | Python 3.11+ | Default |
| [`02-local-llm-agent`](examples/02-local-llm-agent/README.md) | Ollama-compatible structured JSON adapter + opt-in `--live` | Python 3.11+ | Default |
| [`03-mcp-server-and-client`](examples/03-mcp-server-and-client/README.md) | Read-only JSON-RPC 2.0 MCP server/client with schema validation | Python 3.11+ | Default |
| [`04-citation-grounded-rag`](examples/04-citation-grounded-rag/README.md) | Citation-linked RAG + explicit `INSUFFICIENT_EVIDENCE` refusal | Python 3.11+ | Default |
| [`05-stateful-approval-workflow`](examples/05-stateful-approval-workflow/README.md) | SQLite checkpointing, human approval pause/resume, idempotency | Python 3.11+ | Default |
| [`06-agent-evals-and-tracing`](examples/06-agent-evals-and-tracing/README.md) | Labeled fixture eval harness + structured latency spans | Python 3.11+ | Default |
| [`07-java-spring-agent-api`](examples/07-java-spring-agent-api/README.md) | Spring Boot 3.5 + Spring AI 1.1.8 gateway (validation, retries, `@Profile("ollama")`) | Java 21 / Maven | `MockAgentClient` |
| [`08-typescript-mcp-ui`](examples/08-typescript-mcp-ui/README.md) | Zero-dep TypeScript/Node 22 MCP client + streaming SSE UI | Node 22 / TS | Default |
| [`09-docker-compose-deployment`](examples/09-docker-compose-deployment/README.md) | Production Docker Compose stack (Ollama + Qdrant + LiteLLM + Langfuse) | Docker Compose | Config validated |
| [`10-guardrail-firewall`](examples/10-guardrail-firewall/firewall.py) | Prompt-injection fencing, Unicode normalization, SSRF/path-traversal guard, PII redaction, SHA-256 HITL | Python 3.11+ | Default |
| [`11-otel-eval-ci-gate`](examples/11-otel-eval-ci-gate/otel_gate.py) | OpenTelemetry GenAI (`gen_ai.provider.name`) JSONL spans + hard accuracy/p95/cost CI gates | Python 3.11+ | Default |
| [`12-go-mcp-server`](examples/12-go-mcp-server/main.go) | Stdlib-only Go 1.22 MCP (`2025-11-25`) JSON-RPC 2.0 server with table-driven tests | Go 1.22+ | Default |

### Benchmarks & CLI Utilities

- **Retrieval Benchmark (`benchmarks/eval_retrieval_bench.py`)**: Reproducible `--strict` evaluation comparing BM25 vs. Hybrid RRF (`k=60`) on Recall@3, MRR@3, and abstention precision/recall.
- **Hardware & Cost Estimator (`scripts/estimate_stack.py`)**: GQA KV-cache VRAM sizing and self-hosted vs. hosted API monthly break-even calculator.

## Contributing, Attribution & Licensing

- **Contributing**: Read [`CONTRIBUTING.md`](CONTRIBUTING.md) for catalog inclusion criteria, evidence requirements, and local validation commands.
- **Attribution**: Initial 2026 taxonomy and discovery coverage were inspired by *Open Source Toolkit for Building AI Agents 2026* by [Let's Code](https://lets-code.co.in/) (credited to Avinash Singh). The original spreadsheet is not tracked or redistributed here; all descriptions, guides, and examples are independently authored. See [`NOTICE.md`](NOTICE.md) for full details.
- **License**: Original code and examples are MIT-licensed ([`LICENSE`](LICENSE)); original docs and normalized metadata are CC BY 4.0 ([`NOTICE.md`](NOTICE.md)). External tools and open-weight models remain governed by their respective upstream licenses.

If this guide helps you choose tools or ship an agent, consider starring the repository so you can find it again. Contributions and real-world engineering lessons are welcome.
