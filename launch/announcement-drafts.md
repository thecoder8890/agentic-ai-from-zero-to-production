# Launch Announcement Drafts (Do Not Publish Without Authorization)

Replace `<REPO_URL>` with the actual verified GitHub repository URL before posting. Every figure below reflects verified repository counts as of `v0.1.0-rc.1`.

## 1. LinkedIn Launch Post

Most AI agent lists are just walls of links. When you actually ship an agent into production, you need answers to harder questions: *When is a plain Python loop better than a framework? How do you prevent infinite loops, prompt injection, or broken citations? Which tools actually have permissive licenses vs. open-core enterprise clauses?*

I've been building **Awesome AI Agent Engineering (2026 Edition)** — an open-source, machine-readable engineering guide and runnable example suite:
- **285 normalized tools & open-weight model families** across 14 engineering layers (with transparent verified vs. pending license audits)
- **7 practical stack recipes** (from ₹0 laptop learning to air-gapped private GPU and enterprise stacks)
- **7 runnable examples** (including an offline agent loop from scratch, local Ollama adapter, read-only MCP server/client, citation-grounded RAG with refusal path, SQLite human-approval workflow, eval/tracing harness, and a Java/Spring Boot agent API)
- **12-week roadmap, 14 portfolio specs, and 40 interview engineering topics**

Everything runs offline with deterministic tests — no paid API keys required to try it out: `<REPO_URL>`

If you maintain an open-source agent tool or spot a license nuance we should verify next, PRs and evidence-backed corrections are very welcome.

## 2. X / Twitter Post

Built **Awesome AI Agent Engineering** — not just a link dump, but a machine-readable catalog (285 tools across 14 layers), 7 stack recipes, 8 production architectures, and 7 offline-testable examples (Python + Java/Spring Boot, MCP, citation RAG, evals, approval checkpoints).

Clone and run the test suite offline with zero API keys: `<REPO_URL>`

## 3. Show HN Draft

**Title**: Show HN: Awesome AI Agent Engineering – Machine-readable catalog, architectures, and offline-testable examples

**Text**:
Hi HN, I put together an open-source repository focused on the engineering side of building AI agents rather than prompt tricks: `<REPO_URL>`.

What makes it different from a typical awesome-list:
- Normalized JSON/CSV catalog across 14 layers (`data/catalog/*.json`) that separates verified upstream licenses (catching open-core/source-available nuances like LiteLLM `enterprise/`, Langfuse `ee/`, and Open WebUI's >50-user branding clause) from entries still pending verification.
- 7 small, self-contained examples (`examples/01-*` to `07-*`) that run deterministically offline with mock adapters (plain loop, Ollama adapter, read-only JSON-RPC MCP server/client, hybrid citation-grounded RAG with explicit refusal, SQLite human-approval checkpointing, JSONL tracing + fixture evals, and a Java/Spring Boot resilient API client).
- Constraint-driven architecture comparisons, a 12-week roadmap, and 40 interview engineering breakdowns.

Would love feedback on the schema design, missing failure modes, or license corrections.

## 4. Developer Community Post (Reddit / Discord / Forums)

Sharing an open-source engineering handbook I built for developers moving into AI agents (`<REPO_URL>`). It includes a structured 14-layer catalog (JSON/CSV + Markdown), 7 stack recipes from laptop-only to private GPU deployments, and 7 offline-tested examples (no API keys needed for tests). Looking for honest feedback on what production patterns or examples would be most useful to add next.

## 5. Technical Blog Post Draft Outline

**Title**: *How to Design a Production AI Agent Stack Without Over-Engineering It*
1. Why 80% of "agents" should be deterministic workflows with one bounded LLM node.
2. Compounding step error math ($0.95^{20} \approx 35.8\%$) and why `max_steps` + idempotency keys matter.
3. Auditing open-source vs. open-core vs. open-weight licenses before committing a stack.
4. Wiring offline evals and JSONL/OpenTelemetry traces before scaling features.
5. Walkthrough of the 7 runnable patterns in `<REPO_URL>`.

## 6. Maintainer Correction / Collaboration Outreach Template

> Hi [Maintainer Name],
> We cataloged [Project Name] in Awesome AI Agent Engineering (`<REPO_URL>`) and want to make sure our license classification and primary use-case notes accurately reflect your latest release. Currently we list `[license]` referencing `[license_url]`. If anything has changed or there's an official docs link you'd prefer us to cite, feel free to reply or open a quick correction issue. Thanks for maintaining the project!

## 7. Short 60-Second Terminal Demo Script

```bash
git clone <REPO_URL>
cd awesome-ai-agent-engineering
python3 scripts/validate_catalog.py
python3 -m unittest discover -s tests -v
python3 examples/01-agent-from-scratch/agent.py "Compute (18 * 4) + 7 and look up return policy"
python3 examples/04-citation-grounded-rag/rag.py "What is the refund window?"
```
