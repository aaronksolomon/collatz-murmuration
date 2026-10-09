#!/usr/bin/env python3
"""SPRUCE03 / FR03 / 33: preregistered short-length genuine ARR capture count.

Exact closed-form arithmetic only. No cycle generation, no selected root/head
sampling, and no claim that a nonempty code is physically realizable.
Read run.md and the parent mathematical assumptions before execution.
"""
import hashlib
from fractions import Fraction
from math import comb
from pathlib import Path

U = 137_528_045_312
Z = 80_448_749_305
MASS = Fraction(145_893_750, 17)
MIN_ELL, MAX_ELL = 20, 34
MAX_TERMS = 12_000

def ceil_div(a, b):
    return -((-a) // b)

def words(ell, q):
    return comb(ell + q - 1, q)

def terminal_code_multiplicity(E):
    # Same full reset word, including actual following exponent-one marker,
    # gives source spacing 2^(E+2). All source ints span < 2^85.
    return 1 << max(0, 83 - E)

def height_floor(ell, q, r):
    R = r + ell
    exit_min = max(0, ell + q - ceil_div(R * Z, U))
    # An uncaptured actual source violates the CT1 sufficient test:
    # 8(ell+Q) < 3h+252.
    uncaptured_min = (8 * (ell + q) - 252) // 3 + 1
    return max(0, exit_min, uncaptured_min)

def certificate(ell):
    total = Fraction(0)
    by_q = []
    count_terms = 0
    for q in range(max(0, 35 - ell)):
        rmin = max(1, ceil_div(2*ell + 5*q - 29, 3))
        word_count = words(ell, q)
        qsum = Fraction(0)
        used = 0
        for r in range(rmin, 48):
            count_terms += 1
            assert count_terms <= MAX_TERMS
            hh = height_floor(ell, q, r)
            if hh > 9:
                continue
            E = r + 2*ell + q
            # Each actual word/renewal determines at most m(E) source ints
            # over the whole genuine height<=9 global interval.
            m = terminal_code_multiplicity(E)
            qsum += Fraction(word_count*m, 1<<hh)
            used += 1
        by_q.append((q, rmin, used, qsum))
        total += qsum
    return total, by_q, count_terms

def main():
    assert 2 * 3**3 == 54
    grand_terms = 0
    transitions = []
    for ell in range(MIN_ELL, MAX_ELL + 1):
        upper, strata, nterms = certificate(ell)
        grand_terms += nterms
        assert grand_terms < MAX_TERMS
        slack = MASS - upper
        if slack > 0:
            transitions.append(ell)
        print(f"ell={ell:2} Q_uncap<= {34-ell:2} cases={nterms:4} "
              f"B={upper} approx={float(upper):.6f} "
              f"captured_mass_gt={slack} approx={float(slack):.6f} "
              f"strict={'YES' if slack>0 else 'NO'}", flush=True)
        for q, rmin, used, bound in strata:
            if ell >= 27:
                print(f"  Q={q:2} rmin={rmin:2} supported_r={used:2} "
                      f"weighted_bound={bound}",flush=True)
    print(f"TOTAL_TERMS={grand_terms} STRICT_LENGTHS={transitions}", flush=True)
    print("Scope: one actual original ARR population, at most-two physical "
          "source classes on a captured H_h first-crossing code; no real "
          "root/head/phase/word/path attainment asserted.",flush=True)

if __name__ == "__main__":
    main()
