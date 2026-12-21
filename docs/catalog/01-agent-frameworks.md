# 01 — Agent Frameworks

Libraries and runtimes for orchestrating tool-using LLM loops, state graphs, structured outputs, and multi-agent coordination.

> **Catalog Status**: 31 unique entries (2 independently verified, 29 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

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
| **LangGraph** (`langgraph`) | Orchestration | Python, TypeScript | MIT (open source) | yes | Verified (2026-12-21) | [Project](https://github.com/langchain-ai/langgraph) |
| **Microsoft Agent Framework** (`microsoft-agent-framework`) | Multi-agent | Python, C# | MIT (open source) | yes | Verified (2026-12-21) | [Project](https://github.com/microsoft/agent-framework) |
| **AG2** (`ag2`) | Multi-agent | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/ag2ai/ag2) |
| **Agno** (`agno`) | Framework | Python | MPL-2.0 (open source) | unknown | Pending | [Project](https://github.com/agno-agi/agno) |
| **Atomic Agents** (`atomic-agents`) | Framework | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/BrainBlend-AI/atomic-agents) |
| **AutoGen** (`autogen`) | Multi-agent | Python, .NET | MIT (open source) | unknown | Pending | [Project](https://github.com/microsoft/autogen) |
| **BeeAI Framework** (`beeai-framework`) | Framework | Python, TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/i-am-bee/beeai-framework) |
| **CAMEL** (`camel`) | Multi-agent | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/camel-ai/camel) |
| **Claude Agent SDK** (`claude-agent-sdk`) | Framework | Python, TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/anthropics/claude-agent-sdk-python) |
| **CrewAI** (`crewai`) | Multi-agent | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/crewAIInc/crewAI) |
| **Dify** (`dify`) | Low-code | Python, TypeScript | Modified Apache (open source) | unknown | Pending | [Project](https://github.com/langgenius/dify) |
| **DSPy** (`dspy`) | Optimization | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/stanfordnlp/dspy) |
| **ElizaOS** (`elizaos`) | Framework | TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/elizaOS/eliza) |
| **Flowise** (`flowise`) | Low-code | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/FlowiseAI/Flowise) |
| **Google ADK** (`google-adk`) | Framework | Python, Java | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/google/adk-python) |
| **Haystack** (`haystack`) | Framework | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/deepset-ai/haystack) |
| **LangChain** (`langchain`) | Framework | Python, JavaScript | MIT (open source) | unknown | Pending | [Project](https://github.com/langchain-ai/langchain) |
| **Langflow** (`langflow`) | Low-code | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/langflow-ai/langflow) |
| **LlamaIndex Workflows** (`llamaindex-workflows`) | Orchestration | Python, TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/run-llama/llama_index) |
| **Mastra** (`mastra`) | Framework | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/mastra-ai/mastra) |
| **MetaGPT** (`metagpt`) | Multi-agent | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/geekan/MetaGPT) |
| **n8n** (`n8n`) | Automation | TypeScript | Fair-code (unclear) | unknown | Pending | [Project](https://github.com/n8n-io/n8n) |
| **OpenAI Agents SDK** (`openai-agents-sdk`) | Framework | Python, JavaScript | MIT (open source) | unknown | Pending | [Project](https://github.com/openai/openai-agents-python) |
| **OpenClaw** (`openclaw`) | Personal agent | TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/openclaw/openclaw) |
| **Pydantic AI** (`pydantic-ai`) | Framework | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/pydantic/pydantic-ai) |
| **Rig** (`rig`) | Framework | Rust | MIT (open source) | unknown | Pending | [Project](https://github.com/0xPlaygrounds/rig) |
| **Semantic Kernel** (`semantic-kernel`) | Framework | C#, Python, Java | MIT (open source) | unknown | Pending | [Project](https://github.com/microsoft/semantic-kernel) |
| **Smolagents** (`smolagents`) | Framework | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/huggingface/smolagents) |
| **Strands Agents** (`strands-agents`) | Framework | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/strands-agents/sdk-python) |
| **SuperAGI** (`superagi`) | Autonomous | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/TransformerOptimus/SuperAGI) |
| **Vercel AI SDK** (`vercel-ai-sdk`) | Framework | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/vercel/ai) |

## Verified Entry Notes & Tradeoffs

### LangGraph (`langgraph`)

- **Summary**: Low-level graph orchestration runtime for stateful, long-running AI agents with explicit nodes, conditional edges, checkpointing, and human-in-the-loop interrupts.
- **Best for**: Production workflows requiring deterministic control flow, persistent checkpoints, retries, and approval gates.
- **Tradeoffs**: Higher initial boilerplate than single-call wrappers; managed platform features are separate from the MIT open-source library.
- **Verified license**: `MIT` ([license source](https://github.com/langchain-ai/langgraph/blob/main/LICENSE), checked 2026-12-21)
- **Related IDs**: `langfuse`, `qdrant`, `ollama`

### Microsoft Agent Framework (`microsoft-agent-framework`)

- **Summary**: Microsoft's unified agent orchestration framework supporting Python and C#/.NET with graph workflows, sequential/concurrent/handoff patterns, checkpointing, and human-in-the-loop support.
- **Best for**: Enterprise engineering teams standardizing agent orchestration across Python and .NET services.
- **Tradeoffs**: Broad surface area; teams migrating from older AutoGen or Semantic Kernel codebases must follow migration guides.
- **Verified license**: `MIT` ([license source](https://github.com/microsoft/agent-framework), checked 2026-12-21)
- **Related IDs**: `autogen`, `langfuse`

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

Spot a license change, moved repository, or stale status? Open a [Catalog Correction](../../.github/ISSUE_TEMPLATE/correction.md) with an official upstream link.
