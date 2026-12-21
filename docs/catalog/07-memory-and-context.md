# 07 — Memory and Context

Short-term state checkpointing, long-term semantic memory layers, temporal knowledge graphs, and context compaction patterns.

> **Catalog Status**: 12 unique entries (12 independently verified, 0 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Managing short-term conversation state, durable cross-session facts, episodic histories, and context window compaction without leaking sensitive data.

## When to Use It (and When to Skip It)

Use checkpointing for multi-turn/long-running tasks and structured memory layers when agents must recall user or entity history across sessions. Skip external memory services when simple relational tables suffice.

## Architecture Overview

```mermaid
flowchart LR
  Turn["Incoming Turn"] --> Short["Short-Term Thread State"]
  Turn --> Long["Long-Term Memory Store"]
  Short --> Prune["Context Compaction & Redaction"]
  Long --> Prune
  Prune --> Prompt["Bounded Model Context"]
```

*Text alternative:* Flowchart showing an incoming turn combining short-term thread state and long-term memory through context compaction and redaction into a bounded model context.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **Cognee** (`cognee`) | Memory engine | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/topoteretes/cognee) |
| **Context compaction** (`context-compaction`) | Technique | Concept | N/A (not applicable) | unknown | Verified (2026-12-22) | [Project](https://github.com/langchain-ai/langgraph) |
| **File system as memory** (`file-system-as-memory`) | Technique | Concept | N/A (not applicable) | unknown | Verified (2026-12-22) | [Project](https://github.com/openclaw/openclaw) |
| **Graphiti** (`graphiti`) | Temporal graph | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/getzep/graphiti) |
| **LangGraph checkpointers** (`langgraph-checkpointers`) | State persistence | Python, JavaScript | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/langchain-ai/langgraph) |
| **Letta** (`letta`) | Agent memory OS | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/letta-ai/letta) |
| **Mem0** (`mem0`) | Memory layer | Python, TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/mem0ai/mem0) |
| **Memobase** (`memobase`) | User profiles | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/memodb-io/memobase) |
| **Postgres** (`postgres`) | Durable state | C | PostgreSQL (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/postgres/postgres) |
| **Prompt caching** (`prompt-caching`) | Technique | Concept | N/A (not applicable) | unknown | Verified (2026-12-22) | [Project](https://docs.claude.com/en/docs/build-with-claude/prompt-caching) |
| **Redis** (`redis`) | Working memory | C | RSALv2 / SSPLv1 / AGPLv3 (Redis 8+) (source available) | unknown | Verified (2026-12-21) | [Project](https://github.com/redis/redis) |
| **Supermemory** (`supermemory`) | Memory API | TypeScript | MIT (repo) / Apache-2.0 (SDKs) / Proprietary (engine) (open core) | unknown | Verified (2026-12-22) | [Project](https://github.com/supermemoryai/supermemory) |

## Verified Entry Notes & Tradeoffs

### Cognee (`cognee`)

- **Summary**: Memory engine component in the memory and context layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating memory engine capabilities within the memory and context layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/topoteretes/cognee/blob/main/LICENSE), checked 2026-12-21)

### Context compaction (`context-compaction`)

- **Summary**: Technique component in the memory and context layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating technique capabilities within the memory and context layer.
- **Tradeoffs**: Architectural pattern (not a licensed package).

### File system as memory (`file-system-as-memory`)

- **Summary**: Technique component in the memory and context layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating technique capabilities within the memory and context layer.
- **Tradeoffs**: Architectural pattern (not a licensed package).

### Graphiti (`graphiti`)

- **Summary**: Temporal graph component in the memory and context layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating temporal graph capabilities within the memory and context layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/getzep/graphiti/blob/main/LICENSE), checked 2026-12-21)

### LangGraph checkpointers (`langgraph-checkpointers`)

- **Summary**: State persistence component in the memory and context layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating state persistence capabilities within the memory and context layer.
- **Tradeoffs**: MIT (part of langchain-ai/langgraph).
- **Verified license**: `MIT` ([license source](https://github.com/langchain-ai/langgraph/blob/main/LICENSE), checked 2026-12-22)

### Letta (`letta`)

- **Summary**: Agent memory OS component in the memory and context layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating agent memory os capabilities within the memory and context layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/letta-ai/letta/blob/main/LICENSE), checked 2026-12-21)

### Mem0 (`mem0`)

- **Summary**: Memory layer component in the memory and context layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating memory layer capabilities within the memory and context layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/mem0ai/mem0/blob/main/LICENSE), checked 2026-12-21)

### Memobase (`memobase`)

- **Summary**: User profiles component in the memory and context layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating user profiles capabilities within the memory and context layer.
- **Tradeoffs**: Apache-2.0 (low commit cadence in 2026).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/memodb-io/memobase), checked 2026-12-22)

### Postgres (`postgres`)

- **Summary**: Durable state component in the memory and context layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating durable state capabilities within the memory and context layer.
- **Tradeoffs**: OSI-approved PostgreSQL License.
- **Verified license**: `PostgreSQL` ([license source](https://www.postgresql.org/about/licence/), checked 2026-12-22)

### Prompt caching (`prompt-caching`)

- **Summary**: Technique component in the memory and context layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating technique capabilities within the memory and context layer.
- **Tradeoffs**: Architectural pattern (not a licensed package).

### Redis (`redis`)

- **Summary**: Working memory component in the memory and context layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating working memory capabilities within the memory and context layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `RSALv2 / SSPLv1 / AGPLv3 (Redis 8+)` ([license source](https://github.com/redis/redis/blob/unstable/LICENSE.txt), checked 2026-12-21)

### Supermemory (`supermemory`)

- **Summary**: Memory API component in the memory and context layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating memory api capabilities within the memory and context layer.
- **Tradeoffs**: Open-core: MIT repo/MCP + proprietary memory engine.
- **Verified license**: `MIT (repo) / Apache-2.0 (SDKs) / Proprietary (engine)` ([license source](https://github.com/supermemoryai/supermemory/blob/main/LICENSE), checked 2026-12-22)

## Constraint-Based Decision Guide

- **Workflow pause/resume**: Use framework checkpointers backed by PostgreSQL or SQLite.
- **Cross-session user facts**: Evaluate structured profile/fact extractors (e.g., Mem0) or relational tables with explicit TTLs.
- **Time-sensitive entity histories**: Evaluate bi-temporal graph memory (e.g., Graphiti) when validity windows matter.

## Common Pitfalls and Mitigations

- **Storing secrets or raw PII**: Never persist API keys, credentials, or unconsented personal records into long-term agent memory.
- **Memory poisoning**: Validate and scope extracted facts per tenant/user with explicit deletion APIs.

## Related Categories

- [`01-agent-frameworks`](01-agent-frameworks.md)
- [`05-vector-and-retrieval`](05-vector-and-retrieval.md)
- [`10-guardrails-and-security`](10-guardrails-and-security.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
