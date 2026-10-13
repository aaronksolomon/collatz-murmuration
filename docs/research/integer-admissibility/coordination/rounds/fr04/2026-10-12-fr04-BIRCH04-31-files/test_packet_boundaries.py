"""Predeclared deterministic odd-trajectory boundary fixtures, no seed sweep."""
import unittest

from independent_replay import verify_trace
from test_independent_replay import make_trace


class RealPacketBoundaryTests(unittest.TestCase):
    def test_touching_reset_image_is_next_actual_source(self):
        result=verify_trace(make_trace(27,11))
        pk={p['s']:p for p in result['completed_local_packets']}
        self.assertEqual(pk[2]['reset_image_phase'],8)
        self.assertEqual(pk[8]['source'],pk[2]['reset_image'])
        self.assertEqual(pk[8]['reset_image_phase'],10)
        self.assertFalse(any(p['s']==0 for p in result['completed_local_packets']))

    def test_preceding54_is_literal_actual_word_not_cyclic_padding(self):
        # Known long ordinary Collatz starting integer: a fixed correctness fixture.
        # 128 odd steps are an actual deterministic prefix, NOT an FR04-root claim.
        saved=make_trace(837799,128)
        got=verify_trace(saved)
        pk={p['s']:p for p in got['completed_local_packets']}
        self.assertIn(59,pk)
        p=pk[59]
        self.assertEqual((p['r'],p['ell'],p['reset_image_phase']),(3,4,66))
        self.assertEqual(len(p['observed_incoming54']),54)
        self.assertEqual(p['observed_incoming54'],[t['e'] for t in saved['steps'][5:59]])
        self.assertEqual(p['original_ARR_selected'],'UNOBSERVED')
        self.assertIsNone(pk[3]['observed_incoming54'])

    def test_observed_small_fixed_point_is_not_row_cycle(self):
        got=verify_trace(make_trace(1,60))
        self.assertEqual(got['ending_state'],'1')
        self.assertEqual(got['first_cycle_necessary_failure']['gate'],'root_numerical_window')
        self.assertFalse(got['completed_local_packets'])
        self.assertIn('full_period_closure',got['unobserved_global'])


if __name__=='__main__':
    unittest.main()
