#!/usr/bin/env python3
"""Exact bounded checks for CR05 RABT3/01. Standard library only."""
from __future__ import annotations
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from math import comb, gcd, log2
import json
import platform

QMAX = 16
CYCLE_MAX = 11
ROW_MAX = 14

def exceptional(d: int) -> bool:
    return d == 2 or d >= 6

def counts_from_rises(rises: list[int]) -> tuple[int, int]:
    gaps = [b-a for a, b in zip(rises, rises[1:])]
    return sum(d <= 5 for d in gaps), sum(exceptional(d) for d in gaps)

def line_counts(bits: tuple[int, ...]) -> tuple[int, int]:
    return counts_from_rises([i for i in range(len(bits)-1)
                             if bits[i] == 0 and bits[i+1] == 1])

def bits_of(mask: int, n: int) -> tuple[int, ...]:
    return tuple((mask >> i) & 1 for i in range(n))

def gf_coeffs(tau: Q, bad, nmax: int) -> list[Q]:
    # C=1/(1-F); then G=(2-z)/(1-z)^2+z*C/(1-z)^4.
    f = [Q(0)] * (nmax+1)
    for d in range(2, nmax+1):
        f[d] = (d-1)*(tau if bad(d) else 1)
    c = [Q(1)] + [Q(0)]*nmax
    for n in range(1, nmax+1):
        c[n] = sum((f[d]*c[n-d] for d in range(2, n+1)), Q(0))
    return [Q(q+2) + sum((comb(q-k+2, 3)*c[k]
                         for k in range(q)), Q(0)) for q in range(nmax+1)]

def rational_data(z: Q, tau: Q, which: str) -> tuple[Q, Q]:
    all_gaps = z*z/(1-z)**2
    long_gaps = z**6*(5-4*z)/(1-z)**2
    if which == 'short':
        f = tau*(all_gaps-long_gaps)+long_gaps
    else:
        f = 2*z**3+3*z**4+4*z**5+tau*(z*z+long_gaps)
    assert f < 1
    g = (2-z)/(1-z)**2+z/(1-z)**4/(1-f)
    return f, g

def main() -> None:
    short_gf = gf_coeffs(Q(1,8), lambda d: d <= 5, QMAX)
    exc_gf = gf_coeffs(Q(1,128), exceptional, QMAX)
    summaries = []
    words = 0
    for q in range(QMAX+1):
        cs: Counter[int] = Counter()
        ce: Counter[int] = Counter()
        for mask in range(1 << (q+1)):
            s, e = line_counts(bits_of(mask, q+1))
            cs[s] += 1
            ce[e] += 1
            words += 1
        hs = sum((Q(v, 8**s) for s, v in cs.items()), Q(0))
        he = sum((Q(v, 128**e) for e, v in ce.items()), Q(0))
        assert hs == short_gf[q], (q, 'short GF')
        assert he == exc_gf[q], (q, 'exception GF')
        assert hs < 512*Q(5,3)**q
        assert he < 32768*Q(19,11)**q
        summaries.append([q, sorted(cs.items()), sorted(ce.items()), str(hs), str(he)])

    cycles = horizons = windows = 0
    for u in range(1, CYCLE_MAX+1):
        for mask in range(1 << u):
            b = bits_of(mask, u)
            rises = [i for i in range(u) if b[i] == 0 and b[(i+1) % u] == 1]
            gaps = ([rises[i+1]-rises[i] for i in range(len(rises)-1)]
                    + [u+rises[0]-rises[-1]]) if rises else []
            cycles += 1
            for q in range(1, u):
                got_s = got_e = 0
                for t in range(u):
                    s, e = line_counts(tuple(b[(t+j) % u] for j in range(q+1)))
                    got_s += s
                    got_e += e
                    windows += 1
                want_s = sum(max(q-d, 0) for d in gaps if d <= 5)
                want_e = sum(max(q-d, 0) for d in gaps if exceptional(d))
                assert (got_s, got_e) == (want_s, want_e), (u, mask, q)
                horizons += 1

    rows = candidates = legal = positive_rise = 0
    maximum_split_loss = 0
    rank_examples = []
    for u in range(3, ROW_MAX+1):
        for n in range(u+1, 2*u):
            if gcd(n,u) != 1 or 2**n-3**u <= 1:
                continue
            rows += 1
            m = [t*n//u for t in range(u+1)]
            a = [m[t+1]-m[t]-1 for t in range(u)]
            for mask in range(1 << (u-2)):
                L = (0,0) + bits_of(mask, u-2)
                candidates += 1
                if any(L[(t+1) % u] > L[t]+a[t] for t in range(u)):
                    continue
                legal += 1
                rises = [t for t in range(u) if L[(t+1) % u] == L[t]+1]
                if not rises:
                    continue
                positive_rise += 1
                gaps = ([rises[i+1]-rises[i] for i in range(len(rises)-1)]
                        + [u+rises[0]-rises[-1]])
                long_n = sum(d >= 6 for d in gaps)
                anchors = sorted({0,1,u-1, *rises, *((t+1) % u for t in rises)})
                residual = 0
                for p, q in zip(anchors, anchors[1:] + [anchors[0]+u]):
                    drop = L[p] - L[q % u]
                    if drop == 1 and q-p >= 5:
                        residual += 1
                rank = max(residual-1, 0)
                assert long_n-residual <= 3, (u,n,L,long_n,residual)
                assert long_n <= rank+4, (u,n,L,long_n,rank)
                maximum_split_loss = max(maximum_split_loss, long_n-residual)
                if long_n >= 2 and len(rank_examples) < 4:
                    rank_examples.append({'u':u,'n':n,'L':''.join(map(str,L)),
                                          'long_links':long_n,'residual':residual,'rank':rank})

    fs, gs = rational_data(Q(3,5), Q(1,8), 'short')
    fe, ge = rational_data(Q(11,19), Q(1,128), 'exception')
    assert fs == Q(2952,3125) and gs == Q(1196095,2768) and gs < 512
    assert ge < 32768 and 1-fe > Q(31,25600)
    out = {
        'status':'PASS', 'python':platform.python_version(),
        'limits':{'q_max':QMAX,'cycle_u_max':CYCLE_MAX,'row_u_max':ROW_MAX},
        'binary_words':words, 'binary_cycle_profiles':cycles,
        'cyclic_horizons':horizons,'cyclic_windows':windows,
        'core_rows':rows,'geometric_candidate_bridges':candidates,
        'legal_bridges':legal,'positive_rise_legal_bridges':positive_rise,
        'maximum_auxiliary_link_split_loss_observed':maximum_split_loss,
        'rational_constants':{'FOX_F':str(fs),'FOX_G':str(gs),'FC_F':str(fe),'FC_G':str(ge)},
        'density_constants_decimal_only':{
            'FOX_short_density':log2(27/25)/6,
            'RABT_exception_density':log2(363/361)/14},
        'rank_examples':rank_examples,
        'enumeration_summary_sha256':sha256(json.dumps(summaries,separators=(',',':')).encode()).hexdigest(),
        'scope':'Exact finite language/incidence/geometry checks, not R1 admission or cycle exclusion.'}
    print(json.dumps(out, indent=2, sort_keys=True))

if __name__ == '__main__':
    main()
