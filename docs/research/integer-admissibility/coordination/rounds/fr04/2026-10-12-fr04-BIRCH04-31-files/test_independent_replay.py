"""Deterministic correctness fixtures only; NO root panels or empirical pilot."""
import copy
import unittest

from independent_replay import (
    TraceError, first_support_from_head, odd_to_odd, verify_trace,
    valuation2, observed_packets, mechanics, ROOT_LO, ROOT_HI,
)


def oracle_step(x: int) -> tuple[int, int]:
    """Deliberately different implementation: repeated division, not bit trick."""
    if x <= 0 or x % 2 != 1:
        raise ValueError("positive odd only")
    y = 3*x+1
    e = 0
    while y % 2 == 0:
        y //= 2
        e += 1
    return y, e


def make_trace(root: int, n: int, *, reason="fixture") -> dict:
    steps = []
    x = root
    for t in range(n):
        y,e=oracle_step(x)
        steps.append({"t":t,"x":str(x),"e":e,"next_x":str(y)})
        x=y
    return {"root":str(root),"start_phase":0,"steps":steps,
            "termination":{"status":reason},"checkpoint":{"committed_steps":n}}


class ExactOddStepTests(unittest.TestCase):
    def test_odd_to_odd_not_one_binary_half(self):
        self.assertEqual(odd_to_odd(5), (1, 4))
        self.assertEqual(odd_to_odd(3), (5, 1))
        self.assertEqual(odd_to_odd(1), (1, 2))
        self.assertEqual(valuation2(16), 4)
        with self.assertRaises(TraceError):
            odd_to_odd(8)

    def test_all_saved_transition_exponents_independent_oracle(self):
        for x in (1,3,5,7,11,27,41,99,ROOT_LO,2361183241435159740411):
            self.assertEqual(odd_to_odd(x), oracle_step(x))

    def test_s129_shift_is_only_necessary(self):
        d=first_support_from_head(7)
        self.assertEqual(d['j'], 2)
        self.assertTrue(d['necessary_shift_bit'])
        self.assertEqual(d['expected_first_support'], 2)
        self.assertEqual(d['license'],'UNOBSERVED')


class ReplayTests(unittest.TestCase):
    def test_full_odd_prefix_from_27_keeps_local_packets(self):
        result=verify_trace(make_trace(27,25))
        self.assertEqual(result['verdict'],'VALID_ACTUAL_ODD_PREFIX')
        self.assertEqual(result['observed_odd_steps'],25)
        self.assertEqual(result['termination_status'],'fixture')
        packets=result['completed_local_packets']
        self.assertTrue(any(p['s']==2 and p['r']==4 and p['ell']==2 and p['reset_image_phase']==8 for p in packets))
        self.assertTrue(all(p['original_ARR_selected']=='UNOBSERVED' for p in packets))
        self.assertIn('full_period_closure',result['unobserved_global'])

    def test_missing_terminal_marker_is_not_complete_packet(self):
        without=verify_trace(make_trace(27,8))
        self.assertFalse(any(p['s']==2 for p in without['completed_local_packets']))
        self.assertIn({'s':2,'reason':'next_reset_marker_not_observed'}, without['incomplete_reset_starts'])
        with_marker=verify_trace(make_trace(27,9))
        self.assertTrue(any(p['s']==2 for p in with_marker['completed_local_packets']))

    def test_birch_fixed_root_actual_phase42_fails_two_gates(self):
        root=2361183241435159740411
        self.assertGreaterEqual(root,ROOT_LO)
        self.assertLess(root,ROOT_HI)
        d=verify_trace(make_trace(root,42))
        f=d['first_cycle_necessary_failure']
        self.assertEqual(f['phase'],42)
        self.assertEqual(f['L'],-1)
        self.assertIn('negative_canonical_height', f['gates'])
        self.assertIn('cycle_minimum', f['gates'])
        self.assertEqual(f['state'],'1750703826104447715671')
        self.assertEqual(d['head_necessary']['expected_first_support'],7)
        self.assertTrue(d['head_necessary']['first_support_consistent'])

    def test_wrong_one_binary_half_detected(self):
        fixture=make_trace(5,1)
        fixture['steps'][0]['e']=1
        fixture['steps'][0]['next_x']='8'
        with self.assertRaisesRegex(TraceError,'successor/exponent mismatch'):
            verify_trace(fixture)

    def test_rotated_root_or_bad_phase_or_gap_rejected(self):
        t=make_trace(27,5)
        t['start_phase']=5
        with self.assertRaisesRegex(TraceError,'start at phase 0'):
            verify_trace(t)
        t=make_trace(27,5)
        t['steps'][2]['t']=4
        with self.assertRaisesRegex(TraceError,'continuity'):
            verify_trace(t)
        t=make_trace(27,5)
        t['steps'][1]['x']='999'
        with self.assertRaisesRegex(TraceError,'continuity'):
            verify_trace(t)

    def test_reject_bad_types_false_declared_height_and_closed_claim(self):
        t=make_trace(27,3)
        t['steps'][0]['e']=1.0
        with self.assertRaisesRegex(TraceError,'decimal integer'):
            verify_trace(t)
        t=make_trace(27,3)
        t['steps'][0]['height_after']=999
        with self.assertRaisesRegex(TraceError,'post-height mismatch'):
            verify_trace(t)
        t=make_trace(27,3)
        t['termination']['status']='complete_cycle'
        with self.assertRaisesRegex(TraceError,'full-row cycle'):
            verify_trace(t)
        t=make_trace(27,3)
        t['claim']='licensed_root'
        with self.assertRaisesRegex(TraceError,'global cycle/license'):
            verify_trace(t)

    def test_empty_interrupted_trace_and_wrong_checkpoint(self):
        t=make_trace(1,0,reason='interrupted')
        self.assertEqual(verify_trace(t)['observed_odd_steps'],0)
        t['checkpoint']['committed_steps']=1
        with self.assertRaisesRegex(TraceError,'committed count'):
            verify_trace(t)

    def test_short_unobserved_incoming_and_integer_ceilings(self):
        t=make_trace(27,25)
        packets=verify_trace(t)['completed_local_packets']
        self.assertTrue(all(p['observed_incoming54'] is None for p in packets))
        with self.assertRaisesRegex(TraceError,'bounded complete list'):
            verify_trace(make_trace(1,11),max_steps=10)
        with self.assertRaisesRegex(TraceError,'bit ceiling'):
            verify_trace(make_trace(1,0),max_bits=0)


if __name__=='__main__':
    unittest.main()
