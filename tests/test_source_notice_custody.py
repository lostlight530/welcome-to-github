import hashlib
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1] / "docs/brain"))
from document_hygiene import render_snapshot
from harvester import Harvester


class SourceNoticeCustodyTests(unittest.TestCase):
    def test_local_notice_exact_blob_and_drift(self):
        raw = b"MIT notice and copyright\n"
        sha = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        profile = {"repo": "owner/repo", "notice_custody": {"LICENSE": sha}}
        with tempfile.TemporaryDirectory() as temp:
            h = Harvester.__new__(Harvester)
            h.inputs = Path(temp)
            dst = h.inputs / "source-notices" / "owner_repo" / sha / "LICENSE"
            dst.parent.mkdir(parents=True)
            dst.write_bytes(raw)
            h._validate_notice_custody(profile)
            h._verify_notice_tree(profile, [{"type": "blob", "path": "LICENSE", "sha": sha}])
            for items in ([], [{"type": "blob", "path": "LICENSE", "sha": "0" * 40}]):
                with self.assertRaisesRegex(ValueError, "source notice identity changed"):
                    h._verify_notice_tree(profile, items)
            dst.write_bytes(b"tampered")
            with self.assertRaisesRegex(ValueError, "custody mismatch"):
                h._validate_notice_custody(profile)

    def test_reference_only_does_not_reproduce_source_headings_or_diff(self):
        p = {"source_repo": "owner/repo", "source_path": "README.md",
             "commit_sha": "1" * 40, "tree_sha": "2" * 40, "blob_sha": "3" * 40,
             "retrieved_at": "2026-12-28T00:00:00Z", "entity_id": "external_doc"}
        secret = "DO_NOT_REPRODUCE"
        text = render_snapshot(p, "# " + secret, "+" + secret * 2000, "model",
                               normalized_content_hash="4" * 64, reference_only=True)
        self.assertIn("PINNED_EXTERNAL_REFERENCE", text)
        self.assertIn("REFERENCE_ONLY", text)
        self.assertNotIn(secret, text)
        self.assertNotIn("展开完整外部原文", text)
        self.assertIn("3" * 40, text)

    def test_inline_notice_identity_is_recorded_without_changing_source(self):
        p = {"source_repo": "owner/repo", "source_path": "README.md",
             "commit_sha": "1" * 40, "tree_sha": "2" * 40, "blob_sha": "3" * 40,
             "retrieved_at": "2026-12-28T00:00:00Z", "entity_id": "external_doc"}
        notice = "5" * 40
        text = render_snapshot(p, "original body", "+original body", "model",
                               notice_custody={"LICENSE": notice})
        self.assertIn("original body", text)
        self.assertIn("LICENSE@" + notice, text)

if __name__ == "__main__":
    unittest.main()
