import unittest
from estimate_stack import estimate_breakeven_tokens_per_month, estimate_vram_gib


class EstimateStackTests(unittest.TestCase):
    def test_exact_gqa_8b_kv_cache(self) -> None:
        res = estimate_vram_gib(params_b=8, weight_bits=4, seq_len=8192, batch_size=8, kv_bits=16, num_layers=32, num_kv_heads=8, head_dim=128)
        self.assertEqual(res["mode"], "exact_gqa")
        self.assertEqual(res["kv_cache_gib"], 8.0)

    def test_breakeven_math(self) -> None:
        res = estimate_breakeven_tokens_per_month(gpu_hourly_usd=1.80, num_gpus=1, hours_per_month=730, api_input_per_1m=3.0, api_output_per_1m=15.0, in_out_ratio=4.0)
        self.assertEqual(res["fixed_monthly_usd"], 1314.0)
        self.assertEqual(res["api_blended_per_1m_usd"], 5.4)
        self.assertAlmostEqual(res["breakeven_million_tokens_per_month"], 243.33, places=2)


if __name__ == "__main__":
    unittest.main()
