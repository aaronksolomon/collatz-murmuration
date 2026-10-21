#!/usr/bin/env python3
"""ASH6/03: preregistered exact short-class large-K harmonic bound (no source/root census)."""
import json
from fractions import Fraction as F
from functools import lru_cache
from math import comb

U = 137528045312
Z = 80448749305
C0 = F(23343 * 1036078, 5440000 * (2**20) * (2**40 + 1))


@lru_cache(maxsize=None)
def N(L, q):
    if q < 0:
        return 0
    lo = max(1, (L - q + 1) // 2)
    hi = (L + 1) // 2
    return sum(comb(min(q, L - 2*j + 1) + j - 1, j - 1)
               for j in range(lo, hi + 1))


def b(v):
    return 1 - F(4, 7) * v if v <= F(1, 2) else F(13, 14) - F(3, 7) * v


def g(K):
    return min(F(K), F(7*K, 10) + F(1, 2))


def one(ell, J):
    B_adapt, B_harm = F(0), F(0)
    viable, improved, maxK = 0, 0, 1
    for r in range(1, 48):
        R = r + ell
        k, t = divmod(R * Z, U)
        assert 0 < t < U
        v = F(U-t, U)
        beta = b(v)
        qc = (3*r+29-2*ell)//5
        for h in range(10):
            H = min(h+J, r+2*ell)
            L = H-r
            K = 2**(h+J-H)
            assert r < H <= r+2*ell
            qm = min(qc, h+k-ell)
            qp = min(qc, h+k+1-ell)
            a = N(L, qm)
            c = N(L, qp)-a
            assert a >= 0 and c >= 0
            if not a+c:
                continue
            viable += 1
            maxK = max(K, maxK)
            cap = K*(a+beta*c)
            G = g(K)
            har = G*a + min(G, K*beta)*c
            assert har <= cap
            if har < cap:
                improved += 1
            B_adapt += cap / 2**h
            B_harm += har / 2**h
    assert B_harm <= B_adapt
    lower = C0 * 2**(J-1)
    ra = (1 + B_adapt) / (C0*2**71)
    rh = (1 + B_harm) / (C0*2**71)
    return {
        'ell':ell,'J':J,'viable_strata':viable,
        'improved_strata':improved,'max_viable_K':maxK,
        'B_adapt':str(B_adapt),'B_harm':str(B_harm),
        'B_adapt_decimal':f'{float(B_adapt):.6f}',
        'B_harm_decimal':f'{float(B_harm):.6f}',
        'full_band_exclusion_adapt':1+B_adapt<lower,
        'full_band_exclusion_harm':1+B_harm<lower,
        'cap_adapt_over_2pow71_decimal':f'{float(ra):.9f}',
        'cap_harm_over_2pow71_decimal':f'{float(rh):.9f}'
    }


def main():
    rows = [one(ell, J) for ell in range(1,32) for J in (72,73,74,75)]
    with open('harmonic_short_output.json','w',encoding='utf-8') as f:
        json.dump({'source':'ASH6/03 A.4','status':'author exact arithmetic, not independently reviewed',
                   'domain':{'ell':[1,31],'J':[72,75],'r':[1,47],'h':[0,9]},
                   'c0':str(C0),'rows':rows},f,indent=2);f.write('\n')
    for ell in range(1,32):
        subs = [r for r in rows if r['ell'] == ell]
        print(' '.join(f'{r["J"]}:{r["cap_harm_over_2pow71_decimal"]}/{r["cap_adapt_over_2pow71_decimal"]}' for r in subs)
              + f' length={ell:02d}; Kmax={max(r["max_viable_K"] for r in subs)}')
    print('exact rows',len(rows),'fixed strata',len(rows)*470)


if __name__ == '__main__':
    main()
