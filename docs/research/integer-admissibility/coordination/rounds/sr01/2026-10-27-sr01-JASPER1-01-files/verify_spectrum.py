#!/usr/bin/env python3
"""Preregistered exact scalar test for JASPER1/01; NOT an orbit search."""
import json
from itertools import combinations

R, S = 1369, 2490
N, U = 4 * R + 2 * S, 3 * R + S
J = (0, 1, 3, 4)
assert (N, U, N - U) == (10456, 6597, 3859)

TWO_N = 2 ** N
THREE_U = 3 ** U
D = TWO_N - THREE_U
assert D > 0
assert D % 121 == 55
assert 1000 * D > TWO_N

a = 27 ** R
b = 16 ** R
assert (a - b) % 11 == 0
p_u = 19 * ((a - b) // 11)
p_v = 4 ** S - 3 ** S
p_empty = (3 ** S) * p_u + b * p_v
assert p_empty % 11 == 6
assert 1650936778695 * D < (10 ** 9) * p_empty < 1650936778696 * D

deltas = tuple(2 ** (4 * R + 2 * j) * 3 ** (S - j - 1) for j in J)
assert tuple(v % 11 for v in deltas) == (3, 4, 1, 5)

assert -502 * R == -687238
assert -502 * R + 276 * (S - 1) == -274
assert all(-502 * R + 276 * j + 665 < 0 for j in J)
assert 665 * N - 1054 * U == 2

cases = []
residues = set()
max_shift = 0
for mask in range(16):
    subset = [J[i] for i in range(4) if mask & (1 << i)]
    diff = sum(deltas[i] for i in range(4) if mask & (1 << i))
    numerator = p_empty + diff
    assert 1650 * D < numerator < 1651 * D
    assert 0 <= diff * 1000000 < D
    residue = numerator % 11
    residues.add(residue)
    max_shift = max(max_shift, diff)
    cases.append({"positions": subset, "numerator_mod_11": residue})
assert residues == set(range(11))
assert cases[8]["positions"] == [4] and cases[8]["numerator_mod_11"] == 0

print(json.dumps({
    "status": "PASS",
    "checked_words": len(cases),
    "row": [N, U, N - U],
    "D_bit_length": D.bit_length(),
    "D_mod_121": D % 121,
    "baseline_mod_11": p_empty % 11,
    "delta_mod_11": [v % 11 for v in deltas],
    "covered_mod_11": sorted(residues),
    "max_shift_to_D_less_than_one_millionth": max_shift * 1000000 < D,
    "checks": ["exact fixed-root interval", "sixteen root intervals",
               "initial/final determinant guards", "four changed midpoints"],
    "cases": cases
}, separators=(",", ":")))
