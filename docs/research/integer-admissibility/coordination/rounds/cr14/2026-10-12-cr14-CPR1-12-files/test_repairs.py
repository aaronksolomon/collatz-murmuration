"""Deterministic fault and independent replay checks, no empirical panels."""

import json
import sys
import tempfile
import unittest
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

import cr_probe
import fr_probe
from check_saved import relative_clock
from test_cr_probe import small_config

CHECKER = Path(__file__).resolve().parents[2] / "fr04" / "2026-10-12-fr04-BIRCH04-31-files"
sys.path.insert(0, str(CHECKER))
from journal_check import check_jsonl  # noqa: E402


class RepairTests(unittest.TestCase):
    def test_exact_normalized_recovery_clock(self):
        self.assertEqual(relative_clock([]), Fraction(0))
        self.assertEqual(relative_clock([1, 2]), Fraction(5, 9))

    def test_cr_interruption_counters_include_saved_active_steps(self):
        cfg = small_config((1,), root=7, prefix=1, steps=4)
        original = cr_probe.odd_successor
        calls = 0

        def interrupted(x):
            nonlocal calls
            calls += 1
            if calls == 3:
                raise KeyboardInterrupt
            return original(x)

        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "cfg.json").write_text(json.dumps(cfg))
            with patch.object(cr_probe, "odd_successor", side_effect=interrupted):
                result = cr_probe.run_probe(p / "cfg.json", p / "out")
            self.assertEqual(result["total_odd_steps"], 2)
            self.assertEqual(result["status"], "partial_interrupted")
            self.assertEqual(result["remaining_odd_transition_budget"], 2)

    def test_cr_last_successor_bit_exit_is_partial(self):
        cfg = small_config((1,), root=7, prefix=1, steps=1)
        cfg["limits"]["max_state_bits"] = 3
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "cfg.json").write_text(json.dumps(cfg))
            result = cr_probe.run_probe(p / "cfg.json", p / "out")
            self.assertIn("state_bit_limit", result["status"])
            self.assertEqual(result["total_odd_steps"], 1)

    def test_fr_producer_replays_and_strict_exits_match_checker(self):
        root = 2361183241435159740411
        manifest = {
            "caps": {
                "workers": 1,
                "odd_steps_per_seed": 60,
                "total_odd_steps": 60,
                "bit_length_per_state": 512,
                "wall_seconds": 300,
                "flush_every_observed_steps": 8,
            },
            "seeds": [{"ordinal": 0, "seed_id": "fixed-H42", "stratum": "fixed_regression", "root": str(root)}],
        }
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "cfg.json").write_text(json.dumps(manifest))
            strict = fr_probe.run(p / "cfg.json", p / "strict", "strict")
            reviewed = check_jsonl(p / "strict" / "events.jsonl")
            self.assertEqual(strict["total_odd_steps"], reviewed["observed_odd_steps"])
            self.assertEqual(strict["first_failures"][0]["phase"], 42)
            self.assertEqual(reviewed["reports"][0]["first_cycle_necessary_failure"]["phase"], 42)
            control = fr_probe.run(p / "cfg.json", p / "control", "continuation_control")
            checked = check_jsonl(p / "control" / "events.jsonl")
            self.assertEqual(control["total_odd_steps"], 60)
            self.assertEqual(checked["observed_odd_steps"], 60)
            self.assertEqual(control["first_failures"][0]["phase"], 42)

    def test_fr_interrupt_preserves_open_seed_and_counter(self):
        manifest = {
            "caps": {
                "workers": 1,
                "odd_steps_per_seed": 5,
                "total_odd_steps": 5,
                "bit_length_per_state": 512,
                "wall_seconds": 300,
                "flush_every_observed_steps": 1,
            },
            "seeds": [{"ordinal": 0, "seed_id": "one", "stratum": "fixed_regression", "root": str(fr_probe.LOW)}],
        }
        original = fr_probe.odd_step
        calls = 0

        def interrupted(x):
            nonlocal calls
            calls += 1
            if calls == 3:
                raise KeyboardInterrupt
            return original(x)

        with tempfile.TemporaryDirectory() as d:
            p = Path(d)
            (p / "cfg.json").write_text(json.dumps(manifest))
            with patch.object(fr_probe, "odd_step", side_effect=interrupted):
                result = fr_probe.run(p / "cfg.json", p / "out", "continuation_control")
            audit = check_jsonl(p / "out" / "events.jsonl")
            self.assertEqual(result["total_odd_steps"], 2)
            self.assertTrue(audit["interrupted_trace"])
            self.assertEqual(audit["observed_odd_steps"], 2)


if __name__ == "__main__":
    unittest.main()
