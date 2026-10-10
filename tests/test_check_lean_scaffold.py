"""Structural guardrails without a Lean installation or third-party test runner."""

from __future__ import annotations

import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path

from tools.check_lean_scaffold import check_scaffold, main


class ScaffoldTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / "lean").mkdir()
        (self.root / "lean/lakefile.toml").write_text(
            'name = "collatz"\ndefaultTargets = ["Collatz"]\n'
            '[[lean_lib]]\nname = "Collatz"\n[[lean_lib]]\nname = "CollatzCandidates"\n'
        )
        for name in ("lean/Collatz.lean", "lean/CollatzCandidates.lean", "source.md", "review.md", "check.md"):
            (self.root / name).touch()
        self.entries: list[dict] = []
        self.write_crosswalk()

    def write_crosswalk(self) -> None:
        (self.root / "lean/crosswalk.json").write_text(json.dumps({"schema_version": 1, "results": self.entries}))

    def accepted(self) -> dict:
        return {
            "source": {"path": "source.md", "revision": "a" * 40, "result_id": "R1"},
            "declaration": "Collatz.example",
            "module": "Collatz",
            "lean_revision": "b" * 40,
            "proof_status": "proved",
            "adoption_status": "accepted",
            "freshness": "current",
            "semantic_review": {"reviewer": "independent", "revision": "b" * 40, "receipt": "review.md"},
            "proof_check": {"revision": "b" * 40, "receipt": "check.md"},
            "unresolved_premises": [],
        }

    def test_empty_scaffold_is_not_coverage(self) -> None:
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(main(["--root", str(self.root)]), 0)
        self.assertIn("0 crosswalk entries (not verified formal coverage)", output.getvalue())
        self.assertIn("Formal checks not performed:", output.getvalue())

    def test_stale_acceptance_preserves_history(self) -> None:
        entry = self.accepted()
        entry["freshness"] = "stale"
        self.entries = [entry]
        self.write_crosswalk()
        self.assertEqual(check_scaffold(self.root), 1)

    def test_candidate_needs_no_proof_revision(self) -> None:
        entry = self.accepted()
        entry.update(
            adoption_status="candidate",
            proof_status="unformalized",
            lean_revision=None,
            semantic_review=None,
            proof_check=None,
            unresolved_premises=["Scope still under review"],
        )
        self.entries = [entry]
        self.write_crosswalk()
        self.assertEqual(check_scaffold(self.root), 1)

    def test_accepted_conditional_can_retain_application_premise(self) -> None:
        entry = self.accepted()
        entry["unresolved_premises"] = ["Application requires R2: all profiles satisfy the endpoint hypothesis"]
        self.entries = [entry]
        self.write_crosswalk()
        self.assertEqual(check_scaffold(self.root), 1)
        entry["proof_status"] = "in-progress"
        self.write_crosswalk()
        with self.assertRaisesRegex(ValueError, "accepted entry must be proved"):
            check_scaffold(self.root)

    def test_acceptance_requires_consistent_evidence(self) -> None:
        for changes in (
            {"semantic_review": None},
            {"proof_check": None},
            {"lean_revision": None},
            {"proof_status": "in-progress"},
            {"proof_check": {"revision": "c" * 40, "receipt": "check.md"}},
        ):
            with self.subTest(changes=changes):
                entry = self.accepted()
                entry.update(changes)
                self.entries = [entry]
                self.write_crosswalk()
                with self.assertRaises(ValueError):
                    check_scaffold(self.root)

    def test_rejects_duplicate_declarations(self) -> None:
        self.entries = [self.accepted(), self.accepted()]
        self.write_crosswalk()
        with self.assertRaisesRegex(ValueError, "duplicate declaration"):
            check_scaffold(self.root)

    def test_invalid_source_paths(self) -> None:
        for path in ("../source.md", str(self.root / "source.md"), "missing.md", "..\\source.md"):
            with self.subTest(path=path):
                entry = self.accepted()
                entry["source"]["path"] = path
                self.entries = [entry]
                self.write_crosswalk()
                with self.assertRaises(ValueError):
                    check_scaffold(self.root)

    def test_symlink_escape(self) -> None:
        with tempfile.TemporaryDirectory() as outside:
            target = Path(outside) / "outside.md"
            target.touch()
            (self.root / "escape.md").symlink_to(target)
            entry = self.accepted()
            entry["source"]["path"] = "escape.md"
            self.entries = [entry]
            self.write_crosswalk()
            with self.assertRaisesRegex(ValueError, "escapes repository"):
                check_scaffold(self.root)

    def test_missing_receipt_and_module(self) -> None:
        for filename in ("review.md", "check.md", "lean/Collatz.lean"):
            with self.subTest(filename=filename):
                self.entries = [self.accepted()]
                self.write_crosswalk()
                (self.root / filename).unlink()
                with self.assertRaises(ValueError):
                    check_scaffold(self.root)
                (self.root / filename).touch()
        self.entries[0]["module"] = "Collatz.Missing"
        self.write_crosswalk()
        with self.assertRaisesRegex(ValueError, "module"):
            check_scaffold(self.root)

    def test_bad_schema_reports_clean_failure(self) -> None:
        for payload in (
            [],
            {"schema_version": True, "results": []},
            {"schema_version": 1, "results": {}},
            {"schema_version": 1, "results": [{}]},
        ):
            with self.subTest(payload=payload):
                (self.root / "lean/crosswalk.json").write_text(json.dumps(payload))
                with contextlib.redirect_stderr(io.StringIO()):
                    self.assertEqual(main(["--root", str(self.root)]), 1)

    def test_accepted_module_must_be_present_and_in_accepted_library(self) -> None:
        for module in (None, "CollatzCandidates"):
            with self.subTest(module=module):
                entry = self.accepted()
                if module is None:
                    del entry["module"]
                else:
                    entry["module"] = module
                self.entries = [entry]
                self.write_crosswalk()
                with self.assertRaisesRegex(ValueError, "module"):
                    check_scaffold(self.root)

    def test_candidate_library_cannot_be_default(self) -> None:
        path = self.root / "lean/lakefile.toml"
        path.write_text(path.read_text().replace('["Collatz"]', '["Collatz", "CollatzCandidates"]'))
        with self.assertRaisesRegex(ValueError, "defaultTargets"):
            check_scaffold(self.root)


if __name__ == "__main__":
    unittest.main()
