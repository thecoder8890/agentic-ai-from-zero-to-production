# 03 — Inference and Serving

Local model runtimes, high-throughput GPU serving engines, quantization runtimes, and multi-provider API gateways.

> **Catalog Status**: 19 unique entries (9 independently verified, 10 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Running open-weight models reliably across laptops, single GPUs, and multi-GPU clusters while abstracting provider APIs and controlling latency/cost.

## When to Use It (and When to Skip It)

Use local runtimes for private development, GPU serving engines when self-hosting at scale, and gateways when routing across multiple providers. Skip self-hosting GPUs until volume, privacy, or latency justifies dedicated ops.

## Architecture Overview

```mermaid
flowchart LR
  Agent["Agent Service"] --> GW["Model Gateway (Routing & Budgets)"]
  GW -->|Dev / Local| Local["Local Runtime (Ollama / llama.cpp)"]
  GW -->|Self-Hosted GPU| GPU["Serving Engine (vLLM / SGLang)"]
  GW -->|Fallback| API["Hosted Model API"]
```

*Text alternative:* Flowchart showing an agent service calling a model gateway that routes requests across a local runtime, a self-hosted GPU serving engine, or a hosted model API.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **BentoML** (`bentoml`) | Serving platform | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/bentoml/BentoML) |
| **LiteLLM** (`litellm`) | Gateway | Python | MIT (core) / Commercial (enterprise/) (open core) | yes | Verified (2026-12-21) | [Project](https://github.com/BerriAI/litellm) |
| **llama.cpp** (`llama-cpp`) | Local runtime | C, C++ | MIT (open source) | yes | Verified (2026-12-21) | [Project](https://github.com/ggml-org/llama.cpp) |
| **LocalAI** (`localai`) | Local runtime | Go | MIT (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/mudler/LocalAI) |
| **Ollama** (`ollama`) | Local runtime | Go | MIT (CLI/server repo; check desktop app terms separately) (open source) | yes | Verified (2026-12-21) | [Project](https://github.com/ollama/ollama) |
| **SGLang** (`sglang`) | Serving engine | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/sgl-project/sglang) |
| **TensorRT-LLM** (`tensorrt-llm`) | Serving engine | C++, Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/NVIDIA/TensorRT-LLM) |
| **Text Generation Inference** (`text-generation-inference`) | Serving engine | Rust, Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/huggingface/text-generation-inference) |
| **vLLM** (`vllm`) | Serving engine | Python, C++, CUDA | Apache-2.0 (open source) | yes | Verified (2026-12-21) | [Project](https://github.com/vllm-project/vllm) |
| **ExLlamaV2** (`exllamav2`) | Local runtime | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/turboderp-org/exllamav2) |
| **KServe** (`kserve`) | Serving platform | Go, Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/kserve/kserve) |
| **KTransformers** (`ktransformers`) | Local runtime | Python, C++ | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/kvcache-ai/ktransformers) |
| **llamafile** (`llamafile`) | Local runtime | C++ | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/mozilla-ai/llamafile) |
| **LMDeploy** (`lmdeploy`) | Serving engine | Python, C++ | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/InternLM/lmdeploy) |
| **MLC LLM** (`mlc-llm`) | Edge runtime | Python, C++ | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/mlc-ai/mlc-llm) |
| **OpenLLM** (`openllm`) | Serving platform | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/bentoml/OpenLLM) |
| **Ray Serve** (`ray-serve`) | Serving platform | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/ray-project/ray) |
| **Triton Inference Server** (`triton-inference-server`) | Serving platform | C++ | BSD-3 (open source) | unknown | Pending | [Project](https://github.com/triton-inference-server/server) |
| **Xinference** (`xinference`) | Serving platform | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/xorbitsai/inference) |

## Verified Entry Notes & Tradeoffs

### BentoML (`bentoml`)

- **Summary**: Serving platform component in the inference and serving layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating serving platform capabilities within the inference and serving layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/bentoml/BentoML/blob/main/LICENSE), checked 2026-12-21)

### LiteLLM (`litellm`)

- **Summary**: Unified model gateway and Python SDK exposing an OpenAI-compatible interface across 100+ hosted and self-hosted LLM providers with budget and key controls.
- **Best for**: Abstracting provider APIs, enforcing per-team budgets, and implementing fallback routing.
- **Tradeoffs**: Open-core model: code outside litellm/enterprise/ is MIT, while enterprise directory features require a commercial license.
- **Verified license**: `MIT (core) / Commercial (enterprise/)` ([license source](https://github.com/BerriAI/litellm/blob/main/LICENSE), checked 2026-12-21)
- **Related IDs**: `vllm`, `ollama`, `langfuse`

### llama.cpp (`llama-cpp`)

- **Summary**: Portable C/C++ LLM inference engine supporting GGUF quantized models across CPUs, Apple Silicon Metal, and discrete GPUs.
- **Best for**: Running quantized 3B–32B open-weight models on consumer hardware, edge devices, or CPU-only servers.
- **Tradeoffs**: Lower multi-user batching throughput than GPU-native serving engines like vLLM or SGLang.
- **Verified license**: `MIT` ([license source](https://github.com/ggml-org/llama.cpp/blob/master/LICENSE), checked 2026-12-21)
- **Related IDs**: `ollama`, `qwen3`

### LocalAI (`localai`)

- **Summary**: Local runtime component in the inference and serving layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating local runtime capabilities within the inference and serving layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `MIT` ([license source](https://github.com/mudler/LocalAI/blob/master/LICENSE), checked 2026-12-21)

### Ollama (`ollama`)

- **Summary**: Developer-friendly local model runner providing a CLI and local OpenAI-compatible API over quantized open-weight models.
- **Best for**: Local laptop prototyping, offline development, and single-user agent demos.
- **Tradeoffs**: Not designed for high-concurrency multi-tenant GPU serving; verify desktop installer terms separately from the MIT CLI/server repo.
- **Verified license**: `MIT (CLI/server repo; check desktop app terms separately)` ([license source](https://github.com/ollama/ollama/blob/main/LICENSE), checked 2026-12-21)
- **Related IDs**: `llama-cpp`, `qwen3`, `langgraph`

### SGLang (`sglang`)

- **Summary**: Serving engine component in the inference and serving layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating serving engine capabilities within the inference and serving layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/sgl-project/sglang/blob/main/LICENSE), checked 2026-12-21)

### TensorRT-LLM (`tensorrt-llm`)

- **Summary**: Serving engine component in the inference and serving layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating serving engine capabilities within the inference and serving layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/NVIDIA/TensorRT-LLM/blob/main/LICENSE), checked 2026-12-21)

### Text Generation Inference (`text-generation-inference`)

- **Summary**: Serving engine component in the inference and serving layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating serving engine capabilities within the inference and serving layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/huggingface/text-generation-inference/blob/main/LICENSE), checked 2026-12-21)

### vLLM (`vllm`)

- **Summary**: High-throughput LLM inference and serving engine built around PagedAttention, continuous batching, and an OpenAI-compatible HTTP server.
- **Best for**: Self-hosting open-weight models on dedicated GPUs with high concurrency and predictable throughput.
- **Tradeoffs**: Requires GPU infrastructure and careful VRAM/KV-cache tuning; heavier setup than laptop runners like Ollama.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/vllm-project/vllm/blob/main/LICENSE), checked 2026-12-21)
- **Related IDs**: `qwen3`, `litellm`, `docker`

## Constraint-Based Decision Guide

- **Laptop prototyping & offline demos**: Use Ollama or llama.cpp with quantized GGUF weights.
- **High-concurrency GPU serving**: Use vLLM or SGLang with continuous batching and prefix caching.
- **Multi-provider routing & spend limits**: Put an OpenAI-compatible gateway (e.g., LiteLLM) in front of all callers.

## Common Pitfalls and Mitigations

- **Confusing runtime with model weights**: Serving engines and model families have separate licenses and hardware requirements.
- **Ignoring KV-cache memory**: Long agent contexts exhaust VRAM quickly even when model weights fit comfortably.
- **Unbounded retries on 429/5xx**: Implement exponential backoff with jitter and circuit breakers.

## Related Categories

- [`04-open-weight-models`](04-open-weight-models.md)
- [`14-deployment-and-infrastructure`](14-deployment-and-infrastructure.md)
- [`09-observability-and-evaluation`](09-observability-and-evaluation.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
