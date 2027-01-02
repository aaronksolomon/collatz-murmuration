"""CEDAR1/02: exhaustive check of the entrance shell of G's boxes.

Claim (GORGE1/05 21:44, used by run G at 21:47 with inner bounds G_I, Z_I):
every step from a state outside the inner box I = {|g| <= G_I, |z| <= Z_I}
to a state inside I lands in B = {|g| = G_I or 2|z| + 3^|g| > Z_I}.
Checked over every state with |g| <= G_O, |z| <= Z_O outside I, both frames
(unfolded), both coins. Usage: python3 shell.py G_O Z_O G_I Z_I
"""
import sys

import numpy as np


def succ(g: np.ndarray, z: np.ndarray, p: int) -> tuple:
    """Successor in the frame g >= 0 (apply to exchanged states for g < 0)."""
    r = (z + p) & 1
    g2 = g + r - p
    z2 = np.where(g2 >= 0,
                  (np.where(r == 1, 3 * z, z) + r - np.power(3, np.maximum(g2, 0)) * p) // 2,
                  (3 * z - 1) // 2)
    return g2, z2


def main() -> None:
    GO, ZO, GI, ZI = (int(a) for a in sys.argv[1:5])
    bad = 0
    entries = 0
    zs = np.arange(-ZO, ZO + 1, dtype=np.int64)
    for g0 in range(-GO, GO + 1):
        z0 = zs
        outside = (abs(g0) > GI) | (np.abs(z0) > ZI)
        z0 = z0[outside]
        if len(z0) == 0:
            continue
        sgn = -1 if g0 < 0 else 1
        G = np.full(len(z0), abs(g0), dtype=np.int64)
        Zv = sgn * z0
        for p in (0, 1):
            g2, z2 = succ(G, Zv, p)
            g2, z2 = sgn * g2, sgn * z2
            inside = (np.abs(g2) <= GI) & (np.abs(z2) <= ZI)
            entries += int(np.sum(inside))
            ok = (np.abs(g2) == GI) | (2 * np.abs(z2) + np.power(3, np.abs(g2)) > ZI)
            nb = int(np.sum(inside & ~ok))
            if nb:
                i = np.nonzero(inside & ~ok)[0][0]
                print(f"VIOLATION from ({g0},{int(z0[i])}) coin {p} to ({int(g2[i])},{int(z2[i])})")
            bad += nb
    print(f"outer ({GO},{ZO}) inner ({GI},{ZI}): {entries} entering steps checked, {bad} outside B")


if __name__ == "__main__":
    main()
