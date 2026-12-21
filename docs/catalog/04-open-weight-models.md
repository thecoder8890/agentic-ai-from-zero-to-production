# 04 — Open Weight Models

Downloadable open-weight model families for general reasoning, coding, embeddings, reranking, and regional/multilingual tasks.

> **Catalog Status**: 25 unique entries (11 independently verified, 14 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Selecting downloadable model weights for reasoning, coding, tool calling, embeddings, or regional languages without vendor lock-in.

## When to Use It (and When to Skip It)

Use open-weight models for data residency, predictable unit economics at high volume, offline execution, or fine-tuning. Always inspect the exact release's model card rather than assuming one license covers an entire family.

## Architecture Overview

```mermaid
flowchart LR
  Task["Workload Profile"] --> Size["Parameter & Quantization Tier"]
  Size --> Card["Verify Model Card & License"]
  Card --> Eval["Run Domain Tool-Calling Eval"]
  Eval --> Deploy["Serve via Ollama / vLLM"]
```

*Text alternative:* Flowchart from workload profile to parameter and quantization tier, model card and license verification, domain tool-calling evaluation, and deployment.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **Command** (`command`) | RAG tuned | N/A | CC-BY-NC + Cohere Labs AUP (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/CohereLabs) |
| **DeepSeek** (`deepseek`) | Reasoning | N/A | Varies by release (MIT / DeepSeek Model License) (open weight) | partial | Verified (2026-12-21) | [Project](https://huggingface.co/deepseek-ai) |
| **Gemma** (`gemma`) | Small models | N/A | Gemma Terms of Use (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/google) |
| **gpt-oss** (`gpt-oss`) | General | N/A | Apache-2.0 (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/openai) |
| **Kimi K2** (`kimi-k2`) | Agentic | N/A | Modified MIT License (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/moonshotai) |
| **Krutrim** (`krutrim`) | India | N/A | Krutrim Community License Agreement v1.0 (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/krutrim-ai-labs) |
| **Llama family** (`llama-family`) | General | N/A | Llama Community License Agreement (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/meta-llama) |
| **Mistral and Magistral** (`mistral-and-magistral`) | General | N/A | Apache-2.0 (open weights) + commercial models (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/mistralai) |
| **Nemotron** (`nemotron`) | Enterprise | N/A | NVIDIA Open Model License Agreement (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/nvidia) |
| **Qwen3** (`qwen3`) | General | N/A | Apache-2.0 (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/Qwen) |
| **Sarvam AI** (`sarvam-ai`) | India | N/A | Sarvam AI Research License (sarvam-1) / mixed (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/sarvamai) |
| **AI4Bharat IndicTrans** (`ai4bharat-indictrans`) | India | N/A | MIT (open weight) | unknown | Pending | [Project](https://huggingface.co/ai4bharat) |
| **BGE and BGE-M3** (`bge-and-bge-m3`) | Embeddings | N/A | MIT (open weight) | unknown | Pending | [Project](https://huggingface.co/BAAI) |
| **Devstral** (`devstral`) | Coding | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/mistralai) |
| **Falcon** (`falcon`) | General | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/tiiuae) |
| **GLM** (`glm`) | General | N/A | MIT (open weight) | unknown | Pending | [Project](https://huggingface.co/zai-org) |
| **Granite** (`granite`) | Enterprise | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/ibm-granite) |
| **Jina Embeddings** (`jina-embeddings`) | Embeddings | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/jinaai) |
| **MiniMax** (`minimax`) | Long context | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/MiniMaxAI) |
| **Nomic Embed** (`nomic-embed`) | Embeddings | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/nomic-ai) |
| **OLMo** (`olmo`) | Fully open | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/allenai) |
| **Phi** (`phi`) | Small models | N/A | MIT (open weight) | unknown | Pending | [Project](https://huggingface.co/microsoft) |
| **Qwen3 Embedding and Reranker** (`qwen3-embedding-and-reranker`) | Embeddings | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/Qwen) |
| **Qwen3-Coder** (`qwen3-coder`) | Coding | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/Qwen) |
| **SmolLM** (`smollm`) | Tiny models | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/HuggingFaceTB) |

## Verified Entry Notes & Tradeoffs

### Command (`command`)

- **Summary**: Open-weight model family (rag tuned) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating rag tuned open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `CC-BY-NC + Cohere Labs AUP` ([license source](https://huggingface.co/CohereLabs/c4ai-command-r-v01), checked 2026-12-21)

### DeepSeek (`deepseek`)

- **Summary**: Open-weight reasoning and MoE model family from DeepSeek covering general language and test-time reasoning workloads.
- **Best for**: Cost-efficient reasoning tasks, self-hosted inference, and synthetic data or distillation workflows where model terms permit.
- **Tradeoffs**: Licenses vary by checkpoint (e.g., MIT on some reasoning releases vs. custom DeepSeek Model License with use restrictions on V3-Base/V2.5); verify each model card individually.
- **Verified license**: `Varies by release (MIT / DeepSeek Model License)` ([license source](https://huggingface.co/deepseek-ai/DeepSeek-V3-Base/blob/main/LICENSE-MODEL), checked 2026-12-21)
- **Related IDs**: `vllm`, `ollama`

### Gemma (`gemma`)

- **Summary**: Open-weight model family (small models) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating small models open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Gemma Terms of Use` ([license source](https://gemma.ai/resources/terms/), checked 2026-12-21)

### gpt-oss (`gpt-oss`)

- **Summary**: Open-weight model family (general) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating general open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://huggingface.co/openai/gpt-oss-20b/blob/main/LICENSE), checked 2026-12-21)

### Kimi K2 (`kimi-k2`)

- **Summary**: Open-weight model family (agentic) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating agentic open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Modified MIT License` ([license source](https://github.com/MoonshotAI/Kimi-K2/blob/main/LICENSE), checked 2026-12-21)

### Krutrim (`krutrim`)

- **Summary**: Open-weight model family (india) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating india open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Krutrim Community License Agreement v1.0` ([license source](https://huggingface.co/krutrim-ai-labs/Krutrim-2-instruct/blob/main/LICENSE.md), checked 2026-12-21)

### Llama family (`llama-family`)

- **Summary**: Open-weight model family (general) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating general open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Llama Community License Agreement` ([license source](https://huggingface.co/meta-llama/Llama-4-Scout-17B-16E/blob/main/LICENSE), checked 2026-12-21)

### Mistral and Magistral (`mistral-and-magistral`)

- **Summary**: Open-weight model family (general) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating general open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0 (open weights) + commercial models` ([license source](https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503), checked 2026-12-21)

### Nemotron (`nemotron`)

- **Summary**: Open-weight model family (enterprise) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating enterprise open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `NVIDIA Open Model License Agreement` ([license source](https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/), checked 2026-12-21)

### Qwen3 (`qwen3`)

- **Summary**: Open-weight model family (general) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating general open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/QwenLM/Qwen3), checked 2026-12-21)

### Sarvam AI (`sarvam-ai`)

- **Summary**: Open-weight model family (india) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating india open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Sarvam AI Research License (sarvam-1) / mixed` ([license source](https://huggingface.co/sarvamai/sarvam-1/blob/main/LICENSE.md), checked 2026-12-21)

## Constraint-Based Decision Guide

- **Laptop 8–16 GB RAM**: 3B–14B quantized (Q4_K_M) models for routing, extraction, and local tool loops.
- **Single 24–80 GB GPU**: 14B–32B dense or mid-size MoE models for general agent reasoning and coding.
- **Strict commercial compliance**: Verify exact SPDX/custom terms on the specific checkpoint's model card before deployment.

## Common Pitfalls and Mitigations

- **Assuming family-wide licensing**: Different checkpoints within the same family often carry different licenses.
- **Ignoring tool-calling accuracy**: Benchmark structured JSON and function-calling fidelity on your own schemas.
- **Mixing API availability with local weights**: Hosted API behavior can differ from self-hosted quantized weights.

## Related Categories

- [`03-inference-and-serving`](03-inference-and-serving.md)
- [`11-fine-tuning-and-rl`](11-fine-tuning-and-rl.md)
- [`09-observability-and-evaluation`](09-observability-and-evaluation.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
