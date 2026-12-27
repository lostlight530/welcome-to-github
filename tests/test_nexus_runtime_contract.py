"""Standalone NEXUS rebuild and literal-prefix retrieval contracts."""
import contextlib
import io
import json
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

BRAIN = Path(__file__).resolve().parents[1] / "docs" / "brain"
sys.path.insert(0, str(BRAIN))
import nexus


class NexusRuntimeContracts(unittest.TestCase):
    def fixture(self, root):
        entity_path = root / "knowledge" / "entities" / "concept.jsonl"
        relation_path = root / "knowledge" / "relations" / "canonical.jsonl"
        entity_path.parent.mkdir(parents=True)
        relation_path.parent.mkdir(parents=True)
        entity_path.write_text(
            json.dumps({"id": "a", "type": "concept", "name": "AND OR NOT", "desc": ""})
            + "\n\n"
            + json.dumps({"id": "b", "type": "concept", "name": "ordinary", "desc": "prefix"})
            + "\n", encoding="utf-8",
        )
        relation_path.write_text(
            json.dumps({"src": "a", "rel": "related_to", "dst": "b", "context": ""}) + "\n",
            encoding="utf-8",
        )
        return entity_path, relation_path

    def seed_index(self, root):
        db = nexus.Cortex(root / "cortex.db")
        try:
            db.add_entity("previous", "concept", "previous index", "retained on failure", save_to_disk=False)
        finally:
            db.conn.close()
        return root / "cortex.db"

    def run_rebuild(self, root):
        stdout = io.StringIO()
        stderr = io.StringIO()
        code = 0
        with patch.object(nexus, "BRAIN_ROOT", root), patch.object(nexus, "DB_PATH", root / "cortex.db"):
            with patch.object(sys, "argv", ["nexus.py", "rebuild"]):
                with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
                    try:
                        nexus.main()
                    except SystemExit as exc:
                        code = exc.code
        return code, stdout.getvalue(), stderr.getvalue()

    def test_rebuild_valid_ledger_and_relation_aliases(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            entities, relations = self.fixture(root)
            before = [p.read_bytes() for p in (entities, relations)]
            previous_db = self.seed_index(root)
            code, output, _ = self.run_rebuild(root)
            self.assertEqual(code, 0)
            self.assertIn("Database rebuilt", output)
            with sqlite3.connect(previous_db) as db:
                self.assertEqual(db.execute("SELECT id FROM entities ORDER BY id").fetchall(),
                                 [("a",), ("b",)])
                self.assertEqual(db.execute("SELECT source, relation, target FROM relations").fetchall(),
                                 [("a", "related_to", "b")])
            self.assertEqual([p.read_bytes() for p in (entities, relations)], before)

    def test_invalid_ledger_is_reported_before_index_replacement(self):
        cases = [
            ("entities", "{not JSON"),
            ("entities", "[]"),
            ("entities", json.dumps({"id": "bad", "type": "concept", "name": "missing desc"})),
            ("entities", json.dumps({"id": "bad", "type": "concept", "name": 0, "desc": ""})),
            ("relations", "{not JSON"),
            ("relations", json.dumps({"src": "a", "relation": "related_to"})),
            ("relations", json.dumps({"src": "a", "relation": "related_to", "dst": "b", "desc": []})),
            ("entities", json.dumps({"id": "a", "type": "concept", "name": "duplicate", "desc": ""})),
            ("relations", json.dumps({"src": "a", "relation": "related_to", "dst": "b"})),
            ("relations", json.dumps({"src": "a", "relation": "related_to", "dst": "missing"})),
            ("nested", "{not JSON"),
        ]
        for group, invalid in cases:
            with self.subTest(group=group, invalid=invalid), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                entity_path, relation_path = self.fixture(root)
                if group == "nested":
                    target = entity_path.parent / "nested" / "fragment.jsonl"
                    target.parent.mkdir()
                else:
                    target = entity_path if group == "entities" else relation_path
                with target.open("a", encoding="utf-8") as handle:
                    handle.write(invalid + "\n")
                expected_line = len(target.read_text(encoding="utf-8").splitlines())
                ledger_paths = sorted({entity_path, relation_path, target})
                before = [p.read_bytes() for p in ledger_paths]
                old_index = self.seed_index(root)
                old_bytes = old_index.read_bytes()
                code, output, stderr = self.run_rebuild(root)
                self.assertEqual(code, 1)
                self.assertNotIn("Database rebuilt", output)
                self.assertIn(f"{target}:{expected_line}:", output + stderr)
                self.assertEqual(old_index.read_bytes(), old_bytes)
                self.assertEqual([p.read_bytes() for p in ledger_paths], before)

    def test_recursive_active_fragments_do_not_include_archives(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            entity_path, _ = self.fixture(root)
            nested = entity_path.parent / "nested" / "fragment.jsonl"
            nested.parent.mkdir()
            nested.write_text(json.dumps({"id": "c", "type": "concept", "name": "nested", "desc": ""}) + "\n",
                              encoding="utf-8")
            archived = entity_path.parent / "archive" / "historical.jsonl"
            archived.parent.mkdir()
            archived.write_text("{unparseable historical bytes\n", encoding="utf-8")
            code, output, _ = self.run_rebuild(root)
            self.assertEqual(code, 0, output)
            with sqlite3.connect(root / "cortex.db") as db:
                self.assertEqual(db.execute("SELECT id FROM entities ORDER BY id").fetchall(),
                                 [("a",), ("b",), ("c",)])
            self.assertEqual(archived.read_text(encoding="utf-8"), "{unparseable historical bytes\n")

    def test_search_ordinary_keywords_are_literal_prefix_terms(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            db = nexus.Cortex(root / "cortex.db")
            try:
                db.add_entity("a", "concept", "AND OR NOT NEAR", "ordinary prefix", save_to_disk=False)
                db.add_entity("b", "concept", "another", "unrelated text", save_to_disk=False)
                for query in ("and", "AND", "OR", "NOT", "NEAR", "AND OR", "ord", "ordinary prefix"):
                    with self.subTest(query=query):
                        self.assertEqual([r["id"] for r in db.search(query)], ["a"])
                self.assertEqual(db.search("!!!"), [])
                self.assertEqual(db.search("missing"), [])
            finally:
                db.conn.close()


if __name__ == "__main__":
    unittest.main()
