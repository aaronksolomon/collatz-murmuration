"""Run L5: residues of the sum s = T^m(x) + T^m(q - x) at the multiplier prime, equal weights v >= 1."""
import numpy as np
from collections import Counter

def int_run(x, m, M):
    w = np.zeros_like(x)
    for _ in range(m):
        o = x & 1; w += o
        x = np.where(o == 1, (M * x + 1) >> 1, x >> 1)
    return x, w

def t2_run(a, b, m):
    """T_2 on Z[alpha], alpha^2 = -2, M = -1 + alpha; z = a + b alpha."""
    w = np.zeros_like(a)
    for _ in range(m):
        o = a & 1; w += o
        na = np.where(o == 1, -a - 2 * b + 1, a); nb = np.where(o == 1, a - b, b)
        a, b = nb, -(na >> 1)
    return a, b, w

for m in (12, 15, 18):
    x = np.arange(1 << m, dtype=np.int64)
    for M, P in ((3, 3), (5, 5), (7, 7)):
        tx, wx = int_run(x, m, M); hist = Counter()
        for q in range(1, 16):
            ty, wy = int_run(q - x, m, M); ok = (wx == wy) & (wx >= 1)
            hist.update(((tx + ty)[ok] % P).tolist())
        print(f"m={m} {M}x+1 mod {P}: {dict(sorted(hist.items()))}")
    h1, h2 = (m + 1) // 2, m // 2
    A, Bc = np.meshgrid(np.arange(1 << h1, dtype=np.int64), np.arange(1 << h2, dtype=np.int64), indexing="ij")
    A, Bc = A.ravel(), Bc.ravel()
    ta, tb, wx = t2_run(A, Bc, m); hist = Counter()
    for q in range(1, 16):
        ua, ub, wy = t2_run(q - A, -Bc, m); ok = (wx == wy) & (wx >= 1)
        hist.update(((ta + ua + tb + ub)[ok] % 3).tolist())  # residue mod M: a + b alpha -> a + b (alpha = 1)
    print(f"m={m} T_2 mod M (F_3): {dict(sorted(hist.items()))}")
