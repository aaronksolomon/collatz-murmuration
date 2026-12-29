"""Run L9: 3x+1 reversal shares at q = 1, 2, 3 for m = 23..26 (self-contained)."""
import sys
import numpy as np

def run(x, m):
    w = np.zeros(x.shape, dtype=np.int8)
    for _ in range(m):
        o = (x & 1).astype(np.int8); w += o
        x = np.where(o == 1, (3 * x + 1) >> 1, x >> 1)
    return x, w

for m in range(23, 27):
    x = np.arange(1 << m, dtype=np.int64)
    tx, wx = run(x.copy(), m)
    out = []
    for q in (1, 2, 3):
        ty, wy = run(x + q, m)
        h = int(np.count_nonzero((wx == wy) & (ty - tx == -q))); out.append(f"q={q} H={h} share={h / 2 ** m:.6f}")
        del ty, wy
    print(f"m={m} " + " ".join(out), flush=True)
    del x, tx, wx
