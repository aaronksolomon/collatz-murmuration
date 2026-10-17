#!/usr/bin/env python3
"""Fixed arithmetic/engineering fixtures only; not an exploratory E2 panel."""
import tempfile
import subprocess
import sys
import json
import unittest
from collections import Counter
from pathlib import Path

import mink_e2 as e2


LIMITS = {'max_cases': 8, 'max_pairs': 24, 'max_roots': 2048,
          'max_transitions': 2000000, 'max_output_bytes': 10000000,
          'max_state_bits': 512, 'max_exponent_sum': 4096,
          'max_seconds': 60, 'heartbeat_pairs': 10}
Q_X = (7,11,47,71,107,161,121,175,263,395,593,445,167,251,377,283,481,361,271,143,215,323,485,221,83,125,17)
Q_E = (1,1,1,1,1,2,2,1,1,1,2,3,1,1,2,1,2,2,1,1,1,1,4,3,1,3,2)


def preset_q27():
    return {'name': 'Q27_1_3_5_adverse', 'source': 'OTTER14/27 exact saved Q27 root/exponent witness',
            'cap_mode': 'canonical', 'slots': [
                {'word':[ee], 'start': None if j in (1,3,5) else x}
                for j, (x, ee) in enumerate(zip(Q_X, Q_E))],
            'selected_joins': [1,3,5]}


def config(max_state=700):
    return {'mode':'presets', 'max_state':max_state, 'cap_mode':'uniform',
            'terminal_canonical_cap': False, 'limits': LIMITS}


class ExactFixtures(unittest.TestCase):
    def test_native_cylinders(self):
        for word, residue, modulus, root, terminal in [
            ((1,),3,4,3,5), ((2,),1,8,1,1), ((3,),13,16,13,5),
            ((1,2),11,16,11,13)]:
            b=e2.block(word)
            self.assertEqual((b.native,b.modulus),(residue,modulus))
            self.assertEqual(e2.replay(root,word)[1],terminal)
            self.assertIsNone(e2.replay(root+2,word))

    def test_odd_valuation_matters(self):
        self.assertEqual(e2.replay(7,(1,1)),((7,11),17))
        self.assertIsNone(e2.replay(1,(1,)))
        self.assertIsNone(e2.replay(5,(3,)))

    def test_strict_caps(self):
        self.assertEqual(e2.strict_integer_cap(6,3),1)
        self.assertEqual(e2.strict_integer_cap(7,3),2)

    def test_trivial_cycle_positive(self):
        c={'name':'fixture:2,2,2','slots':[{'word':[2],'start':None} for _ in range(3)],
           'selected_joins':[0,1,2]}
        cfg=config(max_state=1)
        lim=e2.Limits(cfg)
        ins=e2.validation(c,cfg,lim)
        row=e2.run_case(ins,lim,lambda unused: None)
        self.assertEqual(row['exact_scalar_points'],1)
        self.assertEqual(row['all_actual_indexed_joins'],1)
        self.assertEqual(row['inclusion_minimal_cores'],[])
        self.assertEqual(row['mask_histogram'],{7:1})

    def test_negative_determinant_analytic_control(self):
        c={'name':'fixture:1,1,1','slots':[{'word':[1],'start':None} for _ in range(3)],
           'selected_joins':[0,1,2]}
        cfg=config(max_state=17)
        lim=e2.Limits(cfg)
        row=e2.run_case(e2.validation(c,cfg,lim),lim,lambda _:None)
        self.assertLess(int(row['D']),0)
        self.assertEqual(row['earliest_empty'],'product by D<=0')

    def test_q27_broken_scalar_and_alternative(self):
        c=preset_q27()
        cfg=config(700)
        limits=e2.Limits(cfg)
        instance=e2.validation(c,cfg,limits)
        caps=instance['caps']
        self.assertTrue(all(x <= cap for x,cap in zip(Q_X,caps)))
        for left,right in [(11,71),(71,11)]:
            values=list(Q_X); values[1]=left; values[3]=right; values[5]=161
            terminals=[e2.replay(x,(ee,))[1] for x,ee in zip(values,Q_E)]
            self.assertEqual(sum(values),sum(terminals))
            self.assertEqual(e2.prod(values),e2.prod(terminals))
            self.assertTrue(all(x<=cap for x,cap in zip(values,caps)))
            mask=sum((1<<j) for j,i in enumerate((1,3,5)) if terminals[i]==values[(i+1)%len(values)])
            self.assertEqual(mask,6 if left==11 else 4)
            self.assertGreater(len([i for i,z in enumerate(terminals) if z!=values[(i+1)%len(values)]]),2)

    def test_minimal_core_removal_witnesses(self):
        hist=Counter({1:1,2:1,4:1})
        reps={1:{'source_roots':[1]},2:{'source_roots':[2]},4:{'source_roots':[3]}}
        feasible,cores=e2.subset_results(hist,reps,[0,1,2])
        self.assertEqual(feasible['3']['count'],0)
        self.assertIn(3,[c['bitmask'] for c in cores])
        self.assertEqual(cores[0]['removal_witnesses']['0']['source_roots'],[2])

    def test_partial_pair_budget_flag(self):
        c={'name':'fixture:partial','slots':[{'word':[2],'start':None} for _ in range(3)],
           'selected_joins':[0,1,2]}
        cfg=config(41)
        cfg['limits']=dict(LIMITS,max_pairs=1)
        lim=e2.Limits(cfg)
        row=e2.run_case(e2.validation(c,cfg,lim),lim,lambda _:None)
        self.assertTrue(row['status'].startswith('partial'))
        self.assertEqual(row['core_status'],'not certified: incomplete pair enumeration')

    def test_analytic_component_counts_agree_with_exact_join_on_fixed_fixture(self):
        c={'name':'fixture:joins','slots':[{'word':[1],'start':None},
           {'word':[2],'start':None}, {'word':[1],'start':None}],
           'selected_joins':[0,1,2]}
        cfg=config(63)
        lim=e2.Limits(cfg)
        ins=e2.validation(c,cfg,lim)
        analytic=e2.analytic_components(ins)
        grids=ins['grids']
        self.assertEqual(int(analytic['0']['count']),
                         e2.prod(len(g) for g in grids))
        count_0=0
        count_02=0
        for a in grids[0].values():
            for b in grids[1].values():
                for d in grids[2].values():
                    if a.terminal == b.root:
                        count_0 += 1
                        if d.terminal == a.root:
                            count_02 += 1
        self.assertEqual(int(analytic['1']['count']),count_0)
        self.assertEqual(int(analytic['5']['count']),count_02)

    def test_repair_requires_old_join_subset_preserved(self):
        a={'source_roots':[3,11,17], 'bad_join_indices':[0,1]}
        b={'source_roots':[11,3,17], 'bad_join_indices':[0]}
        self.assertIn('no observed',e2.observed_repair({1:a,6:b})['status'])
        found=e2.observed_repair({4:a,6:b})
        self.assertEqual(found['examples'][0]['preserved_join_mask'],4)
        self.assertEqual(found['examples'][0]['newly_satisfied_bits'],2)
        self.assertEqual(found['examples'][0]['newly_true_original_joins'],[1])
        self.assertEqual(found['examples'][0]['coordination_cyclic_distance'],1)

    def test_cli_fixed_trivial_smoke_and_durable_output(self):
        fixed={'name':'fixture:trivial','slots':[{'word':[2],'start':None}
               for _ in range(3)],'selected_joins':[0,1,2]}
        cfg=config(1)
        cfg['cases']=[fixed]
        with tempfile.TemporaryDirectory() as temp:
            directory=Path(temp)
            inp=directory/'fixture.json'
            out=directory/'out'
            inp.write_text(json.dumps(cfg),encoding='utf-8')
            command=[sys.executable,str(Path(e2.__file__)), '--config',str(inp),
                     '--output-dir',str(out)]
            result=subprocess.run(command,capture_output=True,text=True,timeout=5)
            self.assertEqual(result.returncode,0,result.stderr)
            summary=json.loads((out/'summary.json').read_text())
            case=json.loads((out/'cases.jsonl').read_text().strip())
            survivors=[json.loads(x) for x in (out/'survivors.jsonl').read_text().splitlines()]
            self.assertEqual(summary['status'],'complete')
            self.assertEqual(summary['cases_completed'],1)
            self.assertEqual(case['all_actual_indexed_joins'],1)
            self.assertEqual(survivors[0]['roots'],[1,1,1])
            self.assertEqual(int(case['analytic_component_counts']['7']['count']),1)

    def test_per_root_odd_transition_ceiling(self):
        lim=e2.Limits(config(1))
        with self.assertRaisesRegex(RuntimeError,'per-root'):
            lim.count_replay(tuple([1]*2049),1)
        self.assertEqual(lim.transitions,0)

    def test_exact_affine_moment_weight(self):
        b=e2.block((1,2))
        for k in (0,1,3):
            x=b.native+b.modulus*k
            states,z=e2.replay(x,b.word)
            self.assertEqual(z,b.base_end+2*b.a*k)
            self.assertEqual(z-x,b.base_end-b.native+2*(b.a-b.p)*k)


if __name__=='__main__':
    unittest.main(verbosity=2)
