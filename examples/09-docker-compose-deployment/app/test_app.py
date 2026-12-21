import tempfile
import unittest
from pathlib import Path
from app.main import execute_run


class ComposeAppTest(unittest.TestCase):
    def test_mock_run_persists_to_sqlite(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            db = str(Path(tmp) / "runs.db")
            res = execute_run("Summarize deployment status", db_path=db, provider="mock")
            self.assertEqual(res["run_id"], 1)
            self.assertEqual(res["provider"], "mock")
            self.assertIn("Summarize deployment status", str(res["response"]))


if __name__ == "__main__":
    unittest.main()
