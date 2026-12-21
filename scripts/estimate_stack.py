#!/usr/bin/env python3
"""Hardware VRAM (weights + GQA KV cache) and API vs. self-hosted GPU break-even CLI."""
from __future__ import annotations

import argparse
import json

GIB = 1024 ** 3


def estimate_vram_gib(
    *,
    params_b: float,
    weight_bits: int = 4,
    seq_len: int = 8192,
    batch_size: int = 4,
    kv_bits: int = 16,
    overhead_factor: float = 1.15,
    num_layers: int | None = None,
    num_kv_heads: int | None = None,
    head_dim: int = 128,
) -> dict[str, object]:
    weights_gib = (params_b * 1e9 * (weight_bits / 8.0)) / GIB
    weights_with_overhead_gib = weights_gib * overhead_factor

    if num_layers is not None and num_kv_heads is not None:
        kv_bytes_per_tok = 2 * num_layers * num_kv_heads * head_dim * (kv_bits / 8.0)
        mode = "exact_gqa"
    else:
        # GQA heuristic fallback (KiB/token at BF16)
        bf16_kib_per_tok = 128.0 if params_b <= 10 else (256.0 if params_b <= 40 else 320.0)
        kv_bytes_per_tok = bf16_kib_per_tok * 1024.0 * (kv_bits / 16.0)
        mode = "heuristic_gqa"

    kv_gib = (kv_bytes_per_tok * seq_len * batch_size) / GIB
    total_gib = weights_with_overhead_gib + kv_gib
    return {
        "mode": mode,
        "weights_gib": round(weights_gib, 2),
        "weights_with_overhead_gib": round(weights_with_overhead_gib, 2),
        "kv_cache_gib": round(kv_gib, 2),
        "total_vram_gib": round(total_gib, 2),
    }


def estimate_breakeven_tokens_per_month(
    *,
    gpu_hourly_usd: float,
    num_gpus: int = 1,
    hours_per_month: float = 730.0,
    ops_overhead_usd: float = 0.0,
    api_input_per_1m: float = 3.0,
    api_output_per_1m: float = 15.0,
    in_out_ratio: float = 4.0,
) -> dict[str, object]:
    fixed_monthly = (num_gpus * gpu_hourly_usd * hours_per_month) + ops_overhead_usd
    blended_per_1m = (in_out_ratio * api_input_per_1m + api_output_per_1m) / (in_out_ratio + 1.0)
    breakeven_m_tokens = fixed_monthly / blended_per_1m if blended_per_1m > 0 else float("inf")
    return {
        "fixed_monthly_usd": round(fixed_monthly, 2),
        "api_blended_per_1m_usd": round(blended_per_1m, 4),
        "breakeven_million_tokens_per_month": round(breakeven_m_tokens, 2),
    }


def main() -> int:
    p = argparse.ArgumentParser(description="Estimate LLM VRAM and API vs. self-hosted break-even.")
    p.add_argument("--params-b", type=float, default=8.0)
    p.add_argument("--weight-bits", type=int, default=4)
    p.add_argument("--seq-len", type=int, default=8192)
    p.add_argument("--batch-size", type=int, default=4)
    p.add_argument("--gpu-hourly-usd", type=float, default=1.80)
    p.add_argument("--num-gpus", type=int, default=1)
    p.add_argument("--api-input-per-1m", type=float, default=3.0)
    p.add_argument("--api-output-per-1m", type=float, default=15.0)
    args = p.parse_args()
    out = {
        "vram": estimate_vram_gib(params_b=args.params_b, weight_bits=args.weight_bits, seq_len=args.seq_len, batch_size=args.batch_size),
        "cost": estimate_breakeven_tokens_per_month(
            gpu_hourly_usd=args.gpu_hourly_usd,
            num_gpus=args.num_gpus,
            api_input_per_1m=args.api_input_per_1m,
            api_output_per_1m=args.api_output_per_1m,
        ),
    }
    print(json.dumps(out, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
