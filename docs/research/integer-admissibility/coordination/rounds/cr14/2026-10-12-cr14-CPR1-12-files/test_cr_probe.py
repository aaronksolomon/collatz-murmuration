"""Focused deterministic correctness fixtures for IBEX14/36; no exploratory pilot.

Run from the directory containing probe.py using:
python3 -m unittest discover -s . -p 'test_probe.py' -v
"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from cr_probe import (
    _reset_packet,
    feasibility,
    intersect_cylinder,
    observed_affine,
    odd_successor,
    prefix_cylinder,
    reference_inventory,
    run_probe,
    validate_config,
    word_geometry,
)

C1_WORD = (1, 1, 1, 2, 2, 1, 1, 1, 2, 3, 1, 1, 2, 1, 3, 1, 3)
C1_ASSIGNED = (
    47,
    71,
    107,
    161,
    121,
    175,
    263,
    395,
    593,
    445,
    167,
    251,
    377,
    283,
    221,
    83,
    125,
)
Q27_WORD = (
    1,
    1,
    1,
    1,
    1,
    2,
    2,
    1,
    1,
    1,
    2,
    3,
    1,
    1,
    2,
    1,
    2,
    2,
    1,
    1,
    1,
    1,
    4,
    3,
    1,
    3,
    2,
)
Q27_ASSIGNED = (
    7,
    11,
    47,
    71,
    107,
    161,
    121,
    175,
    263,
    395,
    593,
    445,
    167,
    251,
    377,
    283,
    481,
    361,
    271,
    143,
    215,
    323,
    485,
    221,
    83,
    125,
    17,
)


def small_config(
    word: tuple[int, ...],
    *,
    root: int,
    prefix: int,
    steps: int = 5,
    reference: tuple[int, ...] | None = None,
) -> dict:
    return {
        "schema_version": 1,
        "case_id": "fixed-unit-fixture",
        "word_source_scope": "finite_control",
        "source_revision": "unit-test-static-fixture-not-research-source",
        "root_phase": 0,
        "word_exponents": list(word),
        "protected_prefix_steps": prefix,
        "seed_interval": {"low": str(root), "high": str(root)},
        "require_root_cap": False,
        "minimum_odd_state": None,
        "seed_selection": "all_or_report_infeasible",
        "assigned_comparison_states": list(reference) if reference is not None else None,
        "trace_policy": "full",
        "limits": {
            "max_seeds": 1,
            "max_total_odd_steps": steps,
            "max_odd_steps_per_seed": steps,
            "max_wall_seconds": 300,
            "max_state_bits": 256,
        },
    }


class ExactStepAndCylinderTests(unittest.TestCase):
    def test_odd_to_odd_clock_is_not_binary_step_clock(self) -> None:
        self.assertEqual(odd_successor(1), (2, 1))
        self.assertEqual(odd_successor(7), (1, 11))
        self.assertEqual(odd_successor(17), (2, 13))
        with self.assertRaises(ValueError):
            odd_successor(4)

    def test_small_explicit_prefix_cylinders_independent_integer_replay(self) -> None:
        # A small fixed regression truth table, not a trajectory seed search.
        words = [
            (1,),
            (2,),
            (3,),
            (1, 1),
            (1, 2),
            (2, 1),
            (2, 3, 1),
            (1, 1, 3),
            (3, 1, 2),
        ]
        for word in words:
            cylinder = prefix_cylinder(word)
            self.assertEqual(cylinder.modulus, 1 << (sum(word) + 1))
            for initial in range(1, 130, 2):
                x = initial
                actual_match = True
                for expected_e in word:
                    actual_e, x = odd_successor(x)
                    if actual_e != expected_e:
                        actual_match = False
                        break
                self.assertEqual(cylinder.matches(initial), actual_match, (word, initial))
                if actual_match:
                    self.assertEqual(cylinder.endpoint(initial), x)

    def test_cylinder_interval_empty_and_inclusive_boundaries(self) -> None:
        cylinder = prefix_cylinder((2,))
        self.assertEqual(cylinder.modulus, 8)
        self.assertEqual(cylinder.residue, 1)
        self.assertEqual(intersect_cylinder(cylinder, 3, 3).count, 0)
        i = intersect_cylinder(cylinder, 1, 17)
        self.assertEqual((i.first, i.count), (1, 3))
        self.assertEqual(intersect_cylinder(cylinder, 9, 9).count, 1)
        self.assertEqual(intersect_cylinder(cylinder, 2, 8).count, 0)

    def test_actual_affine_displacement_replay(self) -> None:
        actual = [1, 1, 2]
        r = observed_affine(7, actual)
        self.assertEqual((r["steps"], r["exponent_sum"]), (3, 4))
        self.assertEqual(r["lhs"], r["rhs"])
        self.assertNotEqual(r["rho"] - r["D_observed"] * 7, 0)
        with self.assertRaises(ValueError):
            observed_affine(7, (1, 1, 1))

    def test_c1_historical_assigned_false_seam(self) -> None:
        geo = word_geometry(C1_WORD)
        self.assertTrue(geo.legal_rooted)
        self.assertEqual((geo.u, geo.n, geo.determinant), (17, 27, 5_077_565))
        self.assertEqual(geo.mechanical_rho, 548_440_271)
        inventory = reference_inventory(C1_WORD, C1_ASSIGNED)
        self.assertTrue(inventory["types_match"])
        self.assertEqual(inventory["false_edge_phases"], [4, 13])
        self.assertEqual(inventory["true_edge_phases"].__len__(), 15)
        self.assertTrue(prefix_cylinder(C1_WORD[:5]).matches(47))
        x = 47
        for e in C1_WORD[:5]:
            actual, x = odd_successor(x)
            self.assertEqual(actual, e)
        self.assertEqual(x, 91)
        self.assertNotEqual(x, C1_ASSIGNED[5])

    def test_q27_historical_assigned_false_seams_and_first_wrong(self) -> None:
        geo = word_geometry(Q27_WORD)
        self.assertTrue(geo.legal_rooted)
        self.assertEqual((geo.u, geo.n), (27, 43))
        inventory = reference_inventory(Q27_WORD, Q27_ASSIGNED)
        self.assertTrue(inventory["types_match"])
        self.assertEqual(inventory["false_edge_phases"], [1, 6, 15, 18, 22, 25, 26])
        x = 7
        for e in Q27_WORD[:2]:
            actual, x = odd_successor(x)
            self.assertEqual(actual, e)
        self.assertEqual(x, 17)
        actual, _ = odd_successor(x)
        self.assertEqual((Q27_WORD[2], actual), (1, 2))

    def test_root_floor_intersection_does_not_widen_declared_small_control(self) -> None:
        cfg = small_config(C1_WORD, root=47, prefix=2)
        cfg["seed_interval"] = {"low": "1", "high": "107"}
        cfg["require_root_cap"] = True
        cfg["limits"]["max_seeds"] = 64
        result = feasibility(cfg)
        self.assertEqual(result["status"], "ready")
        self.assertIn(47, result["values"])
        cfg["minimum_odd_state"] = str(1 << 71)
        empty = feasibility(cfg)
        self.assertEqual(empty["status"], "empty")
        self.assertEqual(empty["count"], 0)

    def test_rooted_word_gate_and_failure_to_license_negative_D(self) -> None:
        unlicensed = word_geometry((1,))
        self.assertLess(unlicensed.determinant, 0)
        self.assertFalse(unlicensed.physical_caps_licensed)
        cfg = small_config((1,), root=3, prefix=1)
        cfg["require_root_cap"] = True
        self.assertEqual(feasibility(cfg)["status"], "unlicensed_root_cap")
        cfg["require_root_cap"] = False
        self.assertEqual(feasibility(cfg)["status"], "ready")

    def test_validation_rejects_unsupported_source_and_nonzero_root_phase(self) -> None:
        cfg = small_config((2,), root=1, prefix=1)
        cfg["root_phase"] = 2
        with self.assertRaises(ValueError):
            validate_config(cfg)
        cfg["root_phase"] = 0
        cfg["word_source_scope"] = "existential_R3_not_explicit"
        with self.assertRaises(ValueError):
            validate_config(cfg)
        cfg["word_source_scope"] = "explicit_source_word"
        cfg["word_exponents"] = [1]
        self.assertEqual(feasibility(cfg)["status"], "unlicensed_source_word")


class StreamPreservationTests(unittest.TestCase):
    def _run_small(self, cfg: dict) -> tuple[dict, list[dict], list[dict], dict]:
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp)
            config_file = parent / "fixture.json"
            output_dir = parent / "observed"
            config_file.write_text(json.dumps(cfg), encoding="utf-8")
            returned = run_probe(config_file, output_dir)
            events = [json.loads(line) for line in (output_dir / "events.jsonl").read_text().splitlines()]
            seeds = [json.loads(line) for line in (output_dir / "seeds.jsonl").read_text().splitlines()]
            final = json.loads((output_dir / "summary.json").read_text())
            self.assertEqual(returned, final)
            self.assertEqual(events[-1]["event"], "run_end")
            self.assertEqual(events[-1]["status"], final["status"])
            self.assertEqual(final["seeds_finished"], len(seeds))
            self.assertEqual(final["total_odd_steps"], sum(s["observed_odd_steps"] for s in seeds))
            return returned, events, seeds, final

    def test_self_loop_and_exact_observed_identity(self) -> None:
        cfg = small_config((2,), root=1, prefix=1, steps=3, reference=(1,))
        result, events, seeds, _ = self._run_small(cfg)
        self.assertEqual(result["status"], "completed_finite_declared_seed_set")
        self.assertEqual(result["total_odd_steps"], 1)
        self.assertEqual(seeds[0]["status"], "actual_state_repeat")
        self.assertEqual(seeds[0]["observed_endpoint_equals_root"], True)
        self.assertEqual(seeds[0]["endpoint_displacement_lhs"], seeds[0]["endpoint_displacement_rhs"])
        self.assertFalse(seeds[0]["full_word_endpoint_inferred"])
        self.assertIn("exact_observed_state_repeat", {e["event"] for e in events})

    def test_q27_preserves_first_wrong_without_claiming_original_loop(self) -> None:
        cfg = small_config(Q27_WORD, root=7, prefix=2, steps=4, reference=Q27_ASSIGNED)
        _, events, seeds, _ = self._run_small(cfg)
        self.assertEqual(seeds[0]["first_wrong_exponent"]["step"], 2)
        self.assertEqual(seeds[0]["first_wrong_exponent"]["actual"], 2)
        self.assertEqual(seeds[0]["first_assigned_state_departure_step"], 2)
        self.assertFalse(seeds[0]["full_word_endpoint_inferred"])
        self.assertEqual(seeds[0]["endpoint_displacement_lhs"], seeds[0]["endpoint_displacement_rhs"])
        self.assertTrue(any(x["event"] == "assigned_state_departure" for x in events))
        self.assertFalse(any(x["event"] == "same_phase_assigned_state_landing" for x in events))

    def test_per_seed_horizon_is_not_exhaustive_proof(self) -> None:
        cfg = small_config(Q27_WORD, root=7, prefix=2, steps=2)
        result, _, seeds, _ = self._run_small(cfg)
        self.assertEqual(result["status"], "completed_finite_declared_seed_set")
        self.assertEqual(seeds[0]["status"], "per_seed_horizon")
        self.assertIsNone(seeds[0]["first_wrong_exponent"])

    def test_declared_empty_cylinder_produces_no_traces(self) -> None:
        cfg = small_config((2,), root=3, prefix=1)
        result, events, seeds, _ = self._run_small(cfg)
        self.assertEqual(result["status"], "feasibility_empty")
        self.assertEqual(result["seeds_finished"], 0)
        self.assertEqual(seeds, [])
        self.assertTrue(any(x["event"] == "infeasible_stratum" for x in events))


class LiteralResetTests(unittest.TestCase):
    def test_incoming54_and_complete_packet_not_rotated(self) -> None:
        exps = [2] * 55 + [1, 1, 3, 2, 1]
        packet = _reset_packet(exps, 55, 59, 17)
        self.assertEqual(packet["one_run"], 2)
        self.assertEqual(packet["tail_length"], 2)
        self.assertEqual(packet["tail_surplus_Q"], 1)
        self.assertEqual(len(packet["incoming54"]), 54)
        self.assertEqual(packet["incoming54_status"], "fully_observed")
        short = _reset_packet((2, 1, 1, 2, 1), 1, 4, 17)
        self.assertIsNone(short["incoming54"])
        self.assertEqual(short["incoming54_status"], "unobserved_no_cyclic_wrap")


if __name__ == "__main__":
    unittest.main()
