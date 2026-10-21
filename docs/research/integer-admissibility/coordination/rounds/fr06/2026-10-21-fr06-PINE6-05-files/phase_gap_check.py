#!/usr/bin/env python3
"""PINE6/05: bounded exact-integer phase return checker, no root/orbit search."""
from fractions import Fraction

U = 137528045312
Z = 80448749305
CELL_MAX = 2688674476
F = Fraction(145893750, 17)
TRIM = 1054
GROUPS = 560
D_LIMIT = 2_000_000

group_weight_lb = (F - (3 * TRIM + 1)) / GROUPS
min_count = group_weight_lb.numerator // group_weight_lb.denominator + 1
max_phase_gap = (CELL_MAX - 2) // (min_count - 1)
assert min_count == 15320
assert max_phase_gap == 175512

r = 0
first = None
for d in range(1, D_LIMIT + 1):
    r = (r + Z) % U
    delta = r if r <= U // 2 else r - U
    if abs(delta) <= max_phase_gap:
        first = (d, delta, (d * Z - delta) // U)
        break

assert first == (190537, -12799, 111457)
d0, delta0, g0 = first
assert d0 * Z - g0 * U == delta0
assert all(min((d * Z) % U, U - ((d * Z) % U)) > max_phase_gap
           for d in range(1, d0))
# Independent short basis certificate (no scan needed for minimum).
D1, G1 = 111202, 65049
D2, G2 = 79335, 46408
assert D1 * G2 - D2 * G1 == 1
assert D1 * Z - G1 * U == 714322
assert D2 * Z - G2 * U == -727121
assert D1 + D2 == d0 and G1 + G2 == g0
print({"group_weight_strict_lower": str(group_weight_lb),
       "source_count_at_least": min_count,
       "phase_gap_at_most": max_phase_gap,
       "first_time_gap": d0,
       "phase_residue": delta0,
       "integer_exponent_surplus": g0,
       "total_exponent_at_least": d0 + g0,
       "middle_min_at_ell40": d0 - 47 - 40 - 54,
       "no_smaller_hit": True,
       "determinant_basis_verified": True})
