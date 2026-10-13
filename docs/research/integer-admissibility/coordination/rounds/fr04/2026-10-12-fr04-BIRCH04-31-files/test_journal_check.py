"""Deterministic fault fixtures for interrupted/duplicate/corrupt JSONL only."""
import copy
import json
import tempfile
import unittest
from pathlib import Path

from independent_replay import TraceError
from journal_check import check_events, check_jsonl
from test_independent_replay import make_trace


def events_for_trace(x=27,n=10, *, seed_id='A', ordinal=0):
    tr=make_trace(x,n)
    result=[{'type':'seed_start','ordinal':ordinal,'seed_id':seed_id,'root':tr['root'],
             'start_phase':0,'stratum':'toy_fixture_unlicensed'}]
    result += [{'type':'step','seed_id':seed_id,'step':s} for s in tr['steps']]
    return result

class JournalTests(unittest.TestCase):
    def test_rejected_seed_count_and_final_trace(self):
        ev=[{'type':'seed_rejected','ordinal':0,'seed_id':'r0',
             'stratum':'declared_no_necessary_head','root':'7','reason':'head_bit_not_allowed'}]
        ev+=events_for_trace(seed_id='A',ordinal=1)
        ev+=[{'type':'seed_end','seed_id':'A','reason':'fixture_finished','committed_steps':10}]
        d=check_events(ev)
        self.assertEqual((d['attempted_seeds'],d['rejected_before_trace'],d['finalized_traces']),(2,1,1))
        self.assertFalse(d['interrupted_trace'])
        self.assertEqual(d['reports'][1]['observed_odd_steps'],10)

    def test_interrupted_with_checkpoint_and_uncommitted_tail(self):
        ev=events_for_trace(n=6)
        end_state=ev[3]['step']['next_x']
        ev.insert(4,{'type':'checkpoint','seed_id':'A','committed_steps':3,'last_state':end_state})
        d=check_events(ev)
        self.assertTrue(d['interrupted_trace'])
        self.assertEqual(d['reports'][0]['committed_steps'],3)
        self.assertEqual(d['reports'][0]['uncommitted_suffix_steps'],3)
        self.assertEqual(d['reports'][0]['termination_status'],'INTERRUPTED_AT_EOF')

    def test_resume_from_saved_checkpoint(self):
        ev=events_for_trace(n=4)
        y=ev[4]['step']['next_x']
        ev.append({'type':'checkpoint','seed_id':'A','committed_steps':4,'last_state':y})
        ev.append({'type':'resume','seed_id':'A','committed_steps':4,'last_state':y})
        ev.append({'type':'seed_end','seed_id':'A','reason':'fixture_done','committed_steps':4})
        d=check_events(ev)
        self.assertEqual(d['reports'][0]['committed_steps'],4)
        ev[-2]['last_state']='1'
        with self.assertRaisesRegex(TraceError,'last_state'):
            check_events(ev)

    def test_truncation_requires_exit_and_replay_rejects_duplicate(self):
        ev=events_for_trace(n=3)
        ev[3]['step']['t']=4
        with self.assertRaisesRegex(TraceError,'continuity'):
            check_events(ev)
        ev=events_for_trace(n=3)
        ev.append({'type':'seed_start','ordinal':1,'seed_id':'B','root':'1',
                   'start_phase':0,'stratum':'other'})
        with self.assertRaisesRegex(TraceError,'new seed before'):
            check_events(ev)
        ev=events_for_trace(n=3)
        ev.append({'type':'checkpoint','seed_id':'A','committed_steps':999,'last_state':'1'})
        with self.assertRaisesRegex(TraceError,'checkpoint/resume last_state'):
            check_events(ev)

    def test_jsonl_roundtrip_corrupt_last_line_preserved(self):
        ev=events_for_trace(n=3)
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'events.jsonl'
            with p.open('w',encoding='utf-8') as f:
                for x in ev:f.write(json.dumps(x)+'\n')
            self.assertEqual(check_jsonl(p)['reports'][0]['observed_odd_steps'],3)
            with p.open('a',encoding='utf-8') as f:f.write('{"type":"step",')
            with self.assertRaisesRegex(TraceError,'corrupted JSONL line'):
                check_jsonl(p)


if __name__=='__main__':
    unittest.main()
