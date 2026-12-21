# 07 — Memory and Context

Short-term state checkpointing, long-term semantic memory layers, temporal knowledge graphs, and context compaction patterns.

> **Catalog Status**: 12 unique entries (0 independently verified, 12 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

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
| **Cognee** (`cognee`) | Memory engine | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/topoteretes/cognee) |
| **Context compaction** (`context-compaction`) | Technique | Concept | N/A (unclear) | unknown | Pending | [Project](https://github.com/langchain-ai/langgraph) |
| **File system as memory** (`file-system-as-memory`) | Technique | Concept | N/A (unclear) | unknown | Pending | [Project](https://github.com/openclaw/openclaw) |
| **Graphiti** (`graphiti`) | Temporal graph | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/getzep/graphiti) |
| **LangGraph checkpointers** (`langgraph-checkpointers`) | State persistence | Python, JavaScript | MIT (open source) | unknown | Pending | [Project](https://github.com/langchain-ai/langgraph) |
| **Letta** (`letta`) | Agent memory OS | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/letta-ai/letta) |
| **Mem0** (`mem0`) | Memory layer | Python, TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/mem0ai/mem0) |
| **Memobase** (`memobase`) | User profiles | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/memodb-io/memobase) |
| **Postgres** (`postgres`) | Durable state | C | PostgreSQL (open source) | unknown | Pending | [Project](https://github.com/postgres/postgres) |
| **Prompt caching** (`prompt-caching`) | Technique | Concept | N/A (unclear) | unknown | Pending | [Project](https://docs.claude.com/en/docs/build-with-claude/prompt-caching) |
| **Redis** (`redis`) | Working memory | C | RSAL and AGPL (open source) | unknown | Pending | [Project](https://github.com/redis/redis) |
| **Supermemory** (`supermemory`) | Memory API | TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/supermemoryai/supermemory) |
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

Spot a license change, moved repository, or stale status? Open a [Catalog Correction](../../.github/ISSUE_TEMPLATE/correction.md) with an official upstream link.
