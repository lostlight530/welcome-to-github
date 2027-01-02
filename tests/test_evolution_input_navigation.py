"""Regression coverage for root input navigation and ordinary archive custody."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "docs/brain"))

from evolution import Evolver


class EvolutionInputNavigationTests(unittest.TestCase):
    def test_navigation_is_not_scanned_or_archived(self):
        with tempfile.TemporaryDirectory() as tmp:
            inputs = Path(tmp)
            files = {
                "README.md": b"Navigation\n",
                "ARCHIVE_AND_HARVESTER.md": b"Contract\n",
                "ordinary.md": b"Ordinary input\n",
                ".hidden.md": b"Hidden input\n",
                "current/source/README.md__example.md": b"External snapshot\n",
            }
            for name, content in files.items():
                target = inputs / name
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(content)
            evolver = Evolver.__new__(Evolver)
            evolver.inputs_path = inputs

            self.assertEqual({p.name for p in evolver._scan_inputs()}, {"ordinary.md"})
            evolver._archive_inputs()
            self.assertFalse((inputs / "ordinary.md").exists())
            archives = list((inputs / "archive").rglob("*.md"))
            self.assertEqual(len(archives), 1)
            self.assertEqual(archives[0].name, "ordinary.md")
            self.assertEqual(archives[0].read_bytes(), files["ordinary.md"])
            for name in files.keys() - {"ordinary.md"}:
                self.assertEqual((inputs / name).read_bytes(), files[name], name)

            evolver._archive_inputs()
            self.assertEqual(list((inputs / "archive").rglob("*.md")), archives)
            self.assertEqual(archives[0].read_bytes(), files["ordinary.md"])
