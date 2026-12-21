import unittest
from hybrid_rag import Document, HybridRAGIndex


class HybridRAGTest(unittest.TestCase):
    def setUp(self) -> None:
        self.index = HybridRAGIndex(
            [
                Document("policy-refund", "Refund Policy", "Customers may request a full refund within 30 calendar days of purchase."),
                Document("sla-uptime", "API Uptime SLA", "Production API endpoints target 99.95% monthly uptime with automated failover."),
                Document("sec-pii", "PII Redaction", "All customer emails and phone numbers are masked before prompt logging."),
            ]
        )

    def test_hybrid_retrieves_expected_citation(self) -> None:
        res = self.index.answer("What is the refund window?")
        self.assertFalse(res["abstained"])
        self.assertIn("policy-refund", res["citations"])
        self.assertIn("[policy-refund]", res["answer"])

    def test_hybrid_handles_pluralization_and_sla(self) -> None:
        res = self.index.answer("What is the APIs uptime SLA?")
        self.assertFalse(res["abstained"])
        self.assertEqual(res["citations"][0], "sla-uptime")

    def test_abstains_on_unrelated_query_despite_nonzero_rrf(self) -> None:
        res = self.index.answer("What is the orbital velocity of Jupiter?")
        self.assertTrue(res["abstained"])
        self.assertEqual(res["citations"], [])


if __name__ == "__main__":
    unittest.main()
