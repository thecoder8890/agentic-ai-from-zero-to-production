# 11 — Fine-Tuning and RL

Parameter-efficient fine-tuning (LoRA/QLoRA), post-training alignment (DPO/GRPO), quantization, and synthetic dataset generation.

> **Catalog Status**: 20 unique entries (20 independently verified, 0 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

## What Problem This Layer Solves

Adapting smaller open-weight models via SFT, LoRA/QLoRA, DPO, or GRPO to improve structured tool calling, domain style, or inference unit economics.

## When to Use It (and When to Skip It)

Fine-tune only after prompt engineering, context design, and RAG hit measurable ceilings—and when you have clean, legally licensed training traces and a held-out eval suite.

## Architecture Overview

```mermaid
flowchart LR
  Traces["Verified Traces & Licenses"] --> Data["Curated Train / Eval Split"]
  Data --> Tune["LoRA / QLoRA / RL Training"]
  Tune --> Bench["Held-Out Regression Eval"]
  Bench -->|Pass| Serve["Quantize & Serve"]
```

*Text alternative:* Flowchart showing verified traces split into training and evaluation sets, trained with LoRA/QLoRA or RL, validated on held-out evals, and quantized for serving.

## Catalog Comparison Table

| Name | Sub-Category | Languages | License / Openness | Local | Status | Official Link |
|---|---|---|---|---|---|---|
| **Accelerate** (`accelerate`) | Scaling | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/huggingface/accelerate) |
| **Argilla** (`argilla`) | Data curation | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/argilla-io/argilla) |
| **ART** (`art`) | Agent RL | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/OpenPipe/ART) |
| **AutoAWQ** (`autoawq`) | Quantisation | Python | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/casper-hansen/AutoAWQ) |
| **Axolotl** (`axolotl`) | Fine-tuning | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/axolotl-ai-cloud/axolotl) |
| **bitsandbytes** (`bitsandbytes`) | Quantisation | Python, CUDA | MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/bitsandbytes-foundation/bitsandbytes) |
| **DeepSpeed** (`deepspeed`) | Scaling | Python, C++ | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/deepspeedai/DeepSpeed) |
| **Distilabel** (`distilabel`) | Synthetic data | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/argilla-io/distilabel) |
| **GPTQModel** (`gptqmodel`) | Quantisation | Python | Apache-2.0 AND MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/ModelCloud/GPTQModel) |
| **LLaMA-Factory** (`llama-factory`) | Fine-tuning | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/hiyouga/LlamaFactory) |
| **llm-compressor** (`llm-compressor`) | Quantisation | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/vllm-project/llm-compressor) |
| **Megatron-LM** (`megatron-lm`) | Scaling | Python | BSD-3-Clause (NVIDIA) + Apache-2.0/MIT (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/NVIDIA/Megatron-LM) |
| **OpenRLHF** (`openrlhf`) | RL training | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/OpenRLHF/OpenRLHF) |
| **Optimum** (`optimum`) | Optimisation | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/huggingface/optimum) |
| **PEFT** (`peft`) | Efficiency | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-22) | [Project](https://github.com/huggingface/peft) |
| **SkyPilot** (`skypilot`) | Compute | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/skypilot-org/skypilot) |
| **torchtune** (`torchtune`) | Fine-tuning | Python | BSD-3-Clause (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/meta-pytorch/torchtune) |
| **TRL** (`trl`) | Post-training | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/huggingface/trl) |
| **Unsloth** (`unsloth`) | Fine-tuning | Python | Apache-2.0 (core) / AGPL-3.0 (Desktop & Studio UI) (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/unslothai/unsloth) |
| **verl** (`verl`) | RL training | Python | Apache-2.0 (open source) | unknown | Verified (2026-12-21) | [Project](https://github.com/verl-project/verl) |

## Verified Entry Notes & Tradeoffs

### Accelerate (`accelerate`)

- **Summary**: Scaling component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating scaling capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Apache-2.0 (Hugging Face).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/huggingface/accelerate/blob/main/LICENSE), checked 2026-12-22)

### Argilla (`argilla`)

- **Summary**: Data curation component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating data curation capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Apache-2.0 (legacy argilla-python archived).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/argilla-io/argilla), checked 2026-12-22)

### ART (`art`)

- **Summary**: Agent RL component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating agent rl capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Apache-2.0 (OpenPipe Agent Reinforcement Trainer).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/OpenPipe/ART), checked 2026-12-22)

### AutoAWQ (`autoawq`)

- **Summary**: Quantisation component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating quantisation capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: DEPRECATED & ARCHIVED May 11, 2025; succeeded by vllm-project/llm-compressor.
- **Verified license**: `MIT` ([license source](https://github.com/casper-hansen/AutoAWQ/blob/main/LICENSE), checked 2026-12-22)

### Axolotl (`axolotl`)

- **Summary**: Fine-tuning component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating fine-tuning capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/axolotl-ai-cloud/axolotl), checked 2026-12-21)

### bitsandbytes (`bitsandbytes`)

- **Summary**: Quantisation component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating quantisation capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: MIT License.
- **Verified license**: `MIT` ([license source](https://github.com/bitsandbytes-foundation/bitsandbytes), checked 2026-12-22)

### DeepSpeed (`deepspeed`)

- **Summary**: Scaling component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating scaling capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Apache-2.0 (hosted under deepspeedai/DeepSpeed).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/deepspeedai/DeepSpeed/blob/master/LICENSE), checked 2026-12-22)

### Distilabel (`distilabel`)

- **Summary**: Synthetic data component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating synthetic data capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Apache-2.0.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/argilla-io/distilabel/blob/main/LICENSE), checked 2026-12-22)

### GPTQModel (`gptqmodel`)

- **Summary**: Quantisation component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating quantisation capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Apache-2.0 AND MIT.
- **Verified license**: `Apache-2.0 AND MIT` ([license source](https://github.com/ModelCloud/GPTQModel/blob/main/LICENSE), checked 2026-12-22)

### LLaMA-Factory (`llama-factory`)

- **Summary**: Fine-tuning component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating fine-tuning capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/hiyouga/LlamaFactory), checked 2026-12-21)

### llm-compressor (`llm-compressor`)

- **Summary**: Quantisation component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating quantisation capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Apache-2.0 (vLLM successor to AutoAWQ).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/vllm-project/llm-compressor/blob/main/LICENSE), checked 2026-12-22)

### Megatron-LM (`megatron-lm`)

- **Summary**: Scaling component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating scaling capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Multi-license NVIDIA BSD-3-Clause + vendored notices.
- **Verified license**: `BSD-3-Clause (NVIDIA) + Apache-2.0/MIT` ([license source](https://github.com/NVIDIA/Megatron-LM/blob/main/LICENSE), checked 2026-12-22)

### OpenRLHF (`openrlhf`)

- **Summary**: RL training component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating rl training capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/openrlhf/openrlhf), checked 2026-12-21)

### Optimum (`optimum`)

- **Summary**: Optimisation component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating optimisation capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Apache-2.0 (Hugging Face).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/huggingface/optimum), checked 2026-12-22)

### PEFT (`peft`)

- **Summary**: Efficiency component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating efficiency capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Apache-2.0 (Hugging Face).
- **Verified license**: `Apache-2.0` ([license source](https://github.com/huggingface/peft), checked 2026-12-22)

### SkyPilot (`skypilot`)

- **Summary**: Compute component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating compute capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/skypilot-org/skypilot), checked 2026-12-21)

### torchtune (`torchtune`)

- **Summary**: Fine-tuning component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating fine-tuning capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `BSD-3-Clause` ([license source](https://github.com/meta-pytorch/torchtune/blob/main/LICENSE), checked 2026-12-21)

### TRL (`trl`)

- **Summary**: Post-training component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating post-training capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/huggingface/trl/blob/main/LICENSE), checked 2026-12-21)

### Unsloth (`unsloth`)

- **Summary**: Fine-tuning component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating fine-tuning capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0 (core) / AGPL-3.0 (Desktop & Studio UI)` ([license source](https://github.com/unslothai/unsloth/blob/main/LICENSE), checked 2026-12-21)

### verl (`verl`)

- **Summary**: RL training component in the fine-tuning and rl layer; review the upstream repository and documentation for current APIs, runtime prerequisites, and release status.
- **Best for**: Engineers building or evaluating rl training capabilities within the fine-tuning and rl layer.
- **Tradeoffs**: Pending independent upstream verification of current maintenance status, exact license boundaries, and deployment requirements.
- **Verified license**: `Apache-2.0` ([license source](https://github.com/verl-project/verl/blob/main/LICENSE), checked 2026-12-21)

## Constraint-Based Decision Guide

- **Single-GPU LoRA/QLoRA iteration**: Evaluate Unsloth or PEFT.
- **Config-driven multi-GPU SFT/DPO**: Evaluate Axolotl or LLaMA-Factory.
- **Post-training alignment & GRPO**: Evaluate Hugging Face TRL.

## Common Pitfalls and Mitigations

- **Fine-tuning to inject changing facts**: Use retrieval (RAG) for dynamic facts; fine-tune for behavior, format, and cost.
- **Training without data rights**: Verify ownership and licensing of every dataset and synthetic trace before training.

## Related Categories

- [`04-open-weight-models`](04-open-weight-models.md)
- [`03-inference-and-serving`](03-inference-and-serving.md)
- [`09-observability-and-evaluation`](09-observability-and-evaluation.md)

## Corrections & Verification

Spot a license change, moved repository, or stale status? Follow the [Verification & Corrections Methodology](../methodology/index.md) or open a Catalog Correction issue using `.github/ISSUE_TEMPLATE/correction.md`.
