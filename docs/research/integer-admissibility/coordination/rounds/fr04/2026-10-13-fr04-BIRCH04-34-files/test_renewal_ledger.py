"""BIRCH04/34 focused saved-witness correctness tests; NO seed search."""

import copy
from dataclasses import replace
import json
from pathlib import Path
import unittest

from renewal_ledger_check import (
    TraceError, audit_fixture, mechanical, omitted_between, packet_at,
    pair_ledger, replay,
)

FIXTURE = Path(__file__).with_name("witness_fixture.json")


class RenewalLedgerTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        cls.by_id = {w["seed_id"]: w for w in cls.data["witnesses"]}

    def test_all_saved_deterministic_odd_edges_and_failure_phases(self):
        for name, phase in (("P0108", 108), ("P0149", 99), ("P0112", 124)):
            with self.subTest(name=name):
                actual = replay(self.by_id[name])
                self.assertEqual(actual.first_failure, phase)
                self.assertLess(actual.first_head_crossing, 35)

    def test_same_length_three_with_fifteen_skipped_real_packets(self):
        tr = replay(self.by_id["P0112"])
        out = pair_ledger(tr, 58, 116, 3)
        self.assertEqual(out["head_crossing"], 24)
        self.assertEqual(out["true_first_reset_image"], 62)
        self.assertEqual(out["gap_length"], 54)
        self.assertEqual(out["omitted_packet_count"], 15)
        self.assertEqual(out["source_heights"], [3, 3])
        self.assertEqual(out["gap_total_surplus"], 31)
        self.assertEqual(out["delta_U"], 31)
        self.assertEqual(out["net_height_debt"], 0)
        self.assertEqual(out["gross_height_debits"], 6)
        self.assertEqual(out["gross_height_credits"], 6)
        self.assertTrue(out["all_omitted_pass_local_cone_height"])
        self.assertNotIn(3, out["omitted_packet_types"])
        self.assertEqual(out["original_ARR_selection"], "unobserved_global")
        self.assertTrue(out["captured_as_a_word"])

    def test_early_mechanical_zero_height_prefix(self):
        tr = replay(self.by_id["P0112"])
        expected = [1 + mechanical(t+1)-mechanical(t) for t in range(9)]
        self.assertEqual(list(tr.exponents[:9]), expected)
        self.assertEqual(max(tr.heights[:10]), 0)

    def test_cone_failure_and_height_failure_controls(self):
        first = pair_ledger(replay(self.by_id["P0108"]), 88, 98, 1)
        self.assertEqual(first["omitted_packet_count"], 1)
        self.assertFalse(first["all_omitted_pass_local_cone_height"])
        bad = first["omitted_packets"][0]
        self.assertEqual((bad["source"], bad["r"], bad["ell"], bad["Q"]),
                         (90, 3, 5, 6))
        self.assertGreater(2*bad["ell"]+5*bad["Q"], 3*bad["r"]+29)

        second = pair_ledger(replay(self.by_id["P0149"]), 66, 79, 1)
        self.assertEqual(second["omitted_packet_count"], 2)
        self.assertIn(11, [p["L_source"] for p in second["omitted_packets"]])
        self.assertFalse(second["all_omitted_pass_local_cone_height"])

    def test_truncated_next_marker_is_censored_not_complete(self):
        tr = replay(self.by_id["P0112"])
        truncated = replace(tr, exponents=tr.exponents[:122])
        with self.assertRaises(TraceError):
            packet_at(truncated, 116)
        with self.assertRaises(TraceError):
            omitted_between(tr, 62, 117)

    def test_one_bit_tampering_is_not_a_new_odd_step(self):
        changed = copy.deepcopy(self.by_id["P0112"])
        changed["exponents"][60] += 1
        with self.assertRaises(TraceError):
            replay(changed)

    def test_long_gap_unit_toll_is_automatic_from_geometry(self):
        for d in range(108, 257):
            self.assertGreaterEqual((7*d)//12 - 9, d//2)

    def test_mechanical_zero_and_one_run_census(self):
        u,z = 137528045312,80448749305
        n1,n2 = 2*u-3*z,2*z-u
        self.assertEqual((n1,n2),(33709842709,23369453298))
        self.assertEqual(n1+n2,u-z)
        self.assertEqual(n1+2*n2,z)

    def test_single_official_source_and_scope(self):
        out = audit_fixture(self.data)
        self.assertEqual(out["total_observed_odd_transitions"],331)
        self.assertEqual(out["primary"]["original_ARR_selection"],"unobserved_global")
        self.assertIn("Finite",out["statement_scope"])


if __name__ == "__main__":
    unittest.main()
