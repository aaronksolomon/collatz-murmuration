"""Check cloud diagnostic receipts without installing or running Lean."""

from __future__ import annotations

import ast
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.lean_cloud_check import (
    MANIFEST,
    MAX_REPORT_BYTES,
    OWNERS,
    PYTHON_TEST_PROGRAM,
    SOURCE,
    NotReadyError,
    blob_sha,
    cache_roots,
    fetch_peer,
    finalize,
    initialize,
    run,
    validate_plan,
)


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


class TeamCloudCheckTests(CloudCheckTests):
    def write_plan(
        self,
        agent: str = "LCYCLE1",
        files: list[str] | None = None,
        targets: list[str] | None = None,
        dependencies: list[dict] | None = None,
    ) -> dict:
        files = files if files is not None else list(OWNERS[agent])
        targets = (
            targets
            if targets is not None
            else [path.removeprefix("lean/").removesuffix(".lean").replace("/", ".") for path in files]
        )
        dependencies = (
            dependencies if dependencies is not None else [{"agent": "LWORD1", "commit": "c" * 40, "files": [SOURCE]}]
        )
        plan = {"schema_version": 1, "agent": agent, "files": files, "targets": targets, "dependencies": dependencies}
        for path in files:
            candidate = self.source / path
            candidate.parent.mkdir(parents=True, exist_ok=True)
            if path.endswith(".lean"):
                candidate.write_text("import CollatzCandidates.Words\nimport Mathlib.Data.Nat.GCD.Basic\n")
            else:
                candidate.write_text("# original candidate Python\n")
        (self.source / MANIFEST).write_text(json.dumps(plan))
        self.source_sha = self.commit(self.source)
        return plan

    def team_init(self, agent: str = "LCYCLE1") -> dict:
        with patch("tools.lean_cloud_check.fetch_peer", return_value=(self.bytes, blob_sha(self.bytes))):
            return initialize(self.infra, self.source, self.output, self.sha, "12", "1", "candidate", agent)

    def test_workflow_allowlists_match_trusted_registry(self) -> None:
        from tools.lean_cloud_registry import BRANCHES

        root = Path(__file__).resolve().parents[1]
        candidate = (root / ".github/workflows/lean-candidate.yml").read_text()
        publisher = (root / ".github/workflows/lean-candidate-report.yml").read_text()
        branches = ast.literal_eval(re.search(r"branches: (\[.*\])", candidate).group(1))
        options = re.search(r"options: \[(.*?)\]", candidate).group(1).split(", ")
        self.assertEqual(set(branches), set(BRANCHES.values()))
        self.assertEqual(set(options), {agent.lower() for agent in BRANCHES})
        guards = [json.loads(value) for value in re.findall(r"fromJSON\('(\[.*?\])'\)", candidate)]
        ref_guard = next(values for values in guards if values[0].startswith("refs/heads/"))
        self.assertEqual(set(ref_guard), {"refs/heads/" + branch for branch in BRANCHES.values()})
        successor = {agent.lower() for agent, branch in BRANCHES.items() if branch.startswith("lean02/")}
        self.assertTrue(all(set(values) == successor for values in guards if values is not ref_guard))
        publish_guard = json.loads(re.search(r"fromJSON\('(\[.*?\])'\)", publisher).group(1))
        self.assertEqual(set(publish_guard), set(BRANCHES.values()))

    def test_successor_initializes_with_registered_branch(self) -> None:
        self.write_plan("LCYCLE2")
        report = self.team_init("lean02/lcycle2")
        self.assertEqual(report["status"], "setup_pending")
        self.assertEqual(report["agent"], "LCYCLE2")
        self.assertEqual(report["source_branch"], "lean02/lcycle2")
        with self.assertRaises(ValueError):
            self.team_init("lean01/lcycle2")
        with self.assertRaises(ValueError):
            self.team_init("lean02/lcycle1")

    def test_successor_rejects_unowned_source_and_overlapping_providers(self) -> None:
        plan = self.write_plan("LCYCLE2")
        plan["files"].append("lean/CollatzCandidates/Endpoint.lean")
        with self.assertRaises(ValueError):
            validate_plan(plan, "LCYCLE2")
        plan = self.write_plan("LARCH2")
        for provider in ("LCYCLE1", "LCYCLE2"):
            plan["dependencies"].append({"agent": provider, "commit": "d" * 40, "files": list(OWNERS[provider])})
        with self.assertRaises(ValueError):
            validate_plan(plan, "LARCH2")

    def test_successor_dependency_order_ignores_manifest_order(self) -> None:
        from tools.lean_cloud_check import candidate_build_commands

        dependencies = [
            {"agent": agent, "commit": "d" * 40, "files": list(OWNERS[agent])}
            for agent in ("LARCH2", "LCYCLE2", "LWORD1")
        ]
        plan = self.write_plan("LVERIFY2", dependencies=dependencies)
        validate_plan(plan, "LVERIFY2")
        report = self.team_init("LVERIFY2")
        stages = candidate_build_commands(report)
        commands = [command for stage, command in stages if stage == "dependency-build"]
        self.assertEqual(commands[0], ["lake", "build", "+CollatzCandidates.Words"])
        self.assertIn("+CollatzCandidates.Cycles", commands[1])
        self.assertIn("+CollatzCandidates.Endpoint", commands[2])

    def test_team_builds_pinned_dependencies_first(self) -> None:
        plan = self.write_plan()
        report = self.team_init("lcycle1")
        self.assertEqual(report["schema_version"], 2)
        self.assertEqual(report["status"], "setup_pending")
        self.assertEqual(report["manifest_sha256"], hashlib.sha256((self.source / MANIFEST).read_bytes()).hexdigest())
        self.assertEqual(report["dependencies"][0]["commit"], "c" * 40)
        self.assertEqual(report["cache_roots"], ["Mathlib.Data.Nat.Basic", "Mathlib.Data.Nat.GCD.Basic"])
        with patch("tools.lean_cloud_check.execute", return_value=0) as execute:
            report = run(self.infra, self.source, self.output)
        self.assertEqual(report["status"], "passed")
        self.assertEqual(execute.call_args_list[2].args[-1], ["lake", "build", "+CollatzCandidates.Words"])
        self.assertEqual(
            execute.call_args_list[3].args[-1], ["lake", "build", *["+" + target for target in plan["targets"]]]
        )
        self.assertEqual((self.infra / SOURCE).read_bytes(), self.bytes)
        for path in plan["files"]:
            self.assertEqual((self.infra / path).read_bytes(), (self.source / path).read_bytes())

    def test_dependency_failure_distinct_from_owner_failure(self) -> None:
        self.write_plan()
        self.team_init()
        with patch("tools.lean_cloud_check.execute", side_effect=[0, 0, 1]) as execute:
            report = run(self.infra, self.source, self.output)
        self.assertEqual(report["status"], "dependency_failed")
        self.assertEqual(execute.call_count, 3)
        self.team_init()
        with patch("tools.lean_cloud_check.execute", side_effect=[0, 0, 0, 1]):
            report = run(self.infra, self.source, self.output)
        self.assertEqual(report["status"], "failed")

    def test_empty_target_and_missing_owned_file_are_not_ready(self) -> None:
        self.write_plan(files=[], targets=[])
        report = self.team_init()
        self.assertEqual(report["status"], "not_ready")
        self.write_plan()
        (self.source / OWNERS["LCYCLE1"][0]).unlink()
        report = self.team_init()
        self.assertEqual(report["status"], "not_ready")
        with patch("tools.lean_cloud_check.execute") as execute:
            self.assertEqual(run(self.infra, self.source, self.output)["status"], "not_ready")
        execute.assert_not_called()

    def test_rejects_unowned_files_peer_pins_and_duplicate_paths(self) -> None:
        plan = self.write_plan()
        cases = [
            {**plan, "files": [SOURCE]},
            {**plan, "files": plan["files"] * 2},
            {**plan, "targets": ["Collatz"]},
            {**plan, "dependencies": [{"agent": "LCYCLE1", "commit": "c" * 40, "files": [SOURCE]}]},
            {**plan, "dependencies": [{"agent": "OTHER", "commit": "c" * 40, "files": [SOURCE]}]},
            {**plan, "dependencies": [{"agent": "LWORD1", "commit": "short", "files": [SOURCE]}]},
            {**plan, "dependencies": [{"agent": "LWORD1", "commit": "c" * 40, "files": [SOURCE, SOURCE]}]},
            {**plan, "dependencies": [{"agent": "LWORD1", "commit": "c" * 40, "files": ["lean/lakefile.toml"]}]},
        ]
        for case in cases:
            with self.subTest(case=case), self.assertRaises(ValueError):
                validate_plan(case, "LCYCLE1")
        with self.assertRaises(NotReadyError):
            validate_plan({**plan, "dependencies": []}, "LCYCLE1")

    def test_peer_staged_bytes_tampering_rejected_without_fetch_in_run(self) -> None:
        self.write_plan()
        self.team_init()
        (self.output.with_suffix(".inputs") / SOURCE).write_bytes(b"tampered")
        with patch("tools.lean_cloud_check.execute") as execute, patch("tools.lean_cloud_check.fetch_peer") as fetch:
            report = run(self.infra, self.source, self.output)
        self.assertEqual(report["status"], "setup_failed")
        execute.assert_not_called()
        fetch.assert_not_called()

    def test_lcheck_python_executes_before_peer_compilation(self) -> None:
        dependencies = [
            {"agent": "LWORD1", "commit": "c" * 40, "files": [SOURCE]},
            {"agent": "LARCH1", "commit": "d" * 40, "files": ["lean/CollatzCandidates/Profiles.lean"]},
        ]
        files = list(OWNERS["LCHECK1"])
        targets = [
            "python-tests",
            "CollatzCandidates.Validation.WordsFixtures",
            "CollatzCandidates.Validation.ProfileFixtures",
        ]
        self.write_plan("LCHECK1", files, targets, dependencies)
        self.team_init("LCHECK1")
        with patch("tools.lean_cloud_check.execute", side_effect=[0, 0, 0, 1]) as execute:
            report = run(self.infra, self.source, self.output)
        self.assertEqual(report["status"], "dependency_failed")
        self.assertEqual(report["python_tests"]["status"], "passed")
        self.assertEqual(execute.call_args_list[0].kwargs["workdir"], self.infra / "CandidateTools")
        self.assertEqual(
            (self.infra / "CandidateTools/tools/check_acceptance.py").read_bytes(),
            (self.source / "tools/check_acceptance.py").read_bytes(),
        )

    def test_narrow_import_roots_exclude_comments_and_core(self) -> None:
        roots = cache_roots(
            [
                (
                    "example.lean",
                    b"/- import Mathlib /- nested -/ -/\nimport Lean.Elab.Tactic.Omega\n"
                    b"import Init.Data.Nat.Basic\nimport Mathlib.Data.Nat.Basic -- Mathlib.Tactic\n",
                )
            ]
        )
        self.assertEqual(roots, ["Mathlib.Data.Nat.Basic"])
        for umbrella in (b"import Mathlib\n", b"import Mathlib.Tactic\n"):
            with self.assertRaises(ValueError):
                cache_roots([("example.lean", umbrella)])

    def test_python_only_checker_needs_no_lean_dependencies_or_commands(self) -> None:
        self.write_plan(
            "LCHECK1",
            files=["tools/check_acceptance.py", "tests/test_check_acceptance.py"],
            targets=["python-tests"],
            dependencies=[],
        )
        report = self.team_init("LCHECK1")
        self.assertEqual(report["status"], "setup_pending")
        self.assertEqual(report["dependencies"], [])
        self.assertEqual(report["cache_roots"], [])
        with patch("tools.lean_cloud_check.execute", return_value=0) as execute:
            report = run(self.infra, self.source, self.output)
        self.assertEqual(report["status"], "passed")
        self.assertEqual(report["python_tests"]["status"], "passed")
        self.assertEqual(execute.call_count, 1)
        self.assertNotIn("lake", execute.call_args.args[-1])
        self.assertEqual(execute.call_args.kwargs["workdir"], self.infra / "CandidateTools")

    def test_zero_discovered_python_tests_fail(self) -> None:
        self.write_plan(
            "LCHECK1",
            files=["tools/check_acceptance.py", "tests/test_check_acceptance.py"],
            targets=["python-tests"],
            dependencies=[],
        )
        self.team_init("LCHECK1")
        # Execute the trusted test program itself; the platform sandbox blocks ps
        # used by the RSS supervisor, whose limits are verified separately.
        result = subprocess.run(
            [sys.executable, "-c", PYTHON_TEST_PROGRAM],
            cwd=self.source,
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("zero tests", result.stderr)
        with patch("tools.lean_cloud_check.execute", return_value=result.returncode) as execute:
            report = run(self.infra, self.source, self.output)
        self.assertEqual(report["status"], "failed")
        self.assertEqual(report["failed_stage"], "python-tests")
        self.assertEqual(execute.call_count, 1)
        self.assertEqual(execute.call_args.args[-1], [sys.executable, "-c", PYTHON_TEST_PROGRAM])

    def test_optional_cycle_dependencies_build_in_topological_order(self) -> None:
        from tools.lean_cloud_check import candidate_build_commands

        word = {"agent": "LWORD1", "commit": "a" * 40, "files": [SOURCE]}
        cycle = {"agent": "LCYCLE1", "commit": "b" * 40, "files": list(OWNERS["LCYCLE1"])}
        arch = {"agent": "LARCH1", "commit": "c" * 40, "files": list(OWNERS["LARCH1"])}
        reuse = {"agent": "LREUSE1", "commit": "d" * 40, "files": ["lean/CollatzCandidates/Incoming.lean"]}
        plan = self.write_plan("LARCH1", dependencies=[cycle, word])
        validate_plan(plan, "LARCH1")
        plan = self.write_plan(
            "LCHECK1", files=list(OWNERS["LCHECK1"]), targets=["python-tests"], dependencies=[reuse, arch, cycle, word]
        )
        validate_plan(plan, "LCHECK1")
        report = {
            "cache_roots": [],
            "targets": plan["targets"],
            "source_files": [{"path": path} for path in plan["files"]],
            "dependencies": [
                {**dependency, "files": [{"path": path} for path in dependency["files"]]}
                for dependency in plan["dependencies"]
            ],
        }
        commands = candidate_build_commands(report)
        builds = [command for stage, command in commands if stage == "dependency-build"]
        self.assertEqual(
            builds,
            [
                ["lake", "build", "+CollatzCandidates.Words"],
                ["lake", "build", "+CollatzCandidates.Cycles", "+CollatzCandidates.Rooting"],
                [
                    "lake",
                    "build",
                    "+CollatzCandidates.Profiles",
                    "+CollatzCandidates.Quotient",
                    "+CollatzCandidates.Endpoint",
                ],
                [
                    "lake",
                    "build",
                    "+CollatzCandidates.Incoming",
                ],
            ],
        )

    def test_fetch_peer_authenticates_pinned_contents_without_logging_credentials(self) -> None:
        import base64
        import io
        from urllib.error import HTTPError

        payload = json.dumps(
            {
                "type": "file",
                "path": SOURCE,
                "encoding": "base64",
                "content": base64.b64encode(self.bytes).decode(),
                "sha": blob_sha(self.bytes),
            }
        ).encode()
        with (
            patch.dict(os.environ, {"GH_TOKEN": "test-secret"}),
            patch("tools.lean_cloud_check.urllib.request.urlopen", return_value=io.BytesIO(payload)) as request,
        ):
            self.assertEqual(fetch_peer("owner/repo", "c" * 40, SOURCE), (self.bytes, blob_sha(self.bytes)))
        self.assertEqual(
            request.call_args.args[0].full_url,
            f"https://api.github.com/repos/owner/repo/contents/{SOURCE}?ref=" + "c" * 40,
        )
        for code, exception in ((404, NotReadyError), (403, ValueError)):
            with (
                patch.dict(os.environ, {"GH_TOKEN": "test-secret"}),
                patch(
                    "tools.lean_cloud_check.urllib.request.urlopen",
                    side_effect=HTTPError("url", code, "test-secret", {}, None),
                ),
                self.assertRaises(exception) as caught,
            ):
                fetch_peer("owner/repo", "c" * 40, SOURCE)
            self.assertNotIn("test-secret", str(caught.exception))

    def test_import_modifiers_and_legacy_modes_have_clear_identity(self) -> None:
        roots = cache_roots([("example.lean", b"public import Mathlib.Data.Nat.Basic\nmeta import Lean\n")])
        self.assertEqual(roots, ["Mathlib.Data.Nat.Basic"])
        for mode in ("words", "smoke-pass", "smoke-fail"):
            with self.assertRaises(ValueError):
                initialize(self.infra, self.source, self.output, self.sha, "12", "1", mode, "LCYCLE1")
        self.write_plan()
        self.assertEqual(self.team_init("LEAN01/LCYCLE1")["agent"], "LCYCLE1")

    def test_execute_does_not_inherit_tokens(self) -> None:
        from tools.lean_cloud_check import execute

        report = self.init()
        with (
            patch.dict(os.environ, {"GH_TOKEN": "sensitive", "GITHUB_TOKEN": "sensitive"}),
            patch("tools.lean_cloud_check.subprocess.run", side_effect=self.fake_command([0])) as process,
        ):
            execute(self.infra, self.output, report, ["lake", "env", "lean", "--version"])
        environment = process.call_args.kwargs["env"]
        self.assertNotIn("GH_TOKEN", environment)
        self.assertNotIn("GITHUB_TOKEN", environment)
        self.assertNotIn("sensitive", self.output.read_text())


if __name__ == "__main__":
    unittest.main()
