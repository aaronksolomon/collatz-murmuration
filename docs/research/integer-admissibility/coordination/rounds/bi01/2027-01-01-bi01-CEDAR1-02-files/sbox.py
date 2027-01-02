"""CEDAR1/02: a boxed certificate for the signed first-return difference s.

Same chain and folding as sfold.py (see its docstring). Folded mass lives in a
rectangle 0 <= g <= G, |z| <= Z (at g = 0 only z > 0). Mass is an integer in
units of 2^-60: each step a state's mass m is split as two halves truncated
toward zero, and the lost unit (|m| - 2|half|, 0 or 1) is charged to the error.
A successor outside the rectangle is an exit: its signed mass is summed per
folded exit state over all times, because the continuation value V_s of a
state does not depend on the time (time-homogeneous chain), and |V_s| <= 1.
Enclosure after n steps:
    s in [S - E, S + E],  E = sum |net exit mass| + sum |unfinished| + charges,
all in units of 2^-60, exact integers.

Usage: python3 sbox.py G Z N
"""
import sys

import numpy as np

UNIT = 60


def run(G: int, Z: int, n: int) -> None:
    W = 2 * Z + 1
    M = np.zeros((G + 1) * W, dtype=np.int64)
    M[0 * W + (1 + Z)] = 1 << UNIT
    S = 0
    charge = 0
    exits: dict = {}
    p3 = np.array([3 ** k for k in range(G + 3)], dtype=np.int64)
    for t in range(1, n + 1):
        idx = np.nonzero(M)[0]
        m = M[idx]
        g = idx // W
        z = idx % W - Z
        h = np.sign(m) * (np.abs(m) // 2)
        charge += int(np.sum(np.abs(m) - 2 * np.abs(h)))
        keys_in, vals_in = [], []
        for p in (0, 1):
            r = (z + p) & 1
            g2 = g + r - p
            pos = g2 >= 0
            z2 = np.empty_like(z)
            z2[pos] = (np.where(r[pos] == 1, 3 * z[pos], z[pos]) + r[pos]
                       - p3[g2[pos]] * p) // 2
            z2[~pos] = (3 * z[~pos] - 1) // 2
            hh = h.copy()
            at0 = g2 == 0
            S += int(np.sum(hh[at0 & (z2 == 1)])) - int(np.sum(hh[at0 & (z2 == -1)]))
            alive = ~(at0 & ((z2 == 1) | (z2 == -1) | (z2 == 0)))
            g2, z2, hh = g2[alive], z2[alive], hh[alive]
            flip = (g2 < 0) | ((g2 == 0) & (z2 < 0))
            g2 = np.where(flip, -g2, g2)
            z2 = np.where(flip, -z2, z2)
            hh = np.where(flip, -hh, hh)
            inside = (g2 <= G) & (np.abs(z2) <= Z)
            keys_in.append(g2[inside] * W + (z2[inside] + Z))
            vals_in.append(hh[inside])
            out = ~inside
            if np.any(out):
                ek = g2[out].astype(object) * (1 << 40) + z2[out].astype(object)
                for k, v in zip(ek.tolist(), hh[out].tolist()):
                    exits[k] = exits.get(k, 0) + v
        keys = np.concatenate(keys_in)
        vals = np.concatenate(vals_in)
        order = np.argsort(keys, kind="stable")
        keys, vals = keys[order], vals[order]
        starts = np.concatenate(([0], np.nonzero(np.diff(keys))[0] + 1)) if len(keys) else np.array([], dtype=np.int64)
        M = np.zeros_like(M)
        if len(keys):
            M[keys[starts]] = np.add.reduceat(vals, starts)
        if t % 128 == 0 or t == n:
            unf = int(np.sum(np.abs(M)))
            ex = sum(abs(v) for v in exits.values())
            gross = None
            E = ex + unf + charge
            D = 1 << UNIT
            print(f"G={G} Z={Z} t={t:5d} S={S / D:.10f} exit_net={ex / D:.3e} "
                  f"unfinished={unf / D:.3e} charges={charge / D:.3e} "
                  f"s in [{(S - E) / D:.6f}, {(S + E) / D:.6f}] "
                  f"exit states {len(exits)}")
            sys.stdout.flush()
    D = 1 << UNIT
    E = sum(abs(v) for v in exits.values()) + int(np.sum(np.abs(M))) + charge
    print(f"FINAL G={G} Z={Z} n={n}: D*s in [{S - E}, {S + E}] with D = 2^{UNIT}; "
          f"S = {S}, E = {E}")


if __name__ == "__main__":
    run(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
