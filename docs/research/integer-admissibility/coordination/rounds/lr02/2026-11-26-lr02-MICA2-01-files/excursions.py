"""MICA2 bounded first-return count-excursion discriminator. See run.md."""
from __future__ import annotations
import argparse
from collections import Counter
import json
from pathlib import Path
import random
import time


def step(x: int) -> int:
    return (3*x+1)//2 if x & 1 else x//2


def path(seed: int, length: int) -> list[int]:
    xs = [seed]
    for _ in range(length):
        if xs[-1] <= 2:
            break
        xs.append(step(xs[-1]))
    return xs


def scan(seed: int, n: int, u: int, shifts: int, counts: Counter, selected: dict, deadline: float, limit: int) -> None:
    xs = path(seed, n+shifts)
    # Do not inspect past the declared n+shifts trajectory horizon.
    xs = xs[:n+shifts+1]
    if len(xs) <= n:
        counts['too_short'] += 1
        return
    prefix = [0]
    for x in xs[:-1]:
        prefix.append(prefix[-1]+(x&1))
    max_offset = min(shifts, len(xs)-1-n)
    for i in range(max_offset+1):
        if time.monotonic() >= deadline or counts['offsets'] >= limit:
            return
        counts['offsets'] += 1
        if prefix[i+n]-prefix[i] != u:
            continue
        counts['count_matches'] += 1
        x,y = xs[i],xs[i+n]
        if x<=y or i==max_offset:
            continue
        direction = (x&1)-(y&1)
        if not direction:
            continue
        counts['examined'] += 1
        trace = [[0,x,y,0,x-y]]
        depths = [0]
        cross = None
        closed = False
        for k in range(1,min(32,max_offset-i)+1):
            j=i+k
            d = u-(prefix[j+n]-prefix[j])
            X,Y = xs[j],xs[j+n]
            a,b = xs[j-1]&1,xs[j+n-1]&1
            h = direction*d
            if h < 0:
                raise AssertionError('skipped count zero')
            # In upper excursions swap the endpoint roles, so scaled gap is integral.
            A,B = (X,Y) if direction==1 else (Y,X)
            p,q = (a,b) if direction==1 else (b,a)
            Z = A-3**h*B
            prev = trace[-1][4]
            prev_h = depths[-1]
            if k==1 and direction==-1:
                prev = -prev
            if 2*Z != 3**p*prev+p-3**h*q:
                raise AssertionError('scaled gap recurrence')
            if prev<0 and Z>=0:
                raise AssertionError('negative half-line invariant')
            if prev>=0 and Z<0:
                if not (p,q) in ((1,1),(0,1)) or not 0<prev<3**(prev_h-1):
                    raise AssertionError('crossing grammar')
                cross = k
            depths.append(h)
            trace.append([k,X,Y,d,Z])
            if d==0:
                closed=True
                break
        depth=max(depths)
        if cross is not None:
            counts[f'crossings_{direction}'] += 1
        if closed:
            k=trace[-1][0]
            X,Y=xs[i+k],xs[i+n+k]
            eligible=min(xs[i:i+n+k+1])>2 and len(set(xs[i:i+n]))==n and len(set(xs[i+k:i+n+k]))==n
            least=x<=2**n and X<=2**n
            flipped=Y>X
            counts[f'return_{direction}_depth_{depth}'] += 1
            counts['eligible_returns'] += int(eligible)
            counts['least_eligible_returns'] += int(eligible and least)
            if direction==1 and X>=Y and (X-Y)*x >= (x-y)*X:
                raise AssertionError('lower excursion nonflip failed')
            if direction==-1 and 2*3**u>2**n and (X<=Y or (X-Y)*x<=(x-y)*X):
                raise AssertionError('upper excursion failed')
            if direction==1 and flipped:
                counts['lower_flips'] += 1
                counts['eligible_lower_flips'] += int(eligible and least)
            category='lower_flip' if direction==1 and flipped else ('lower_deep' if direction==1 and depth>=2 else ('upper' if direction==-1 else 'unit'))
        else:
            counts['incomplete'] += 1
            if cross is None:
                continue
            category='incomplete_crossing'
            eligible=least=False
            k=trace[-1][0]
        key=(n,u,category)
        rec=dict(seed=seed,offset=i,n=n,u=u,category=category,trace=trace,closed=closed,eligible=eligible,least=least,cross=cross,depth=depth,shifts=k,original_bits=''.join(str(t&1) for t in xs[i:i+k]),incoming_bits=''.join(str(t&1) for t in xs[i+n:i+n+k]))
        rank=(eligible and least,eligible,depth>=2,-k)
        if key not in selected or rank>selected[key][0]:
            selected[key]=(rank,rec)


def main() -> None:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--evaluator',type=Path,required=True)  # explicit version path, not used for scoring
    ap.add_argument('--output',type=Path,required=True)
    ap.add_argument('--requests',type=Path,required=True)
    args=ap.parse_args()
    if not args.evaluator.is_file():
        raise FileNotFoundError(args.evaluator)
    selected={}
    rng=random.Random(2601126)
    small=[rng.randrange(3,4096) for _ in range(64)]+[41,108]
    batches=[('measured',[(485,306,[11750041759],96),(62,39,[41],96),(8,5,[108],96)],15),('bounded',[(485,306,list(range(11750041759-8,11750041759+9)),96),(62,39,small,64),(8,5,small,64)],45)]
    total=0
    with args.output.open('x') as out, args.requests.open('x') as requests:
        for label, groups, seconds in batches:
            started=time.monotonic()
            deadline=started+seconds
            for n,u,seeds,shifts in groups:
                counts=Counter()
                attempted=0
                for seed in seeds:
                    if total+counts['offsets']>=12000 or time.monotonic()>=deadline:
                        break
                    attempted+=1
                    scan(seed,n,u,shifts,counts,selected,deadline,12000-total)
                total+=counts['offsets']
                record=dict(batch=label,row=[n,u],attempted_seeds=attempted,counts=dict(counts),elapsed_seconds=time.monotonic()-started)
                print(json.dumps(record),flush=True)
                out.write(json.dumps(record)+'\n');out.flush()
        # Include at most six structurally contrasting pairs; no top-score ranking.
        order={'lower_flip':0,'lower_deep':1,'incomplete_crossing':2,'upper':3,'unit':4}
        choices=sorted((rec for _,rec in selected.values()),key=lambda r:(order[r['category']],not(r['eligible'] and r['least']),-r['n']))[:6]
        for rec in choices:
            out.write(json.dumps({'selected':rec})+'\n');out.flush()
            for offset,label in [(rec['offset'],'original'),(rec['offset']+rec['shifts'],'returned')]:
                if label=='returned' and not rec['closed']:
                    continue
                req=dict(seed=str(rec['seed']),offset=offset,length=rec['n'],expected_row=[rec['n'],rec['u']],provenance=dict(generator='MICA2 bounded count excursion pilot',phase=label,reason=rec['category'],prior_coverage='SRRA-R7/R8; deeper mechanism candidate',contrast=f"seed={rec['seed']},offset={rec['offset']},k={rec['shifts']},depth={rec['depth']}"))
                requests.write(json.dumps(req)+'\n');requests.flush()
        print(json.dumps({'total_offsets':total,'selected_pairs':len(choices)}),flush=True)


if __name__=='__main__':
    main()
