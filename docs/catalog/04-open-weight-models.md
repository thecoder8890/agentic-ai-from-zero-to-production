# 04 — Open Weight Models

Downloadable open-weight model families for general reasoning, coding, embeddings, reranking, and regional/multilingual tasks.

> **Catalog Status**: 25 unique entries (25 independently verified, 0 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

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
| **AI4Bharat IndicTrans** (`ai4bharat-indictrans`) | India | N/A | MIT (open weight) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/ai4bharat) |
| **BGE and BGE-M3** (`bge-and-bge-m3`) | Embeddings | N/A | MIT (open weight) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/BAAI) |
| **Command** (`command`) | RAG tuned | N/A | CC-BY-NC + Cohere Labs AUP (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/CohereLabs) |
| **DeepSeek** (`deepseek`) | Reasoning | N/A | Varies by release (MIT / DeepSeek Model License) (open weight) | partial | Verified (2026-12-21) | [Project](https://huggingface.co/deepseek-ai) |
| **Devstral** (`devstral`) | Coding | N/A | Apache-2.0 (Small) / Modified MIT (Devstral 2 123B) (open weight) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/mistralai) |
| **Falcon** (`falcon`) | General | N/A | TII Falcon-LLM 2.0 / Apache-2.0 (40B, H1) (open weight) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/tiiuae) |
| **Gemma** (`gemma`) | Small models | N/A | Gemma Terms of Use (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/google) |
| **GLM** (`glm`) | General | N/A | MIT (open weight) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/zai-org) |
| **gpt-oss** (`gpt-oss`) | General | N/A | Apache-2.0 (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/openai) |
| **Granite** (`granite`) | Enterprise | N/A | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/ibm-granite) |
| **Jina Embeddings** (`jina-embeddings`) | Embeddings | N/A | Qwen Research License (v4) / CC-BY-NC-4.0 (v3, clip-v2) (open weight) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/jinaai) |
| **Kimi K2** (`kimi-k2`) | Agentic | N/A | Modified MIT License (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/moonshotai) |
| **Krutrim** (`krutrim`) | India | N/A | Krutrim Community License Agreement v1.0 (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/krutrim-ai-labs) |
| **Llama family** (`llama-family`) | General | N/A | Llama Community License Agreement (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/meta-llama) |
| **MiniMax** (`minimax`) | Long context | N/A | Apache-2.0 (M1) / Modified MIT LICENSE-MODEL (M2+) (open weight) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/MiniMaxAI) |
| **Mistral and Magistral** (`mistral-and-magistral`) | General | N/A | Apache-2.0 (open weights) + commercial models (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/mistralai) |
| **Nemotron** (`nemotron`) | Enterprise | N/A | NVIDIA Open Model License Agreement (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/nvidia) |
| **Nomic Embed** (`nomic-embed`) | Embeddings | N/A | Apache-2.0 (open weight) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/nomic-ai) |
| **OLMo** (`olmo`) | Fully open | N/A | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/allenai) |
| **Phi** (`phi`) | Small models | N/A | MIT (open weight) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/microsoft) |
| **Qwen3** (`qwen3`) | General | N/A | Apache-2.0 (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/Qwen) |
| **Qwen3 Embedding and Reranker** (`qwen3-embedding-and-reranker`) | Embeddings | N/A | Apache-2.0 (open weight) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/Qwen) |
| **Qwen3-Coder** (`qwen3-coder`) | Coding | N/A | Apache-2.0 (open weight) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/Qwen) |
| **Sarvam AI** (`sarvam-ai`) | India | N/A | Sarvam AI Research License (sarvam-1) / mixed (open weight) | unknown | Verified (2026-12-21) | [Project](https://huggingface.co/sarvamai) |
| **SmolLM** (`smollm`) | Tiny models | N/A | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://huggingface.co/HuggingFaceTB) |

## Verified Entry Notes & Tradeoffs

### AI4Bharat IndicTrans (`ai4bharat-indictrans`)

- **Summary**: Open-weight model family (india) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating india open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: MIT code and weights.
- **Verified license**: `MIT` ([license source](https://huggingface.co/ai4bharat/indictrans2-indic-en-dist-200M/blob/main/LICENSE), checked 2026-12-22)

### BGE and BGE-M3 (`bge-and-bge-m3`)

- **Summary**: Open-weight model family (embeddings) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating embeddings open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: MIT open weights (BAAI/bge-m3).
- **Verified license**: `MIT` ([license source](https://github.com/FlagOpen/FlagEmbedding/blob/master/LICENSE), checked 2026-12-22)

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

### Devstral (`devstral`)

- **Summary**: Open-weight model family (coding) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating coding open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Small-2505 is Apache-2.0; Devstral-2-123B uses Mistral Modified MIT.
- **Verified license**: `Apache-2.0 (Small) / Modified MIT (Devstral 2 123B)` ([license source](https://huggingface.co/mistralai/Devstral-Small-2505), checked 2026-12-22)

### Falcon (`falcon`)

- **Summary**: Open-weight model family (general) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating general open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Mixed family: 40B/H1 permissive Apache-2.0; 180B/Falcon3 custom TII terms.
- **Verified license**: `TII Falcon-LLM 2.0 / Apache-2.0 (40B, H1)` ([license source](https://huggingface.co/tiiuae/falcon-180B/blob/main/LICENSE.txt), checked 2026-12-22)

### Gemma (`gemma`)

- **Summary**: Open-weight model family (small models) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating small models open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Gemma Terms of Use` ([license source](https://gemma.ai/resources/terms/), checked 2026-12-21)

### GLM (`glm`)

- **Summary**: Open-weight model family (general) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating general open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: MIT (org migrated to zai-org).
- **Verified license**: `MIT` ([license source](https://github.com/zai-org/GLM-4.5/blob/main/LICENSE), checked 2026-12-22)

### gpt-oss (`gpt-oss`)

- **Summary**: Open-weight model family (general) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating general open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://huggingface.co/openai/gpt-oss-20b/blob/main/LICENSE), checked 2026-12-21)

### Granite (`granite`)

- **Summary**: Open-weight model family (enterprise) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating enterprise open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Apache-2.0 (Granite 4.0 active; 3.3 repo archived).
- **Verified license**: `Apache-2.0` ([license source](https://huggingface.co/ibm-granite/granite-4.0-micro), checked 2026-12-22)

### Jina Embeddings (`jina-embeddings`)

- **Summary**: Open-weight model family (embeddings) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating embeddings open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Non-commercial/research weights (commercial use requires Jina license/API).
- **Verified license**: `Qwen Research License (v4) / CC-BY-NC-4.0 (v3, clip-v2)` ([license source](https://huggingface.co/jinaai/jina-embeddings-v4), checked 2026-12-22)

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

### MiniMax (`minimax`)

- **Summary**: Open-weight model family (long context) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating long context open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: M1 is Apache-2.0; M2/M2.1/M2.5 use custom modified-mit LICENSE-MODEL.
- **Verified license**: `Apache-2.0 (M1) / Modified MIT LICENSE-MODEL (M2+)` ([license source](https://huggingface.co/MiniMaxAI/MiniMax-M2.5/blob/main/LICENSE-MODEL), checked 2026-12-22)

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

### Nomic Embed (`nomic-embed`)

- **Summary**: Open-weight model family (embeddings) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating embeddings open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Apache-2.0 open weights.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/nomic-ai/contrastors/blob/main/LICENSE), checked 2026-12-22)

### OLMo (`olmo`)

- **Summary**: Open-weight model family (fully open) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating fully open open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Fully open source (code, weights, training data) under Apache-2.0.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/allenai/OLMo/blob/main/LICENSE), checked 2026-12-22)

### Phi (`phi`)

- **Summary**: Open-weight model family (small models) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating small models open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: MIT open weights (Microsoft Phi-4).
- **Verified license**: `MIT` ([license source](https://huggingface.co/microsoft/phi-4/blob/main/LICENSE), checked 2026-12-22)

### Qwen3 (`qwen3`)

- **Summary**: Open-weight model family (general) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating general open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/QwenLM/Qwen3), checked 2026-12-21)

### Qwen3 Embedding and Reranker (`qwen3-embedding-and-reranker`)

- **Summary**: Open-weight model family (embeddings) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating embeddings open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Apache-2.0 open weights (0.6B/4B/8B + Reranker).
- **Verified license**: `Apache-2.0` ([license source](https://huggingface.co/Qwen/Qwen3-Embedding-8B/blob/main/LICENSE), checked 2026-12-22)

### Qwen3-Coder (`qwen3-coder`)

- **Summary**: Open-weight model family (coding) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating coding open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Apache-2.0 open weights.
- **Verified license**: `Apache-2.0` ([license source](https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct/blob/main/LICENSE), checked 2026-12-22)

### Sarvam AI (`sarvam-ai`)

- **Summary**: Open-weight model family (india) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating india open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Sarvam AI Research License (sarvam-1) / mixed` ([license source](https://huggingface.co/sarvamai/sarvam-1/blob/main/LICENSE.md), checked 2026-12-21)

### SmolLM (`smollm`)

- **Summary**: Open-weight model family (tiny models) cataloged for agentic, reasoning, or domain workloads; inspect the official model card for release-specific terms and parameter sizes.
- **Best for**: Teams evaluating tiny models open-weight models for self-hosted or hybrid agent deployments.
- **Tradeoffs**: Apache-2.0 (weights + public data mixture + configs).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/huggingface/smollm), checked 2026-12-22)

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
