"""Focused synthetic-checkout tests; does not access the real repository."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import apply_integration as tool


class InstallerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        base = Path(self.tmp.name)
        self.repo, self.package = base / "repo", base / "package"
        self.repo.mkdir()
        self.package.mkdir()
        subprocess.run(["git", "init", "-q", str(self.repo)], check=True)
        (self.repo / "source.md").write_bytes(b"source\n")
        (self.repo / "results").mkdir()
        (self.package / "evidence").mkdir()
        targets = []
        assets = {}
        for i in range(3):
            name = f"result{i}.md"
            data = f"RR-R{48+i} full proof\n".encode()
            (self.package / name).write_bytes(data)
            assets[name] = hashlib.sha256(data).hexdigest()
            targets.append(dict(path=f"results/{name}", payload=name, mode="create"))
        for name in ("index.md", "work.md"):
            before, extra = b"old history\n", b"\nnew block\n"
            (self.repo / name).write_bytes(before)
            (self.package / name).write_bytes(extra)
            assets[name] = hashlib.sha256(extra).hexdigest()
            targets.append(dict(path=name, payload=name, mode="append", before_blob=tool.blob_sha(before)))
        self.manifest = dict(schema=1, targets=targets, assets_sha256=assets,
                             source_blobs={"source.md": tool.blob_sha(b"source\n")},
                             proposed_ids=["RR-R48", "RR-R49", "RR-R50"],
                             result_directory="results", index_path="index.md")
        self.save()

    def save(self) -> None:
        (self.package / "evidence/integration-manifest.json").write_text(json.dumps(self.manifest))

    def test_dry_run_and_idempotency(self) -> None:
        edits = tool.prepare(self.repo, self.package)
        self.assertEqual(sum(e.changed for e in edits), 5)
        self.assertEqual(list((self.repo / "results").iterdir()), [])
        (self.repo / "unrelated.txt").write_text("preserve")
        tool.apply(edits)
        self.assertEqual(sum(e.changed for e in tool.prepare(self.repo, self.package)), 0)
        self.assertEqual((self.repo / "unrelated.txt").read_text(), "preserve")
        self.assertEqual((self.repo / "work.md").read_bytes(), b"old history\n\nnew block\n")

    def test_divergent_target(self) -> None:
        (self.repo / "index.md").write_text("someone else's edit")
        with self.assertRaises(tool.Conflict):
            tool.prepare(self.repo, self.package)

    def test_tampered_payload(self) -> None:
        (self.package / "result0.md").write_text("altered proof")
        with self.assertRaises(tool.Conflict):
            tool.prepare(self.repo, self.package)

    def test_source_drift(self) -> None:
        (self.repo / "source.md").write_text("new definition")
        with self.assertRaises(tool.Conflict):
            tool.prepare(self.repo, self.package)

    def test_id_collision(self) -> None:
        (self.repo / "results/other.md").write_text("RR-R48 already exists")
        with self.assertRaises(tool.Conflict):
            tool.prepare(self.repo, self.package)

    def test_path_escape_and_symlink(self) -> None:
        with self.assertRaises(tool.Conflict):
            tool.safe_path(self.repo, "../outside")
        (self.repo / "alias").symlink_to(self.package, target_is_directory=True)
        with self.assertRaises(tool.Conflict):
            tool.safe_path(self.repo, "alias/result0.md")

    def test_preflight_race(self) -> None:
        edits = tool.prepare(self.repo, self.package)
        (self.repo / "index.md").write_text("concurrent edit")
        with self.assertRaises(tool.Conflict):
            tool.apply(edits)
        self.assertEqual(list((self.repo / "results").iterdir()), [])

    def test_staged_conflict(self) -> None:
        (self.repo / "index.md").write_text("staged other edit")
        subprocess.run(["git", "-C", str(self.repo), "add", "index.md"], check=True)
        (self.repo / "index.md").write_bytes(b"old history\n")
        with self.assertRaises(tool.Conflict):
            tool.prepare(self.repo, self.package)

    def test_rollback_on_write_failure(self) -> None:
        edits = tool.prepare(self.repo, self.package)
        real = tool.replace_bytes
        calls = 0
        def failing(path: Path, data: bytes) -> None:
            nonlocal calls
            calls += 1
            if calls == 2:
                raise OSError("injected failure")
            real(path, data)
        with patch.object(tool, "replace_bytes", side_effect=failing):
            with self.assertRaises(OSError):
                tool.apply(edits)
        self.assertEqual(list((self.repo / "results").iterdir()), [])
        self.assertEqual((self.repo / "index.md").read_bytes(), b"old history\n")


if __name__ == "__main__":
    unittest.main(verbosity=2)
