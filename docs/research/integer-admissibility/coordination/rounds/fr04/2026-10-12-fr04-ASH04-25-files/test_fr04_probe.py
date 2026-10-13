"""Deterministic correctness fixtures for the proposed FR04 finite probe.

These tests are *not* an empirical seed panel or a licensed S129 run.
"""
from __future__ import annotations

from pathlib import Path
import json
import tempfile
import unittest

import fr04_probe as p


def independent_odd_step(x: int) -> tuple[int, int]:
    z = 3 * x + 1
    e = 0
    while z % 2 == 0:
        z //= 2
        e += 1
    return z, e


class StepAndCylinder(unittest.TestCase):
    def test_exact_odd_successor(self) -> None:
        for x, expected in ((1,(1,2)),(59,(89,1)),(89,(67,2)),
                            (157,(59,3)),(39,(59,1))):
            self.assertEqual(p.odd_step(x),expected)
            self.assertEqual(p.odd_step(x),independent_odd_step(x))
        for wrong in (0,2,-1,False,1.5):
            with self.assertRaises(ValueError):
                p.odd_step(wrong)

    def test_cylinder_odd_prefix(self) -> None:
        word=(1,2,1)
        residue, modulus=p.odd_prefix_cylinder(word)
        self.assertEqual(modulus,32)
        self.assertEqual(residue,27)
        for x in (27,59,91):
            self.assertEqual(x%modulus,residue)
            y=x
            seen=[]
            for e in word:
                y,actual=p.odd_step(y)
                seen.append(actual)
            self.assertEqual(tuple(seen),word)
        self.assertNotEqual(61%modulus,residue)

    def test_validate_first_head_crossing(self) -> None:
        word=(1,)+(2,)*17  # first total 35, preceding 33
        residue,modulus=p.validate_head_word(word)
        self.assertEqual(modulus,1<<36)
        # Finite word cylinder, not a claim of S129 licensing.
        x=residue or residue+modulus
        self.assertEqual(x%4,3)
        actual=[]
        for _ in word:
            x,e=p.odd_step(x)
            actual.append(e)
        self.assertEqual(tuple(actual),word)
        for bad in ((2,)*17,(1,2,1),(1,)+(2,)*18):
            with self.assertRaises(ValueError):
                p.validate_head_word(bad)

    def test_floor_exact_and_canonical(self) -> None:
        self.assertTrue(p.floor_matches(67,39,0))
        self.assertTrue(p.floor_matches(101,39,1))
        self.assertFalse(p.floor_matches(19,39,-2))
        self.assertFalse(p.floor_matches(78,39,0))
        self.assertEqual(p.canonical(3,4),(1,(3*p.Z)%p.U,0))

    def test_progression_counts_exact(self) -> None:
        self.assertEqual(p.progression(59,155,27,32),(59,3))
        self.assertEqual(p.progression(60,65,27,32),(60+31,0))


class TracePacketRecovery(unittest.TestCase):
    def test_known_odd_path_replay_and_packets(self) -> None:
        trace=p.trace_seed(157,max_steps=12,max_bits=256,
                           stop_on_failure=False,min_required=False)
        self.assertEqual(trace.states[:8],[157,59,89,67,101,19,29,11])
        self.assertEqual(trace.exponents[:7],[3,1,2,1,4,1,3])
        for i,exp in enumerate(trace.exponents):
            y,e=independent_odd_step(trace.states[i])
            self.assertEqual((trace.states[i+1],exp),(y,e))
        packets,censored=p.packets(trace)
        self.assertEqual([(r['source_phase'],r['r'],r['ell'],r['Q'],
                           r['next_reset_phase']) for r in packets],
                         [(1,1,1,0,3),(3,1,1,2,5),(5,1,1,1,7)])
        self.assertEqual(len(censored),1)
        self.assertTrue(all(r['original_ARR_selection']=='unobserved_global'
                            for r in packets))
        self.assertFalse(any(r['local_observed_eligible'] for r in packets))
        records=p.recovery_records(trace,packets,window=5)
        self.assertEqual(records[0]['status'],'observed_relaxed_recovery')
        self.assertEqual(records[0]['elapsed_odd_steps'],0)
        self.assertEqual(records[0]['relative_clock']['numerator'],'0')
        self.assertEqual(records[-1]['status'],'right_censored_next_complete_packet')

    def test_no_fake_root_incoming_or_censored_packet(self) -> None:
        trace=p.trace_seed(59,max_steps=3,max_bits=256,
                           stop_on_failure=False,min_required=False)
        pks,censored=p.packets(trace)
        self.assertEqual(pks,[])
        self.assertGreaterEqual(len(censored),0)
        self.assertEqual(trace.exponents,[1,2,1])
        self.assertEqual(censored[0]["reason"],"positive_run_not_started_at_horizon")
        # Source phase 0 is not an eligible observed reset without previous edge.

    def test_finite_clock_factor_identity(self) -> None:
        exps=[1,2,1]
        # Relative cost over first two sources: 1/3+(2/3)/3 = 5/9.
        self.assertEqual(p.relative_clock(exps,0,2),p.Fraction(5,9))
        self.assertEqual(p.relative_clock(exps,1,1),p.Fraction(0))
        with self.assertRaises(ValueError):
            p.relative_clock(exps,2,1)

    def test_chunk_replay_and_truncation(self) -> None:
        chunks=[]
        tr=p.trace_seed(39,max_steps=4,max_bits=256,
                        stop_on_failure=False,min_required=False,
                        chunk=lambda *row: chunks.append(row))
        self.assertEqual(tr.reason,'horizon_censored')
        self.assertEqual(len(chunks),1)
        start,start_x,letters,B=chunks[0]
        self.assertEqual((start,start_x,B),(0,39,0))
        x=start_x
        for exp in letters:
            x,e=independent_odd_step(x)
            self.assertEqual(e,exp)
        self.assertEqual(x,tr.states[-1])
        self.assertIsNone(tr.head_index)


class ConfigAndStream(unittest.TestCase):
    def setUp(self) -> None:
        self.word=(1,)+(2,)*17
        self.lo=p.ROOT_LOW
        self.hi=p.ROOT_LOW+(1<<40)
        self.config={"schema":"fr04_probe_config_v1","run_id":"deterministic-fixture-only",
            "sampling_salt":"fixture-salt", "max_seeds":1,"max_odd_steps_per_seed":8,
            "max_total_odd_steps":100,"max_wall_seconds":10,"strata":[]}

    def test_no_licensed_input_fail_closed(self) -> None:
        cfg,strata=p.validate_config(self.config)
        self.assertEqual(p.feasibility(cfg,strata)['status'],
                         'blocked_no_nonempty_head_class')
        with tempfile.TemporaryDirectory() as td:
            filename=Path(td)/'evidence.jsonl'
            self.assertIn('blocked',p.run_probe(self.config,filename))
            self.assertTrue(filename.exists())
            self.assertIn('run_blocked',filename.read_text())

    def test_duplicate_across_strata_is_not_rejected_again_on_resume(self) -> None:
        residue, modulus = p.validate_head_word(self.word)
        first, count = p.progression(self.lo, self.hi, residue, modulus)
        self.assertGreater(count, 0)
        entries = [
            {"id": name, "lower": str(first), "upper": str(first + 1),
             "head_exponents": list(self.word),
             "authority": "necessary_only_development"}
            for name in ("duplicate-fixture-A", "duplicate-fixture-B")
        ]
        config = {**self.config, "max_seeds": 2, "strata": entries}
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "events.jsonl"
            p.run_probe(config, out, development=True)
            events = [json.loads(line) for line in out.read_text().splitlines()]
            self.assertEqual(sum(e["type"] == "seed_rejected" for e in events), 1)
            p.run_probe(config, out, development=True, resume=True)
            events = [json.loads(line) for line in out.read_text().splitlines()]
            self.assertEqual(sum(e["type"] == "seed_rejected" for e in events), 1)

    def test_provenance_gate_and_dev_mode(self) -> None:
        entry={"id":"fixture-not-licensed","lower":str(self.lo),
               "upper":str(self.hi),"head_exponents":list(self.word),
               "authority":"necessary_only_development"}
        c={**self.config,"strata":[entry]}
        with self.assertRaises(ValueError):
            p.validate_config(c)
        ok, ss=p.validate_config(c,development=True)
        self.assertTrue(ss[0].count>=1)
        self.assertFalse(p.feasibility(ok,ss)['license_verified_by_code'])
        self.assertEqual(p.feasibility(ok,ss)['status'], 'ready_unlicensed_development')
        a=p.stratum_seed(ss[0],0,'abc')
        self.assertEqual(a%ss[0].modulus,ss[0].residue)
        self.assertTrue(self.lo<=a<self.hi)
        self.assertEqual(a,p.stratum_seed(ss[0],0,'abc'))
        claimed={**entry,"authority":"source_claimed_S129"}
        with self.assertRaises(ValueError):
            p.validate_config({**c,"strata":[claimed]})
        claimed['provenance']={"source_path":"s129-record", "git_blob":"sha", 
              "class_id":"one-of-16","license_hypotheses":"external conditional"}
        ok,_=p.validate_config({**c,"strata":[claimed]})
        self.assertTrue(ok)

    def test_bound_rejections(self) -> None:
        for key,val in (("max_seeds",2049),("max_total_odd_steps",2_000_001),
                        ("max_odd_steps_per_seed",20_001),("max_wall_seconds",301)):
            with self.assertRaises(ValueError):
                p.validate_config({**self.config,key:val})
        cfg,strata=p.validate_config(self.config)
        horizons=p.feasibility(cfg,strata)['horizon_access']
        self.assertFalse(horizons['GNP6_s_ge_80000'])
        self.assertFalse(horizons['CB10_s_ge_8000000'])

    def test_stream_and_resume_not_overwritten(self) -> None:
        entry={"id":"fixture-not-licensed","lower":str(self.lo),
               "upper":str(self.hi),"head_exponents":list(self.word),
               "authority":"necessary_only_development"}
        c={**self.config,"strata":[entry]}
        with tempfile.TemporaryDirectory() as td:
            output=Path(td)/'events.jsonl'
            first=p.run_probe(c,output,development=True)
            self.assertEqual(first['completed'],1)
            lines=[json.loads(x) for x in output.read_text().splitlines()]
            self.assertTrue(any(x['type']=='seed_begin' for x in lines))
            self.assertTrue(any(x['type']=='seed_end' for x in lines))
            self.assertTrue(any(x['type']=='chunk' for x in lines))
            before=len(lines)
            p.run_probe(c,output,resume=True,development=True)
            lines=[json.loads(x) for x in output.read_text().splitlines()]
            self.assertEqual(len([x for x in lines if x['type']=='seed_end']),1)
            self.assertGreater(len(lines),before)
            with self.assertRaises(FileExistsError):
                p.run_probe(c,output,development=True)

    def test_interrupted_chunk_preservation_and_resume(self) -> None:
        entry={"id":"fixture-not-licensed","lower":str(self.lo),
               "upper":str(self.hi),"head_exponents":list(self.word),
               "authority":"necessary_only_development"}
        c={**self.config,"strata":[entry],"max_odd_steps_per_seed":5,
           "chunk_steps":1}
        original_trace=p.trace_seed
        first=[True]
        def cut(*args, **kwargs):
            callback=kwargs['chunk']
            def wrapped(*row):
                callback(*row)
                if first[0]:
                    first[0]=False
                    raise KeyboardInterrupt('fixture interruption')
            kwargs['chunk']=wrapped
            return original_trace(*args, **kwargs)
        with tempfile.TemporaryDirectory() as td:
            output=Path(td)/'events.jsonl'
            try:
                p.trace_seed=cut
                with self.assertRaises(KeyboardInterrupt):
                    p.run_probe(c,output,development=True)
            finally:
                p.trace_seed=original_trace
            before=[json.loads(s) for s in output.read_text().splitlines()]
            self.assertEqual(len([e for e in before if e['type']=='seed_begin']),1)
            self.assertEqual(len([e for e in before if e['type']=='chunk']),1)
            self.assertEqual(len([e for e in before if e['type']=='seed_end']),0)
            p.run_probe(c,output,resume=True,development=True)
            after=[json.loads(s) for s in output.read_text().splitlines()]
            self.assertEqual(len([e for e in after if e['type']=='seed_end']),1)
            self.assertEqual({e['epoch'] for e in after if e['type']=='seed_begin'}, {0,1})
            self.assertGreater(len(after),len(before))

    def test_resume_rejects_changed_mode_and_config(self) -> None:
        entry={"id":"fixture-not-licensed","lower":str(self.lo),
               "upper":str(self.hi),"head_exponents":list(self.word),
               "authority":"necessary_only_development"}
        c={**self.config,"strata":[entry]}
        with tempfile.TemporaryDirectory() as td:
            output=Path(td)/'events.jsonl'
            p.run_probe(c,output,development=True)
            with self.assertRaises(ValueError):
                p.run_probe({**c,'run_id':'changed'},output,development=True,resume=True)
            with self.assertRaises(ValueError):
                p.run_probe(c,output,development=False,resume=True)



class IndependentEventReplay(unittest.TestCase):
    def test_independent_replay_on_stream(self) -> None:
        import fr04_replay
        word=(1,)+(2,)*17
        lo=p.ROOT_LOW
        config={"schema":"fr04_probe_config_v1","run_id":"replay-fixture",
                "sampling_salt":"abc","max_seeds":1,"max_odd_steps_per_seed":5,
                "max_total_odd_steps":10,"max_wall_seconds":10,"chunk_steps":1,
                "strata":[{"id":"dev","lower":str(lo),"upper":str(lo+(1<<41)),
                           "authority":"necessary_only_development",
                           "head_exponents":list(word)}]}
        with tempfile.TemporaryDirectory() as td:
            path=Path(td)/'stream.jsonl'
            p.run_probe(config,path,development=True)
            result=fr04_replay.check_events(path,allow_partial=False)
            self.assertEqual(result['completed_attempts'],1)
            self.assertGreaterEqual(result['observed_chunk_steps'],1)
            lines=[json.loads(x) for x in path.read_text().splitlines()]
            chunks=[x for x in lines if x['type']=='chunk']
            if chunks:
                chunks[0]['start_integer']='3'
                with tempfile.TemporaryDirectory() as td2:
                    invalid=Path(td2)/'bad.jsonl'
                    invalid.write_text(''.join(json.dumps(x)+'\n' for x in lines))
                    with self.assertRaisesRegex(ValueError,'wrong chunk starting'):
                        fr04_replay.check_events(invalid)


if __name__=='__main__':
    unittest.main(verbosity=2)
