"""Read-only regression tests for existing NEXUS archive/source custody.

All checks use local, checked-out files and original Git objects. No network,
harvest, archive mutation, main push, or generated ledger modification.
"""
import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
SYSTEM = ROOT / "docs/brain"
sys.path.insert(0, str(ROOT / "docs/brain"))
from harvester import Harvester


class NexusArchiveCustodyTests(unittest.TestCase):
    def test_current_snapshots_match_registered_source_state(self):
        inputs = SYSTEM / "inputs"
        profiles = json.loads((SYSTEM / "source_profiles.json").read_text(encoding="utf-8"))
        state = json.loads((inputs / ".harvester_state.json").read_text(encoding="utf-8"))
        approved = {profile["repo"] for profile in profiles["sources"]}
        self.assertEqual(len(approved), len(profiles["sources"]))
        self.assertTrue(set(state["repositories"]).issubset(approved))

        expected = set()
        for repo, repo_state in state["repositories"].items():
            for source, document in repo_state["documents"].items():
                output = PurePosixPath(document["output"])
                self.assertEqual(output.parts[0], "current", (repo, source, output))
                self.assertNotIn("..", output.parts)
                target = inputs.joinpath(*output.parts)
                self.assertTrue(target.is_file(), (repo, source, target))
                self.assertNotIn(target, expected)
                expected.add(target)

        observed = set((inputs / "current").rglob("*.md"))
        self.assertEqual(expected, observed)
        # Harvester validates each selected source's persisted provenance,
        # bounded content hash, source identity, and on-disk current snapshot.
        harvester = Harvester(SYSTEM)
        self.assertEqual(harvester.validate_active_snapshots()["documents"], len(expected))

    def test_sealed_precanonical_archive_matches_original_manifest_bytes(self):
        archive = ROOT / "AGI" / "observation-history" / "phase-01" / "history" / "knowledge" / "pre-canonical-2026-07-13"
        manifest = json.loads((archive / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema"], "nexus-ledger-archive")
        declared = set()
        for entry in manifest["files"]:
            rel = PurePosixPath(entry["path"])
            self.assertEqual(rel.suffix, ".jsonl")
            self.assertFalse(rel.is_absolute())
            self.assertNotIn("..", rel.parts)
            target = archive.joinpath(*rel.parts)
            self.assertTrue(target.is_file(), target)
            self.assertNotIn(target, declared)
            declared.add(target)

            # EOL conversion may change worktree bytes; Git blob identity is
            # authoritative for the historical archive manifest.
            object_name = target.relative_to(ROOT).as_posix()
            raw = subprocess.check_output(
                ["git", "show", f"HEAD:{object_name}"], cwd=ROOT
            )
            self.assertEqual(len(raw), entry["size"], object_name)
            self.assertEqual(hashlib.sha256(raw).hexdigest(), entry["sha256"], object_name)
            self.assertEqual(
                sum(bool(line.strip()) for line in raw.splitlines()),
                entry["records"],
                object_name,
            )

        observed = set(archive.rglob("*.jsonl"))
        self.assertEqual(declared, observed)


    def test_phase01_archive_covers_exact_original_bytes(self):
        archive = ROOT / "AGI" / "observation-history" / "phase-01"
        manifest = json.loads((archive / "MANIFEST.json").read_text(encoding="utf-8"))
        self.assertEqual(manifest["schema"], "observation-phase-archive-v1")
        entries = manifest["entries"]
        self.assertEqual(len(entries), manifest["original_objects"])
        self.assertEqual(len({e["original_path"] for e in entries}), len(entries))
        cache = {}
        covered = set()
        for entry in entries:
            if "archive_path" not in entry:
                self.assertEqual(entry["custody"], "native_retained")
                continue
            path = PurePosixPath(entry["archive_path"])
            self.assertFalse(path.is_absolute())
            self.assertNotIn("..", path.parts)
            dst = ROOT.joinpath(*path.parts)
            self.assertTrue(dst.is_relative_to(archive))
            covered.add(dst)
            if dst not in cache:
                cache[dst] = subprocess.check_output(
                    ["git", "show", f"HEAD:{path.as_posix()}"], cwd=ROOT
                )
            raw = cache[dst]
            if "byte_offset" in entry:
                start = entry["byte_offset"]
                raw = raw[start:start + entry["byte_length"]]
            self.assertEqual(len(raw), entry["bytes"], entry["original_path"])
            self.assertEqual(hashlib.sha256(raw).hexdigest(), entry["sha256"], entry["original_path"])
            self.assertEqual(hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest(), entry["git_blob"])
        self.assertEqual(covered, {p for p in archive.rglob("*") if p.is_file()} - {archive / "README.md", archive / "MANIFEST.json"})

    def test_pending_phase_rejects_old_sources_and_performs_no_harvest(self):
        import tempfile
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "inputs").mkdir()
            profile = root / "source_profiles.json"
            state = root / "inputs" / ".harvester_state.json"
            profile.write_text(json.dumps({
                "owner": "test", "schema_version": 2, "sources": [],
                "collection_status": "AWAITING_APPROVED_SOURCES",
            }), encoding="utf-8")
            empty = {"schema_version": 5, "repositories": {}}
            state.write_text(json.dumps(empty), encoding="utf-8")
            original = state.read_bytes()
            with patch.object(Harvester, "_source", side_effect=AssertionError("unexpected collection")):
                self.assertEqual(Harvester(root).fetch_github_data(), [])
            self.assertEqual(state.read_bytes(), original)
            state.write_text(json.dumps({"schema_version": 5, "repositories": {"old/repo": {"documents": {}}}}), encoding="utf-8")
            with self.assertRaises(ValueError):
                Harvester(root)


if __name__ == "__main__":
    unittest.main()
