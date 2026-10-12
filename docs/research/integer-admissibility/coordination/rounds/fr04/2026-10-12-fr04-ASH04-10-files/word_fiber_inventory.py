#!/usr/bin/env python3
"""ASH04/10: bounded exact low-precision complete-word inventory.

The result is a necessary combinatorial upper on a hypothetical actual
original ARR-selected population, never a realization of such sources.
See sibling run.md for the prerecord, assumptions, and interpretation.
"""
from fractions import Fraction
from math import comb

H3 = Fraction(39975191, 1088)
F = Fraction(145893750, 17)

def terms(ell):
    """Return (r, Q, E, composition_count, source_capacity) for E <= 82."""
    out = []
    for r in range(1, 48):
        qmax = (3 * r + 29 - 2 * ell) // 5
        for q in range(max(0, qmax + 1)):
            e = r + 2 * ell + q
            if e <= 82:
                num_words = comb(ell + q - 1, q)
                cap = num_words * (1 << (83 - e))
                out.append((r, q, e, num_words, cap))
    return out

def fmt(q):
    return str(q.numerator) if q.denominator == 1 else f"{q.numerator}/{q.denominator}"

def main():
    print("ASH04/10 exact outgoing-word low-E inventory (no source/word realization)")
    print("Cone: 1<=ell<=44, 1<=r<=47, Q>=0, 2ell+5Q<=3r+29")
    print("E = r + 2ell + Q; only E<=82; cap per word = 2^(83-E)")
    print(f"ELM-H3={fmt(H3)}; original full selected weight F={fmt(F)}")
    c = {ell: sum(row[4] for row in terms(ell)) for ell in range(1, 45)}
    print("ell | C_ell | H3-C_ell (negative = no positive intersection bound)")
    for ell in range(26, 45):
        print(f"{ell} | {c[ell]} | {fmt(H3-c[ell])}")
    for ell in range(31, 35):
        print(f"DECOMPOSITION ell={ell}:")
        for r, q, e, words, count in terms(ell):
            print(f"  r={r:2d} Q={q:2d} E={e:2d} words={words:8d} cap={count}")
        print(f"  total={c[ell]}")
    expected = {31: 57536, 32: 4382, 33: 228, 34: 6}
    for ell, want in expected.items():
        ok = c[ell] == want
        print(f"CHECK C[{ell}]: expected={want} actual={c[ell]} {'PASS' if ok else 'FAIL'}")
    print("CHECK positive original H3 high-precision intersection ell32:",
          "PASS" if H3 - c[32] > 0 else "FAIL")
    print("CHECK ell31 comparator does not fire:",
          "PASS" if H3 - c[31] <= 0 else "FAIL")
    print("FINISHED: exactly 44*47 short r/Q grids, no orbit search")

if __name__ == "__main__":
    main()
