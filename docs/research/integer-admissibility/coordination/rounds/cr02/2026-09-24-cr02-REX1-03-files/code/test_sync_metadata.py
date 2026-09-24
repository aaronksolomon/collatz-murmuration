"""Tests only the metadata splice mechanism, not research claims."""
import tempfile
import unittest
from pathlib import Path
from sync_metadata import apply, blob_sha, prepare

class MetadataTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "index.md").write_bytes(b"original\n")
        self.plan = {"required_result_blobs": {}, "appends": [{
            "path": "index.md", "before_blob": blob_sha(b"original\n"),
            "append_text": "\nnew entry\n"}]}

    def test_preserves_prefix_and_is_idempotent(self):
        changes = prepare(self.root, self.plan)
        self.assertEqual(changes[0]["state"], "pending")
        apply(changes)
        self.assertEqual((self.root / "index.md").read_bytes(), b"original\n\nnew entry\n")
        again = prepare(self.root, self.plan)
        self.assertEqual(again[0]["state"], "applied")
        apply(again)
        self.assertEqual((self.root / "index.md").read_bytes(), b"original\n\nnew entry\n")

    def test_rejects_unknown_changes(self):
        (self.root / "index.md").write_bytes(b"other agent\n")
        with self.assertRaises(ValueError):
            prepare(self.root, self.plan)

    def test_rechecks_before_writing(self):
        changes = prepare(self.root, self.plan)
        (self.root / "index.md").write_bytes(b"concurrent edit\n")
        with self.assertRaises(ValueError):
            apply(changes)
        self.assertEqual((self.root / "index.md").read_bytes(), b"concurrent edit\n")

    def test_result_hash_guard(self):
        self.plan["required_result_blobs"] = {"index.md": "0" * 40}
        with self.assertRaises(ValueError):
            prepare(self.root, self.plan)

    def test_no_partial_apply_on_failed_preflight(self):
        self.plan["appends"].append({"path":"missing.md", "before_blob":"0"*40, "append_text":"\nentry\n"})
        with self.assertRaises(OSError):
            prepare(self.root, self.plan)
        self.assertEqual((self.root / "index.md").read_bytes(), b"original\n")

if __name__ == "__main__":
    unittest.main()
