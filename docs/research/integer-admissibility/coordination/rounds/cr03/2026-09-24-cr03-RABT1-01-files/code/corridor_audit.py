"""Bounded exact audit of CR03-R0 corridor-allocation candidate statements.

Standard library only. This audits geometry and local arithmetic, not seed
feasibility, integer cycles, or a new row-exclusion claim.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools as it
import json
import math
import platform
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Iterator


def compositions(total: int, size: int) -> Iterator[tuple[int, ...]]:
    if size == 1:
        yield (total,)
    else:
        for value in range(total + 1):
            for tail in compositions(total - value, size - 1):
                yield (value,) + tail


def bridges(n: int, u: int) -> Iterator[tuple[int, ...]]:
    a = [(t + 1) * n // u - t * n // u - 1 for t in range(u)]
    def visit(values: list[int]) -> Iterator[tuple[int, ...]]:
        t = len(values)
        if t == u:
            yield tuple(values)
        else:
            for h in range(values[-1] + a[t - 1] + 1):
                yield from visit(values + [h])
    yield from visit([0])


def geometry(L: tuple[int, ...]):
    u = len(L)
    O = tuple(t for t in range(u) if L[(t + 1) % u] == L[t] + 1)
    A = tuple(sorted({0, 1, u - 1, *O, *((t + 1) % u for t in O)}))
    H = max(L)
    c = tuple(L.count(h) for h in range(H + 1))
    cor = []
    for p, q in zip(A, A[1:] + (u,)):
        if q == p + 1 and p in O:
            continue
        if q > p + 1:
            cor.append((p, q, L[q % u], L[p]))
    key = (O, A, tuple(L[t] for t in A), c)
    return key, tuple(cor)


def box_count(bounds: list[tuple[int, int]], target: int) -> int:
    dp = {0: 1}
    for lo, hi in bounds:
        if lo > hi:
            return 0
        nxt: dict[int, int] = defaultdict(int)
        for old, count in dp.items():
            for t in range(lo, hi + 1):
                nxt[old + t] += count
        dp = nxt
    return dp.get(target, 0)


def main(output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    counts: Counter[str] = Counter()
    summary = {"status": "running", "python": platform.python_version(),
               "source_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               "scope": "finite geometry/local arithmetic; no seed or cycle search",
               "counts": counts, "rows": []}
    progress = (output / 'progress.jsonl').open('w')
    def checkpoint(phase: str, **details):
        event = {"phase": phase, "elapsed_seconds": round(time.monotonic()-started, 6),
                 "counts": dict(counts), **details}
        progress.write(json.dumps(event, sort_keys=True) + '\n'); progress.flush()
        print(json.dumps(event, sort_keys=True), flush=True)
        (output/'corridor-audit.json').write_text(json.dumps(summary, indent=2, sort_keys=True)+'\n')
    def check(ok: bool, label: str, **details):
        if not ok:
            raise ValueError(json.dumps({"test": label, **details}, default=list))
    def clock():
        if time.monotonic() - started > 45:
            raise TimeoutError('preregistered 45-second wall ceiling')
    try:
        pattern_cap = False
        for n in range(5, 18):
            for u in range(n//2 + 1, n):
                if math.gcd(n,u) != 1 or 2**n - 3**u <= 1:
                    continue
                groups = defaultdict(list); corr = {}
                before = counts['boundary_patterns']
                for L in bridges(n,u):
                    counts['legal_profiles'] += 1
                    key, cs = geometry(L)
                    if not key[0]:
                        check(not any(L), 'mechanical')
                        counts['mechanical_profiles'] += 1
                        continue
                    groups[key].append(L); corr[key] = cs
                for key, population in groups.items():
                    O,A,hs,c = key; H=len(c)-1; cs=corr[key]
                    residual = list(c)
                    for h in hs: residual[h] -= 1
                    encodings = set()
                    for L in population:
                        table = tuple(tuple(L[p+1:q].count(h) for h in range(H+1))
                                      for p,q,lo,hi in cs)
                        check(all(sum(row[h] for row in table)==residual[h] for h in range(H+1)),
                              'table_column', n=n,u=u,L=L)
                        reconstructed = dict(zip(A,hs))
                        for (p,q,lo,hi),row in zip(cs,table):
                            vals = tuple(h for h in range(H,-1,-1) for _ in range(row[h]))
                            check(len(vals)==q-p-1 and all(lo<=h<=hi for h in vals), 'table_row')
                            reconstructed.update(zip(range(p+1,q),vals))
                        check(tuple(reconstructed[t] for t in range(u))==L,'table_decode')
                        encodings.add(table); counts['table_checks'] += 1
                    check(len(encodings)==len(population),'bijection')
                    counts['all_rise_groups'] += 1
                    if any(hi-lo>1 for p,q,lo,hi in cs):
                        continue
                    counts['narrow_groups'] += 1
                    cprime = residual[:]; Ds=Counter(); indexgroups=defaultdict(list)
                    for k,(p,q,lo,hi) in enumerate(cs):
                        d=q-p-1
                        if lo==hi: cprime[lo] -= d
                        else: Ds[hi] += d; indexgroups[hi].append(k)
                    totals = {h:sum(Ds[j] for j in range(1,h+1))-sum(cprime[:h])
                              for h in range(1,H+1)}
                    def predict(pattern=None):
                        bounds = {}
                        for k,(p,q,lo,hi) in enumerate(cs):
                            d=q-p-1
                            if lo==hi:
                                if pattern is not None and pattern[k]!=(lo,lo): return 0,{}
                                continue
                            l,b=0,d
                            if pattern is not None:
                                first,last=pattern[k]
                                if first not in (lo,hi) or last not in (lo,hi): return 0,{}
                                if first==hi: l=max(l,1)
                                else: b=0
                                if last==hi: l=d
                                else: b=min(b,d-1)
                            bounds[k]=(l,b)
                        ways=1; ranges={}
                        for h in range(1,H+1):
                            ids=indexgroups[h]; pairs=[bounds[k] for k in ids]
                            ways *= box_count(pairs,totals[h])
                            for k in ids:
                                l,b=bounds[k]
                                ranges[k]=(max(l,totals[h]-sum(bounds[j][1] for j in ids if j!=k)),
                                           min(b,totals[h]-sum(bounds[j][0] for j in ids if j!=k)))
                        return ways,ranges
                    predicted,_=predict()
                    check(predicted==len(population),'factorization',n=n,u=u,key=key,predicted=predicted,actual=len(population))
                    attained = {tuple((L[p+1],L[q-1]) for p,q,lo,hi in cs) for L in population}
                    patterns=set(attained)
                    for pattern in attained:
                        for k,(p,q,lo,hi) in enumerate(cs):
                            for side in (0,1):
                                for h in range(lo,hi+1):
                                    pairs=list(pattern); z=list(pairs[k]);z[side]=h;pairs[k]=tuple(z)
                                    patterns.add(tuple(pairs))
                    for pattern in sorted(patterns):
                        if counts['boundary_patterns']>=200000:
                            pattern_cap=True; break
                        actual=[L for L in population if tuple((L[p+1],L[q-1]) for p,q,lo,hi in cs)==pattern]
                        ways,ranges=predict(pattern)
                        check(ways==len(actual),'boundary_count',n=n,u=u,key=key,pattern=pattern,predicted=ways,actual=len(actual))
                        if ways:
                            for k,(low,high) in ranges.items():
                                p,q,lo,hi=cs[k]; values=[L[p+1:q].count(hi) for L in actual]
                                check((min(values),max(values))==(low,high),'coordinate_range')
                                counts['coordinate_ranges'] += 1
                        counts['boundary_patterns'] += 1
                    clock()
                counts['core_rows'] += 1
                summary['rows'].append({"n":n,"u":u,"all_rise_groups":len(groups),
                                        "positive_rise_profiles":sum(map(len,groups.values())),
                                        "boundary_patterns":counts['boundary_patterns']-before})
                checkpoint('legal_row',n=n,u=u);clock()
        summary['pattern_cap_reached']=pattern_cap
        for H in range(4):
            size=H+1; intervals=[(a,b) for a in range(size) for b in range(a,size)]
            for K in range(1,4):
                for masses in it.product((1,2),repeat=K):
                    total=sum(masses)
                    if total>4: continue
                    supplies=list(compositions(total,size))
                    for Is in it.product(intervals,repeat=K):
                        reachable={(0,)*size}
                        for m,(a,b) in zip(masses,Is):
                            options=[(0,)*a+part+(0,)*(H-b) for part in compositions(m,b-a+1)]
                            reachable={tuple(x+y for x,y in zip(old,part)) for old in reachable for part in options}
                        for c in supplies:
                            test=all(sum(m for m,(lo,hi) in zip(masses,Is) if a<=lo and hi<=b)<=sum(c[a:b+1])
                                     for a,b in intervals)
                            check(test==(c in reachable),'interval_Hall',H=H,masses=masses,intervals=Is,supply=c)
                            counts['interval_systems'] += 1
                        if counts['interval_systems']%4096<60: clock()
            checkpoint('interval_height',H=H);clock()
        for x in range(1,512,2):
            if x%3==0: continue
            for a in (0,1):
                for anchor_h in range(7):
                    allowed=[]
                    epsilon=0 if ((-1 if (1+a-anchor_h)%2 else 1)*x)%3==1 else 1
                    for h in range(7):
                        exponent=1+a+h-anchor_h
                        modular=exponent>=1 and (2**exponent*x)%9 in (4,7)
                        explicit=False
                        if exponent>=1:
                            numerator=2**exponent*x-1
                            if numerator%3==0:
                                pre=numerator//3
                                explicit=pre>0 and pre%2==1 and pre%3!=0
                        check(modular==explicit,'predecessor_equivalence',x=x,a=a,anchor_h=anchor_h,h=h)
                        if modular:
                            check(h%2==epsilon,'predecessor_parity');allowed.append(h)
                        counts['predecessor_heights'] += 1
                    check(all(not(h in allowed and h+1 in allowed) for h in range(6)), 'narrow_predecessor_unique')
                    counts['narrow_predecessor_sets'] += 1
            clock()
        summary['status']='complete_with_pattern_cap' if pattern_cap else 'complete'
        summary['discrepancies']=0
        checkpoint('complete')
    except Exception as exc:
        summary['status']='partial_timeout' if isinstance(exc,TimeoutError) else 'failed'
        summary['error']=repr(exc)
        checkpoint('stopped')
        raise
    finally:
        summary['elapsed_seconds']=round(time.monotonic()-started,6)
        summary['counts']=dict(counts)
        (output/'corridor-audit.json').write_text(json.dumps(summary,indent=2,sort_keys=True)+'\n')
        progress.close()


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path('data'))
    main(parser.parse_args().output)
