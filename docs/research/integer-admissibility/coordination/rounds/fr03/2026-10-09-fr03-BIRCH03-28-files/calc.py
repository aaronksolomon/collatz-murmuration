#!/usr/bin/env python3
"""FR03 BIRCH03 CWT1: bounded exact short-branch ARR mass-to-RUL2 transfer.

Source-space, word and reset-image multipliers refer to the SAME genuine
ARR-selected integer. No orbit generation, phase assignment, random search
or external software is performed.
"""
from fractions import Fraction
from math import comb

ELL_MIN, ELL_MAX = 27, 34
RENEWAL_MAX = 47
REQUIRED = Fraction(145893750, 17)

def ceildiv(a, b):
    return -(-a // b)

def bound_for(ell, low_q_end):
    total = Fraction(0)
    unweighted = 0
    pieces = []
    for q in range(low_q_end + 1):
        number_words = comb(ell + q - 1, q)
        group = Fraction(0)
        group_unweighted = 0
        r_min = max(1, ceildiv(2 * ell + 5 * q - 29, 3))
        for r in range(r_min, RENEWAL_MAX + 1):
            E = r + 2 * ell + q
            multiplicity = 1 << max(0, 83 - E)
            alpha = Fraction(3 ** (r + ell), 1 << E)
            reset_weight = min(Fraction(1), alpha)
            assert 0 < reset_weight <= 1 and multiplicity >= 1
            group += multiplicity * reset_weight
            group_unweighted += multiplicity
        contribution = number_words * group
        total += contribution
        unweighted += number_words * group_unweighted
        pieces.append((q, number_words, r_min, contribution))
    return total, unweighted, pieces

def main():
    print("CWT1 exact source-word-actual-reset weight, root uniform")
    print("required", REQUIRED)
    first_firing = None
    for ell in range(ELL_MIN, ELL_MAX + 1):
        q0 = 34 - ell
        assert q0 >= 0
        w, count, pieces = bound_for(ell, q0)
        margin = REQUIRED - w
        fires = margin > 0
        if fires and first_firing is None:
            first_firing = ell
        print("ELL", ell, "Q_LOW_MAX", q0,
              "WEIGHT_BOUND", w, "UNWEIGHTED_COUNT_BOUND", count,
              "MARGIN", margin, "FORCES_RUL2_CAPTURE", fires)
        print("  Q_COMPONENTS", repr(pieces))
    print("FIRST_FIRING_LENGTH_WITHIN_DOMAIN", first_firing)

if __name__ == "__main__":
    main()
