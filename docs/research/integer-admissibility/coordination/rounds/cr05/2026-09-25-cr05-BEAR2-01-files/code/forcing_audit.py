#!/usr/bin/env python3
"""Registered exact audit of CR05 BEAR2 BF1-BF6; no R1/root search."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import platform
import time
from typing import Iterator


class BudgetStop(RuntimeError):
    pass


def legal_bridges(a: list[int]) -> Iterator[tuple[int, ...]]:
    """Return L_0,...,L_(u-1); the final height L_u=0 is implicit."""
    u = len(a)
    values = [0]
    def visit() -> Iterator[tuple[int, ...]]:
        i = len(values)
        if i == u:
            yield tuple(values)
            return
        for h in range(values[-1] + a[i-1] + 1):
            values.append(h)
            yield from visit()
            values.pop()
    yield from visit()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--max-u', type=int, default=9)
    parser.add_argument('--max-profiles', type=int, default=25000)
    parser.add_argument('--max-checks', type=int, default=5000000)
    parser.add_argument('--seconds', type=float, default=40)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    if not (2 <= args.max_u <= 9 and 0 < args.seconds <= 40):
        raise ValueError('Outside registered bounds')
    start_time = time.monotonic()
    counts: Counter[str] = Counter()
    checkpoints: list[dict[str, object]] = []
    unions: dict[tuple[object, ...], set[tuple[int, ...]]] = defaultdict(set)
    record_ids: set[tuple[object, ...]] = set()
    status = 'complete'
    detail = None

    def budget() -> None:
        if (counts['profiles'] > args.max_profiles
                or counts['window_conditions'] > args.max_checks
                or time.monotonic() - start_time > args.seconds):
            raise BudgetStop('Registered limit reached')

    # Exact abstract language recurrence and independent decorated enumeration.
    T = {j: 1 for j in range(-4, 1)}
    for q in range(1, 257):
        T[q] = 2*T[q-3] + 3*T[q-4] + 4*T[q-5]
        assert T[q] * 11**(q+4) <= 19**(q+4), ('pressure', q)
        counts['pressure_bound_checks'] += 1
    pressure = (2*Fraction(11,19)**3 + 3*Fraction(11,19)**4
                + 4*Fraction(11,19)**5)
    assert pressure == Fraction(2439723,2476099) < 1
    assert Fraction(19,11)**2 < 3
    # At t=1/sqrt(3), the base pressure is 1/3+10/(9sqrt(3)).
    assert 100 < 108  # base < 1
    assert 100 > 27   # adding a length-two decoration makes pressure > 1
    assert 900 > 507  # adding five length-six decorations makes pressure > 1

    def coverings(rem: int, prefix: tuple[tuple[int,int], ...] = ()):
        if rem <= 0:
            yield prefix
        else:
            for e in (3,4,5):
                for fall in range(1,e):
                    yield from coverings(rem-e, prefix+((e,fall),))

    for q in range(1,11):
        got = 0
        for cover in coverings(q):
            lengths = [e for e,_ in cover]
            assert q <= sum(lengths) <= q+4
            assert sum(lengths[:-1]) < q
            got += 1
        assert got == T[q], ('covering recurrence', q, got, T[q])
        counts['decorated_coverings'] += got
        counts['independent_recurrence_checks'] += 1

    try:
        for u in range(2, args.max_u+1):
            for n in range(u+1,2*u):
                if math.gcd(n,u) != 1 or 2**n-3**u <= 1:
                    continue
                a = [(t+1)*n//u-t*n//u-1 for t in range(u)]
                before = counts['profiles']
                for L in legal_bridges(a):
                    counts['profiles'] += 1
                    budget()
                    H = max(L)
                    gaps = tuple(a[t]+L[t]-L[(t+1)%u] for t in range(u))
                    assert min(gaps) >= 0 and sum(gaps)+u == n
                    rises = tuple(t for t in range(u) if L[(t+1)%u] == L[t]+1)
                    anchors = tuple(sorted({0,1,u-1}.union(rises).union(
                        {(t+1)%u for t in rises})))
                    hist = tuple(L.count(h) for h in range(H+1))
                    rec = (n,u,hist,rises,tuple((t,L[t]) for t in anchors),1+L[-1])
                    record_ids.add(rec)
                    regular: dict[int,bool] = {}
                    lengths: dict[int,int] = {}
                    good = [False]*u
                    for j,t in enumerate(rises):
                        nxt = rises[(j+1)%len(rises)]
                        e = (nxt-t)%u or u
                        lengths[t] = e
                        regular[t] = L[t] == L[nxt] and e in (3,4,5)
                        if regular[t]:
                            for k in range(e):
                                good[(t+k)%u] = True

                    # Independent original-corridor count and crossing identities.
                    residual = 0
                    full_crossings = [0]*H
                    for j,p in enumerate(anchors):
                        end = anchors[(j+1)%len(anchors)]
                        d = (end-p)%u or u
                        hp,hq = L[p],L[end]
                        if hp >= hq:
                            for h in range(hq,hp):
                                full_crossings[h] += 1
                            if d>1 and hp>hq and not (hp-hq==1 and d<=4):
                                residual += 1
                    for h in range(H):
                        assert full_crossings[h] == sum(L[t]==h for t in rises)
                        counts['level_crossing_checks'] += 1
                    assert sum(full_crossings)-H == len(rises)-H
                    counts['full_rank_checks'] += 1
                    if H == 1:
                        assert all(e>=2 for e in lengths.values())
                        long_links = sum(e>=6 for e in lengths.values())
                        rank = max(residual-1,0)
                        assert long_links <= residual+3
                        assert long_links <= rank+4, (n,u,L,long_links,rank)
                        counts['height_one_rank_transfers'] += 1

                    for q in range(1,u):
                        words_by_start: dict[int,tuple[int,...]] = {}
                        eligible: list[int] = []
                        for t in rises:
                            if all(good[(t+i)%u] for i in range(q)):
                                eligible.append(t)
                                word = tuple(gaps[(t+i)%u] for i in range(q))
                                words_by_start[t] = word
                                assert sum(word)+q >= q*n//u-1
                                counts['physical_length_checks'] += 1
                        for h in range(H+1):
                            selected = [t for t in rises if L[t]<=h]
                            valid = [t for t in eligible if L[t]<=h]
                            exceptional = [t for t in selected if not regular[t]]
                            assert len(valid) >= len(selected)-q*len(exceptional)
                            charges: Counter[int] = Counter()
                            for t in selected:
                                if t in valid:
                                    continue
                                hit = [s for s in rises if not regular[s] and (s-t)%u<q]
                                assert hit, ('missing first exception',n,u,L,t,q,h)
                                first = min(hit,key=lambda s:(s-t)%u)
                                assert L[first] == L[t] <= h
                                charges[first] += 1
                            assert all(v<=q for v in charges.values())
                            assert sum(charges.values()) == len(selected)-len(valid)
                            key = (rec,q,h)
                            unions[key].update(words_by_start[t] for t in valid)
                            assert len(unions[key]) <= (q+1)*T[q]
                            counts['window_conditions'] += 1
                            counts['shielding_checks'] += 1
                        if q%4 == 0:
                            budget()
                counts['rows'] += 1
                checkpoint = {'n':n,'u':u,'profiles':counts['profiles']-before,
                              'cumulative_profiles':counts['profiles']}
                checkpoints.append(checkpoint)
                print(json.dumps(checkpoint), flush=True)
        for key,words in unions.items():
            _,q,h = key
            assert len(words) <= (q+1)*T[q]
            counts['whole_record_union_checks'] += 1
        budget()
    except BudgetStop as exc:
        status,detail = 'stopped',str(exc)
    except Exception as exc:
        status,detail = 'failed',repr(exc)

    counts['records'] = len(record_ids)
    out = {
        'status':status,'detail':detail,'python':platform.python_version(),
        'elapsed_seconds':round(time.monotonic()-start_time,6),
        'code_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'limits': {'max_u':args.max_u,'max_profiles':args.max_profiles,
                   'max_checks':args.max_checks,'seconds':args.seconds},
        'counters':dict(sorted(counts.items())), 'checkpoints':checkpoints,
        'pressure': {'r':'19/11','sum':str(pressure),'r_squared':'361/121',
                     'base_at_sqrt3_below_one':'100<108',
                     'adding_spacing2_above_one':'100>27',
                     'adding_spacing6_above_one':'900>507'},
        'T_q_first_20':[T[q] for q in range(1,21)],
        'not_tested':['full R1 feasibility','integer roots','cycle existence',
                      'asymptotic screen-density implication'],
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(json.dumps({'status':status,'counters':out['counters'],'detail':detail}),flush=True)
    if status=='failed':
        raise SystemExit(1)


if __name__ == '__main__':
    main()
