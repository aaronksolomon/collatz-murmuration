"""Independent metadata/evidence tests for the LCHECK1 candidate checker.

Run with stdlib unittest or directly.  These tests never launch Lean, Lake,
LeanChecker, or the bounded runner.  The end-to-end fixture uses a temporary
local Git repository, opaque artifact bytes, and explicitly synthetic recorded
receipts.  It tests evidence accounting, never mathematical correctness.
"""

from __future__ import annotations

import contextlib
import copy
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest import mock


sys.dont_write_bytecode = True
TOOL_PATH = Path(__file__).resolve().parents[1] / "tools/check_acceptance.py"
SPEC = importlib.util.spec_from_file_location("lcheck1_candidate_acceptance", TOOL_PATH)
assert SPEC is not None and SPEC.loader is not None
checker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)

PIN = "1234567890abcdef1234567890abcdef12345678"
REQUEST_ID = "fedcba9876543210fedcba9876543210"
MARKER = "LCHECK1-AUDIT-V1 "


def entry(declaration="Endpoint.rule", module="Collatz.Core", status="accepted"):
    return {
        "source": {"path": "docs/source.md", "revision": PIN, "result_id": "SYNTHETIC-ONLY"},
        "declaration": declaration,
        "module": module,
        "lean_revision": PIN,
        "proof_status": "proved",
        "semantic_review": None,
        "proof_check": None,
        "adoption_status": status,
        "freshness": "current",
        "unresolved_premises": [],
    }


def request(entries=None):
    return {
        "schema_version": 1,
        "request_id": REQUEST_ID,
        "created_unix": 1000.0,
        "repository": "/synthetic/repository",
        "coordinator_root": "/synthetic/coordinator",
        "role": "integrator",
        "entries": [entry()] if entries is None else entries,
        "inner_commands": {
            "build": ["/synthetic/lake", "build", "Collatz"],
            "audit": ["/synthetic/lake", "env", "lean", "/synthetic/Audit.lean"],
            "replay": ["/synthetic/lake", "env", "leanchecker", "-v", "Collatz"],
        },
    }


def report(req=None):
    req = request() if req is None else req
    return {
        "schema_version": 1,
        "request_id": req["request_id"],
        "imported_modules": ["Lean", "Collatz.Core", "Collatz"],
        "project_modules": [
            {"name": "Collatz", "is_module": False,
             "olean": ".lake/build/lib/lean/Collatz.olean", "declaration_count": 0},
            {"name": "Collatz.Core", "is_module": True,
             "olean": ".lake/build/lib/lean/Collatz/Core.olean", "declaration_count": 2},
        ],
        "declarations": [
            {"name": req["entries"][0]["declaration"], "module": "Collatz.Core", "axioms": []},
            {"name": "_private.Foreign.0.helper", "module": "Collatz.Core", "axioms": ["propext"]},
        ],
    }


def log_for(value):
    return "unrelated diagnostic\n" + MARKER + json.dumps(value) + "\n"


def recorded_receipt(req, stage, started=1001.0):
    return {
        "command": copy.deepcopy(req["inner_commands"][stage]),
        "root": req["coordinator_root"],
        "workdir": str(Path(req["repository"]) / "lean"),
        "role": "integrator",
        "timeout_seconds": 1800,
        "rss_limit_mib": 6144,
        "exit_code": 0,
        "reason": "completed",
        "slot": 0,
        "started_unix": started,
        "elapsed_seconds": 1.0,
    }


def put(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(content, bytes):
        path.write_bytes(content)
    else:
        path.write_text(content, encoding="utf-8")
    return path


def put_json(path, value):
    return put(path, json.dumps(value, indent=2) + "\n")


class SelectionTests(unittest.TestCase):
    def test_zero_research_coverage_is_not_success(self):
        for results in ([], [entry(status="candidate")]):
            with self.subTest(results=results), self.assertRaises(ValueError):
                checker.select_entries({"schema_version": 1, "results": results}, [])

    def test_explicit_proposal_does_not_rewrite_adoption(self):
        proposed = entry(status="candidate")
        crosswalk = {"schema_version": 1, "results": [proposed]}
        before = copy.deepcopy(crosswalk)
        selected = checker.select_entries(crosswalk, [proposed["declaration"]])
        self.assertEqual([row["declaration"] for row in selected], ["Endpoint.rule"])
        self.assertEqual(selected[0]["adoption_status"], "candidate")
        self.assertEqual(crosswalk, before)

    def test_all_adopted_entries_are_selected_with_or_without_proposals(self):
        rows = [entry("Zeta.adopted"), entry("Alpha.adopted"),
                entry("Beta.proposed", status="candidate"), entry("Gamma.unselected", status="candidate")]
        crosswalk = {"schema_version": 1, "results": rows}
        self.assertEqual(
            {item["declaration"] for item in checker.select_entries(crosswalk, [])},
            {"Zeta.adopted", "Alpha.adopted"},
        )
        self.assertEqual(
            {item["declaration"] for item in checker.select_entries(crosswalk, ["Beta.proposed"])},
            {"Zeta.adopted", "Alpha.adopted", "Beta.proposed"},
        )

    def test_proposal_must_exist_and_be_a_completed_staged_proof(self):
        for changes, proposed in (({}, ["Missing.result"]),
                                  ({"proof_status": "in-progress"}, ["Endpoint.rule"]),
                                  ({"module": "CollatzCandidates.Core"}, ["Endpoint.rule"]),
                                  ({"lean_revision": "123abc"}, ["Endpoint.rule"])):
            row = entry(status="candidate")
            row.update(changes)
            with self.subTest(changes=changes, proposed=proposed), self.assertRaises(ValueError):
                checker.select_entries({"schema_version": 1, "results": [row]}, proposed)

    def test_duplicate_declaration_does_not_hide_an_adopted_entry(self):
        with self.assertRaises(ValueError):
            checker.select_entries({"schema_version": 1, "results": [entry(), entry(status="candidate")]}, [])

    def test_generated_probe_uses_only_the_accepted_root_for_project_imports(self):
        text = checker.render_probe([entry(module="Collatz.SomeDeep.Module")], REQUEST_ID)
        imports = [line.strip() for line in text.splitlines() if line.strip().startswith("import ")]
        self.assertIn("import Collatz", imports)
        self.assertNotIn("import Collatz.SomeDeep.Module", imports)
        self.assertFalse(any(line.startswith("import CollatzCandidates") for line in imports))


class RequestPlanMetadataTests(unittest.TestCase):
    """The recorded plan has a fixed command grammar before any evidence is read."""

    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="lcheck1-plan-")
        self.addCleanup(self.temporary.cleanup)
        base = Path(self.temporary.name)
        self.root, coordinator = base / "repository", base / "coordinator"
        self.root.mkdir()
        put(self.root / "lean/lean-toolchain", "leanprover/lean4:v4.34.1\n")
        put_json(self.root / "lean/lake-manifest.json", {"packages": [
            {"name": "mathlib", "rev": "d13f23b723b8a846827a245b89c10fc7d3f11612"},
        ]})
        runner = put(coordinator / "tools/run_lean_command.py", "# Never executed.\n")
        probe = put(base / "evidence/AcceptedAudit.lean", "-- Never elaborated.\n")
        lake = str(put(base / "DO_NOT_EXECUTE_lake", "# Never executed.\n"))
        self.req = request()
        self.req.update(repository=str(self.root), coordinator_root=str(coordinator),
                        probe=str(probe), declared_toolchain="leanprover/lean4:v4.34.1",
                        declared_mathlib_revision="d13f23b723b8a846827a245b89c10fc7d3f11612")
        self.req["inner_commands"] = {
            "build": [lake, "build", "Collatz"],
            "audit": [lake, "env", "lean", str(probe)],
            "replay": [lake, "env", "leanchecker", "-v", "Collatz"],
        }
        prefix = [sys.executable, str(runner), "--root", str(coordinator),
                  "--workdir", str(self.root / "lean"), "--role", "integrator", "--"]
        self.req["bounded_commands"] = {
            stage: prefix + command for stage, command in self.req["inner_commands"].items()
        }

    def test_valid_plan_accepts_both_recorded_resource_roles(self):
        for role in ("integrator", "researcher"):
            with self.subTest(role=role):
                planned = copy.deepcopy(self.req)
                planned["role"] = role
                for command in planned["bounded_commands"].values():
                    command[7] = role
                self.assertEqual(checker.validate_request_plan(planned), self.root)

    def test_request_and_schema_types_are_checked_before_paths(self):
        for malformed in (None, [], "request", 1):
            with self.subTest(request=malformed), self.assertRaises(ValueError):
                checker.validate_request_plan(malformed)
        for version in (None, True, "1", 0, 2):
            malformed = copy.deepcopy(self.req)
            malformed["schema_version"] = version
            with self.subTest(schema=version), self.assertRaises(ValueError):
                checker.validate_request_plan(malformed)

    def test_request_id_is_a_lowercase_hex_identifier(self):
        for identifier in (None, [], 7, "", "a" * 31, "g" * 32, "A" * 32):
            malformed = copy.deepcopy(self.req)
            malformed["request_id"] = identifier
            with self.subTest(request_id=identifier), self.assertRaises(ValueError):
                checker.validate_request_plan(malformed)

    def test_role_must_name_an_existing_resource_allowance(self):
        for role in (None, [], True, "", "unbounded"):
            malformed = copy.deepcopy(self.req)
            malformed["role"] = role
            with self.subTest(role=role), self.assertRaises(ValueError):
                checker.validate_request_plan(malformed)

    def test_creation_time_is_finite_and_nonnegative(self):
        for value in (None, True, "1000", -1, float("inf"), float("nan")):
            malformed = copy.deepcopy(self.req)
            malformed["created_unix"] = value
            with self.subTest(created_unix=value), self.assertRaises(ValueError):
                checker.validate_request_plan(malformed)

    def test_repository_coordinator_and_probe_require_absolute_paths(self):
        for field in ("repository", "coordinator_root", "probe"):
            for value in (None, 7, "relative/path"):
                malformed = copy.deepcopy(self.req)
                malformed[field] = value
                with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                    checker.validate_request_plan(malformed)

    def test_executable_paths_cannot_be_relative_even_when_the_plan_agrees(self):
        relative_lake = copy.deepcopy(self.req)
        for stage, command in relative_lake["inner_commands"].items():
            command[0] = "lake"
            relative_lake["bounded_commands"][stage][9] = "lake"
        relative_python = copy.deepcopy(self.req)
        for command in relative_python["bounded_commands"].values():
            command[0] = "python3"
        for malformed in (relative_lake, relative_python):
            with self.subTest(plan=malformed), self.assertRaises(ValueError):
                checker.validate_request_plan(malformed)


class AuditReportTests(unittest.TestCase):
    def setUp(self):
        self.req = request()
        self.good = report(self.req)

    def parse(self, value):
        return checker.parse_report(log_for(value), self.req)

    def test_valid_report_counts_every_project_declaration(self):
        parsed = self.parse(self.good)
        self.assertEqual(len(parsed["declarations"]), 2)
        self.assertEqual(sum(row["declaration_count"] for row in parsed["project_modules"]), 2)

    def test_missing_result_is_rejected_even_when_axiom_audit_is_empty(self):
        self.good["declarations"] = []
        for module in self.good["project_modules"]:
            module["declaration_count"] = 0
        with self.assertRaises(ValueError):
            self.parse(self.good)

    def test_second_adopted_entry_cannot_be_omitted_from_a_valid_first_audit(self):
        self.req["entries"].append(entry("Endpoint.also_adopted"))
        with self.assertRaises(ValueError):
            self.parse(self.good)

    def test_actual_origin_must_match_the_recorded_module(self):
        self.good["declarations"][0]["module"] = "Collatz"
        self.good["project_modules"][0]["declaration_count"] = 1
        self.good["project_modules"][1]["declaration_count"] = 1
        with self.assertRaises(ValueError):
            self.parse(self.good)

    def test_transitive_candidate_import_is_rejected(self):
        self.good["imported_modules"].insert(0, "CollatzCandidates.Hidden.Deep")
        with self.assertRaises(ValueError):
            self.parse(self.good)

    def test_unselected_private_helper_is_subject_to_transitive_axiom_audit(self):
        for forbidden in ("sorryAx", "Local.extraAssumption"):
            bad = copy.deepcopy(self.good)
            bad["declarations"][1]["axioms"].append(forbidden)
            with self.subTest(axiom=forbidden), self.assertRaises(ValueError):
                self.parse(bad)

    def test_all_three_standard_axioms_remain_allowed(self):
        self.good["declarations"][1]["axioms"] = ["propext", "Classical.choice", "Quot.sound"]
        self.parse(self.good)

    def test_project_origin_is_independent_of_declaration_namespace(self):
        self.req["entries"][0]["declaration"] = "Nat.foreign_namespace_endpoint"
        self.good["declarations"][0]["name"] = "Nat.foreign_namespace_endpoint"
        self.parse(self.good)

    def test_project_namespace_does_not_substitute_for_project_origin(self):
        self.good["declarations"][0]["name"] = "Collatz.looks_local"
        self.good["declarations"][0]["module"] = "Mathlib.FakeOrigin"
        with self.assertRaises(ValueError):
            self.parse(self.good)

    def test_coverage_must_include_all_module_constants(self):
        self.good["project_modules"][1]["declaration_count"] = 3
        with self.assertRaises(ValueError):
            self.parse(self.good)

    def test_coverage_count_cannot_be_a_boolean(self):
        self.good["project_modules"][0]["declaration_count"] = False
        with self.assertRaises(ValueError):
            self.parse(self.good)

    def test_ambiguous_duplicate_declaration_is_rejected(self):
        self.good["declarations"].append(copy.deepcopy(self.good["declarations"][0]))
        self.good["project_modules"][1]["declaration_count"] = 3
        with self.assertRaises(ValueError):
            self.parse(self.good)

    def test_declared_project_closure_cannot_omit_an_imported_module(self):
        self.good["imported_modules"].insert(0, "Collatz.Unreported")
        with self.assertRaises(ValueError):
            self.parse(self.good)

    def test_missing_duplicate_or_broken_marker_is_rejected(self):
        good_log = log_for(self.good)
        for text in ("no machine evidence", good_log + good_log, MARKER + "{broken-json}\n"):
            with self.subTest(log=text), self.assertRaises(ValueError):
                checker.parse_report(text, self.req)

    def test_json_report_must_be_an_object(self):
        for malformed in ([], None, "not an object", 42):
            with self.subTest(report=malformed), self.assertRaises(ValueError):
                self.parse(malformed)

    def test_wrong_schema_or_old_request_is_rejected(self):
        for changes in ({"schema_version": 0}, {"schema_version": True},
                        {"request_id": "0" * 32}, {"request_id": None}):
            bad = copy.deepcopy(self.good)
            bad.update(changes)
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.parse(bad)


class RunnerReceiptTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(prefix="lcheck1-receipts-")
        self.addCleanup(self.directory.cleanup)
        self.path = Path(self.directory.name) / "receipt.json"
        self.req = request()

    def read(self, record, stage="replay"):
        put_json(self.path, record)
        return checker.receipt(self.req, self.path, stage)

    def test_successful_recorded_receipt_is_accepted(self):
        record = recorded_receipt(self.req, "replay")
        self.assertEqual(self.read(record), record)

    def test_failure_timeout_and_invalid_slot_are_rejected(self):
        for changes in ({"exit_code": 1}, {"exit_code": True}, {"reason": "timeout"},
                        {"slot": -1}, {"slot": 2}, {"slot": True}):
            bad = recorded_receipt(self.req, "replay")
            bad.update(changes)
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.read(bad)

    def test_stale_receipt_is_rejected(self):
        with self.assertRaises(ValueError):
            self.read(recorded_receipt(self.req, "replay", started=999.0))

    def test_wrong_worktree_coordinator_and_resource_allowance_are_rejected(self):
        for changes in ({"root": "/another/coordinator"}, {"workdir": "/another/repository/lean"},
                        {"role": "researcher"}, {"timeout_seconds": 600}, {"rss_limit_mib": 4096}):
            bad = recorded_receipt(self.req, "replay")
            bad.update(changes)
            with self.subTest(changes=changes), self.assertRaises(ValueError):
                self.read(bad)

    def test_wrong_command_and_fresh_mode_cannot_replace_the_planned_replay(self):
        for command in (["/synthetic/lake", "build", "Collatz"],
                        ["/synthetic/lake", "env", "leanchecker", "--fresh", "-v", "Collatz"],
                        ["/synthetic/lake", "env", "leanchecker", "-v", "Collatz.Core"]):
            bad = recorded_receipt(self.req, "replay")
            bad["command"] = command
            with self.subTest(command=command), self.assertRaises(ValueError):
                self.read(bad)

    def test_negative_recorded_duration_is_rejected(self):
        bad = recorded_receipt(self.req, "replay")
        bad["elapsed_seconds"] = -1
        with self.assertRaises(ValueError):
            self.read(bad)

    def test_nonfinite_times_and_boolean_durations_are_rejected(self):
        for field, value in (("started_unix", float("inf")), ("started_unix", float("nan")),
                             ("elapsed_seconds", float("inf")), ("elapsed_seconds", True)):
            bad = recorded_receipt(self.req, "replay")
            bad[field] = value
            with self.subTest(field=field, value=value), self.assertRaises(ValueError):
                self.read(bad)

    def test_receipt_json_must_be_an_object(self):
        for malformed in (None, [], "not a receipt"):
            with self.subTest(record=malformed), self.assertRaises(ValueError):
                self.read(malformed)


class ReplayScopeTests(unittest.TestCase):
    def setUp(self):
        self.report = report()

    def test_complete_project_closure_is_required_and_sufficient(self):
        self.assertEqual(
            checker.validate_replay("replaying Collatz.Core\nreplaying Collatz\n", self.report),
            ["Collatz", "Collatz.Core"],
        )

    def test_root_only_replay_is_not_full_closure(self):
        with self.assertRaises(ValueError):
            checker.validate_replay("replaying Collatz\n", self.report)

    def test_fresh_log_is_rejected_even_if_normal_lines_are_also_present(self):
        for text in ("replaying Collatz.Core with --fresh\nreplaying Collatz\n",
                     "replaying Collatz.Core\nreplaying Collatz\nreplaying Collatz.Core with --fresh\n"):
            with self.subTest(log=text), self.assertRaises(ValueError):
                checker.validate_replay(text, self.report)

    def test_external_scope_cannot_be_misreported_as_project_scoped_replay(self):
        with self.assertRaises(ValueError):
            checker.validate_replay("replaying Collatz.Core\nreplaying Collatz\nreplaying Mathlib\n", self.report)

    def test_unreported_project_module_cannot_be_added_to_replay_scope(self):
        with self.assertRaises(ValueError):
            checker.validate_replay("replaying Collatz.Core\nreplaying Collatz\nreplaying Collatz.Extra\n", self.report)


class ProofArtifactTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(prefix="lcheck1-artifacts-")
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.report = report()
        self.files = [
            self.root / "lean/.lake/build/lib/lean/Collatz.olean",
            self.root / "lean/.lake/build/lib/lean/Collatz/Core.olean",
            self.root / "lean/.lake/build/lib/lean/Collatz/Core.olean.server",
            self.root / "lean/.lake/build/lib/lean/Collatz/Core.olean.private",
        ]
        for path in self.files:
            put(path, b"opaque synthetic fixture; never a Lean artifact\n")

    def test_package_relative_artifact_paths_are_resolved_and_all_parts_hashed(self):
        captured = checker.artifact_snapshot(self.report, self.root)
        self.assertEqual(set(captured), {str(path.resolve()) for path in self.files})
        for path in self.files:
            self.assertEqual(captured[str(path.resolve())], hashlib.sha256(path.read_bytes()).hexdigest())

    def test_module_server_and_private_parts_are_both_required(self):
        for suffix in (".server", ".private"):
            path = Path(str(self.files[1]) + suffix)
            original = path.read_bytes()
            path.unlink()
            try:
                with self.subTest(part=suffix), self.assertRaises((ValueError, OSError)):
                    checker.artifact_snapshot(self.report, self.root)
            finally:
                path.write_bytes(original)

    def test_artifact_from_another_worktree_is_rejected(self):
        foreign = put(self.root / "other-worktree/Collatz.olean", b"foreign artifact")
        self.report["project_modules"][0]["olean"] = str(foreign)
        with self.assertRaises(ValueError):
            checker.artifact_snapshot(self.report, self.root)

    def test_relative_path_to_the_wrong_existing_module_is_rejected(self):
        self.report["project_modules"][0]["olean"] = ".lake/build/lib/lean/Collatz/Core.olean"
        with self.assertRaises(ValueError):
            checker.artifact_snapshot(self.report, self.root)

    def test_build_directory_cannot_be_symlinked_outside_the_worktree(self):
        with tempfile.TemporaryDirectory(prefix="lcheck1-external-build-") as external:
            build = self.root / "lean/.lake/build"
            moved = Path(external) / "build"
            build.rename(moved)
            build.symlink_to(moved, target_is_directory=True)
            for inspect in (lambda: checker.artifact_snapshot(self.report, self.root),
                            lambda: checker.compiled_project_snapshot(self.root)):
                with self.subTest(inspect=inspect), self.assertRaises(ValueError):
                    inspect()

    def test_private_proof_part_cannot_escape_through_a_symlink(self):
        with tempfile.TemporaryDirectory(prefix="lcheck1-external-private-") as external:
            foreign = put(Path(external) / "foreign.private", b"foreign private proof bytes")
            private = self.files[-1]
            private.unlink()
            private.symlink_to(foreign)
            for inspect in (lambda: checker.artifact_snapshot(self.report, self.root),
                            lambda: checker.compiled_project_snapshot(self.root)):
                with self.subTest(inspect=inspect), self.assertRaises(ValueError):
                    inspect()

    def test_nonmodule_root_cannot_retain_stale_module_system_sidecars(self):
        put(Path(str(self.files[0]) + ".private"), b"stale sidecar")
        with self.assertRaises(ValueError):
            checker.artifact_snapshot(self.report, self.root)

    def test_pre_audit_inventory_does_not_silently_drop_unreported_project_artifacts(self):
        extra = put(self.root / "lean/.lake/build/lib/lean/Collatz/Unreported.olean", b"extra project bytes")
        inventory = checker.compiled_project_snapshot(self.root)
        self.assertEqual(set(inventory), {str(path.resolve()) for path in [*self.files, extra]})

    def test_normal_lake_hash_sidecars_are_not_misidentified_as_proof_parts(self):
        for path in self.files:
            put(Path(str(path) + ".hash"), "synthetic Lake hash sidecar\n")
        inventory = checker.compiled_project_snapshot(self.root)
        self.assertEqual(set(inventory), {str(path.resolve()) for path in self.files})


@unittest.skipUnless(shutil.which("git"), "local Git is needed for the synthetic evidence fixture")
class SyntheticWorkflowTests(unittest.TestCase):
    def test_prepare_capture_check_with_synthetic_evidence_and_no_lean_execution(self):
        with tempfile.TemporaryDirectory(prefix="lcheck1-workflow-") as directory:
            base = Path(directory)
            root, coordinator, out = base / "repository", base / "coordinator", base / "evidence"
            root.mkdir()
            lake = put(base / "DO_NOT_EXECUTE_lake", "raise RuntimeError('Lake must never execute in this test')\n")
            put(coordinator / "tools/run_lean_command.py", "raise RuntimeError('Runner must never execute in this test')\n")
            scaffold = put(root / "tools/check_lean_scaffold.py",
                           "# Synthetic structural stub; no Lean or real validation.\nprint('synthetic fixture only')\n")
            put(root / "lean/Collatz.lean", "-- Synthetic input, never elaborated.\nimport Collatz.Core\n")
            put(root / "lean/Collatz/Core.lean", "-- Synthetic source bytes only; never elaborated.\n")
            put(root / "lean/CollatzCandidates.lean", "-- Synthetic candidate root.\n")
            put(root / "lean/lean-toolchain", "leanprover/lean4:v4.34.1\n")
            put(root / "lean/lakefile.toml",
                'name = "synthetic"\ndefaultTargets = ["Collatz"]\n'
                '[[lean_lib]]\nname = "Collatz"\n[[lean_lib]]\nname = "CollatzCandidates"\n')
            put_json(root / "lean/lake-manifest.json", {"packages": [
                {"name": "mathlib", "rev": "d13f23b723b8a846827a245b89c10fc7d3f11612"},
            ]})
            put(root / "docs/source.md", "Synthetic source fixture; no theorem or proof claim.\n")
            put(root / "docs/proof.md", "Synthetic proof receipt placeholder; no Lean execution.\n")
            put(root / "docs/review.md", "Synthetic semantic receipt placeholder; no actual review.\n")
            put_json(root / "lean/crosswalk.json", {"schema_version": 1, "results": []})

            def local_git(*args):
                return subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True,
                                      timeout=5).stdout.decode().strip()

            local_git("init", "--quiet")
            local_git("config", "user.name", "Synthetic Fixture")
            local_git("config", "user.email", "synthetic@example.invalid")
            local_git("add", ".")
            local_git("-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", "commit", "--quiet", "-m", "synthetic seed")
            historical_revision = local_git("rev-parse", "HEAD")
            candidate = entry(status="candidate")
            candidate["source"]["revision"] = historical_revision
            candidate["lean_revision"] = historical_revision
            candidate["proof_check"] = {"revision": historical_revision, "receipt": "docs/proof.md"}
            candidate["semantic_review"] = {"revision": historical_revision, "receipt": "docs/review.md",
                                            "reviewer": "SYNTHETIC-REVIEWER"}
            adopted = copy.deepcopy(candidate)
            adopted["declaration"] = "Retained.adopted"
            adopted["adoption_status"] = "accepted"
            crosswalk = {"schema_version": 1, "results": [candidate, adopted]}
            put_json(root / "lean/crosswalk.json", crosswalk)
            local_git("add", "lean/crosswalk.json")
            local_git("-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null", "commit", "--quiet", "-m", "record synthetic candidate")
            run_revision = local_git("rev-parse", "HEAD")

            actual_run = subprocess.run
            observed_commands = []

            def forbid_lean_and_runner(command, *args, **kwargs):
                observed_commands.append([str(part) for part in command])
                allowed_git = command[0] == "git"
                allowed_scaffold = command[:2] == [sys.executable, str(scaffold)]
                self.assertTrue(allowed_git or allowed_scaffold, f"unexpected process launch: {command}")
                return actual_run(command, *args, **kwargs)

            def invoke(arguments, now):
                stdout, stderr = io.StringIO(), io.StringIO()
                with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr), \
                     mock.patch.object(checker.subprocess, "run", side_effect=forbid_lean_and_runner), \
                     mock.patch.object(checker.time, "time", return_value=now):
                    code = checker.main(arguments)
                return code, stdout.getvalue(), stderr.getvalue()

            code, _, error = invoke([
                "prepare", "--repo", str(root), "--coordinator-root", str(coordinator),
                "--out", str(out), "--lake", str(lake), "--python", sys.executable,
                "--role", "integrator", "--proposed", "Endpoint.rule",
            ], 1000.0)
            self.assertEqual(code, 0, error)
            req_path = out / "request.json"
            req = json.loads(req_path.read_text())
            self.assertEqual(req["run_revision"], run_revision)
            self.assertEqual(req["entries"][0]["adoption_status"], "candidate")
            self.assertEqual(req["inner_commands"], {
                "build": [str(lake), "build", "Collatz"],
                "audit": [str(lake), "env", "lean", str(out / "CollatzCandidates/Validation/AcceptedAudit.lean")],
                "replay": [str(lake), "env", "leanchecker", "-v", "Collatz"],
            })

            audit_report = report(req)
            audit_report["declarations"][1]["name"] = "Retained.adopted"
            artifact_paths = []
            for module in audit_report["project_modules"]:
                part = root / "lean" / module["olean"]
                for suffix in (("", ".server", ".private") if module["is_module"] else ("",)):
                    artifact_paths.append(put(Path(str(part) + suffix), b"synthetic proof bytes, never compiled\n"))
            build_receipt = put_json(out / "build.json", recorded_receipt(req, "build", started=1001.0))
            snapshot_path = out / "artifact-snapshot.json"
            base_args = ["--request", str(req_path), "--build-receipt", str(build_receipt)]
            common = [*base_args,
                      "--snapshot", str(snapshot_path)]

            with self.subTest(case="capture before completed build"):
                premature = out / "premature-capture-must-not-exist.json"
                code, _, _ = invoke(["capture", *base_args, "--snapshot", str(premature)], 1001.5)
                self.assertEqual(code, 1)
                self.assertFalse(premature.exists())

            code, _, error = invoke(["capture", *common], 1003.0)
            self.assertEqual(code, 0, error)
            self.assertEqual(len(json.loads(snapshot_path.read_text())["artifacts"]), 4)

            audit_log = put(out / "audit.log", log_for(audit_report))
            audit_receipt = put_json(out / "audit.json", recorded_receipt(req, "audit", started=1004.0))
            replay_receipt = put_json(out / "replay.json", recorded_receipt(req, "replay", started=1006.0))
            replay_log = put(out / "replay.log", "replaying Collatz.Core\nreplaying Collatz\n")
            result_path = out / "result.json"
            replay_args = ["--audit-receipt", str(audit_receipt), "--audit-log", str(audit_log),
                           "--replay-receipt", str(replay_receipt), "--replay-log", str(replay_log)]
            code, _, error = invoke(["check", *common, *replay_args, "--result", str(result_path)], 1008.0)
            self.assertEqual(code, 0, error)
            result = json.loads(result_path.read_text())
            self.assertEqual(result["selected_declarations"], 2)
            self.assertEqual(result["audited_project_declarations"], 2)
            self.assertEqual(result["replayed_modules"], ["Collatz", "Collatz.Core"])
            self.assertIn("acceptance pending", result["status"])
            self.assertTrue(result["pending_external_gates"])
            self.assertEqual(result["entries"][0]["adoption_status"], "candidate")
            self.assertEqual(json.loads((root / "lean/crosswalk.json").read_text()), crosswalk)

            evidence_paths = {"request": req_path, "snapshot": snapshot_path, "build_receipt": build_receipt,
                              "audit_receipt": audit_receipt, "audit_log": audit_log,
                              "replay_receipt": replay_receipt, "replay_log": replay_log}
            self.assertEqual(set(result["evidence_sha256"]), set(evidence_paths))
            for label, path in evidence_paths.items():
                self.assertEqual(result["evidence_sha256"][label], {
                    "path": str(path.resolve()), "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
                })
            self.assertEqual(result["tool_sha256"], hashlib.sha256(TOOL_PATH.read_bytes()).hexdigest())

            def rejected_check(label, snapshot=snapshot_path):
                rejected_result = out / (label + "-must-not-exist.json")
                code, _, error = invoke([
                    "check", *base_args, "--snapshot", str(snapshot), *replay_args,
                    "--result", str(rejected_result),
                ], 1010.0)
                self.assertEqual(code, 1, error)
                self.assertFalse(rejected_result.exists())
                return error

            def rejected_request_plan(label, tampered):
                # Rebind every receipt and the synthetic capture record to the
                # edited request. Rejection must concern the plan itself, not
                # a stale request digest or a mismatching recorded command.
                preserved = {path: path.read_bytes() for path in
                             (req_path, build_receipt, audit_receipt, replay_receipt, snapshot_path)}
                try:
                    put_json(req_path, tampered)
                    for stage, path, started in (("build", build_receipt, 1001.0),
                                                 ("audit", audit_receipt, 1004.0),
                                                 ("replay", replay_receipt, 1006.0)):
                        put_json(path, recorded_receipt(tampered, stage, started=started))
                    matching_snapshot = json.loads(preserved[snapshot_path])
                    matching_snapshot["request_sha256"] = hashlib.sha256(req_path.read_bytes()).hexdigest()
                    matching_snapshot["build_receipt_sha256"] = hashlib.sha256(build_receipt.read_bytes()).hexdigest()
                    put_json(snapshot_path, matching_snapshot)
                    rejected_capture = out / (label + "-capture-must-not-exist.json")
                    code, _, error = invoke([
                        "capture", *base_args, "--snapshot", str(rejected_capture),
                    ], 1003.0)
                    self.assertEqual(code, 1, error)
                    self.assertFalse(rejected_capture.exists())
                    rejected_check(label)
                finally:
                    for path, data in preserved.items():
                        path.write_bytes(data)

            inner_mutations = (
                ("candidate-root-build", "build", [str(lake), "build", "CollatzCandidates"]),
                ("version-instead-of-build", "build", [str(lake), "--version"]),
                ("different-audit-probe", "audit", [str(lake), "env", "lean", str(out / "Other.lean")]),
                ("replay-without-verbose", "replay", [str(lake), "env", "leanchecker", "Collatz"]),
                ("fresh-replay-plan", "replay", [str(lake), "env", "leanchecker", "--fresh", "-v", "Collatz"]),
                ("different-replay-lake", "replay",
                 [str(base / "OTHER_DO_NOT_EXECUTE_lake"), "env", "leanchecker", "-v", "Collatz"]),
            )
            for label, stage, command in inner_mutations:
                with self.subTest(case="edited inner command and matching receipt", mutation=label):
                    tampered = copy.deepcopy(req)
                    tampered["inner_commands"][stage] = command
                    bounded = tampered["bounded_commands"][stage]
                    prefix_end = bounded.index("--") + 1
                    tampered["bounded_commands"][stage] = bounded[:prefix_end] + command
                    rejected_request_plan(label, tampered)

            bounded_mutations = (
                ("unwrapped-build", "build", None, None),
                ("foreign-runner", "audit", 1, str(root / "tools/run_lean_command.py")),
                ("wrong-coordinator", "build", 3, str(root)),
                ("wrong-workdir", "replay", 5, str(coordinator / "lean")),
                ("different-bounded-role", "audit", 7, "researcher"),
                ("different-bounded-python", "replay", 0, str(base / "OTHER_DO_NOT_EXECUTE_python")),
            )
            for label, stage, index, value in bounded_mutations:
                with self.subTest(case="edited bounded runner plan", mutation=label):
                    tampered = copy.deepcopy(req)
                    if index is None:
                        tampered["bounded_commands"][stage] = tampered["inner_commands"][stage]
                    else:
                        tampered["bounded_commands"][stage][index] = value
                    rejected_request_plan(label, tampered)
            with self.subTest(case="bounded replay command omitted"):
                tampered = copy.deepcopy(req)
                del tampered["bounded_commands"]["replay"]
                rejected_request_plan("missing-bounded-replay", tampered)

            for field, value in (("declared_toolchain", "leanprover/lean4:SYNTHETIC_CHANGED"),
                                 ("declared_mathlib_revision", "0" * 40)):
                with self.subTest(case="declared dependency pin edited", field=field):
                    tampered = copy.deepcopy(req)
                    tampered[field] = value
                    rejected_request_plan("changed-" + field, tampered)

            pin_mutations = (
                ("lean/lean-toolchain", "leanprover/lean4:SYNTHETIC_CHANGED\n"),
                ("lean/lake-manifest.json", json.dumps({"packages": [
                    {"name": "mathlib", "rev": "0" * 40},
                ]}) + "\n"),
            )
            for relative, changed_bytes in pin_mutations:
                with self.subTest(case="current pin changed with refreshed revision and input hashes", pin=relative):
                    try:
                        put(root / relative, changed_bytes)
                        local_git("add", relative)
                        local_git("-c", "commit.gpgsign=false", "-c", "core.hooksPath=/dev/null",
                                  "commit", "--quiet", "-m", "synthetic changed dependency pin")
                        tampered = copy.deepcopy(req)
                        tampered["run_revision"] = local_git("rev-parse", "HEAD")
                        # Neutralize the pre-existing clean-revision/input-hash
                        # checks. The pinned value must be rechecked on disk.
                        with mock.patch.object(checker.subprocess, "run", side_effect=forbid_lean_and_runner):
                            tampered["inputs"] = checker.source_snapshot(root, tampered["entries"])
                        self.assertNotEqual(tampered["inputs"][relative], req["inputs"][relative])
                        rejected_request_plan("changed-current-" + Path(relative).name, tampered)
                    finally:
                        # This repository is created solely inside this test's
                        # TemporaryDirectory; no user checkout is touched.
                        local_git("reset", "--hard", run_revision)

            with self.subTest(case="audit before pre-audit artifact capture"):
                original = audit_receipt.read_bytes()
                put_json(audit_receipt, recorded_receipt(req, "audit", started=1002.5))
                try:
                    rejected_check("old-audit")
                finally:
                    audit_receipt.write_bytes(original)

            with self.subTest(case="replay before completed audit"):
                original = replay_receipt.read_bytes()
                put_json(replay_receipt, recorded_receipt(req, "replay", started=1004.5))
                try:
                    rejected_check("premature-replay")
                finally:
                    replay_receipt.write_bytes(original)

            with self.subTest(case="replacement proof bytes after baseline"):
                original = artifact_paths[-1].read_bytes()
                artifact_paths[-1].write_bytes(b"replacement private proof bytes\n")
                try:
                    rejected_check("changed-proof")
                finally:
                    artifact_paths[-1].write_bytes(original)

            with self.subTest(case="new project artifact after baseline"):
                added = put(root / "lean/.lake/build/lib/lean/Collatz/Stale.olean", b"new unaudited bytes")
                try:
                    rejected_check("extra-proof")
                finally:
                    added.unlink()

            with self.subTest(case="old audit A then replacement B then late capture and replay B"):
                # B matches its new capture and could kernel-replay, but A's earlier
                # axiom audit cannot certify B.  The old workflow accepted this order.
                original = artifact_paths[-1].read_bytes()
                artifact_paths[-1].write_bytes(b"replacement B after recorded audit of A\n")
                late_snapshot = out / "late-capture.json"
                try:
                    code, _, error = invoke(["capture", *base_args, "--snapshot", str(late_snapshot)], 1005.5)
                    self.assertEqual(code, 0, error)
                    rejected_check("late-capture-old-audit", snapshot=late_snapshot)
                finally:
                    artifact_paths[-1].write_bytes(original)

            with self.subTest(case="edited request drops an accepted result and regenerates its probe"):
                tampered = copy.deepcopy(req)
                tampered["entries"] = [row for row in tampered["entries"] if row["adoption_status"] == "candidate"]
                probe_path = Path(req["probe"])
                original_probe = probe_path.read_bytes()
                tampered_probe = checker.render_probe(tampered["entries"], tampered["request_id"])
                probe_path.write_text(tampered_probe, encoding="utf-8")
                tampered["probe_sha256"] = hashlib.sha256(probe_path.read_bytes()).hexdigest()
                try:
                    with mock.patch.object(checker.subprocess, "run", side_effect=forbid_lean_and_runner), \
                         self.assertRaises(ValueError):
                        checker.stable_inputs(tampered)
                finally:
                    probe_path.write_bytes(original_probe)

            with self.subTest(case="edited generated probe with a correspondingly edited digest"):
                tampered = copy.deepcopy(req)
                probe_path = Path(req["probe"])
                original_probe = probe_path.read_bytes()
                probe_path.write_bytes(original_probe + b"\n-- changed probe bytes\n")
                tampered["probe_sha256"] = hashlib.sha256(probe_path.read_bytes()).hexdigest()
                try:
                    with mock.patch.object(checker.subprocess, "run", side_effect=forbid_lean_and_runner), \
                         self.assertRaises(ValueError):
                        checker.stable_inputs(tampered)
                finally:
                    probe_path.write_bytes(original_probe)

            self.assertTrue(observed_commands)
            self.assertFalse(any(str(lake) == command[0] for command in observed_commands))
            self.assertFalse(any("run_lean_command.py" in part for command in observed_commands for part in command))


if __name__ == "__main__":
    unittest.main(verbosity=2)
