"""Exact independent finite arithmetic check of ELM04-HC2/r1.

Read sibling run.md before executing. Python 3 stdlib only.
This does not check the semantic source-matching lemmas.
"""
from fractions import Fraction
from math import comb

Z = 80448749305
F = Fraction(145893750, 17)
C8 = 80940545457
S = Fraction(1023, 512)

def rcount(ell: int, q: int) -> int:
    threshold = 2 * ell + 5 * q - 29
    lower_r = max(1, (threshold + 2) // 3)
    return max(0, 48 - lower_r)

def low_word_cap(ell: int, a: int) -> int:
    return sum(rcount(ell, q) * comb(ell + q - 1, q) for q in range(a))

def label_count(ell: int, a: int) -> int:
    q_max = (3 * 47 + 29 - 2 * ell) // 5
    return sum(rcount(ell, q) for q in range(a, q_max + 1))

def audit_one(ell: int, a: int, b: int, mcap: int, ncap: int) -> None:
    m = low_word_cap(ell, a)
    n = label_count(ell, a)
    u = Fraction(C8 // (62 + ell), 128)
    lower = F - 991 - u - b - m
    unmatched_and_matched = (907337 + 672 * n) * S
    margin = lower - unmatched_and_matched
    assert m <= mcap, (ell, a, "M exceeds declared bound", m, mcap)
    assert n <= ncap, (ell, a, "label count exceeds", n, ncap)
    assert margin > 0, (ell, a, "matching margin nonpositive", margin)
    print(
        f"ell={ell:2d}, a={a}, b={b:6d}, "
        f"M={m:6d}, n={n:3d}, "
        f"U={float(u):.3f}, L={float(lower):.3f}, "
        f"matched_upper={float(unmatched_and_matched):.3f}, "
        f"margin={margin.numerator}/{margin.denominator}"
    )

def main() -> None:
    count = 0
    for ell in range(38, 45):
        audit_one(ell, 3, 80000, 30062, 232)
        count += 1
    for ell in range(42, 45):
        audit_one(ell, 4, 115000, 342539 if ell == 42 else 390287, 166 if ell == 42 else 156)
        count += 1
    audit_one(44, 4, 185000, 375062, 147)
    count += 1

    for b, m in ((80000, 13), (115000, 14), (185000, 15)):
        dur_upper = 95 * sum((Fraction(8, 5) ** j for j in range(m)), Fraction(0, 1))
        assert dur_upper < b - 87, (b, m, "J3 duration cutoff fails", dur_upper)
        print(f"J3 cutoff b={b}, m={m}: rational_duration_upper={dur_upper} < b-87={b-87}")

    assert C8 // 74 == 1093791154
    assert C8 // 89 == 909444330
    assert C8 // 100 == 809405454
    assert C8 // 104 == 778274475
    print(f"PASS: {count} exact selected-length cases and three head-gap cutoffs; no nonpositive matching margin")

if __name__ == "__main__":
    main()
