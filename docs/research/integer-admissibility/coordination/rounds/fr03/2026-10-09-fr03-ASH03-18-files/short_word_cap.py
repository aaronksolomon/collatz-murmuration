#!/usr/bin/env python3
"""Exact finite CW1 capacity, ASH03 FR03/18. No orbit enumeration or network."""
from __future__ import annotations

import argparse
from fractions import Fraction
from math import comb
import json


def pow2(k: int) -> Fraction:
    return Fraction(1 << k, 1) if k >= 0 else Fraction(1, 1 << (-k))


def min_renewal(ell: int, q: int) -> int:
    return max(1, -(-(2 * ell + 5 * q - 29) // 3))


def one_word_weight(ell: int, q: int, r: int) -> Fraction:
    e = r + 2 * ell + q
    alpha = Fraction(3 ** (r + ell), 2 ** e)
    out = Fraction()
    for h in range(10):
        source_lifts = 1 + pow2(h + 74 - e)
        weight = min(pow2(-h), alpha)
        assert source_lifts > 0 and weight > 0
        out += source_lifts * weight
    return out


def loose_per_word(ell: int, q: int, r: int) -> Fraction:
    return Fraction(2) + 10 * pow2(74 - r - 2 * ell - q)


def analyze(ell: int, show_top: int) -> dict:
    k = 34 - ell
    assert 26 <= ell <= 31 and 3 <= k <= 8
    threshold = Fraction(145893750, 17)
    cap = Fraction(1)
    loose = Fraction(1)
    terms: list[tuple[Fraction, int, int, int]] = []
    by_q: dict[int, Fraction] = {}
    evaluated = 0
    for q in range(k + 1):
        ways = comb(ell + q - 1, q)
        qcap = Fraction()
        for r in range(min_renewal(ell, q), 48):
            assert 2 * ell + 5 * q <= 3 * r + 29
            exact = one_word_weight(ell, q, r) * ways
            upper = loose_per_word(ell, q, r) * ways
            assert exact <= upper
            qcap += exact
            loose += upper
            terms.append((exact, q, r, ways))
            evaluated += 10
        cap += qcap
        by_q[q] = qcap
    assert evaluated < 30000
    gap = threshold - cap
    terms.sort(reverse=True)
    fmt = lambda x: {"numerator": str(x.numerator), "denominator": str(x.denominator), "decimal": format(float(x), ".9f")}
    return {
        "ell": ell, "k": k, "captured_q_at_least": k + 1,
        "terms": evaluated,
        "cap": fmt(cap),
        "threshold": fmt(threshold),
        "signed_threshold_minus_cap": fmt(gap),
        "fires": gap > 0,
        "loose_cap": fmt(loose),
        "q_contributions": [{"q": q, "bound": fmt(a)} for q,a in by_q.items()],
        "largest_q_r_contributions": [{"q": q,"r": r,"formal_words": ways,"weight_bound": fmt(v)} for v,q,r,ways in terms[:show_top]],
    }


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--ell-min", type=int, required=True)
    p.add_argument("--ell-max", type=int, required=True)
    p.add_argument("--show-top", type=int, default=3)
    args = p.parse_args()
    if (args.ell_min, args.ell_max) != (26, 31):
        raise SystemExit("preregistered domain is exactly ell 26..31")
    if args.show_top != 3:
        raise SystemExit("preregistered show-top is exactly 3")
    results = [analyze(ell, args.show_top) for ell in range(args.ell_min, args.ell_max + 1)]
    print(json.dumps({"object":"ASH03 CW1-r1 exact one-source word+reset weight test","results":results},sort_keys=True,indent=2))


if __name__ == "__main__":
    main()
