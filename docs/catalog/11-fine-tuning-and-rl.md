# 11 — Fine-Tuning and RL

Parameter-efficient fine-tuning (LoRA/QLoRA), post-training alignment (DPO/GRPO), quantization, and synthetic dataset generation.

> **Catalog Status**: 20 unique entries (0 independently verified, 20 pending upstream verification). Records marked `pending` have not yet been audited against upstream license files.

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
| **Accelerate** (`accelerate`) | Scaling | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/huggingface/accelerate) |
| **Argilla** (`argilla`) | Data curation | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/argilla-io/argilla) |
| **ART** (`art`) | Agent RL | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/OpenPipe/ART) |
| **AutoAWQ** (`autoawq`) | Quantisation | Python | MIT (open source) | unknown | Pending | [Project](https://github.com/casper-hansen/AutoAWQ) |
| **Axolotl** (`axolotl`) | Fine-tuning | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/axolotl-ai-cloud/axolotl) |
| **bitsandbytes** (`bitsandbytes`) | Quantisation | Python, CUDA | MIT (open source) | unknown | Pending | [Project](https://github.com/bitsandbytes-foundation/bitsandbytes) |
| **DeepSpeed** (`deepspeed`) | Scaling | Python, C++ | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/deepspeedai/DeepSpeed) |
| **Distilabel** (`distilabel`) | Synthetic data | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/argilla-io/distilabel) |
| **GPTQModel** (`gptqmodel`) | Quantisation | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/ModelCloud/GPTQModel) |
| **LLaMA-Factory** (`llama-factory`) | Fine-tuning | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/hiyouga/LLaMA-Factory) |
| **llm-compressor** (`llm-compressor`) | Quantisation | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/vllm-project/llm-compressor) |
| **Megatron-LM** (`megatron-lm`) | Scaling | Python | Custom (source available) | unknown | Pending | [Project](https://github.com/NVIDIA/Megatron-LM) |
| **OpenRLHF** (`openrlhf`) | RL training | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/OpenRLHF/OpenRLHF) |
| **Optimum** (`optimum`) | Optimisation | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/huggingface/optimum) |
| **PEFT** (`peft`) | Efficiency | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/huggingface/peft) |
| **SkyPilot** (`skypilot`) | Compute | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/skypilot-org/skypilot) |
| **torchtune** (`torchtune`) | Fine-tuning | Python | BSD-3 (open source) | unknown | Pending | [Project](https://github.com/pytorch/torchtune) |
| **TRL** (`trl`) | Post-training | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/huggingface/trl) |
| **Unsloth** (`unsloth`) | Fine-tuning | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/unslothai/unsloth) |
| **verl** (`verl`) | RL training | Python | Apache-2.0 (open source) | unknown | Pending | [Project](https://github.com/volcengine/verl) |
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

Spot a license change, moved repository, or stale status? Open a [Catalog Correction](../../.github/ISSUE_TEMPLATE/correction.md) with an official upstream link.
