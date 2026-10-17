"""A fixed trivial-family positive control and tampered-count negative control."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import audit_e2


class IndependentAudit(unittest.TestCase):
    def test_fixed_trivial_and_rejected_false_count(self):
        owned = Path(__file__).resolve().parent
        producer = owned.parent / "2026-10-16-cr14-MINK14-02-files/mink_e2.py"
        template = owned.parent / "2026-10-16-cr14-MINK14-02-files/e2-tiny.json"
        config = json.loads(template.read_text())
        config["family"]["exponents"] = [2]
        config["max_state"] = 1
        config["limits"]["max_cases"] = 1
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            source, output = base / "fixed.json", base / "output"
            source.write_text(json.dumps(config))
            result = subprocess.run(
                [sys.executable, str(producer), "--config", str(source), "--output-dir", str(output)],
                capture_output=True,
                timeout=5,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            verified = audit_e2.audit(source, output)
            self.assertEqual(verified["totals"]["closed_assignments"], 1)
            row = json.loads((output / "cases.jsonl").read_text())
            row["exact_scalar_points"] = 2
            (output / "cases.jsonl").write_text(json.dumps(row) + "\n")
            with self.assertRaisesRegex(ValueError, "scalar count"):
                audit_e2.audit(source, output)


if __name__ == "__main__":
    unittest.main()
