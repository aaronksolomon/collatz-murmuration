#!/usr/bin/env python3
"""Exact finite constant audit of SPRUCE04/02 conditioned original carrier."""
from fractions import Fraction as Q
from math import comb
import json
import sys

F = Q(145893750, 17)
C8 = 80940545457
u, z = 137528045312, 80448749305
assert 190537*z - 111457*u == -12799
T = {26: Q(191899329, 32), 27: Q(3952293, 4),
     28: Q(602147, 4), 29: Q(328891, 16),
     30: Q(38691, 16), 31: Q(234),
     32: Q(35, 2), 33: Q(115, 128), 34: Q(3, 128)}
T.update({e: Q(0) for e in range(35, 45)})
def n_cell(e):
    return comb(30, 31-e) if 26 <= e <= 31 else 0
def hp_cap(e):
    return Q(C8 // (62+e), 128)
def lower(e):
    return F - 991 - T[e] - n_cell(e) - hp_cap(e)
rows = [{"ell": e, "miss_T": str(T[e]), "cell_N": n_cell(e),
         "high_positive_U": str(hp_cap(e)), "conditioned_L": str(lower(e)),
         "conditioned_positive": lower(e) > 0}
        for e in range(26, 45)]
assert lower(26) < 0
assert C8 // 89 == 909444330
assert C8 // 94 == 861069632
assert lower(27) == Q(501004651, 1088)
assert lower(32) == Q(31515795, 17)
assert all(lower(e) >= lower(27) > 0 for e in range(27, 45))
assert all(lower(e) >= lower(32) for e in range(32, 45))
s_h = sum((Q(1, 2**h) for h in range(10)), Q(0))
c_mono = (56*12800+190537)*s_h
assert s_h == Q(1023, 512)
assert c_mono == Q(928205751, 512)
paired_excess = (lower(32)-c_mono)/2
min_matching = paired_excess.numerator // paired_excess.denominator + 1
assert min_matching == 20485
groups = 10*56
min_one_fiber = (min_matching + groups - 1)//groups
assert min_one_fiber == 37
result = {"status": "passed", "domain": "ell=26..44; exact constants only",
          "ell27_uniform_lower_strict": str(lower(27)),
          "ell32_uniform_lower_strict": str(lower(32)),
          "monotone_unmatched_upper": str(c_mono),
          "matching_excess": str(paired_excess),
          "forced_matching_edges_min": min_matching,
          "forced_pairs_in_one_fiber_min": min_one_fiber,
          "forced_distinct_reset_nodes_one_fiber_min": 3*min_one_fiber,
          "rows": rows}
print(json.dumps(result, indent=2))
