"""The accepted import policy covers every configured local Lean library."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from run_lean_acceptance import forbidden_imports  # noqa: E402


class ImportPolicyTests(unittest.TestCase):
    def test_rejects_setup_and_candidates_in_transitive_inventory(self) -> None:
        config = {"lean_lib": [{"name": "Collatz"}, {"name": "CollatzCandidates"},
                               {"name": "CollatzSetup"}]}
        imports = ["Mathlib.Data.Nat.Basic", "Collatz.Words", "Collatz",
                   "CollatzSetup", "CollatzCandidates.Incoming"]
        self.assertEqual(forbidden_imports(config, imports),
                         ["CollatzSetup", "CollatzCandidates.Incoming"])

    def test_rejects_new_local_library_without_manual_allowlist_edit(self) -> None:
        config = {"lean_lib": [{"name": "Collatz"}, {"name": "NewLocal"}]}
        self.assertEqual(forbidden_imports(config, ["NewLocal.Helpers"]),
                         ["NewLocal.Helpers"])

    def test_requires_accepted_library_configuration(self) -> None:
        with self.assertRaises(ValueError):
            forbidden_imports({"lean_lib": [{"name": "CollatzSetup"}]}, [])


if __name__ == "__main__":
    unittest.main()
