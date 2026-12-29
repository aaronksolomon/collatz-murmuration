"""Run L6: total mass of exact translated hits, M0 (q in a fixed list) and 3x+1 reversal (q = 1, 2, 3)."""
import sys
import numpy as np
from translate import ff_iter, int_iter

QS = {1: "1", 2: "x", 3: "x+1", 4: "x^2", 5: "x^2+1", 7: "x^2+x+1"}
MMAX = 22
acc = {("FF", q): 0.0 for q in QS} | {("INT", q): 0.0 for q in (1, 2, 3)}
for m in range(2, MMAX + 1):
    x = np.arange(1 << m, dtype=np.int64)
    tx, wx = ff_iter(x, m)
    line = [f"m={m:2d}"]
    for q in QS:
        ty, wy = ff_iter(x ^ q, m); h = int(((wx == wy) & ((tx ^ ty) == q)).sum())
        acc[("FF", q)] += h / 2 ** m; line.append(f"FF[{QS[q]}] {h} {h / 2 ** m:.5f} S={acc[('FF', q)]:.4f}")
    tx, wx = int_iter(x, m)
    for q in (1, 2, 3):
        ty, wy = int_iter(x + q, m); h = int(((wx == wy) & (ty - tx == -q)).sum())
        acc[("INT", q)] += h / 2 ** m; line.append(f"INT[-{q}] {h} {h / 2 ** m:.5f} S={acc[('INT', q)]:.4f}")
    print(" | ".join(line), flush=True)
