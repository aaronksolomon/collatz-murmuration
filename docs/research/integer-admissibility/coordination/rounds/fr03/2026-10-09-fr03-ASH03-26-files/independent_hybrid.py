#!/usr/bin/env python3
"""Independent ASH03 exact-Fraction audit of BIRCH03/34 finite hybrid bound.

Counts symbolic source classes only. Does not enumerate Collatz orbits or roots.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import comb

F = Fraction(145893750, 17)
H28 = Fraction(47670095421715215138314946414380359,
               4951760157141521099596496896)
H29 = Fraction(701817027733730360003734502049993,
               309485009821345068724781056)
CW28 = Fraction(8604998206174127154792734759364345,
                309485009821345068724781056)
CW29 = Fraction(3687058940854002325907030785432609,
                618970019642690137449562112)


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def first_crossing_codes_two_ways(L: int, max_excess: int) -> tuple[int, int]:
    """Independent explicit first-crossing code inventory vs hockey-stick."""
    explicit = 0
    closed = 0
    for j in range(max(2, ceil_div(L - max_excess, 2)), (L + 1) // 2 + 1):
        max_earlier = min(max_excess, L - 2*j + 1)
        if max_earlier < 0:
            continue
        explicit += sum(comb(prior+j-2, j-2)
                        for prior in range(max_earlier+1))
        closed += comb(max_earlier+j-1, j-1)
    assert explicit == closed, (L, max_excess, explicit, closed)
    return explicit, closed


def one_length(ell: int) -> dict:
    qmax = 34 - ell
    total_h = Fraction()
    total_w = Fraction()
    strata = []
    num_terms = 0
    stopped_terms = 0
    for q in range(qmax+1):
        formal_words = comb(ell+q-1, q)
        at_q = Fraction()
        all_at_q = Fraction()
        for r in range(max(1, ceil_div(2*ell+5*q-29,3)),48):
            assert 2*ell+5*q <= 3*r+29
            E = r+2*ell+q
            word_lifts = 1 << max(0, 83-E)
            complete_word_upper = formal_words * word_lifts
            if E >= 85:
                L = 85-r
                explicit, closed = first_crossing_codes_two_ways(L,q)
                assert explicit == closed
                n_source = min(complete_word_upper, explicit)
                stopped_terms += 1
            else:
                n_source = complete_word_upper
            assert 0 <= n_source <= complete_word_upper
            multiplier = Fraction(3**(r+ell), 1<<E)
            weight = min(Fraction(1),multiplier)
            at_q += n_source * weight
            all_at_q += complete_word_upper * weight
            num_terms += 1
        assert at_q <= all_at_q
        strata.append({"q":q,"upper":[at_q.numerator,at_q.denominator],
                       "complete_word_only":[all_at_q.numerator,all_at_q.denominator]})
        total_h += at_q
        total_w += all_at_q
    assert total_h <= total_w
    margin = F-total_h
    return {"ell":ell,"qmax":qmax,"terms":num_terms,"stopped_terms":stopped_terms,
            "hybrid":[total_h.numerator,total_h.denominator],
            "complete_word_only":[total_w.numerator,total_w.denominator],
            "margin_F_minus_hybrid":[margin.numerator,margin.denominator],
            "fires":total_h<F,"by_q":strata}


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--ell-first", type=int, required=True)
    p.add_argument("--ell-last", type=int, required=True)
    p.add_argument("--verify-m28-m29", action="store_true")
    args = p.parse_args()
    if (args.ell_first,args.ell_last,args.verify_m28_m29)!=(25,29,True):
        raise SystemExit("Only preregistered ell25..29 exact comparison permitted.")
    rows = [one_length(ell) for ell in range(25,30)]
    h = {row["ell"]:Fraction(*row["hybrid"]) for row in rows}
    w = {row["ell"]:Fraction(*row["complete_word_only"]) for row in rows}
    checks = {
        "H28_equals_BIRCH":h[28] == H28,
        "H29_equals_BIRCH":h[29] == H29,
        "CWT28_equals_prior":w[28] == CW28,
        "CWT29_equals_prior":w[29] == CW29,
        "H28_corrected_margin":Fraction(1044913)<H28-F<Fraction(1044914),
        "H29_strict_mass":F-H29>Fraction(6314292),
    }
    assert all(checks.values()),checks
    first = next((ell for ell in range(25,30) if h[ell]<F),None)
    assert first == 29
    print(json.dumps({"F":[F.numerator,F.denominator],"rows":rows,
                      "checks":checks,"first_firing_ell":first,
                      "total_terms":sum(r["terms"] for r in rows),
                      "total_stopped_terms":sum(r["stopped_terms"] for r in rows)},
                     indent=2,sort_keys=True))


if __name__=="__main__":
    main()
