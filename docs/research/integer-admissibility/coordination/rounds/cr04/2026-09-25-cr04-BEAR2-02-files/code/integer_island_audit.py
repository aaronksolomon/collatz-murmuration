#!/usr/bin/env python3
"""Registered exact checks for CR04 BEAR2/02; no root or cycle search."""
from __future__ import annotations
import argparse
import hashlib
import itertools
import json
import math
import platform
import time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--seconds', type=float, default=40)
    parser.add_argument('--max-words', type=int, default=2_000_000)
    args = parser.parse_args()
    started = time.monotonic()
    counts: Counter[str] = Counter()
    checkpoints: list[dict] = []
    report = {'status': 'running', 'python': platform.python_version(),
              'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'limits': {'seconds': args.seconds, 'max_words': args.max_words},
              'checkpoints': checkpoints}

    def check_budget() -> None:
        if time.monotonic() - started > args.seconds:
            raise TimeoutError('registered wall-clock limit')
        if counts['expanded_local_words'] > args.max_words:
            raise TimeoutError('registered word limit')

    def must(test: bool, label: str, detail=None) -> None:
        if not test:
            raise AssertionError((label, detail))

    def mcap(q: int) -> int:
        return max(3**a * 4**b
                   for b in range((q + 4)//5 + 1)
                   for a in range((q + 4 - 5*b)//4 + 1))

    def schedule(a: list[int], start: int, stop: int, gap: int) -> list[int]:
        r = start if a[start] else start + 1
        must(a[r] == 1, 'initial rise exists')
        result = [r]
        while True:
            nxt = r + gap
            if nxt > stop:
                break
            if not a[nxt]:
                nxt += 1
            if nxt > stop:
                break
            must(a[nxt] == 1, 'eligible next rise')
            result.append(nxt)
            r = nxt
        return result

    try:
        # A: exact local languages, grouped by their padded mechanical context.
        for u in range(12, 65):
            for n in range(u + 1, 2*u):
                if math.gcd(n, u) != 1 or 5*n >= 8*u or 2**n - 3**u <= 1:
                    continue
                a = [(t+1)*n//u - t*n//u - 1 for t in range(u)]
                rises = schedule(a, 1, u-2, 4)
                row_words_before = counts['expanded_local_words']
                for q in range(2, 13):
                    groups: dict[tuple, set] = defaultdict(set)
                    products: dict[tuple, int] = {}
                    for j, t in enumerate(rises[:-1]):
                        if t+q > rises[-1] or t+q+5 > u:
                            continue
                        ds = []
                        k = j
                        while rises[k] < t+q:
                            ds.append(rises[k+1]-rises[k])
                            k += 1
                        context = tuple(a[t:t+q+5])
                        decoded = []
                        pos = 0
                        while pos < q:
                            d = 4 if context[pos+4] else 5
                            must(context[pos+d] == 1, 'decoder eligible rise')
                            decoded.append(d)
                            pos += d
                        must(decoded == ds, 'mechanical context decoder', (n,u,t,q))
                        counts['decoder_checks'] += 1
                        product = math.prod(d-1 for d in ds)
                        must(sum(ds) <= q+4, 'padded length')
                        must(product <= mcap(q), 'product knapsack bound')
                        if context in products:
                            must(products[context] == product, 'same-context product')
                        products[context] = product
                        for falls in itertools.product(*(range(1,d) for d in ds)):
                            heights = [0]*(q+1)
                            offset = 0
                            for d, f in zip(ds, falls):
                                for k in range(1,f+1):
                                    if offset+k <= q:
                                        heights[offset+k] = 1
                                offset += d
                            gaps = tuple(a[t+i]+heights[i]-heights[i+1] for i in range(q))
                            must(min(gaps) >= 0, 'legal local gap')
                            length = sum(g+1 for g in gaps)
                            must(length >= q*n//u-1, 'physical length')
                            must(length == (t+q)*n//u-t*n//u-heights[-1], 'length identity')
                            groups[context].add(gaps)
                            counts['expanded_local_words'] += 1
                            counts['physical_length_checks'] += 1
                            if counts['expanded_local_words'] % 2048 == 0:
                                check_budget()
                    if groups:
                        must(len(groups) <= q+6, 'mechanical factor count')
                        union: set = set()
                        for context, words in groups.items():
                            must(len(words) <= products[context], 'same-context union')
                            union.update(words)
                            counts['context_union_checks'] += 1
                        must(len(union) <= (q+6)*mcap(q), 'complete factor bound')
                        counts['factor_bound_checks'] += 1
                counts['mechanical_rows'] += 1
                checkpoints.append({'phase':'A','n':n,'u':u,
                                    'words':counts['expanded_local_words']-row_words_before})
                check_budget()
        # B: nonvacuous two-ended integer trajectory audit.
        for length in range(1,6):
            for exponents in itertools.product((1,2,3), repeat=length):
                for entrance in range(1,128,2):
                    states = [Fraction(entrance)]
                    for e in exponents:
                        states.append((3*states[-1]+1)/(2**e))
                    end = states[-1]
                    counts['two_ended_candidates'] += 1
                    if end.denominator == 1 and end.numerator % 2 == 1:
                        must(all(x.denominator == 1 for x in states), 'two-ended integrality')
                        must(all(x.numerator % 2 for x in states), 'two-ended odd parity')
                        must(all(x.numerator % 3 for x in states[1:]), 'incoming unit')
                        counts['two_ended_accepted'] += 1
                check_budget()
        checkpoints.append({'phase':'B','accepted':counts['two_ended_accepted']})

        # C: explicit whole records; the remainder has a large real count-exchange graph.
        records = []
        for n,u in ((2024,1277),(24727,15601)):
            check_budget()
            a = [(t+1)*n//u-t*n//u-1 for t in range(u)]
            mountain = schedule(a,1,u//4,8)
            short = schedule(a,u//4+10,u//2,4)
            sparse = schedule(a,u//2+10,u-10,8)
            variable_count = len(sparse)-1
            total = variable_count//2
            rise_set = set(mountain+short+sparse)
            anchors = sorted({0,1,u-1}|rise_set|{t+1 for t in rise_set})

            def profile(rotation: int) -> list[int]:
                L = [0]*(u+1)
                for j,t in enumerate(mountain):
                    stop = mountain[j+1]+1 if j+1<len(mountain) else t+2
                    for i in range(t+1,stop):
                        L[i] = j+1
                for t in short:
                    L[t+1] = 1
                for j,t in enumerate(sparse[:-1]):
                    L[t+1] = L[t+2] = 1
                    L[t+3] = int((j-rotation)%variable_count < total)
                L[sparse[-1]+1] = 1
                return L

            family = [profile(r) for r in (0,1,2)]
            histograms = []
            for L in family:
                must(L[0] == L[u] == L[u-1] == 0, 'root and terminal pins')
                must(all(L[i+1] <= L[i]+a[i] for i in range(u)), 'whole-profile legality')
                must({i for i in range(u) if L[i+1] > L[i]} == rise_set, 'complete rise set')
                must(all(L[i] == family[0][i] for i in anchors), 'common original anchors')
                histograms.append(Counter(L[:-1]))
                counts['whole_profiles'] += 1
            must(histograms[0] == histograms[1] == histograms[2], 'exact common histogram')
            must(len({tuple(L) for L in family}) == 3, 'distinct legal controls')
            L = family[0]
            H = max(L)
            # Conservative HAWK incidence graph on the actual original intervals.
            edges = []
            remaining = []
            for p,r in zip(anchors,anchors[1:]+[u]):
                hp,hr = L[p],L[r]
                good = r-p == 1 or hp == hr or (hp-hr == 1 and r-p <= 4)
                if not good:
                    must(hp >= hr, 'residual descending interval')
                    k = len(remaining)
                    remaining.append((p,r,hp,hr))
                    edges.extend(((('c',k),('h',h))) for h in range(hr,hp+1))
            vertices = {v for e in edges for v in e}
            parent = {v:v for v in vertices}
            def find(v):
                while parent[v] != v:
                    parent[v] = parent[parent[v]]
                    v = parent[v]
                return v
            for v,w in edges:
                rv,rw = find(v),find(w)
                if rv != rw:
                    parent[rv] = rw
            components = len({find(v) for v in vertices})
            cycle_rank = len(edges)-len(vertices)+components
            must(cycle_rank >= variable_count-1, 'linear residual cycle rank')
            D = 2**n-3**u
            weight = 3**(u-1)
            rho = 0
            for t in range(u):
                rho += weight
                if t+1<u:
                    must(weight % 3 == 0, 'exact kernel step')
                    weight = weight*(2**(1+a[t]))//3
            b = 1
            while (1<<(b+1))*D < 6*rho+D:
                b += 1
            R = len(rise_set)
            screen17 = b+1+b*R >= n  # chi >= R, all h >= 0.
            screen18 = 20*R >= n and (2*b+1)**2*2**b > n*n
            q = 2
            while (1<<(q*n//u-1))*D < 2*rho:
                q += 1
            N = sum(t+q<=short[-1] for t in short[:-1])
            F = (q+6)*mcap(q)
            row_data = {'n':n,'u':u,'rises':R,'height':H,'zero_height_count':histograms[0][0],
                        'mountain_rises':len(mountain),'short_rises':len(short),
                        'short_span':short[-1]-short[0],'variable_cells':variable_count,
                        'fixed_high_variables':total,'source_face_dimension':variable_count-1,
                        'residual_corridors':len(remaining),'residual_cycle_rank':cycle_rank,
                        'mechanical_root_upper_integer':(rho+D-1)//D,'base_b':b,
                        'G1_G17_sufficient_test':screen17,'G18_sufficient_test':screen18,
                        'quadratic_ceiling_4u2_over_3':3*rho <= 4*u*u*D,
                        'integer_factor_horizon_q':q,'eligible_valley_starts':N,
                        'factor_upper_bound':F,'finite_rejection_test':N>F,
                        'profile_sha256':[hashlib.sha256(json.dumps(x,separators=(',',':')).encode()).hexdigest()
                                          for x in family]}
            records.append(row_data)
            checkpoints.append({'phase':'C','n':n,'u':u,'screen_tests_pass':screen17 and screen18,
                                'finite_rejection_test':N>F})
            check_budget()
        report['whole_record_controls'] = records
        # D: exact checks of the written dyadic argument, not cutoff search.
        for k in range(40,101):
            q = (24*k+18)//19+2
            cap = mcap(q)
            must(cap**5 <= 2**(2*(q+4)), 'exponential product inequality')
            must(19*q//12 >= 2*k+3, 'root modulus threshold')
            must(50*(q+6)*cap < 2**(k-1), 'dyadic factor deficit')
            must(10*q <= 2**(k-1), 'eligible start lower bound')
            counts['dyadic_cutoff_checks'] += 1
        checkpoints.append({'phase':'D','first_k':40,'last_k':100})
        report['status'] = 'complete'
    except Exception as exc:
        report['status'] = 'stopped' if isinstance(exc,TimeoutError) else 'failure'
        report['error'] = {'type':type(exc).__name__,'message':str(exc)}
    report['counters'] = dict(counts)
    report['elapsed_seconds'] = round(time.monotonic()-started,6)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(json.dumps({'status':report['status'],'counters':report['counters'],
                      'elapsed_seconds':report['elapsed_seconds'],
                      'error':report.get('error')},sort_keys=True))
    return 0 if report['status']=='complete' else 1

if __name__ == '__main__':
    raise SystemExit(main())
