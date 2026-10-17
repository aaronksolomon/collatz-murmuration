"""Focused guards and interruption fixtures for CPR1's E1 integration."""

import json
import tempfile
import unittest
from pathlib import Path

from e1_joint_admission import compare
from e1_joint_probe import analyze_witness, stream_items


def fixture():
    return {
        "seed_id": "fixed",
        "root": "7",
        "exponents": [1, 1, 2, 3],
        "same_length_positive_gaps": [],
    }


class Repairs(unittest.TestCase):
    def test_out_of_window_removal_witness_rejected(self):
        with self.assertRaisesRegex(ValueError, "interval"):
            compare([1, 2], [1, 3], 19, 19, 27)

    def test_completed_record_survives_later_interruption(self):
        calls = 0

        def interrupted(item, **kwargs):
            nonlocal calls
            calls += 1
            if calls == 2:
                raise KeyboardInterrupt("fixed interruption fixture")
            return analyze_witness(item, **kwargs)

        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            with self.assertRaises(KeyboardInterrupt):
                stream_items([fixture(), fixture()], out, analyzer=interrupted)
            self.assertEqual(len((out / "results.jsonl").read_text().splitlines()), 1)
            status = json.loads((out / "status.json").read_text())
            self.assertEqual(status["completed_roots"], 1)
            self.assertIn("partial", status["status"])

    def test_prefix_cap_preserves_unprocessed_count(self):
        with tempfile.TemporaryDirectory() as directory:
            status = stream_items([fixture(), fixture()], Path(directory), max_seeds=1)
            self.assertEqual(status["completed_roots"], 1)
            self.assertEqual(status["unprocessed_roots"], 1)
            self.assertIn("partial", status["status"])

    def test_connector_word_and_clock_are_checked(self):
        item = fixture()
        pair = {
            "source_phase": 0,
            "reset_phase": 0,
            "next_source_phase": 4,
            "gap": 4,
            "word": [1, 1, 2, 3],
            "clock": ["73", "81"],
        }
        item["same_length_positive_gaps"] = [pair]
        result = analyze_witness(item)
        self.assertTrue(result["segments"][0]["connector_metadata_validated"])
        pair["clock"] = ["74", "81"]
        with self.assertRaisesRegex(ValueError, "clock"):
            analyze_witness(item)
        pair["clock"] = ["73", "81"]
        pair["word"] = [1, 1, 3, 2]
        with self.assertRaisesRegex(ValueError, "metadata"):
            analyze_witness(item)

    def test_existing_journal_is_not_overwritten(self):
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory)
            (out / "results.jsonl").write_text("preserve\n")
            with self.assertRaises(FileExistsError):
                stream_items([fixture()], out)
            self.assertEqual((out / "results.jsonl").read_text(), "preserve\n")


if __name__ == "__main__":
    unittest.main()
