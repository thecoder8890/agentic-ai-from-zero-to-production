# 01 — Agent Frameworks

Libraries and runtimes for orchestrating tool-using LLM loops, state graphs, structured outputs, and multi-agent coordination.

> **Catalog Status**: 31 unique entries (13 independently verified, 18 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Coordinating model calls, typed tool invocations, state transitions, retries, persistence, and human-in-the-loop interrupts without writing ad-hoc orchestration plumbing for every service.

## When to Use It (and When to Skip It)

Use a framework when you need resumable state, cyclic graphs, multi-agent handoffs, or standardized telemetry across teams. Skip a framework when a single bounded Python or Java loop with 2–3 tools solves the problem cleanly.

## Architecture Overview

```mermaid
flowchart LR
  User["User / Event Trigger"] --> State["Typed State & Checkpointer"]
  State --> Node["Model Decision Node"]
  Node -->|Tool Call| Tools["Validated Tool Executor"]
  Tools --> State
  Node -->|Approval Needed| Human["Human-in-the-Loop Gate"]
  Human --> State
  Node -->|Final Answer| Out["Structured Response"]
```

*Text alternative:* Flowchart showing a user or event trigger entering a typed state store with checkpointing, looping between a model decision node, validated tool executor, and optional human approval gate before returning a structured response.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **AG2** (`ag2`) | Multi-agent | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/ag2ai/ag2) |
| **Agno** (`agno`) | Framework | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/agno-agi/agno) |
| **AutoGen** (`autogen`) | Multi-agent | Python, .NET | CC-BY-4.0 (root LICENSE; code historically MIT) (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/microsoft/autogen) |
| **Dify** (`dify`) | Low-code | Python, TypeScript | Dify Open Source License (Modified Apache-2.0) (source available) | unknown | Verified (2026-12-21) | [Project](https://github.com/langgenius/dify) |
| **Flowise** (`flowise`) | Low-code | TypeScript | Apache-2.0 + Commercial License (enterprise) (open core) | unknown | Verified (2026-12-21) | [Project](https://github.com/FlowiseAI/Flowise) |
| **Langflow** (`langflow`) | Low-code | Python | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/langflow-ai/langflow) |
| **LangGraph** (`langgraph`) | Orchestration | Python, TypeScript | MIT (open source) | yes | Verified (2026-12-21) | [Project](https://github.com/langchain-ai/langgraph) |
| **Mastra** (`mastra`) | Framework | TypeScript | Apache-2.0 + Enterprise License (ee/LICENSE) (open core) | unknown | Verified (2026-12-21) | [Project](https://github.com/mastra-ai/mastra) |
| **Microsoft Agent Framework** (`microsoft-agent-framework`) | Multi-agent | Python, C# | MIT (open source) | yes | Verified (2026-12-21) | [Project](https://github.com/microsoft/agent-framework) |
| **n8n** (`n8n`) | Automation | TypeScript | Sustainable Use License + n8n Enterprise License (source available) | unknown | Verified (2026-12-21) | [Project](https://github.com/n8n-io/n8n) |
| **OpenClaw** (`openclaw`) | Personal agent | TypeScript | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/openclaw/openclaw) |
| **Semantic Kernel** (`semantic-kernel`) | Framework | C#, Python, Java | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/microsoft/semantic-kernel) |
| **SuperAGI** (`superagi`) | Autonomous | Python | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/TransformerOptimus/SuperAGI) |
| **Atomic Agents** (`atomic-agents`) | Framework | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/Eigenwise/atomic-agents) |
| **BeeAI Framework** (`beeai-framework`) | Framework | Python, TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/i-am-bee/beeai-framework) |
| **CAMEL** (`camel`) | Multi-agent | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/camel-ai/camel) |
| **Claude Agent SDK** (`claude-agent-sdk`) | Framework | Python, TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/anthropics/claude-agent-sdk-python) |
| **CrewAI** (`crewai`) | Multi-agent | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/crewAIInc/crewAI) |
| **DSPy** (`dspy`) | Optimization | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/stanfordnlp/dspy) |
| **ElizaOS** (`elizaos`) | Framework | TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/elizaOS/eliza) |
| **Google ADK** (`google-adk`) | Framework | Python, Java | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/google/adk-python) |
| **Haystack** (`haystack`) | Framework | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/deepset-ai/haystack) |
| **LangChain** (`langchain`) | Framework | Python, JavaScript | MIT (open source) | unknown | Pending | [Project](https://github.com/langchain-ai/langchain) |
| **LlamaIndex Workflows** (`llamaindex-workflows`) | Orchestration | Python, TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/run-llama/llama_index) |
| **MetaGPT** (`metagpt`) | Multi-agent | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/FoundationAgents/MetaGPT) |
| **OpenAI Agents SDK** (`openai-agents-sdk`) | Framework | Python, JavaScript | MIT (open source) | unknown | Pending | [Project](https://github.com/openai/openai-agents-python) |
| **Pydantic AI** (`pydantic-ai`) | Framework | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/pydantic/pydantic-ai) |
| **Rig** (`rig`) | Framework | Rust | MIT (open source) | unknown | Pending | [Project](https://github.com/0xPlaygrounds/rig) |
| **Smolagents** (`smolagents`) | Framework | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/huggingface/smolagents) |
| **Strands Agents** (`strands-agents`) | Framework | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/strands-agents/harness-sdk) |
| **Vercel AI SDK** (`vercel-ai-sdk`) | Framework | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/vercel/ai) |

## Verified Entry Notes & Tradeoffs

### AG2 (`ag2`)

- **Summary**: Multi-agent component in the agent frameworks layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating multi-agent capabilities within the agent frameworks layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/ag2ai/ag2/blob/main/LICENSE), checked 2026-12-21)

### Agno (`agno`)

- **Summary**: Framework component in the agent frameworks layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating framework capabilities within the agent frameworks layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/agno-agi/agno/blob/main/LICENSE), checked 2026-12-21)

### AutoGen (`autogen`)

- **Summary**: Multi-agent component in the agent frameworks layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating multi-agent capabilities within the agent frameworks layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `CC-BY-4.0 (root LICENSE; code historically MIT)` ([license source](https://github.com/microsoft/autogen/blob/main/LICENSE), checked 2026-12-21)

### Dify (`dify`)

- **Summary**: Low-code component in the agent frameworks layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating low-code capabilities within the agent frameworks layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Dify Open Source License (Modified Apache-2.0)` ([license source](https://github.com/langgenius/dify/blob/main/LICENSE), checked 2026-12-21)

### Flowise (`flowise`)

- **Summary**: Low-code component in the agent frameworks layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating low-code capabilities within the agent frameworks layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0 + Commercial License (enterprise)` ([license source](https://github.com/FlowiseAI/Flowise/blob/main/LICENSE.md), checked 2026-12-21)

### Langflow (`langflow`)

- **Summary**: Low-code component in the agent frameworks layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating low-code capabilities within the agent frameworks layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/langflow-ai/langflow/blob/main/LICENSE), checked 2026-12-21)

### LangGraph (`langgraph`)

- **Summary**: Low-level graph orchestration runtime for stateful, long-running AI agents with explicit nodes, conditional edges, checkpointing, and human-in-the-loop interrupts.
- **Best for**: Production workflows requiring deterministic control flow, persistent checkpoints, retries, and approval gates.
- **Tradeoffs**: Higher initial boilerplate than single-call wrappers; managed platform features are separate from the MIT open-source library.
- **Verified license**: `MIT` ([license source](https://github.com/langchain-ai/langgraph/blob/main/LICENSE), checked 2026-12-21)
- **Related IDs**: `langfuse`, `qdrant`, `ollama`

### Mastra (`mastra`)

- **Summary**: Framework component in the agent frameworks layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating framework capabilities within the agent frameworks layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0 + Enterprise License (ee/LICENSE)` ([license source](https://github.com/mastra-ai/mastra/blob/main/LICENSE.md), checked 2026-12-21)

### Microsoft Agent Framework (`microsoft-agent-framework`)

- **Summary**: Microsoft's unified agent orchestration framework supporting Python and C#/.NET with graph workflows, sequential/concurrent/handoff patterns, checkpointing, and human-in-the-loop support.
- **Best for**: Enterprise engineering teams standardizing agent orchestration across Python and .NET services.
- **Tradeoffs**: Broad surface area; teams migrating from older AutoGen or Semantic Kernel codebases must follow migration guides.
- **Verified license**: `MIT` ([license source](https://github.com/microsoft/agent-framework), checked 2026-12-21)
- **Related IDs**: `autogen`, `langfuse`

### n8n (`n8n`)

- **Summary**: Automation component in the agent frameworks layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating automation capabilities within the agent frameworks layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Sustainable Use License + n8n Enterprise License` ([license source](https://github.com/n8n-io/n8n/blob/master/LICENSE.md), checked 2026-12-21)

### OpenClaw (`openclaw`)

- **Summary**: Personal agent component in the agent frameworks layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating personal agent capabilities within the agent frameworks layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/openclaw/openclaw/blob/main/LICENSE), checked 2026-12-21)

### Semantic Kernel (`semantic-kernel`)

- **Summary**: Framework component in the agent frameworks layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating framework capabilities within the agent frameworks layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/microsoft/semantic-kernel/blob/main/LICENSE), checked 2026-12-21)

### SuperAGI (`superagi`)

- **Summary**: Autonomous component in the agent frameworks layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating autonomous capabilities within the agent frameworks layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/TransformerOptimus/SuperAGI/blob/main/LICENSE), checked 2026-12-21)

## Constraint-Based Decision Guide

- **Stateful production workflows with retries & approvals**: Evaluate graph runtimes (e.g., LangGraph, Microsoft Agent Framework).
- **Typed extraction and lightweight single-agent services**: Evaluate schema-first Python/TypeScript SDKs (e.g., Pydantic AI, Vercel AI SDK).
- **Rapid multi-role prototyping**: Evaluate role-based orchestrators (e.g., CrewAI, AutoGen) while setting strict step caps.
- **Minimal dependencies or strict latency budgets**: Write a bounded plain-code loop first (see `examples/01-agent-from-scratch/`).

## Common Pitfalls and Mitigations

- **Unbounded loops**: Always enforce `max_steps`, wall-clock timeouts, and token budgets.
- **Over-abstracting too early**: Framework indirection hides raw prompts and tool payloads; inspect wire-level traces from day one.
- **Skipping deterministic control flow**: Put fixed business rules in normal code rather than asking an LLM to rediscover them on every call.

## Related Categories

- [`03-inference-and-serving`](03-inference-and-serving.md)
- [`07-memory-and-context`](07-memory-and-context.md)
- [`08-tools-mcp-and-sandboxes`](08-tools-mcp-and-sandboxes.md)
- [`09-observability-and-evaluation`](09-observability-and-evaluation.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
