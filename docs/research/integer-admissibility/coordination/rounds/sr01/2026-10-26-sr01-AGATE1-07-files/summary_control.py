"""One fixed summary alias; no new native history or certificate reconstruction."""
from __future__ import annotations
import argparse
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import resource
import signal

LEAF_SHA = '5c0a9b9097c5db2f8e7541593c9f7c8a99c90a2ed5197b0900913360881bcae8'


def require(test: bool, message: str) -> None:
    if not test:
        raise ValueError(message)


def summary(xs: list[int]) -> dict:
    s = set(xs)
    return {
        'size': len(xs), 'minimum': min(xs), 'maximum': max(xs),
        'minimum_spacing': min(b-a for a,b in zip(xs,xs[1:])),
        'native_residue_condition': all(x % 4 == 3 and x % 3 != 0 for x in xs),
        'old_gap_counts': {str(d): sum(x <= 68028 and x+d in s for x in xs)
                           for d in (4,8,12,16,20,24)},
    }


def main() -> None:
    signal.alarm(20)
    resource.setrlimit(resource.RLIMIT_AS, (128*1024*1024,)*2)
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--leaves',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True)
    args = ap.parse_args()
    raw = args.leaves.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == LEAF_SHA, 'accepted leaf identity')
    leaves = [json.loads(line) for line in raw.splitlines()]
    old = sorted(r['x'] for r in leaves if r['action']=='survive')
    require(1055 in old and 67535 not in old, 'declared replacement')
    alias = sorted((set(old)-{1055}) | {67535})
    require(summary(old) == summary(alias), 'summary equality')
    q = Fraction(1<<485,3**306)
    r = Fraction(67583,67535)
    require(r < q, 'alias violates ratio exclusion')
    hit = []
    for row in leaves:
        w = row['word']; a = 0; rho = 0
        for j,b0 in enumerate(w):
            b = int(b0)
            rho = (3 if b else 1)*rho+b*(1<<j)
            a += b
        k = len(w)
        if ((3**a)*67535+rho) % (1<<k) == 0:
            hit.append({'word':w,'length':k,'odd_count':a,'action':row['action']})
    require(len(hit)==1 and hit[0]['action']=='contract', 'one old rejecting leaf')
    require((1<<hit[0]['length']) > 3**hit[0]['odd_count'], 'stored contraction')
    out = {
        'status':'PASS_STATIC_SUMMARY_ALIAS_AUTHOR_CHECK',
        'old_summary':summary(old), 'alias_summary':summary(alias),
        'alias_rule':'(E64 minus {1055}) union {67535}',
        'alias_pair':[67535,67583], 'alias_ratio':{'numerator':r.numerator,'denominator':r.denominator},
        'ratio_below_Q':True, 'missing_native_history':hit[0],
        'existing_leaf_tests':len(leaves), 'new_native_edges':0,
        'interpretation':'Static residue/size/extrema/min-gap summaries do not imply the ratio obstruction. The alias is NOT E64 and NOT a target survivor.',
        'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'leaf_sha256':LEAF_SHA,
    }
    with args.output.open('x',encoding='utf-8') as f:
        json.dump(out,f,indent=2,sort_keys=True); f.write('\n')
    print(json.dumps(out,indent=2))
    signal.alarm(0)

if __name__ == '__main__':
    main()
