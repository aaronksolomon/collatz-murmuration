#!/usr/bin/env python3
"""Independent finite-word review of JASPER J1; NOT an integer orbit or row census.

This verifier appends the literal chronological bits, unlike the reviewed
author's closed block formula and subset-weight computation.
Exactly 16 preregistered words, with fixed four-site swap mask.
"""
import hashlib
import json
from collections import Counter

R, S = 1369, 2490
N, U = 4 * R + 2 * S, 3 * R + S
SITES = (0, 1, 3, 4)
assert (N, U) == (10456, 6597)
D = (1 << N) - pow(3, U)
assert D > 0 and D % 121 == 55

def evaluate(mask):
    """Compute full affine numerator from each bit, plus every proper walk."""
    sites = {SITES[i] for i in range(4) if mask & (1 << i)}
    numerator = index = ones = 0
    max_proper_walk = -10**18
    min_proper_walk = 10**18
    def apply(bit, numerator, index, ones):
        if bit:
            numerator = 3 * numerator + (1 << index)
            ones += 1
        index += 1
        return numerator, index, ones

    for _ in range(R):
        for bit in (1, 1, 1, 0):
            numerator, index, ones = apply(bit, numerator, index, ones)
            walk = 665 * index - 1054 * ones
            assert walk < 0 and index < N
            max_proper_walk = max(max_proper_walk, walk)
            min_proper_walk = min(min_proper_walk, walk)
    for pair_index in range(S):
        bits = (0, 1) if pair_index in sites else (1, 0)
        for bit in bits:
            numerator, index, ones = apply(bit, numerator, index, ones)
            walk = 665 * index - 1054 * ones
            if index < N:
                assert walk < 0
                max_proper_walk = max(max_proper_walk, walk)
                min_proper_walk = min(min_proper_walk, walk)
            else:
                assert walk == 2
    assert (index, ones) == (N, U)
    return numerator, min_proper_walk, max_proper_walk

digest = hashlib.sha256()
residue_counts = Counter()
base_numerator = None
min_walk = 0
max_proper_walk = -10**18
max_shift = 0
for mask in range(16):
    numerator, wmin, wmax = evaluate(mask)
    if mask == 0:
        base_numerator = numerator
        assert 1650936778695 * D < 10**9 * numerator < 1650936778696 * D
    shift = numerator - base_numerator
    assert 0 <= shift * 10**6 < D
    max_shift = max(max_shift, shift)
    assert 1650 * D < numerator < 1651 * D
    residue = numerator % 11
    residue_counts[residue] += 1
    if mask == 8:
        assert residue == 0
    min_walk = min(min_walk, wmin)
    max_proper_walk = max(max_proper_walk, wmax)
    digest.update(mask.to_bytes(1, "big"))
    digest.update(numerator.to_bytes((numerator.bit_length() + 7) // 8, "big"))
assert set(residue_counts) == set(range(11))
assert max_proper_walk < 0
print(json.dumps({
    "status": "PASS_INDEPENDENT_J1_FINITE",
    "reviewer": "TOPAZ1",
    "authorship": "noncoauthor of JASPER1 J1 and independent code",
    "row": [N, U],
    "words": 16,
    "word_affine_bit_updates": 16 * N,
    "prefix_determinant_checks": 16 * (N-1),
    "mod121": D % 121,
    "root_integer_floor": 1650,
    "root_baseline_narrow_interval": ["1650.936778695", "1650.936778696"],
    "proper_walk_max": max_proper_walk,
    "proper_walk_min": min_walk,
    "residues": dict(sorted(residue_counts.items())),
    "singleton_site4_residue": 0,
    "max_root_change_lt_1e-6": max_shift * 10**6 < D,
    "concatenated_numerator_sha256": digest.hexdigest(),
    "scope": "only 16 already-declared literal words; no physical trajectory, integer admission, or J2 test"
}, sort_keys=True, separators=(",", ":")))
