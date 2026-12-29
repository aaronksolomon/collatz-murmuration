"""Run L7: biased-law mass of exact hits at a = b = 1 in M0, by weight."""
import numpy as np
from translate import ff_iter

PS = (0.40, 0.45, 0.50, 0.55, 0.60)
for m in range(8, 23):
    x = np.arange(1 << m, dtype=np.int64)
    tx, wx = ff_iter(x, m); ty, wy = ff_iter(x ^ 1, m)
    hit = (wx == wy) & ((tx ^ ty) == 1)
    Hv = np.bincount(wx[hit], minlength=m + 1)
    W = [sum(p ** v * (1 - p) ** (m - v) * int(Hv[v]) for v in range(m + 1)) for p in PS]
    print(f"m={m:2d} " + " ".join(f"p={p:.2f}: W={w:.3e} mW={m * w:.4f}" for p, w in zip(PS, W)), flush=True)
