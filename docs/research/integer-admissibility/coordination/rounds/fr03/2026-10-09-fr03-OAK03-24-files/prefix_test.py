#!/usr/bin/env python3
"""OAK03/24: finite, preregistered exact 53-edge integer-cylinder audit.

Domain: IR7 ell=1..7 (12,7)+(41,24); IR24 ell=6..24 (53,31).
This tests only the explicitly rooted short rational control prefixes.
"""
from __future__ import annotations

from sys import version

R = 53
E = 84
M = 1 << (E + 1)
LO = (1 << 71) + 3
HI = 1 << 75


def block(R: int, G: int, ell: int) -> list[int]:
    assert 1 <= ell <= min(R - 1, G)
    return [1] * (R - ell) + [2] * (ell - 1) + [2 + G - ell]


def integer_cylinder(word: list[int]) -> tuple[int, int]:
    assert len(word) == R and sum(word) == E
    power, numer = 0, 0
    for letter in word:
        numer = 3 * numer + (1 << power)
        power += letter
    assert power == E
    cross_numer = sum(
        pow(3, R - 1 - i) * (1 << sum(word[:i]))
        for i in range(R)
    )
    assert numer == cross_numer
    c = ((1 << E) - numer) * pow(3, -R, M) % M
    assert c & 1
    assert (pow(3, R, M) * c + numer - (1 << E)) % M == 0
    return c, numer


def main() -> None:
    items = [
        ("IR7", ell, block(12, 7, ell) + block(41, 24, ell))
        for ell in range(1, 8)
    ] + [
        ("IR24", ell, block(53, 31, ell))
        for ell in range(6, 25)
    ]
    assert len(items) == 26
    print("OAK03/24 exact finite dyadic prefix test")
    print(f"python={version.split()[0]} cases={len(items)} R={R} E={E} modulus=2^{E+1}")
    print(f"root_min={LO} root_upper_exclusive={HI}")
    passed = []
    residues = []
    for family, ell, word in items:
        c, numer = integer_cylinder(word)
        hit = LO <= c < HI
        if hit:
            passed.append((family, ell, c))
        residues.append((c, family, ell))
        print(
            f"{family:4} ell={ell:2} residue={c:28} "
            f"hex={c:022x} root_window={int(hit)}"
        )
    print(f"root_window_hits={len(passed)}")
    for family, ell, c in passed:
        print(f"SURVIVOR family={family} ell={ell} x={c}")
    min_r, fam, ell = min(residues)
    print(f"minimum_residue={min_r}, from={fam}, ell={ell}")
    print(f"root_upper={HI}, min_residue_exceeds_upper={min_r>=HI}")
    assert len(residues) == 26


if __name__ == "__main__":
    main()
