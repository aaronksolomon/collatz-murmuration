#!/usr/bin/env python3
"""ORCA13/05 four-witness same-root local-jet comparison.

Replays only the four all-band passing indices of the original 64-sample
preregistered absorption probe; deterministic; exact integer arithmetic.
Proof inputs are in check.py in the same directory.
"""
from __future__ import annotations

import hashlib
from random import Random

from check import (
    A, D, K, N, SEED, U, canonical, draw, guarded_crt, numerator,
    physical_heights,
)

SELECTED = (2, 38, 39, 41)


def sha_bigint(value: int) -> str:
    assert value >= 0
    return hashlib.sha256(
        value.to_bytes(max(1, (value.bit_length() + 7) // 8), "big")
    ).hexdigest()


def mechanical_numerator() -> int:
    power3, total = 3 ** (U - 1), 0
    for t in range(U):
        total += (1 << (t * N // U)) * power3
        power3 //= 3
    return total


def main() -> None:
    mechanical = mechanical_numerator()
    rng = Random(SEED)
    selected = []
    for index in range(max(SELECTED) + 1):
        original = draw(rng)
        if index not in SELECTED:
            continue
        b, H, rotation = canonical(original)
        L = physical_heights(b)
        E = [1 + A * bit for bit in b]
        rho = numerator(b)
        crt = guarded_crt(b, rho, mechanical)
        smax = max(L)
        depths = []
        power3 = 3
        s = 1
        for h in range(smax + 1):
            while power3 * D < (1 << (h + 1)) * mechanical:
                power3 *= 3
                s += 1
            depths.append(s)
        # Validate all exact R4 band assertions without reusing a result flag.
        from check import duplicate
        for h, sh in enumerate(depths):
            ends = [t for t, height in enumerate(L) if height <= h]
            assert duplicate(b, sh, ends) is None, (index, h)
        selected.append((index, tuple(E[:2]), tuple(E[-3:]),
                         crt, sha_bigint(rho % D),
                         sum(H[t] != H[t + 1] for t in range(U)),
                         rotation))
    assert len(selected) == len(SELECTED)
    for index, first, last, crt, digest, changes, rotation in selected:
        print(index, first, last,
              "CRT residue/modulus", crt["class"],
              "root", crt["chosen_root"],
              "root_count", crt["count"],
              "Cq", changes,
              "rotation", rotation,
              "residue_SHA256", digest,
              "local_states", crt["observed"],
              "local_OK", crt["positive_odd_non3_distinct"],
              "defect_nonzero", crt["defect_nonzero"])
        assert crt["positive_odd_non3_distinct"]
        assert crt["defect_nonzero"]
    same = [v for v in selected if v[0] in (2, 39, 41)]
    assert all(v[1:3] == same[0][1:3] for v in same)
    assert all(v[3]["class"] == same[0][3]["class"] for v in same)
    assert all(v[3]["chosen_root"] == same[0][3]["chosen_root"] for v in same)
    assert all(v[3]["observed"] == same[0][3]["observed"] for v in same)
    assert len({v[4] for v in same}) == len(same)
    print("Three exact R4 passers have one same-root local history,"
          " but pairwise distinct nonzero full-D residues.")


if __name__ == "__main__":
    main()
