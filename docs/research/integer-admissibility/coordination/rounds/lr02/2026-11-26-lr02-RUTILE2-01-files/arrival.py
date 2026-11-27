"""RUTILE2 bounded common-future contrasts and reverse-debt envelopes."""
from __future__ import annotations

import argparse
from collections import Counter
from fractions import Fraction as F
import json
from pathlib import Path
import sys

SHARED = Path(__file__).resolve().parent.parent / '2026-11-26-lr02-CPR1-01-files'
sys.path.insert(0, str(SHARED))
from evaluate import evaluate_request


def states(seed: int, horizon: int) -> list[int]:
    out = [seed]
    for _ in range(horizon):
        x = out[-1]
        out.append((3*x+1)//2 if x % 2 else x//2)
    return out


def inverse_motif(anchor: int, word: str) -> int | None:
    x = anchor
    for bit in reversed(word):
        if bit == '0':
            x *= 2
        else:
            x, r = divmod(2*x-1, 3)
            if r or x <= 0 or x % 2 != 1:
                return None
    return x


def rat(x: F) -> str:
    return f'{x.numerator}/{x.denominator}'


def ceil(x: F) -> int:
    return -((-x.numerator)//x.denominator)


def floor(x: F) -> int:
    return x.numerator//x.denominator


def envelope(v: dict, stride: int) -> dict:
    """Use anchor, deterministic tail, and sparse reverse counts, not internal states."""
    k = v['minimum_observed_at']
    m = int(v['minimum_observed'])
    w = v['word']; a = w[:k].count('1')
    reverse = w[:k][::-1]
    q = F(1); low = F(0); high = F(0)
    for j in range(0, k, stride):
        block = reverse[j:j+stride]
        p = block.count('1'); e = len(block)-p
        low += (F(3, 2)**p-1)/(q*2**e)
        high += sum((min(F(1, 3), F(3, 2)**i/(3*q)) for i in range(1, p+1)), F(0))
        q *= 2**len(block)/F(3**p)
        zlo = max(m+1, ceil(q*(m-high)))
        zhi = floor(q*(m-low))
        if zlo > zhi:
            raise ArithmeticError('Native observed path contradicts interval')
        low = m-F(zhi)/q
        high = m-F(zlo)/q
    actual = m - F(int(v['start']))/q
    if not low <= actual <= high:
        raise ArithmeticError('Actual debt outside envelope')
    theta = F(3**v['u'], 2**v['n']); g = 1-theta; y = int(v['end'])
    rlo = (F(y)/(q*(m-low))-theta)/g
    rhi = (F(y)/(q*(m-high))-theta)/g
    r = F(int(v['root_share']['numerator']), int(v['root_share']['denominator']))
    if not rlo <= r <= rhi:
        raise ArithmeticError('Actual root share outside envelope')
    # Distinct-source and disjoint pair bounds are separate prior estimates.
    c_floor = F(3*(m+1)+1,3*(m+1))**a
    pairs = max(0,a-(k+1)//2)
    c_pair = F(3*(m+1)+1,3*(m+1))**(a-2*pairs)*F(9*(m+1)+5,9*(m+1))**pairs
    first_odd = m+1 if (m+1)%2 else m+2
    c_distinct = F(1)
    for i in range(a):
        z = first_odd+2*i
        c_distinct *= F(3*z+1,3*z)
    prior = min(c_floor,c_pair,c_distinct if v['source_distinct'] else c_floor)
    prior_b = m*(1-1/prior)
    return {'k':k,'m':m,'a':a,'stride':stride,'actual_b':rat(actual),
            'b_lo':rat(low),'b_hi':rat(high),'prior_b_hi':rat(prior_b),
            'share_lo':rat(rlo),'share_hi':rat(rhi),'share_actual':rat(r),
            'b_width_float':float(high-low),'prior_b_hi_float':float(prior_b),
            'b_actual_float':float(actual),'share_lo_float':float(rlo),
            'share_hi_float':float(rhi),'share_actual_float':float(r)}


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,required=True)
    out=parser.parse_args().out
    origins=[(11750041759,485,306,64,620),(41,62,39,16,100),(108,62,39,16,100)]
    all_counts=[]; requests=[]; provenance_pairs=[]
    for origin,n,u,offsets,horizon in origins:
        trajectory=states(origin,horizon); counts=Counter(); first=None; last=None; fallback=None
        for s in range(offsets):
            anchor=trajectory[s]
            for k in range(3,9):
                counts['attempted']+=1
                tail=trajectory[s:s+n-k+1]
                if len(tail)!=n-k+1:
                    raise ArithmeticError('Preregistered horizon insufficient')
                if sum(x%2 for x in tail[:-1])+1!=u:
                    counts['row_mismatch']+=1; continue
                motifs=('1'+'0'*(k-1),'001'+'0'*(k-3))
                starts=[inverse_motif(anchor,motif) for motif in motifs]
                if any(x is None for x in starts):
                    counts['inverse_failure']+=1; continue
                counts['integral_pair']+=1
                if starts[0]-starts[1]!=1:
                    raise ArithmeticError('Expected unit entrance difference')
                both=[states(x,n) for x in starts]
                if any(path[k:]!=tail for path in both):
                    raise ArithmeticError('Failed full common-tail join')
                survived=all(min(path)>2 for path in both)
                distinct=all(len(set(path[:-1]))==n for path in both)
                if not survived: counts['non_survival']+=1
                if not distinct: counts['non_distinct']+=1
                if not (survived and distinct):
                    if fallback is None: fallback=(s,k,anchor,motifs,starts)
                    continue
                counts['eligible_pair']+=1
                candidate=(s,k,anchor,motifs,starts)
                if first is None: first=candidate
                last=candidate
        chosen=[]
        if first is not None:
            chosen=[first] if first==last else [first,last]
        elif fallback is not None:
            chosen=[fallback]
        all_counts.append({'origin':origin,'row':[n,u],**dict(counts),'pairs_selected':len(chosen)})
        for s,k,anchor,motifs,starts in chosen:
            provenance_pairs.append({'origin':origin,'offset':s,'k':k,'anchor':anchor,'starts':starts,'motifs':motifs})
            for motif,start in zip(motifs,starts):
                requests.append({'seed':str(start),'offset':0,'length':n,'expected_row':[n,u],
                    'provenance':{'generator':'RUTILE2 equal-count one-odd inverse motifs',
                    'phase':'inverse prefix then exact common future',
                    'reason':'compare common-tail arrival with fixed detuning',
                    'prior_coverage':'PRC1 fixed-count edits; SRRA R1-R8; new reverse-count envelope candidate',
                    'contrast':f'origin={origin},offset={s},length={k},motif={motif}',
                    'origin_seed':str(origin),'origin_offset':s,'anchor':str(anchor),'motif':motif}})
    if len(requests)>12: raise ArithmeticError('Output cap exceeded')
    with (out/'requests.jsonl').open('x') as f:
        for request in requests: f.write(json.dumps(request,sort_keys=True)+'\n')
    results=[]
    with (out/'witnesses-01.jsonl').open('x') as f:
        for request in requests:
            record=evaluate_request(request)
            f.write(json.dumps(record,sort_keys=True)+'\n')
            results.append((request['provenance']['contrast'],record))
    controls=[json.loads(line) for line in (out/'controls-replay.jsonl').read_text().splitlines()]
    results += [(x['request']['provenance']['label'],x) for x in controls]
    diagnostics=[]
    for label,record in results:
        v=record['observed_or_lifted'] or record['least']
        diagnostics.append({'label':label,'word_id':v['word_id'],'start':v['start'],'end':v['end'],
             'survival':v['survives_above_two'],'distinct':v['source_distinct'],
             'least_address':v['least_positive_address'],
             'envelopes':[envelope(v,s) for s in (max(1,v['minimum_observed_at']),64,16)]})
    with (out/'diagnostics.json').open('x') as f:
        json.dump({'counts':all_counts,'pairs':provenance_pairs,'diagnostics':diagnostics},f,indent=2,sort_keys=True)
        f.write('\n')
    print(json.dumps({'counts':all_counts,'pairs':provenance_pairs,
         'diagnostics':[{**{k:v for k,v in d.items() if k!='envelopes'},'envelopes':[
         {k:v for k,v in e.items() if not isinstance(v,str)} for e in d['envelopes']]} for d in diagnostics]},indent=2))

if __name__=='__main__':
    main()
