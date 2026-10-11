"""Check cloud diagnostic receipts without installing or running Lean."""

from __future__ import annotations

import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.lean_cloud_check import MAX_REPORT_BYTES, SOURCE, finalize, initialize, run


class CloudCheckTests(unittest.TestCase):
    def setUp(self) -> None:
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.infra = self.root / "infra"
        self.source = self.root / "source"
        for directory in (self.infra, self.source):
            directory.mkdir()
            subprocess.run(["git", "init", "-q", str(directory)], check=True)
        (self.infra / "lean").mkdir()
        (self.infra / "lean/lean-toolchain").write_text("leanprover/lean4:v4.34.1\n")
        (self.infra / "lean/lake-manifest.json").write_text(
            json.dumps({"packages": [{"name": "mathlib", "rev": "a" * 40}]})
        )
        candidate = self.source / SOURCE
        candidate.parent.mkdir(parents=True)
        self.bytes = b"import Mathlib.Data.Nat.Basic\n-- byte-preserved candidate\n"
        candidate.write_bytes(self.bytes)
        self.sha = self.commit(self.infra)
        self.source_sha = self.commit(self.source)
        self.output = self.root / "report.json"

    @staticmethod
    def commit(root: Path) -> str:
        subprocess.run(["git", "-C", str(root), "add", "."], check=True)
        subprocess.run(
            [
                "git",
                "-C",
                str(root),
                "-c",
                "user.name=Test",
                "-c",
                "user.email=test@example.test",
                "commit",
                "-qm",
                "fixture",
            ],
            check=True,
        )
        return subprocess.run(
            ["git", "-C", str(root), "rev-parse", "HEAD"], check=True, capture_output=True, text=True
        ).stdout.strip()

    def init(self, mode: str = "words") -> dict:
        return initialize(self.infra, self.source, self.output, self.sha, "12", "1", mode)

    @staticmethod
    def fake_command(codes: list[int], stdout: bytes = b"compiler diagnostic\n", stderr: bytes = b""):
        def execute(_argv: list[str], **kwargs: object) -> subprocess.CompletedProcess:
            kwargs["stdout"].write(stdout)
            kwargs["stderr"].write(stderr)
            return subprocess.CompletedProcess(_argv, codes.pop(0))

        return execute

    def test_candidate_copy_and_exact_commands(self) -> None:
        report = self.init()
        self.assertEqual(report["source_commit"], self.source_sha)
        self.assertEqual(len(report["source_blob"]), 40)
        self.assertEqual(report["status"], "setup_pending")
        with patch("tools.lean_cloud_check.execute", side_effect=[0, 0, 0]) as execute:
            report = run(self.infra, self.source, self.output)
        self.assertEqual(report["status"], "passed")
        self.assertEqual(execute.call_args_list[0].args[-1], ["lake", "env", "lean", "--version"])
        self.assertEqual(execute.call_args_list[2].args[-1], ["lake", "env", "lean", "CollatzCandidates/Words.lean"])
        self.assertEqual((self.infra / SOURCE).read_bytes(), self.bytes)
        self.assertEqual((self.source / SOURCE).read_bytes(), self.bytes)

    def test_compile_failure_and_timeout_classification(self) -> None:
        for code, expected in ((1, "failed"), (124, "timeout")):
            self.init()
            with patch("tools.lean_cloud_check.execute", side_effect=[0, 0, code]):
                report = run(self.infra, self.source, self.output)
            self.assertEqual(report["status"], expected)

    def test_resource_failures_are_not_proof_failures(self) -> None:
        for code, reason in ((75, "slots"), (125, "supervisor"), (137, "resource")):
            self.init()
            with patch("tools.lean_cloud_check.execute", side_effect=[0, 0, code]):
                report = run(self.infra, self.source, self.output)
            self.assertEqual(report["status"], "setup_failed")
            self.assertEqual(report["failed_stage"], "compile")
            self.assertEqual(report["failed_exit_code"], code)
            self.assertIn(reason, report["error"])

    def test_cache_failure_and_setup_failure_finalizer(self) -> None:
        self.init()
        self.assertEqual(finalize(self.output)["status"], "setup_failed")
        self.init()
        with patch("tools.lean_cloud_check.execute", return_value=1) as execute:
            self.assertEqual(run(self.infra, self.source, self.output)["status"], "setup_failed")
        self.assertEqual(execute.call_count, 1)
        for codes, stage in (
            ([1], "runtime-version"),
            ([0, 1], "cache"),
            ([124], "runtime-version"),
            ([0, 124], "cache"),
        ):
            self.init()
            with patch("tools.lean_cloud_check.execute", side_effect=codes.copy()):
                report = run(self.infra, self.source, self.output)
            self.assertEqual(report["failed_stage"], stage)
            self.assertEqual(report["status"], "timeout" if codes[-1] == 124 else "setup_failed")

    def test_dirty_or_changed_source_rejected(self) -> None:
        self.init()
        (self.source / SOURCE).write_bytes(b"changed\n")
        with patch("tools.lean_cloud_check.execute") as execute:
            report = run(self.infra, self.source, self.output)
        self.assertEqual(report["status"], "setup_failed")
        execute.assert_not_called()
        self.assertEqual(self.init()["status"], "setup_failed")

    def test_candidate_symlinks_and_size_rejected(self) -> None:
        candidate = self.source / SOURCE
        outside = self.root / "outside.lean"
        outside.write_bytes(self.bytes)
        candidate.unlink()
        candidate.symlink_to(outside)
        report = self.init()
        self.assertEqual(report["status"], "setup_failed")
        self.assertIn("symlinks", report["error"])
        candidate.unlink()
        candidate.write_bytes(b"x" * (256 * 1024 + 1))
        report = self.init()
        self.assertEqual(report["status"], "setup_failed")
        self.assertIn("source limit", report["error"])

    def test_trigger_revision_distinct_from_trusted_infrastructure(self) -> None:
        report = initialize(self.infra, self.source, self.output, "b" * 40, "12", "1", "words")
        self.assertEqual(report["workflow_commit"], "b" * 40)
        self.assertEqual(report["infrastructure_commit"], self.sha)
        self.assertEqual(report["evidence_kind"], "candidate-compiler-feedback")
        with patch("tools.lean_cloud_check.execute", side_effect=[0, 0, 0]):
            self.assertEqual(run(self.infra, self.source, self.output)["status"], "passed")
        self.init()
        (self.infra / "new-trusted-file").write_text("changed infrastructure")
        self.commit(self.infra)
        with patch("tools.lean_cloud_check.execute") as execute:
            self.assertEqual(run(self.infra, self.source, self.output)["status"], "setup_failed")
        execute.assert_not_called()

    def test_full_sha_and_infrastructure_pin_validation(self) -> None:
        with self.assertRaises(ValueError):
            initialize(self.infra, self.source, self.output, "abc", "12", "1", "words")
        self.init()
        (self.infra / "lean/lean-toolchain").write_text("changed")
        self.assertEqual(run(self.infra, self.source, self.output)["status"], "setup_failed")

    def test_smoke_modes_never_copy_candidate(self) -> None:
        for mode in ("smoke-pass", "smoke-fail"):
            self.init(mode)
            with patch("tools.lean_cloud_check.execute", side_effect=[0, 0, 1 if mode == "smoke-fail" else 0]):
                report = run(self.infra, self.source, self.output)
            self.assertEqual(report["target"], "CloudCheckSmoke")
            self.assertFalse((self.infra / SOURCE).exists())
            self.assertEqual((self.source / SOURCE).read_bytes(), self.bytes)

    def test_diagnostics_preserved_with_explicit_truncation(self) -> None:
        from tools.lean_cloud_check import execute

        report = self.init()
        data = b"diagnostic\n" * 20000
        with patch(
            "tools.lean_cloud_check.subprocess.run", side_effect=self.fake_command([1], data, b"stderr evidence")
        ):
            self.assertEqual(execute(self.infra, self.output, report, ["lake", "env", "lean", "test.lean"]), 1)
        self.assertTrue(report["diagnostic_truncated"])
        self.assertIn("truncated", report["commands"][0]["stdout"])
        self.assertIn("stderr evidence", report["commands"][0]["stderr"])
        self.assertIn(data, Path(report["full_log"]).read_bytes())
        self.assertLessEqual(self.output.stat().st_size, MAX_REPORT_BYTES)
        argv = report["commands"][0]["argv"]
        self.assertIn("researcher", argv)
        self.assertIn(str(self.infra), argv)


if __name__ == "__main__":
    unittest.main()
