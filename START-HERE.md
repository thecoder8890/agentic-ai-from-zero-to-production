# Start Here — Navigating Awesome AI Agent Engineering

This repository is organized as a single source of truth for building reliable AI agents. Choose the track that matches your immediate goal.

## 1. Choose Your Path

| If you are... | Start with | Then explore |
|---|---|---|
| **New to AI agents** | [12-Week Learning Roadmap](docs/learning-roadmap/index.md) | [Example 01: Agent from Scratch](examples/01-agent-from-scratch/README.md) |
| **Backend engineer (Python / Java / TS)** | [Production Architectures](docs/architectures/index.md) | [Example 05: Approval Workflow](examples/05-stateful-approval-workflow/README.md) & [Example 07: Java Spring API](examples/07-java-spring-agent-api/README.md) |
| **Architect comparing stacks** | [7 Stack Recipes](docs/stacks/index.md) | [11 Architectural Comparisons](docs/comparisons/index.md) |
| **Running locally / open-weight** | [Hardware & Cost Guide](docs/hardware-and-cost/index.md) | [03 Inference & Serving](docs/catalog/03-inference-and-serving.md) & [Example 02: Local LLM Agent](examples/02-local-llm-agent/README.md) |
| **Preparing for interviews** | [40-Question Interview Handbook](docs/interviews/index.md) | [14 Portfolio Project Specs](docs/projects/index.md) |

## 2. Five Engineering Principles Used Throughout This Repo

1. **Prefer deterministic workflows over unconstrained autonomy**: Give the model routing or tool freedom only where static code genuinely cannot decide.
2. **Design for compounding error**: A 95% reliable step executed 20 times succeeds end-to-end only $0.95^{20} \approx 35.8\%$ of the time. Keep loops short and bounded.
3. **Engineer context, not just prompts**: Retrieval quality, schema clarity, and context pruning affect reliability more than phrasing tweaks.
4. **Instrument traces before scaling features**: Record spans, tool inputs/outputs, token usage, and latency from the first prototype.
5. **Enforce security in runtime code**: Prompt instructions cannot stop prompt injection; enforce tool allowlists, authorization, and sandboxes deterministically.

## 3. Running Verification Locally

```bash
python3 scripts/validate_catalog.py
python3 scripts/generate_catalog.py
python3 scripts/export_catalog.py
python3 -m unittest discover -s tests -v
```
