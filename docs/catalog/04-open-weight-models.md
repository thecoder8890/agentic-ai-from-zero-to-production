# 04 — Open Weight Models

Downloadable open-weight model families for general reasoning, coding, embeddings, reranking, and regional/multilingual tasks.

> **Catalog Status**: 25 unique entries (1 independently verified, 24 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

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
| **DeepSeek** (`deepseek`) | Reasoning | N/A | Varies by release (MIT / DeepSeek Model License) (open weight) | partial | Verified (2026-12-21) | [Project](https://huggingface.co/deepseek-ai) |
| **AI4Bharat IndicTrans** (`ai4bharat-indictrans`) | India | N/A | MIT (open weight) | unknown | Pending | [Project](https://huggingface.co/ai4bharat) |
| **BGE and BGE-M3** (`bge-and-bge-m3`) | Embeddings | N/A | MIT (open weight) | unknown | Pending | [Project](https://huggingface.co/BAAI) |
| **Command** (`command`) | RAG tuned | N/A | CC-BY-NC for weights (open weight) | unknown | Pending | [Project](https://huggingface.co/CohereLabs) |
| **Devstral** (`devstral`) | Coding | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/mistralai) |
| **Falcon** (`falcon`) | General | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/tiiuae) |
| **Gemma** (`gemma`) | Small models | N/A | Gemma terms (open weight) | unknown | Pending | [Project](https://huggingface.co/google) |
| **GLM** (`glm`) | General | N/A | MIT (open weight) | unknown | Pending | [Project](https://huggingface.co/zai-org) |
| **gpt-oss** (`gpt-oss`) | General | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/openai) |
| **Granite** (`granite`) | Enterprise | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/ibm-granite) |
| **Jina Embeddings** (`jina-embeddings`) | Embeddings | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/jinaai) |
| **Kimi K2** (`kimi-k2`) | Agentic | N/A | Modified MIT (open weight) | unknown | Pending | [Project](https://huggingface.co/moonshotai) |
| **Krutrim** (`krutrim`) | India | N/A | Custom (open weight) | unknown | Pending | [Project](https://huggingface.co/krutrim-ai-labs) |
| **Llama family** (`llama-family`) | General | N/A | Custom Llama license (open weight) | unknown | Pending | [Project](https://huggingface.co/meta-llama) |
| **MiniMax** (`minimax`) | Long context | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/MiniMaxAI) |
| **Mistral and Magistral** (`mistral-and-magistral`) | General | N/A | Apache-2.0 and custom (open weight) | unknown | Pending | [Project](https://huggingface.co/mistralai) |
| **Nemotron** (`nemotron`) | Enterprise | N/A | NVIDIA open license (open weight) | unknown | Pending | [Project](https://huggingface.co/nvidia) |
| **Nomic Embed** (`nomic-embed`) | Embeddings | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/nomic-ai) |
| **OLMo** (`olmo`) | Fully open | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/allenai) |
| **Phi** (`phi`) | Small models | N/A | MIT (open weight) | unknown | Pending | [Project](https://huggingface.co/microsoft) |
| **Qwen3** (`qwen3`) | General | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/Qwen) |
| **Qwen3 Embedding and Reranker** (`qwen3-embedding-and-reranker`) | Embeddings | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/Qwen) |
| **Qwen3-Coder** (`qwen3-coder`) | Coding | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/Qwen) |
| **Sarvam AI** (`sarvam-ai`) | India | N/A | Custom and Apache (open weight) | unknown | Pending | [Project](https://huggingface.co/sarvamai) |
| **SmolLM** (`smollm`) | Tiny models | N/A | Apache-2.0 (open weight) | unknown | Pending | [Project](https://huggingface.co/HuggingFaceTB) |

## Verified Entry Notes & Tradeoffs

### DeepSeek (`deepseek`)

- **Summary**: Open-weight reasoning and MoE model family from DeepSeek covering general language and test-time reasoning workloads.
- **Best for**: Cost-efficient reasoning tasks, self-hosted inference, and synthetic data or distillation workflows where model terms permit.
- **Tradeoffs**: Licenses vary by checkpoint (e.g., MIT on some reasoning releases vs. custom DeepSeek Model License with use restrictions on V3-Base/V2.5); verify each model card individually.
- **Verified license**: `Varies by release (MIT / DeepSeek Model License)` ([license source](https://huggingface.co/deepseek-ai/DeepSeek-V3-Base/blob/main/LICENSE-MODEL), checked 2026-12-21)
- **Related IDs**: `vllm`, `ollama`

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

Spot a license change, moved repository, or stale status? Open a [Catalog Correction](../../.github/ISSUE_TEMPLATE/correction.md) with an official upstream link.
