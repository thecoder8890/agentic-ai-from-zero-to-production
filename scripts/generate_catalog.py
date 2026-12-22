#!/usr/bin/env python3
"""Deterministically generate docs/catalog/index.md and all 14 category pages."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG_DIR = ROOT / "data" / "catalog"
DOCS_CATALOG_DIR = ROOT / "docs" / "catalog"

CATEGORY_GUIDES: dict[str, dict] = {
    "01-agent-frameworks": {
        "problem": "Coordinating model calls, typed tool invocations, state transitions, retries, persistence, and human-in-the-loop interrupts without writing ad-hoc orchestration plumbing for every service.",
        "when_needed": "Use a framework when you need resumable state, cyclic graphs, multi-agent handoffs, or standardized telemetry across teams. Skip a framework when a single bounded Python or Java loop with 2–3 tools solves the problem cleanly.",
        "mermaid": """```mermaid
flowchart LR
  User["User / Event Trigger"] --> State["Typed State & Checkpointer"]
  State --> Node["Model Decision Node"]
  Node -->|Tool Call| Tools["Validated Tool Executor"]
  Tools --> State
  Node -->|Approval Needed| Human["Human-in-the-Loop Gate"]
  Human --> State
  Node -->|Final Answer| Out["Structured Response"]
```""",
        "diagram_alt": "Flowchart showing a user or event trigger entering a typed state store with checkpointing, looping between a model decision node, validated tool executor, and optional human approval gate before returning a structured response.",
        "decision_guide": [
            "**Stateful production workflows with retries & approvals**: Evaluate graph runtimes (e.g., LangGraph, Microsoft Agent Framework).",
            "**Typed extraction and lightweight single-agent services**: Evaluate schema-first Python/TypeScript SDKs (e.g., Pydantic AI, Vercel AI SDK).",
            "**Rapid multi-role prototyping**: Evaluate role-based orchestrators (e.g., CrewAI, AutoGen) while setting strict step caps.",
            "**Minimal dependencies or strict latency budgets**: Write a bounded plain-code loop first (see `examples/01-agent-from-scratch/`).",
        ],
        "pitfalls": [
            "**Unbounded loops**: Always enforce `max_steps`, wall-clock timeouts, and token budgets.",
            "**Over-abstracting too early**: Framework indirection hides raw prompts and tool payloads; inspect wire-level traces from day one.",
            "**Skipping deterministic control flow**: Put fixed business rules in normal code rather than asking an LLM to rediscover them on every call.",
        ],
        "related": ["03-inference-and-serving", "07-memory-and-context", "08-tools-mcp-and-sandboxes", "09-observability-and-evaluation"],
    },
    "02-coding-and-cua-agents": {
        "problem": "Automating repository-scale code edits, test-driven bug fixes, browser workflows, and GUI desktop actions safely.",
        "when_needed": "Use coding agents for scoped refactors, migration scripts, and CI-assisted PRs; use browser/CUA agents only when no stable API exists. Skip autonomous execution on production credentials or unreviewed main branches.",
        "mermaid": """```mermaid
flowchart LR
  Task["Scoped Issue / Task"] --> Plan["Repo Map & Diff Plan"]
  Plan --> Sandbox["Isolated Execution Sandbox"]
  Sandbox --> Tests["Automated Lint & Test Gate"]
  Tests -->|Fail| Plan
  Tests -->|Pass| Review["Human Diff Approval"]
```""",
        "diagram_alt": "Flowchart showing a scoped task moving through repository mapping, isolated sandbox execution, automated test gates with retry loop, and mandatory human diff approval.",
        "decision_guide": [
            "**Terminal-first Git workflows**: Evaluate CLI pair programmers with explicit diff review (e.g., Aider).",
            "**Interactive IDE editing**: Evaluate editor extensions with per-command approval (e.g., Cline, Roo Code).",
            "**Headless issue-to-PR automation**: Run containerized coding agents (e.g., OpenHands) inside ephemeral sandboxes.",
            "**Web portal automation without APIs**: Combine structured DOM automation with screenshot verification and strict domain allowlists.",
        ],
        "pitfalls": [
            "**Unconstrained shell access**: Never run coding or CUA agents directly against host credentials or production databases.",
            "**Secret leakage in prompts/diffs**: Redact `.env` files, tokens, and internal keys before context assembly.",
            "**Skipping test gates**: Require deterministic unit/integration test execution before opening PRs.",
        ],
        "related": ["04-open-weight-models", "08-tools-mcp-and-sandboxes", "10-guardrails-and-security"],
    },
    "03-inference-and-serving": {
        "problem": "Running open-weight models reliably across laptops, single GPUs, and multi-GPU clusters while abstracting provider APIs and controlling latency/cost.",
        "when_needed": "Use local runtimes for private development, GPU serving engines when self-hosting at scale, and gateways when routing across multiple providers. Skip self-hosting GPUs until volume, privacy, or latency justifies dedicated ops.",
        "mermaid": """```mermaid
flowchart LR
  Agent["Agent Service"] --> GW["Model Gateway (Routing & Budgets)"]
  GW -->|Dev / Local| Local["Local Runtime (Ollama / llama.cpp)"]
  GW -->|Self-Hosted GPU| GPU["Serving Engine (vLLM / SGLang)"]
  GW -->|Fallback| API["Hosted Model API"]
```""",
        "diagram_alt": "Flowchart showing an agent service calling a model gateway that routes requests across a local runtime, a self-hosted GPU serving engine, or a hosted model API.",
        "decision_guide": [
            "**Laptop prototyping & offline demos**: Use Ollama or llama.cpp with quantized GGUF weights.",
            "**High-concurrency GPU serving**: Use vLLM or SGLang with continuous batching and prefix caching.",
            "**Multi-provider routing & spend limits**: Put an OpenAI-compatible gateway (e.g., LiteLLM) in front of all callers.",
        ],
        "pitfalls": [
            "**Confusing runtime with model weights**: Serving engines and model families have separate licenses and hardware requirements.",
            "**Ignoring KV-cache memory**: Long agent contexts exhaust VRAM quickly even when model weights fit comfortably.",
            "**Unbounded retries on 429/5xx**: Implement exponential backoff with jitter and circuit breakers.",
        ],
        "related": ["04-open-weight-models", "14-deployment-and-infrastructure", "09-observability-and-evaluation"],
    },
    "04-open-weight-models": {
        "problem": "Selecting downloadable model weights for reasoning, coding, tool calling, embeddings, or regional languages without vendor lock-in.",
        "when_needed": "Use open-weight models for data residency, predictable unit economics at high volume, offline execution, or fine-tuning. Always inspect the exact release's model card rather than assuming one license covers an entire family.",
        "mermaid": """```mermaid
flowchart LR
  Task["Workload Profile"] --> Size["Parameter & Quantization Tier"]
  Size --> Card["Verify Model Card & License"]
  Card --> Eval["Run Domain Tool-Calling Eval"]
  Eval --> Deploy["Serve via Ollama / vLLM"]
```""",
        "diagram_alt": "Flowchart from workload profile to parameter and quantization tier, model card and license verification, domain tool-calling evaluation, and deployment.",
        "decision_guide": [
            "**Laptop 8–16 GB RAM**: 3B–14B quantized (Q4_K_M) models for routing, extraction, and local tool loops.",
            "**Single 24–80 GB GPU**: 14B–32B dense or mid-size MoE models for general agent reasoning and coding.",
            "**Strict commercial compliance**: Verify exact SPDX/custom terms on the specific checkpoint's model card before deployment.",
        ],
        "pitfalls": [
            "**Assuming family-wide licensing**: Different checkpoints within the same family often carry different licenses.",
            "**Ignoring tool-calling accuracy**: Benchmark structured JSON and function-calling fidelity on your own schemas.",
            "**Mixing API availability with local weights**: Hosted API behavior can differ from self-hosted quantized weights.",
        ],
        "related": ["03-inference-and-serving", "11-fine-tuning-and-rl", "09-observability-and-evaluation"],
    },
    "05-vector-and-retrieval": {
        "problem": "Storing dense and sparse embeddings to retrieve semantically and lexically relevant context with metadata filtering at low latency.",
        "when_needed": "Add vector retrieval when knowledge exceeds prompt context or changes frequently. Skip a dedicated vector database if your corpus is small enough for PostgreSQL (`pgvector`) or embedded storage.",
        "mermaid": """```mermaid
flowchart LR
  Query["User Query"] --> Dense["Dense Embedding"]
  Query --> Sparse["BM25 / Sparse Terms"]
  Dense --> Index["Filtered Hybrid Index"]
  Sparse --> Index
  Index --> Rerank["Cross-Encoder Reranker"]
  Rerank --> TopK["Top-K Grounded Chunks"]
```""",
        "diagram_alt": "Flowchart showing a query split into dense embedding and sparse lexical terms, merged in a filtered hybrid index, refined by a reranker, and returning top-K grounded chunks.",
        "decision_guide": [
            "**Already running PostgreSQL (<5M vectors)**: Start with `pgvector` to keep business data and vectors transactional.",
            "**Dedicated low-latency production vector search**: Evaluate Qdrant, Weaviate, or Milvus based on scale and filtering needs.",
            "**Local notebooks and prototypes**: Start with embedded stores such as Chroma or `sqlite-vec`.",
        ],
        "pitfalls": [
            "**Pure vector search without lexical matching**: Exact IDs, error codes, and part numbers often fail under dense-only search; use hybrid retrieval.",
            "**Missing tenant filters**: Always enforce tenant/ACL metadata filters inside the retrieval query, never in post-processing prompts.",
        ],
        "related": ["06-rag-and-data-pipelines", "07-memory-and-context", "09-observability-and-evaluation"],
    },
    "06-rag-and-data-pipelines": {
        "problem": "Turning messy PDFs, Office files, tables, scans, and web pages into clean, citation-linked chunks that an agent can ground answers on.",
        "when_needed": "Essential whenever agents answer questions over private or domain documents. Most RAG accuracy problems originate in parsing, table extraction, and chunking rather than the LLM.",
        "mermaid": """```mermaid
flowchart LR
  Docs["PDF / DOCX / HTML"] --> Parse["Layout-Aware Parser & OCR"]
  Parse --> Chunk["Structure-Aware Chunker + Metadata"]
  Chunk --> Index["Hybrid Index"]
  Index --> Synth["Citation-Checked Synthesis"]
  Synth -->|Insufficient Evidence| Refuse["Explicit Refusal"]
```""",
        "diagram_alt": "Flowchart showing documents parsed with layout awareness and OCR, chunked with metadata, indexed, and synthesized with citation checks or explicit refusal when evidence is insufficient.",
        "decision_guide": [
            "**Complex multi-column PDFs and tables**: Use layout-aware parsers such as Docling or RAGFlow.",
            "**Fast lightweight Markdown conversion**: Use MarkItDown when table geometry is simple.",
            "**End-to-end document ingestion orchestration**: Evaluate LlamaIndex or Unstructured.",
        ],
        "pitfalls": [
            "**Silent OCR failures**: Inspect extracted text on scanned tables before indexing.",
            "**Missing refusal paths**: Without an explicit insufficient-evidence branch, models fabricate answers from weakly matched chunks.",
        ],
        "related": ["05-vector-and-retrieval", "09-observability-and-evaluation", "10-guardrails-and-security"],
    },
    "07-memory-and-context": {
        "problem": "Managing short-term conversation state, durable cross-session facts, episodic histories, and context window compaction without leaking sensitive data.",
        "when_needed": "Use checkpointing for multi-turn/long-running tasks and structured memory layers when agents must recall user or entity history across sessions. Skip external memory services when simple relational tables suffice.",
        "mermaid": """```mermaid
flowchart LR
  Turn["Incoming Turn"] --> Short["Short-Term Thread State"]
  Turn --> Long["Long-Term Memory Store"]
  Short --> Prune["Context Compaction & Redaction"]
  Long --> Prune
  Prune --> Prompt["Bounded Model Context"]
```""",
        "diagram_alt": "Flowchart showing an incoming turn combining short-term thread state and long-term memory through context compaction and redaction into a bounded model context.",
        "decision_guide": [
            "**Workflow pause/resume**: Use framework checkpointers backed by PostgreSQL or SQLite.",
            "**Cross-session user facts**: Evaluate structured profile/fact extractors (e.g., Mem0) or relational tables with explicit TTLs.",
            "**Time-sensitive entity histories**: Evaluate bi-temporal graph memory (e.g., Graphiti) when validity windows matter.",
        ],
        "pitfalls": [
            "**Storing secrets or raw PII**: Never persist API keys, credentials, or unconsented personal records into long-term agent memory.",
            "**Memory poisoning**: Validate and scope extracted facts per tenant/user with explicit deletion APIs.",
        ],
        "related": ["01-agent-frameworks", "05-vector-and-retrieval", "10-guardrails-and-security"],
    },
    "08-tools-mcp-and-sandboxes": {
        "problem": "Standardizing how agents discover and call external tools (via Model Context Protocol) while isolating untrusted code and command execution.",
        "when_needed": "Use MCP when exposing internal tools across multiple agent clients/IDEs; always use isolated sandboxes when executing agent-generated code.",
        "mermaid": """```mermaid
flowchart LR
  Client["Agent / MCP Client"] <-->|JSON-RPC / Transports| Server["MCP Server (Schema + AuthZ)"]
  Server --> ReadOnly["Validated Domain APIs"]
  Server --> Sandbox["Ephemeral Execution Sandbox"]
```""",
        "diagram_alt": "Flowchart showing an MCP client communicating over JSON-RPC with an MCP server that enforces schemas and authorization before calling domain APIs or an ephemeral execution sandbox.",
        "decision_guide": [
            "**Standardized tool servers**: Use the official MCP Python or TypeScript SDKs, or FastMCP for concise Python servers.",
            "**Executing model-generated code**: Use container or microVM sandboxes with CPU, memory, network, and filesystem limits.",
        ],
        "pitfalls": [
            "**Over-broad tool permissions**: Split read-only tools from mutating tools and require explicit approval for destructive actions.",
            "**Missing input validation**: Treat every LLM-generated tool argument as untrusted user input.",
        ],
        "related": ["01-agent-frameworks", "02-coding-and-cua-agents", "10-guardrails-and-security"],
    },
    "09-observability-and-evaluation": {
        "problem": "Tracing multi-step agent executions, accounting for latency and token costs, and running automated regression evaluations before shipping prompt or model changes.",
        "when_needed": "Wire up tracing before adding complex features. Add deterministic regression tests on every PR before relying on LLM-as-a-judge scoring.",
        "mermaid": """```mermaid
flowchart LR
  Run["Agent Execution"] --> Trace["OpenTelemetry Spans & Token Logs"]
  Trace --> Dash["Trace UI (Langfuse / Phoenix)"]
  Fixtures["Golden Labeled Fixtures"] --> Eval["Deterministic + Rubric Evaluator"]
  Eval --> CI["CI Regression Gate"]
```""",
        "diagram_alt": "Flowchart showing agent executions emitting OpenTelemetry spans to a trace UI alongside golden fixtures evaluated in CI for regressions.",
        "decision_guide": [
            "**Self-hosted tracing & prompt management**: Evaluate Langfuse or Arize Phoenix.",
            "**Existing APM stack (Datadog/Grafana)**: Emit OpenTelemetry spans via OpenLLMetry.",
            "**CI regression suites**: Combine deterministic assertions (schema, citations, tool calls) with task-level eval harnesses.",
        ],
        "pitfalls": [
            "**Only checking final text**: Log every intermediate tool call, latency, and error so you can isolate which step degraded.",
            "**Unverified judge drift**: Calibrate LLM-as-a-judge rubrics against human-labeled golden fixtures.",
        ],
        "related": ["01-agent-frameworks", "06-rag-and-data-pipelines", "14-deployment-and-infrastructure"],
    },
    "10-guardrails-and-security": {
        "problem": "Defending agents against prompt injection, data exfiltration, PII leakage, excessive agency, and unsafe tool invocations.",
        "when_needed": "Mandatory for any external-facing or enterprise agent with access to private data or write-capable tools. Security controls must be enforced in deterministic runtime code, not only in system prompts.",
        "mermaid": """```mermaid
flowchart LR
  In["User / Untrusted Input"] --> InScan["Input & Injection Scanner"]
  InScan --> Agent["Agent Runtime"]
  Agent --> Policy["Tool Allowlist & AuthZ Policy"]
  Policy --> OutScan["Output & PII Redaction"]
  OutScan --> Resp["Safe Response"]
```""",
        "diagram_alt": "Flowchart showing untrusted input passing through an input scanner, agent runtime, deterministic tool allowlist and authorization policy, and output PII redaction before returning a response.",
        "decision_guide": [
            "**Input/output scanning (PII, secrets, injection)**: Evaluate LLM Guard or Guardrails AI.",
            "**Programmable dialogue & topic rails**: Evaluate NeMo Guardrails.",
            "**Pre-release adversarial probing**: Run automated red-team scanners (e.g., garak) in staging environments.",
        ],
        "pitfalls": [
            "**Relying on prompt instructions for security**: Prompt injection can bypass system-prompt rules; enforce authorization in code.",
            "**Ignoring indirect prompt injection**: Retrieved documents, web pages, and tool outputs are untrusted data.",
        ],
        "related": ["08-tools-mcp-and-sandboxes", "09-observability-and-evaluation", "07-memory-and-context"],
    },
    "11-fine-tuning-and-rl": {
        "problem": "Adapting smaller open-weight models via SFT, LoRA/QLoRA, DPO, or GRPO to improve structured tool calling, domain style, or inference unit economics.",
        "when_needed": "Fine-tune only after prompt engineering, context design, and RAG hit measurable ceilings—and when you have clean, legally licensed training traces and a held-out eval suite.",
        "mermaid": """```mermaid
flowchart LR
  Traces["Verified Traces & Licenses"] --> Data["Curated Train / Eval Split"]
  Data --> Tune["LoRA / QLoRA / RL Training"]
  Tune --> Bench["Held-Out Regression Eval"]
  Bench -->|Pass| Serve["Quantize & Serve"]
```""",
        "diagram_alt": "Flowchart showing verified traces split into training and evaluation sets, trained with LoRA/QLoRA or RL, validated on held-out evals, and quantized for serving.",
        "decision_guide": [
            "**Single-GPU LoRA/QLoRA iteration**: Evaluate Unsloth or PEFT.",
            "**Config-driven multi-GPU SFT/DPO**: Evaluate Axolotl or LLaMA-Factory.",
            "**Post-training alignment & GRPO**: Evaluate Hugging Face TRL.",
        ],
        "pitfalls": [
            "**Fine-tuning to inject changing facts**: Use retrieval (RAG) for dynamic facts; fine-tune for behavior, format, and cost.",
            "**Training without data rights**: Verify ownership and licensing of every dataset and synthetic trace before training.",
        ],
        "related": ["04-open-weight-models", "03-inference-and-serving", "09-observability-and-evaluation"],
    },
    "12-agent-ui-and-low-code": {
        "problem": "Delivering streaming chat interfaces, tool-call inspectors, human approval controls, and visual workflow builders without building a frontend from scratch.",
        "when_needed": "Use self-hosted chat UIs for internal teams, React toolkits for custom product UIs, and visual builders for rapid operational workflows.",
        "mermaid": """```mermaid
flowchart LR
  UI["Streaming Agent UI"] <-->|SSE / WebSocket| API["Agent Backend API"]
  API --> Status["Tool Status & Approval Events"]
  Status --> UI
```""",
        "diagram_alt": "Flowchart showing a streaming agent UI communicating over SSE or WebSockets with an agent backend API that emits tool status and approval events.",
        "decision_guide": [
            "**Turnkey self-hosted team chat**: Evaluate LibreChat, Open WebUI (note branding clause >50 users), or AnythingLLM.",
            "**Custom React product integration**: Evaluate Vercel AI SDK UI or CopilotKit.",
            "**Rapid Python demos**: Evaluate Chainlit or Streamlit.",
        ],
        "pitfalls": [
            "**Unsafe rendering of model output**: Sanitize HTML/Markdown and links rendered from untrusted tool outputs to prevent XSS.",
            "**Hiding agent state**: Show tool progress, citations, and explicit approval buttons rather than a silent spinner.",
        ],
        "related": ["01-agent-frameworks", "13-voice-and-multimodal", "14-deployment-and-infrastructure"],
    },
    "13-voice-and-multimodal": {
        "problem": "Building low-latency speech-to-text, text-to-speech, turn-taking, and vision-grounded agent pipelines.",
        "when_needed": "Use voice pipelines for real-time phone/audio assistants and vision models for UI/document understanding. Account for end-to-end audio latency budgets (<800ms turn-around target) and user consent.",
        "mermaid": """```mermaid
flowchart LR
  Mic["Audio Stream"] --> VAD["Voice Activity Detection"]
  VAD --> ASR["Streaming ASR"]
  ASR --> LLM["Low-Latency LLM"]
  LLM --> TTS["Streaming TTS"]
  TTS --> Spk["Audio Out + Barge-In"]
```""",
        "diagram_alt": "Flowchart showing an audio stream moving through VAD, streaming ASR, a low-latency LLM, and streaming TTS with barge-in support.",
        "decision_guide": [
            "**Real-time conversational voice agents**: Evaluate Pipecat or LiveKit Agents with fast VAD and streaming ASR/TTS.",
            "**Offline or batch transcription**: Evaluate `faster-whisper`, `whisper.cpp`, or `WhisperX` (for diarization).",
        ],
        "pitfalls": [
            "**Ignoring barge-in**: Users interrupt voice agents naturally; cancel active TTS playback cleanly on new speech detection.",
            "**Privacy & consent**: Obtain explicit consent before recording, transcribing, or storing user audio.",
        ],
        "related": ["03-inference-and-serving", "12-agent-ui-and-low-code", "14-deployment-and-infrastructure"],
    },
    "14-deployment-and-infrastructure": {
        "problem": "Packaging, scaling, queuing, monitoring, and securing agent services reliably in production.",
        "when_needed": "Start with Docker Compose for local and small-team deployments; adopt Kubernetes, durable execution (Temporal), and distributed queues when concurrency, SLA, or multi-tenant isolation demands it.",
        "mermaid": """```mermaid
flowchart LR
  API["API Gateway (Auth & Rate Limit)"] --> Queue["Job Queue / Durable Engine"]
  Queue --> Workers["Stateless Agent Workers"]
  Workers --> Store["Postgres / Vector Store / Redis"]
  Workers --> Model["Model Gateway / GPU Pool"]
```""",
        "diagram_alt": "Flowchart showing an API gateway feeding a job queue or durable engine, processed by stateless agent workers backed by databases and a separate model gateway or GPU pool.",
        "decision_guide": [
            "**First production deployment**: Containerize with Docker Compose; keep agent workers CPU-only and call models over HTTP.",
            "**Long-running durable tasks**: Add Temporal or a Redis-backed worker queue with idempotency keys.",
            "**Multi-service enterprise scale**: Deploy on Kubernetes with Helm charts and separate GPU node pools for inference.",
        ],
        "pitfalls": [
            "**Putting GPUs on agent web servers**: Most agent services are I/O-bound and need only CPU; isolate GPU inference behind a serving layer.",
            "**Missing idempotency**: Retried agent jobs can duplicate side effects (emails, charges, tickets) unless tool actions are idempotent.",
        ],
        "related": ["03-inference-and-serving", "09-observability-and-evaluation", "10-guardrails-and-security"],
    },
}


def esc(val: str) -> str:
    return val.replace("|", "\\|").replace("\n", " ").strip()


def generate_all() -> None:
    DOCS_CATALOG_DIR.mkdir(parents=True, exist_ok=True)
    index_rows = []
    total_items = 0
    total_verified = 0

    for path in sorted(CATALOG_DIR.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        cat_id = data["category_id"]
        cat_name = data["category_name"]
        cat_desc = data["description"]
        items = sorted(data["items"], key=lambda x: (x["verified_at"] is None, x["name"].lower()))
        verified_items = [i for i in items if i.get("verified_at")]
        total_items += len(items)
        total_verified += len(verified_items)

        index_rows.append((cat_id, cat_name, len(items), len(verified_items), len(items) - len(verified_items), cat_desc))

        guide = CATEGORY_GUIDES[cat_id]
        lines = [
            f"# {cat_id[:2]} — {cat_name}",
            "",
            f"{cat_desc}",
            "",
            f"> **Catalog Status**: {len(items)} unique entries ({len(verified_items)} independently verified, {len(items) - len(verified_items)} pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.",
            "",
            "## What Problem This Layer Solves",
            "",
            guide["problem"],
            "",
            "## When to Use It (and When to Skip It)",
            "",
            guide["when_needed"],
            "",
            "## Architecture Overview",
            "",
            guide["mermaid"],
            "",
            f"*Text alternative:* {guide['diagram_alt']}",
            "",
            "## Catalog Comparison Table",
            "",
            "| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |",
            "|---|---|---|---|---|---|---|",
        ]

        for item in items:
            langs = ", ".join(item["languages"]) if item.get("languages") else "N/A"
            subcat = ", ".join(item["subcategories"])
            openness = item["openness"].replace("_", " ")
            lic = f"{esc(item['license'])} ({openness})"
            ver = f"Verified ({item['verified_at']})" if item.get("verified_at") else "Pending"
            link = f"[Project]({item['project_url']})"
            lines.append(
                f"| **{esc(item['name'])}** (`{item['id']}`) | {esc(subcat)} | {esc(langs)} | {lic} | {item['local_support']} | {ver} | {link} |"
            )

        if verified_items:
            lines.extend(["", "## Verified Entry Notes & Tradeoffs", ""])
            for item in verified_items:
                lines.append(f"### {item['name']} (`{item['id']}`)")
                lines.append("")
                lines.append(f"- **Summary**: {item['summary']}")
                lines.append(f"- **Best for**: {item['best_for']}")
                lines.append(f"- **Tradeoffs**: {item['tradeoffs']}")
                if item.get("license_url"):
                    lines.append(f"- **Verified license**: `{item['license']}` ([license source]({item['license_url']}), checked {item['verified_at']})")
                if item.get("related_ids"):
                    lines.append(f"- **Related IDs**: {', '.join(f'`{r}`' for r in item['related_ids'])}")
                lines.append("")

        lines.extend([
            "## Constraint-Based Decision Guide",
            "",
            *[f"- {b}" for b in guide["decision_guide"]],
            "",
            "## Common Pitfalls and Mitigations",
            "",
            *[f"- {p}" for p in guide["pitfalls"]],
            "",
            "## Related Categories",
            "",
            *[f"- [`{r}`]({r}.md)" for r in guide["related"]],
            "",
            "## Corrections & Verification",
            "",
            "Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.",
            "",
        ])

        (DOCS_CATALOG_DIR / f"{cat_id}.md").write_text("\n".join(lines), encoding="utf-8")

    # Generate docs/catalog/index.md
    idx_lines = [
        "# Open Source AI Agent Catalog",
        "",
        f"This catalog tracks **{total_items} unique tools and model families** across 14 engineering layers (**{total_verified} independently verified**, **{total_items - total_verified} pending upstream verification**). Download machine-readable exports directly: [catalog-index.json](../downloads/catalog-index.json) · [catalog.csv](../downloads/catalog.csv).",
        "",
        "| Category | Unique Entries | Verified | Pending | Focus |",
        "|---|---:|---:|---:|---|",
    ]
    for cid, cname, tot, ver, pend, desc in index_rows:
        idx_lines.append(f"| [{cid[:2]} {cname}]({cid}.md) | {tot} | {ver} | {pend} | {esc(desc)} |")
    idx_lines.extend([
        "",
        "See [Methodology](../methodology/index.md) for license classification rules, difficulty definitions, and how to submit evidence-backed verifications.",
        "",
    ])
    (DOCS_CATALOG_DIR / "index.md").write_text("\n".join(idx_lines), encoding="utf-8")
    print(f"Generated docs/catalog/index.md and 14 category pages ({total_items} items, {total_verified} verified).")


if __name__ == "__main__":
    generate_all()
