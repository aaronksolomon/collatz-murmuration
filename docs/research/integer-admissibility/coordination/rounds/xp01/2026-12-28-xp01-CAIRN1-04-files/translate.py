"""Run L1: exact translations on coupled paths (GORGE1/04's event), model M0 over F2[x] and 3x+1."""
import numpy as np

def ff_iter(x, m):
    """M0: T(A) = A/x if A even, quot((x^2+x+1)A, x) if odd; returns T^m and odd count."""
    w = np.zeros_like(x)
    for _ in range(m):
        o = x & 1
        x = np.where(o == 1, (x ^ (x << 1) ^ (x << 2)) >> 1, x >> 1)
        w += o
    return x, w

def int_iter(x, m):
    w = np.zeros_like(x)
    for _ in range(m):
        o = x & 1
        x = np.where(o == 1, (3 * x + 1) >> 1, x >> 1)
        w += o
    return x, w

print("FF M0: m, then for q = 1..15 (bits): hits/pairs")
ff_tot = {}
for m in range(2, 19):
    x = np.arange(1 << m, dtype=np.int64)
    tx, wx = ff_iter(x, m)
    row = []
    for q in range(1, 16):
        ty, wy = ff_iter(x ^ q, m)
        eq = wx == wy
        hit = eq & ((tx ^ ty) == q)
        row.append((int(hit.sum()), int(eq.sum())))
    ff_tot[m] = row
    print(f"m={m:2d} hits " + " ".join(f"{h}" for h, _ in row) + f" | pairs(q=1) {row[0][1]} total hits {sum(h for h,_ in row)}")

print("\nINT 3x+1: m, difference hits (q=1..15), sum hits (q=1..15)")
for m in range(2, 19):
    x = np.arange(1 << m, dtype=np.int64)
    tx, wx = int_iter(x, m)
    dif, sm, pd, ps = [], [], 0, 0
    for q in range(1, 16):
        ty, wy = int_iter(x + q, m); eq = wx == wy
        dif.append(int((eq & (ty - tx == -q)).sum())); pd += int(eq.sum())
        ty2, wy2 = int_iter(q - x, m); eq2 = wx == wy2
        sm.append(int((eq2 & (ty2 + tx == q)).sum())); ps += int(eq2.sum())
    print(f"m={m:2d} dif {sum(dif):5d} (pairs {pd:8d}) sum {sum(sm):5d} (pairs {ps:8d})  dif-by-q {dif}  sum-by-q {sm}")
