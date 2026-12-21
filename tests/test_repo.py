import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_module(name: str, rel_path: str):
    path = ROOT / rel_path
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


class TestCatalogIntegrity(unittest.TestCase):
    def test_validate_catalog_zero_errors(self):
        mod = load_module("validate_catalog", "scripts/validate_catalog.py")
        errors = mod.validate_catalog()
        self.assertEqual(errors, [], f"Validation errors: {errors}")

    def test_catalog_index_matches_category_files(self):
        idx = json.loads((ROOT / "data" / "catalog-index.json").read_text(encoding="utf-8"))
        self.assertEqual(idx["total_categories"], 14)
        self.assertEqual(idx["total_items"], 285)
        self.assertEqual(idx["verified_items"] + idx["pending_items"], idx["total_items"])


class TestFlagshipExamples(unittest.TestCase):
    def test_example_01_bounded_agent(self):
        mod = load_module("ex01", "examples/01-agent-from-scratch/agent.py")
        res = mod.build_default_agent().run("Compute (18 * 4) + 7 and check return policy")
        self.assertFalse(res.stopped_by_limit)
        self.assertIn("79", res.final_answer)
        self.assertIn("30 calendar days", res.final_answer)

        loop_res = mod.build_default_agent(max_steps=3, force_loop=True).run("loop forever")
        self.assertTrue(loop_res.stopped_by_limit)
        self.assertEqual(loop_res.steps_taken, 3)

    def test_example_02_local_llm_agent(self):
        mod = load_module("ex02", "examples/02-local-llm-agent/local_agent.py")
        out = mod.triage_incident("API returning HTTP 503 outage", mod.FakeOllamaAdapter())
        self.assertEqual(out["severity"], "high")
        self.assertEqual(out["category"], "availability")

    def test_example_03_mcp_server_and_client(self):
        mod = load_module("ex03", "examples/03-mcp-server-and-client/mcp_demo.py")
        client = mod.MCPClient(mod.ReadOnlyMCPServer())
        tools = client.call("tools/list")
        self.assertEqual(tools["result"]["tools"][0]["name"], "search_services")

        res = client.call("tools/call", {"name": "search_services", "arguments": {"language": "Java", "max_results": 2}})
        self.assertEqual(len(res["result"]["content"][0]["data"]), 2)

        bad = client.call("tools/call", {"name": "drop_database", "arguments": {}})
        self.assertIn("error", bad)

        bad_arg = client.call("tools/call", {"name": "search_services", "arguments": {"max_results": 99}})
        self.assertIn("error", bad_arg)

    def test_example_04_citation_grounded_rag(self):
        mod = load_module("ex04", "examples/04-citation-grounded-rag/rag.py")
        rag = mod.load_default_rag()
        ok = rag.answer("What is the refund window?")
        self.assertEqual(ok["status"], "ANSWERED")
        self.assertEqual(ok["citations"], ["refund-policy#c1"])

        refused = rag.answer("What is the CEO's favorite dessert?")
        self.assertEqual(refused["status"], "INSUFFICIENT_EVIDENCE")
        self.assertEqual(refused["citations"], [])

    def test_example_05_stateful_approval_workflow(self):
        mod = load_module("ex05", "examples/05-stateful-approval-workflow/workflow.py")
        with tempfile.TemporaryDirectory() as tmp:
            db = Path(tmp) / "state.db"
            eng1 = mod.ApprovalWorkflowEngine(db)
            s1 = eng1.start("run-100", "send_invoice:inv-9")
            self.assertEqual(s1["status"], "AWAITING_APPROVAL")
            eng1.conn.close()

            # Simulate restart and resume from SQLite checkpoint
            eng2 = mod.ApprovalWorkflowEngine(db)
            s2 = eng2.decide("run-100", approved=True)
            self.assertEqual(s2["status"], "COMPLETED")
            s3 = eng2.decide("run-100", approved=False)
            self.assertEqual(s3["status"], "COMPLETED")
            eng2.conn.close()

    def test_example_06_evals_and_tracing(self):
        mod = load_module("ex06", "examples/06-agent-evals-and-tracing/eval_harness.py")
        report = mod.run_eval_suite(threshold=1.0)
        self.assertTrue(report["gate_passed"])
        self.assertEqual(report["total"], 3)
        self.assertEqual(report["passed"], 3)


if __name__ == "__main__":
    unittest.main()
