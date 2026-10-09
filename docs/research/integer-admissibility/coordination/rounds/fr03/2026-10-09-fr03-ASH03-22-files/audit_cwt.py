#!/usr/bin/env python3
"""Independent exact CWT1 audit: no orbit enumeration, no network."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from math import comb


F = Fraction(145893750, 17)


def count_by_r(ell: int) -> tuple[Fraction, dict[int, Fraction], int]:
    out = Fraction()
    strata = {}
    n = 0
    for q in range(35 - ell):
        word_count = comb(ell + q - 1, q)
        val = Fraction()
        for r in range(1, 48):
            if 2 * ell + 5 * q > 3 * r + 29:
                continue
            e = r + 2 * ell + q
            m = 1 << max(0, 83 - e)
            alpha = Fraction(3 ** (r + ell), 2 ** e)
            term = word_count * m * min(Fraction(1), alpha)
            val += term
            n += 1
        strata[q] = val
        out += val
    return out, strata, n


def count_by_e(ell: int) -> tuple[Fraction, dict[int, Fraction], int]:
    out = Fraction()
    strata = {}
    n = 0
    for q in range(35 - ell):
        val = Fraction()
        ways = comb(ell + q - 1, q)
        for e in range(2 * ell + q + 1, 2 * ell + q + 48):
            if 3 * e < 8 * (ell + q) - 29:
                continue
            r = e - (2 * ell + q)
            assert 1 <= r <= 47
            multiplicity = 2 ** max(0, 83 - e)
            # Different indexing: R=E-ell-q, and alpha=3^R / 2^E.
            num, den = 3 ** (e - ell - q), 2 ** e
            endpoint = Fraction(num, den)
            val += ways * multiplicity * (endpoint if endpoint < 1 else 1)
            n += 1
        strata[q] = val
        out += val
    return out, strata, n


def decimal(a: Fraction) -> str:
    return format(float(a), ".9f")


def record(a: Fraction) -> dict:
    return {
        "numerator": str(a.numerator),
        "denominator": str(a.denominator),
        "decimal": decimal(a),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ell-min", type=int, required=True)
    parser.add_argument("--ell-max", type=int, required=True)
    parser.add_argument("--max-display", type=int, required=True)
    a = parser.parse_args()
    if (a.ell_min, a.ell_max, a.max_display) != (27, 34, 8):
        raise SystemExit("registered domain ell27..34 and max-display 8 only")
    rows = []
    terms = 0
    for ell in range(27, 35):
        total1, q1, n1 = count_by_r(ell)
        total2, q2, n2 = count_by_e(ell)
        assert total1 == total2 and q1 == q2 and n1 == n2
        terms += n1
        rows.append({
            "ell": ell, "k": 34 - ell,
            "terms": n1, "upper": record(total1),
            "threshold_minus_upper": record(F - total1),
            "forces_captured_high_Q": total1 < F,
            "by_q": [{"q": q, "bound": record(v)} for q, v in q1.items()],
        })
    ref28 = Fraction(8604998206174127154792734759364345, 309485009821345068724781056)
    ref29 = Fraction(3687058940854002325907030785432609, 618970019642690137449562112)
    ref = {"ell28_exact_matches_birch": rows[1]["upper"]["numerator"] == str(ref28.numerator)
            and rows[1]["upper"]["denominator"] == str(ref28.denominator),
           "ell29_exact_matches_birch": rows[2]["upper"]["numerator"] == str(ref29.numerator)
            and rows[2]["upper"]["denominator"] == str(ref29.denominator)}
    print(json.dumps({"object": "ASH03 independent BIRCH CWT1-r1 exact rational reproduction",
                      "threshold": record(F), "term_count": terms,
                      "comparison": ref, "rows": rows}, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
