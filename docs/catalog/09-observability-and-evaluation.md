# 09 — Observability and Evaluation

LLM tracing platforms, OpenTelemetry instrumentation, automated evaluation harnesses, and public agent benchmarks.

> **Catalog Status**: 20 unique entries (11 independently verified, 9 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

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
| **Arize Phoenix** (`arize-phoenix`) | Tracing | Python | Elastic License 2.0 (ELv2) (source available) | unknown | Verified (2026-12-21) | [Project](https://github.com/Arize-ai/phoenix) |
| **DeepEval** (`deepeval`) | Evaluation | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/confident-ai/deepeval) |
| **Helicone** (`helicone`) | Gateway and logs | TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/Helicone/helicone) |
| **Inspect AI** (`inspect-ai`) | Evaluation | Python | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/UKGovernmentBEIS/inspect_ai) |
| **Langfuse** (`langfuse`) | Tracing | TypeScript, Python | MIT (core) / Langfuse Enterprise License (ee/) (open core) | yes | Verified (2026-12-21) | [Project](https://github.com/langfuse/langfuse) |
| **Langtrace** (`langtrace`) | Tracing | Python, TypeScript | AGPL-3.0 (app) / Apache-2.0 (SDKs) (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/Scale3-Labs/langtrace) |
| **MLflow** (`mlflow`) | Lifecycle | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/mlflow/mlflow) |
| **OpenLLMetry** (`openllmetry`) | Instrumentation | Python, TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/traceloop/openllmetry) |
| **Opik** (`opik`) | Tracing and evals | Python, TypeScript | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/comet-ml/opik) |
| **Promptfoo** (`promptfoo`) | Evaluation | TypeScript | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/promptfoo/promptfoo) |
| **Ragas** (`ragas`) | Evaluation | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/vibrantlabsai/ragas) |
| **AgentBench** (`agentbench`) | Benchmark | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/THUDM/AgentBench) |
| **Evidently** (`evidently`) | Monitoring | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/evidentlyai/evidently) |
| **Giskard** (`giskard`) | Testing | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/Giskard-AI/giskard-oss) |
| **lm-evaluation-harness** (`lm-evaluation-harness`) | Benchmarking | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/EleutherAI/lm-evaluation-harness) |
| **OpenTelemetry GenAI** (`opentelemetry-genai`) | Standard | N/A | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/open-telemetry/semantic-conventions) |
| **SWE-bench** (`swe-bench`) | Benchmark | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/SWE-bench/SWE-bench) |
| **tau-bench** (`tau-bench`) | Benchmark | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/sierra-research/tau-bench) |
| **Terminal-Bench** (`terminal-bench`) | Benchmark | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/harbor-framework/terminal-bench-1) |
| **Weave** (`weave`) | Tracing and evals | Python, TypeScript | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/wandb/weave) |

## Verified Entry Notes & Tradeoffs

### Arize Phoenix (`arize-phoenix`)

- **Summary**: Tracing component in the observability and evaluation layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating tracing capabilities within the observability and evaluation layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Elastic License 2.0 (ELv2)` ([license source](https://github.com/Arize-ai/phoenix/blob/main/LICENSE), checked 2026-12-21)

### DeepEval (`deepeval`)

- **Summary**: Evaluation component in the observability and evaluation layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating evaluation capabilities within the observability and evaluation layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/confident-ai/deepeval/blob/main/LICENSE.md), checked 2026-12-21)

### Helicone (`helicone`)

- **Summary**: Gateway and logs component in the observability and evaluation layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating gateway and logs capabilities within the observability and evaluation layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/Helicone/helicone/blob/main/LICENSE), checked 2026-12-21)

### Inspect AI (`inspect-ai`)

- **Summary**: Evaluation component in the observability and evaluation layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating evaluation capabilities within the observability and evaluation layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/UKGovernmentBEIS/inspect_ai/blob/main/LICENSE), checked 2026-12-21)

### Langfuse (`langfuse`)

- **Summary**: Open-core LLM observability and engineering platform offering trace visualization, prompt management, datasets, and evaluation scoring.
- **Best for**: Self-hosted production tracing, token cost accounting, and regression debugging for multi-step agents.
- **Tradeoffs**: Core is MIT-licensed, while features in ee/ are governed by the commercial Langfuse Enterprise License; self-hosting requires Postgres/ClickHouse infrastructure.
- **Verified license**: `MIT (core) / Langfuse Enterprise License (ee/)` ([license source](https://github.com/langfuse/langfuse/blob/main/ee/LICENSE), checked 2026-12-21)
- **Related IDs**: `langgraph`, `litellm`

### Langtrace (`langtrace`)

- **Summary**: Tracing component in the observability and evaluation layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating tracing capabilities within the observability and evaluation layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `AGPL-3.0 (app) / Apache-2.0 (SDKs)` ([license source](https://github.com/scale3-labs/langtrace), checked 2026-12-21)

### MLflow (`mlflow`)

- **Summary**: Lifecycle component in the observability and evaluation layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating lifecycle capabilities within the observability and evaluation layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/mlflow/mlflow/blob/master/LICENSE.txt), checked 2026-12-21)

### OpenLLMetry (`openllmetry`)

- **Summary**: Instrumentation component in the observability and evaluation layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating instrumentation capabilities within the observability and evaluation layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/traceloop/openllmetry/blob/main/LICENSE), checked 2026-12-21)

### Opik (`opik`)

- **Summary**: Tracing and evals component in the observability and evaluation layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating tracing and evals capabilities within the observability and evaluation layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/comet-ml/opik/blob/main/LICENSE), checked 2026-12-21)

### Promptfoo (`promptfoo`)

- **Summary**: Evaluation component in the observability and evaluation layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating evaluation capabilities within the observability and evaluation layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/promptfoo/promptfoo/blob/main/LICENSE), checked 2026-12-21)

### Ragas (`ragas`)

- **Summary**: Evaluation component in the observability and evaluation layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating evaluation capabilities within the observability and evaluation layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/vibrantlabsai/ragas/blob/main/LICENSE), checked 2026-12-21)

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

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
