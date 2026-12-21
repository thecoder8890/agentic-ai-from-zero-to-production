# 09 — Observability and Evaluation

LLM tracing platforms, OpenTelemetry instrumentation, automated evaluation harnesses, and public agent benchmarks.

> **Catalog Status**: 20 unique entries (1 independently verified, 19 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Tracing multi-step agent executions, accounting for latency and token costs, and running automated regression evaluations before shipping prompt or model changes.

## When to Use It (and When to Skip It)

Wire up tracing before adding complex features. Add deterministic regression tests on every PR before relying on LLM-as-a-judge scoring.

## Architecture Overview

```mermaid
flowchart LR
  Run["Agent Execution"] --> Trace["OpenTelemetry Spans & Token Logs"]
  Trace --> Dash["Trace UI (Langfuse / Phoenix)"]
  Fixtures["Golden Labeled Fixtures"] --> Eval["Deterministic + Rubric Evaluator"]
  Eval --> CI["CI Regression Gate"]
```

*Text alternative:* Flowchart showing agent executions emitting OpenTelemetry spans to a trace UI alongside golden fixtures evaluated in CI for regressions.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **Langfuse** (`langfuse`) | Tracing | TypeScript, Python | MIT (core) / Langfuse Enterprise License (ee/) (open core) | yes | Verified (2026-12-21) | [Project](https://github.com/langfuse/langfuse) |
| **AgentBench** (`agentbench`) | Benchmark | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/THUDM/AgentBench) |
| **Arize Phoenix** (`arize-phoenix`) | Tracing | Python | Elastic v2 (source available) | unknown | Pending | [Project](https://github.com/Arize-ai/phoenix) |
| **DeepEval** (`deepeval`) | Evaluation | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/confident-ai/deepeval) |
| **Evidently** (`evidently`) | Monitoring | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/evidentlyai/evidently) |
| **Giskard** (`giskard`) | Testing | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/Giskard-AI/giskard) |
| **Helicone** (`helicone`) | Gateway and logs | TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/Helicone/helicone) |
| **Inspect AI** (`inspect-ai`) | Evaluation | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/UKGovernmentBEIS/inspect_ai) |
| **Langtrace** (`langtrace`) | Tracing | Python, TypeScript | AGPL-3.0 (open source) | unknown | Pending | [Project](https://github.com/Scale3-Labs/langtrace) |
| **lm-evaluation-harness** (`lm-evaluation-harness`) | Benchmarking | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/EleutherAI/lm-evaluation-harness) |
| **MLflow** (`mlflow`) | Lifecycle | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/mlflow/mlflow) |
| **OpenLLMetry** (`openllmetry`) | Instrumentation | Python, TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/traceloop/openllmetry) |
| **OpenTelemetry GenAI** (`opentelemetry-genai`) | Standard | N/A | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/open-telemetry/semantic-conventions) |
| **Opik** (`opik`) | Tracing and evals | Python, TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/comet-ml/opik) |
| **Promptfoo** (`promptfoo`) | Evaluation | TypeScript | MIT (open source) | unknown | Pending | [Project](https://github.com/promptfoo/promptfoo) |
| **Ragas** (`ragas`) | Evaluation | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/explodinggradients/ragas) |
| **SWE-bench** (`swe-bench`) | Benchmark | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/SWE-bench/SWE-bench) |
| **tau-bench** (`tau-bench`) | Benchmark | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/sierra-research/tau-bench) |
| **Terminal-Bench** (`terminal-bench`) | Benchmark | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/laude-institute/terminal-bench) |
| **Weave** (`weave`) | Tracing and evals | Python, TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/wandb/weave) |

## Verified Entry Notes & Tradeoffs

### Langfuse (`langfuse`)

- **Summary**: Open-core LLM observability and engineering platform offering trace visualization, prompt management, datasets, and evaluation scoring.
- **Best for**: Self-hosted production tracing, token cost accounting, and regression debugging for multi-step agents.
- **Tradeoffs**: Core is MIT-licensed, while features in ee/ are governed by the commercial Langfuse Enterprise License; self-hosting requires Postgres/ClickHouse infrastructure.
- **Verified license**: `MIT (core) / Langfuse Enterprise License (ee/)` ([license source](https://github.com/langfuse/langfuse/blob/main/ee/LICENSE), checked 2026-12-21)
- **Related IDs**: `langgraph`, `litellm`

## Constraint-Based Decision Guide

- **Self-hosted tracing & prompt management**: Evaluate Langfuse or Arize Phoenix.
- **Existing APM stack (Datadog/Grafana)**: Emit OpenTelemetry spans via OpenLLMetry.
- **CI regression suites**: Combine deterministic assertions (schema, citations, tool calls) with task-level eval harnesses.

## Common Pitfalls and Mitigations

- **Only checking final text**: Log every intermediate tool call, latency, and error so you can isolate which step degraded.
- **Unverified judge drift**: Calibrate LLM-as-a-judge rubrics against human-labeled golden fixtures.

## Related Categories

- [`01-agent-frameworks`](01-agent-frameworks.md)
- [`06-rag-and-data-pipelines`](06-rag-and-data-pipelines.md)
- [`14-deployment-and-infrastructure`](14-deployment-and-infrastructure.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Open a [Catalog Correction](../../.github/ISSUE_TEMPLATE/correction.md) with an official upstream link.
