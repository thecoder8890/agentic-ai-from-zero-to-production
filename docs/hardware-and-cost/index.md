# Hardware and Cost Planning Guide (Dated Estimates)

All hardware and cloud figures below are **planning ranges** (referenced from historical August 2026 Indian market estimates and general December 2026 sizing rules — **not live vendor quotes**). Always verify current hardware prices, GST/taxes, cloud hourly rates, and API token pricing from official vendor pages before budgeting.

## 1. Twelve Hardware & Deployment Tiers

| # | Hardware / Tier | Spec | Typical Practical Model Range | Planning Notes |
|---|---|---|---|---|
| 1 | **Google Colab Free Tier** | T4 (16 GB VRAM) | 7B–9B (4-bit), small QLoRA | Checkpoints required due to session disconnects; check current quotas. |
| 2 | **Kaggle Notebooks** | Dual T4 / P100 (weekly quota) | 7B–9B (4-bit), batch evals | Useful free learning quota; verify current weekly GPU hours. |
| 3 | **CPU-Only Laptop (8 GB RAM)** | CPU only | 1B–4B quantized (GGUF Q4) | Viable for routers, classifiers, and offline loop learning. |
| 4 | **Apple Silicon Laptop (16 GB Unified)** | Unified memory | 7B–14B quantized (Q4_K_M) | Strong memory bandwidth for local single-user dev via Ollama/llama.cpp. |
| 5 | **Budget Desktop GPU (RTX 3060 12 GB)** | 12 GB VRAM | 7B–14B (4-bit), 7B QLoRA | Historical ~₹25k–₹30k used (Aug 2026 India estimate); verify local market. |
| 6 | **Mid-Range Desktop GPU (RTX 4060 Ti 16 GB)** | 16 GB VRAM | 14B (4-bit), 7B (8-bit) | Historical ~₹45k–₹55k (Aug 2026 India estimate); excludes PSU/cooling. |
| 7 | **Enthusiast GPU (RTX 3090 / 4090 24 GB)** | 24 GB VRAM | 32B (4-bit), 14B (FP16) | Historical ~₹60k–₹1.8L (Aug 2026 India estimate); check power/thermals. |
| 8 | **Rented Cloud A100 40 GB** | 40 GB VRAM | 70B (4-bit), SFT/QLoRA | Historical ~₹100–₹200/hr (~\$1.20–\$2.40/hr); stop idle instances immediately. |
| 9 | **Rented Cloud H100 80 GB** | 80 GB VRAM | Large MoE / high-throughput vLLM | Historical ~₹200–₹400/hr (~\$2.40–\$4.80/hr); rent only after benchmarking workload. |
| 10 | **Spot / Interruptible Cloud GPUs** | Varies | Fault-tolerant training & batch evals | Typically 50–80% cheaper than on-demand; requires checkpointing (e.g., SkyPilot). |
| 11 | **Hosted API First (No GPU)** | Zero local GPU | Any frontier or hosted open-weight API | Usually cheapest below ~20–50M tokens/month; excludes GPU ops overhead. |
| 12 | **CPU VPS for Agent Service** | 2–4 vCPU, 4–8 GB RAM | Agent API + Postgres + UI (calls model API) | Historical ~₹400–₹1,200/mo (~\$5–\$15/mo); most agents need no GPU on the app server. |

## 2. VRAM & Memory Sizing Formulas

Approximate memory needed to load weights:

$$\text{Weight GB} \approx \text{Parameters (B)} \times \frac{\text{Bits per Parameter}}{8} \times 1.15$$

- **Example (14B model at 4-bit quantization)**: $14 \times 0.5 \times 1.15 \approx 8.05\text{ GB}$ for weights alone.
- **Add KV Cache + Runtime Overhead**: Long contexts (16K–32K tokens) and high concurrency expand KV-cache memory rapidly. Reserve at least 25–40% VRAM headroom above weight size for active agent sessions.

## 3. Worked Monthly Token Cost Formula (Illustrative)

$$\text{Monthly API Cost} = N_{\text{req}} \times \left( \frac{T_{\text{in}}}{10^6} \cdot P_{\text{in}} + \frac{T_{\text{out}}}{10^6} \cdot P_{\text{out}} \right)$$

*Illustrative calculation (clearly labeled assumption, not a live quote)*:
- Workload: $N_{\text{req}} = 100{,}000$ agent runs/month, average $T_{\text{in}} = 4{,}000$ input tokens (multi-step context), $T_{\text{out}} = 600$ output tokens.
- Total volume: $400\text{M}$ input tokens + $60\text{M}$ output tokens.
- At an assumed \$0.50 / 1M input and \$1.50 / 1M output: $\$200 + \$90 = \$290/\text{month}$ (approx. ₹24,500–₹25,500/month before taxes, depending on FX rate).
- **Excluded costs**: Vector database hosting, observability storage, egress bandwidth, and engineering maintenance.
