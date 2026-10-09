#!/usr/bin/env python3
"""OAK03/26: preregistered IR31 first-reset exact odd-source cylinder."""
from __future__ import annotations

from sys import version

R = 53
E = 84
M = 1 << 85
LO = (1 << 71) + 3
HI = 1 << 75
CONTROLS = {
    23: 19978002918037017772163071,
    24: 10813085922536245671493631,
}


def source_residue(ell: int) -> int:
    word = [1] * (R - ell) + [2] * (ell - 1) + [2 + 31 - ell]
    assert len(word) == R and sum(word) == E
    n, p = 0, 0
    for e in word:
        n = 3 * n + (1 << p)
        p += e
    assert n == sum(
        3 ** (R - 1 - j) * (1 << sum(word[:j]))
        for j in range(R)
    )
    c = ((1 << E) - n) * pow(3, -R, M) % M
    assert c & 1
    assert (pow(3, R, M) * c + n - (1 << E)) % M == 0
    return c


def main() -> None:
    print(f"OAK03/26 IR31 root cylinder python={version.split()[0]}")
    print(f"domain=ell25..31, regression=ell23,24, R={R}, E={E}")
    print(f"root_lower={LO}, root_upper_exclusive={HI}")
    new = []
    for ell in range(23, 32):
        c = source_residue(ell)
        if ell in CONTROLS:
            assert c == CONTROLS[ell], (ell, c, CONTROLS[ell])
        else:
            new.append((ell, c))
        print(
            f"ell={ell:2} type={'CONTROL' if ell in CONTROLS else 'NEW':7} "
            f"residue={c:28} hex={c:022x} root_window={int(LO<=c<HI)}"
        )
    assert len(new) == 7
    hits = [(ell, c) for ell, c in new if LO <= c < HI]
    ell_min, c_min = min(new, key=lambda p: p[1])
    print(f"new_cases=7 root_window_hits={len(hits)}")
    for ell, c in hits:
        print(f"SURVIVOR ell={ell} residue={c}")
    print(f"minimum_new_residue={c_min} at_ell={ell_min}")
    print(f"all_new_residues_above_root_upper={c_min >= HI}")


if __name__ == "__main__":
    main()
