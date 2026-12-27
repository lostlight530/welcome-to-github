import sys
import unittest
from pathlib import Path


BRAIN_DIR = Path(__file__).resolve().parents[1] / "docs" / "brain"
sys.path.insert(0, str(BRAIN_DIR))

import report_hygiene


class ReportHygieneFullOutputTests(unittest.TestCase):
    def test_daily_dashboard_does_not_backfill_unobserved_dates(self):
        import datetime
        import tempfile
        from types import SimpleNamespace
        from unittest.mock import patch
        import reason

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            memories = root / "memories"
            memories.mkdir()
            today = datetime.datetime.now().date()
            previous = today - datetime.timedelta(days=2)
            missing = today - datetime.timedelta(days=1)
            historical_path = memories / f"{previous:%Y%m%d}-quantitative-dashboard.md"
            historical_path.write_text("sealed historical record\\n", encoding="utf-8")
            fake = SimpleNamespace(
                cortex=SimpleNamespace(get_stats=lambda: {"density": 0.0}),
                _query=lambda _sql: [],
                _generate_pagerank_top_hubs=lambda _limit: "",
                _generate_pagerank_bounty=lambda: None,
            )
            with patch.object(reason, "__file__", str(root / "reason.py")):
                reason.ReasoningEngine._render_daily_archives(
                    fake,
                    {"active_entities": 2, "active_relations": 1},
                    [],
                )
            self.assertFalse((memories / f"{missing:%Y%m%d}-quantitative-dashboard.md").exists())
            self.assertEqual(historical_path.read_text(encoding="utf-8"), "sealed historical record\\n")
            dashboard = memories / f"{today:%Y%m%d}-quantitative-dashboard.md"
            self.assertTrue(dashboard.exists())
            self.assertIn("7-Day Historical Growth: NOT_MEASURED", dashboard.read_text(encoding="utf-8"))
            self.assertNotIn("7-Day Trend:", dashboard.read_text(encoding="utf-8"))
            self.assertTrue((memories / "QUANTITATIVE_LEDGER.md").exists())

    def test_trust_deficit_missing_and_measured_are_distinct(self):
        import datetime
        import sqlite3
        import tempfile
        from types import SimpleNamespace
        from unittest.mock import patch
        import reason

        with tempfile.TemporaryDirectory() as tmp, sqlite3.connect(":memory:") as conn:
            root = Path(tmp)
            engine = reason.ReasoningEngine.__new__(reason.ReasoningEngine)
            engine.cortex = SimpleNamespace(conn=conn, get_stats=lambda: {"density": 0.0})
            engine._generate_pagerank_top_hubs = lambda _limit: ""
            engine._generate_pagerank_bounty = lambda: None
            dashboard = root / "memories" / f"{datetime.datetime.now():%Y%m%d}-quantitative-dashboard.md"
            for sql, expected in (
                (None, "NOT_MEASURED"),
                ("CREATE TABLE agent_trust(score INTEGER)", "NOT_MEASURED"),
                ("INSERT INTO agent_trust VALUES (100)", "0"),
                ("INSERT INTO agent_trust VALUES (82)", "18"),
            ):
                with self.subTest(expected=expected, sql=sql):
                    if sql:
                        conn.execute(sql)
                    with patch.object(reason, "__file__", str(root / "reason.py")):
                        engine._render_daily_archives({"active_entities": 2, "active_relations": 1}, [])
                    raw = dashboard.read_text(encoding="utf-8")
                    self.assertIn(f"Trust Deficit: [{expected}]", raw)
                    self.assertNotIn("Trust Score:", raw)
                    mission = (root / "memories" / "MISSION_ACTIVE.md").read_text(encoding="utf-8")
                    self.assertIn("AST Source Writeback: NOT_EXECUTED", mission)
                    self.assertNotIn("100% (Zero LLM", mission)
                    report_hygiene.core.render_welcome(root / "memories")
                    self.assertIn(f"信任缺口 `{expected}`", dashboard.read_text(encoding="utf-8"))

    def test_inactive_entity_ratio_has_an_explicit_denominator(self):
        import sqlite3
        from types import SimpleNamespace
        from cortex import Cortex
        with sqlite3.connect(":memory:") as conn:
            conn.execute("CREATE TABLE entities(id TEXT, invalid_at TEXT)")
            conn.execute("CREATE TABLE relations(source TEXT, target TEXT, invalid_at TEXT)")
            cortex = SimpleNamespace(conn=conn)
            self.assertIsNone(Cortex.get_dashboard_metrics(cortex)["compression_rate"])
            conn.execute("INSERT INTO entities VALUES ('a', NULL), ('b', '2026-12-01')")
            self.assertEqual(0.5, Cortex.get_dashboard_metrics(cortex)["compression_rate"])
            conn.execute("DELETE FROM entities WHERE id = 'b'")
            self.assertEqual(0.0, Cortex.get_dashboard_metrics(cortex)["compression_rate"])

    def test_pagerank_hubs_disambiguate_duplicate_display_names(self):
        import sqlite3
        from types import SimpleNamespace
        import reason
        with sqlite3.connect(":memory:") as conn:
            conn.execute("CREATE TABLE entities(id TEXT, name TEXT, invalid_at TEXT)")
            conn.execute("CREATE TABLE relations(source TEXT, target TEXT, invalid_at TEXT)")
            conn.execute("INSERT INTO entities VALUES ('repo_a_readme','README.md',NULL), ('repo_b_readme','README.md',NULL)")
            conn.execute("INSERT INTO relations VALUES ('repo_a_readme','repo_b_readme',NULL), ('repo_b_readme','repo_a_readme',NULL)")
            engine = reason.ReasoningEngine.__new__(reason.ReasoningEngine)
            engine.cortex = SimpleNamespace(conn=conn)
            hubs = engine._generate_pagerank_top_hubs()
            self.assertIn("README.md (id=repo_a_readme)", hubs)
            self.assertIn("README.md (id=repo_b_readme)", hubs)
            self.assertIn("id=repo_", engine._generate_pagerank_bounty())

    def test_rejects_chinese_full_stop_inside_details(self):
        rendered = "# Generated report.\n<details>\nraw trace\u3002\n</details>\n"

        with self.assertRaisesRegex(ValueError, "Chinese full stop"):
            report_hygiene.validate_owned_report(rendered)


if __name__ == "__main__":
    unittest.main()
