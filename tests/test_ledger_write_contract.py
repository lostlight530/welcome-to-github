"""Current host ledger errors must remain visible to callers."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("ledger_host_cortex", ROOT / "docs/brain/cortex.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class LedgerWriteContractTests(unittest.TestCase):
    def test_unwritable_ledger_is_not_silently_successful(self):
        with tempfile.TemporaryDirectory() as directory:
            cortex = module.Cortex(Path(directory) / "cortex.db")
            try:
                target = cortex.knowledge_path / "entities" / "blocked.jsonl"
                target.mkdir()
                with self.assertRaises(OSError):
                    cortex._log_to_jsonl("entities", "blocked", {"id": "a"})
                self.assertTrue(target.is_dir())
            finally:
                cortex.conn.close()
