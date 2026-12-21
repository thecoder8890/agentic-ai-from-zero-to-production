import tempfile
import unittest
from pathlib import Path
from otel_gate import emit_genai_span, evaluate_ci_gate


class OTelEvalGateTests(unittest.TestCase):
    def test_gate_passes_within_budgets_and_fails_on_regression(self) -> None:
        pricing = {"gpt-4o-mini": (0.15, 0.60)}
        with tempfile.TemporaryDirectory() as tmp:
            tf = Path(tmp) / "traces.jsonl"
            for i in range(10):
                emit_genai_span(
                    tf,
                    operation="chat",
                    provider="openai",
                    model="gpt-4o-mini",
                    input_tokens=400,
                    output_tokens=120,
                    duration_ms=120.0 + i * 10,
                    case_id=f"case-{i}",
                    passed=True,
                )
            ok = evaluate_ci_gate(tf, pricing)
            self.assertTrue(ok["gate_passed"])
            self.assertEqual(ok["accuracy"], 1.0)

            # Inject latency + accuracy regression
            emit_genai_span(
                tf,
                operation="chat",
                provider="openai",
                model="gpt-4o-mini",
                input_tokens=400,
                output_tokens=120,
                duration_ms=920.0,
                case_id="case-reg",
                passed=False,
            )
            bad = evaluate_ci_gate(tf, pricing, min_accuracy=0.95, max_p95_latency_ms=500.0)
            self.assertFalse(bad["gate_passed"])
            self.assertGreaterEqual(len(bad["failures"]), 2)


if __name__ == "__main__":
    unittest.main()
