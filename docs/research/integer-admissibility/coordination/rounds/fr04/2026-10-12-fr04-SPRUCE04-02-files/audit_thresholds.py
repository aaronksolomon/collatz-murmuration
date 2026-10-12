#!/usr/bin/env python3
"""Exact tiered height/mixed-history constants for original captured sources."""
from fractions import Fraction as Q
from math import comb
import json
F, C8 = Q(145893750, 17), 80940545457
T = {26: Q(191899329, 32), 27: Q(3952293, 4), 28: Q(602147, 4),
     29: Q(328891, 16), 30: Q(38691, 16), 31: Q(234),
     32: Q(35, 2), 33: Q(115, 128), 34: Q(3, 128)}
T.update({e: Q(0) for e in range(35, 45)})
def n(e): return comb(30, 31-e) if 26 <= e <= 31 else 0
def upper(e, H): return Q(C8 // (62+e), 2**H)
def low(e, H): return F - 991 - T[e] - n(e) - upper(e, H)
def strict_pairs(bound):
    mono = Q(928205751,512)
    if bound <= mono: return 0
    a = (bound-mono)/2
    return a.numerator // a.denominator + 1
assert C8 // 88 == 919778925
assert low(26,9) == Q(5615742899,8704)
assert low(26,8) < 0
assert low(27,8) == Q(8732286107,2176)
assert low(27,7) == Q(501004651,1088)
assert low(32,7) == Q(31515795,17)
assert all(low(e, 9)>=low(26,9)>0 for e in range(26,45))
assert all(low(e, 8)>=low(27,8)>0 for e in range(27,45))
assert all(low(e, 7)>=low(27,7)>0 for e in range(27,45))
assert all(low(e, 7)>=low(32,7) for e in range(32,45))
assert strict_pairs(low(27,8)) == 1100049
assert strict_pairs(low(32,7)) == 20485
assert (1100049+559)//560 == 1965
assert (20485+559)//560 == 37
output = {"status":"passed","exact_row_domain":"26..44","tiers":[
    {"height_H":9, "ell_range":"26..44","excluded_high_allpositive":"h>=9 and all incoming54 >=2",
     "retained_alternative":"h<=8 or incoming54 has e=1",
     "minimum_strict_weight_lower":str(low(26,9)), "first_length":26},
    {"height_H":8, "ell_range":"27..44","excluded_high_allpositive":"h>=8 and all incoming54 >=2",
     "retained_alternative":"h<=7 or incoming54 has e=1",
     "minimum_strict_weight_lower":str(low(27,8)), "first_length":27,
     "forced_disjoint_inversions_min":strict_pairs(low(27,8)), "same_fiber_pairs_min":1965,
     "distinct_reset_nodes_same_fiber_min":5895},
    {"height_H":7, "ell_range":"27..44","excluded_high_allpositive":"h>=7 and all incoming54 >=2",
     "retained_alternative":"h<=6 or incoming54 has e=1",
     "minimum_strict_weight_lower":str(low(27,7)), "first_length":27},
    {"height_H":7, "ell_range":"32..44","retained_alternative":"h<=6 or incoming54 has e=1",
     "minimum_strict_weight_lower":str(low(32,7)), "first_length":32,
     "forced_disjoint_inversions_min":strict_pairs(low(32,7)), "same_fiber_pairs_min":37,
     "distinct_reset_nodes_same_fiber_min":111}
], "snapshots":[{"ell":e,"by_height_H":{str(H):str(low(e,H)) for H in (7,8,9)}} for e in (26,27,32,44)]}
print(json.dumps(output, indent=2))
