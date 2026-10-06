#!/usr/bin/env python3
"""FLDR1's independent finite check of FOX2's released-boundary outer test.

Coefficients come from the Green sum. All admissible plateau lengths are
intersected as a single list before the final interval comparison.
This is not a check of full-R1 survival or of universal motif occurrence.
"""
from __future__ import annotations
import argparse
from datetime import datetime
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import platform
import time
from zoneinfo import ZoneInfo

RISES = (1, 10, 17, 25, 34, 41)
CEILING = 1 << 30
PERIOD = 3 * (1 << 19)
MAX_LIFTED = 2_100_000
WORD = '101011010110101011010110101011010110101011'


def v2(n: int) -> int:
    if n <= 0:
        raise ValueError('positive valuation argument required')
    return (n & -n).bit_length() - 1


def coefficients() -> tuple[list[dict], list[int]]:
    m = [(317*i)//200 for i in range(44)]
    a = [m[i+1]-m[i]-1 for i in range(43)]
    if ''.join(str(x) for x in a[1:43]) != WORD:
        raise RuntimeError('mechanical word mismatch')
    out = []
    for p,q in zip(RISES, RISES[1:]):
        c = {
            k: sum((1 << (m[i]-m[p])) * 3**(q-i-1)
                   * (1 if p < i <= p+k else 2) for i in range(p,q))
            for k in range(1,q-p)
        }
        den = 1 << (m[q]-m[p]+1)
        if c[2]-c[q-p-1] >= 2*den:
            raise RuntimeError('local uniqueness bound failed')
        out.append(dict(P=2*3**(q-p), Q=den, C=c, d=q-p,
                        a_first=a[p+1], a_last=a[q-1], a_next=a[q+1]))
    return out,a


def step(r: int, t: dict, *, released: bool = False) -> int | None:
    if r <= 0 or r % 4 != 3 or r % 3 == 0:
        return None
    first = 3+t['a_first']-v2(9*r+5)
    if first not in (0,1):
        return None
    ks = [k for k in range(1,t['d']) if int(k>=2)==first]
    nums = [t['P']*r+t['C'][k] for k in ks]
    ceil_lo = -(-min(nums)//t['Q'])
    s = ceil_lo + (3-ceil_lo)%4
    if s <= 0 or s*t['Q'] > max(nums):
        return None
    # The SAME plateau length determines the last height at q-1.
    ks = [k for k in ks if ((1 << (1+t['a_last']+int(k==t['d']-1)))*s)%9 in (4,7)]
    if not ks:
        return None
    nums = [t['P']*r+t['C'][k] for k in ks]
    if not min(nums) <= s*t['Q'] <= max(nums):
        return None
    tail = 3+t['a_next']-v2(9*s+5)
    if (tail<=1 if released else tail in (0,1)):
        return s
    return None


def audit() -> dict:
    started = datetime.now(ZoneInfo('America/Los_Angeles')).isoformat()
    clock = time.monotonic()
    templates,a = coefficients()
    increment_num = templates[0]['P']*PERIOD
    if increment_num % templates[0]['Q']:
        raise RuntimeError('period does not give an integer translate')
    increment = increment_num//templates[0]['Q']
    if PERIOD%12 or increment%(32*9) or increment != 1889568:
        raise RuntimeError('period invariance guard failed')
    pairs=[]
    inputs=0
    for r in range(3, PERIOD+1, 4):
        if r%3==0:
            continue
        inputs += 1
        out=step(r,templates[0])
        if out is not None:
            pairs.append((r,out))
    print(f'first period: {inputs} tested, {len(pairs)} accepted', flush=True)
    counts=[0]*5
    penultimate=[]
    survivors=[]
    for ri,(base,first) in enumerate(pairs):
        for k in range((CEILING-base)//PERIOD+1):
            r=base+k*PERIOD
            s=first+k*increment
            counts[0]+=1
            if counts[0]>MAX_LIFTED:
                raise RuntimeError('registered lift cap exceeded')
            for stage,t in enumerate(templates[1:],1):
                s=step(s,t,released=(stage==4))
                if s is None:
                    break
                counts[stage]+=1
                if stage==3:
                    penultimate.append(dict(first_rise_state=r, state_at_rise34=s))
            else:
                survivors.append(r)
        if (ri+1)%800==0:
            print(f'period pairs processed {ri+1}/{len(pairs)}; counts {counts}',flush=True)
    result=dict(status='completed', source='FLDR1 independent list-of-K implementation',
                started=started, completed=datetime.now(ZoneInfo('America/Los_Angeles')).isoformat(),
                python=platform.python_version(), elapsed_seconds=round(time.monotonic()-clock,3),
                code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                motif_word=WORD, relative_rises=[t-1 for t in RISES],
                period=PERIOD, endpoint_increment=increment, ceiling=CEILING,
                first_period_inputs=inputs, first_period_accepted=len(pairs),
                period_pairs_sha256=hashlib.sha256(json.dumps(pairs,separators=(',',':')).encode()).hexdigest(),
                stage_counts=counts, penultimate=penultimate, survivors=survivors,
                templates=templates, no_universal_occurrence_claim=True)
    result['matches_published_claim']=(inputs==262144 and len(pairs)==2952 and
                                      counts==[2015234,21638,418,8,0] and not survivors)
    return result


def main() -> None:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--output',type=Path,required=True)
    args=p.parse_args()
    r=audit()
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:r[k] for k in ('first_period_inputs','first_period_accepted','stage_counts',
                                     'period_pairs_sha256','matches_published_claim','elapsed_seconds')},indent=2),flush=True)
    if not r['matches_published_claim']:
        raise SystemExit('DISCREPANCY: evidence saved; do not accept dependent claims')

if __name__=='__main__':
    main()
