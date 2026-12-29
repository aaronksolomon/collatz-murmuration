"""Run L4: GORGE1's checks. (1) common odd steps on M0 hits; (2) weight split at q=1; (3) mod-3 rule, 3x+1."""
import numpy as np
from collections import Counter

def ff_pair(x, y, m):
    wx = np.zeros_like(x); wy = np.zeros_like(x); k = np.zeros_like(x)
    for _ in range(m):
        ox, oy = x & 1, y & 1
        k += ox & oy; wx += ox; wy += oy
        x = np.where(ox == 1, (x ^ (x << 1) ^ (x << 2)) >> 1, x >> 1)
        y = np.where(oy == 1, (y ^ (y << 1) ^ (y << 2)) >> 1, y >> 1)
    return x, y, wx, wy, k

def int_pair(x, y, m):
    wx = np.zeros_like(x); wy = np.zeros_like(x); lx = np.full_like(x, -1); ly = np.full_like(x, -1)
    for i in range(m):
        ox, oy = x & 1, y & 1
        wx += ox; wy += oy; lx = np.where(ox == 1, i, lx); ly = np.where(oy == 1, i, ly)
        x = np.where(ox == 1, (3 * x + 1) >> 1, x >> 1); y = np.where(oy == 1, (3 * y + 1) >> 1, y >> 1)
    return x, y, wx, wy, lx, ly

def deg(a):
    out = np.full(a.shape, -1, dtype=np.int64); b = a.copy()
    while (b > 0).any(): out += (b > 0); b >>= 1
    return out

ORD = {0: 1, 1: 2, 2: 4, 3: 4}
print("(1) M0: m q order | k mod order among hits | among top-returned non-hits")
for m in (16, 17, 18):
    x = np.arange(1 << m, dtype=np.int64)
    for q in range(1, 16):
        tx, ty, wx, wy, k = ff_pair(x, x ^ q, m); eq = wx == wy; d = tx ^ ty
        dq = q.bit_length() - 1; o = ORD[dq]
        top = eq & (d != 0) & (deg(d) == dq); hit = eq & (d == q)
        ch = Counter((k[hit] % o).tolist()); cn = Counter((k[top & ~hit] % o).tolist())
        print(f"{m} {q:2d} {o} | {dict(sorted(ch.items()))} | {dict(sorted(cn.items()))}")
print("\n(2) weight split at q=1: system m v pairs hits")
for m in (16, 18):
    x = np.arange(1 << m, dtype=np.int64)
    tx, ty, wx, wy, k = ff_pair(x, x ^ 1, m); eq = wx == wy; hit = eq & ((tx ^ ty) == 1)
    for v in range(m + 1):
        p = int((eq & (wx == v)).sum())
        if p: print(f"FF {m} {v:2d} {p:6d} {int((hit & (wx == v)).sum()):6d}")
    tx, ty, wx, wy, lx, ly = int_pair(x, x + 1, m); eq = wx == wy; hit = eq & (ty - tx == -1)
    for v in range(m + 1):
        p = int((eq & (wx == v)).sum())
        if p: print(f"INT {m} {v:2d} {p:6d} {int((hit & (wx == v)).sum()):6d}")
print("\n(3) mod-3 rule at m=18, 3x+1: event q | hits with same last parity, opposite last parity")
m = 18; x = np.arange(1 << m, dtype=np.int64)
for ev in ("reversal", "persistence", "sum"):
    for q in range(1, 16):
        if ev == "sum":
            tx, ty, wx, wy, lx, ly = int_pair(x, q - x, m); hit = (wx == wy) & (tx + ty == q)
        else:
            tx, ty, wx, wy, lx, ly = int_pair(x, x + q, m); tgt = -q if ev == "reversal" else q
            hit = (wx == wy) & (ty - tx == tgt)
        hit &= wx >= 1
        same = int((hit & ((lx - ly) % 2 == 0)).sum()); opp = int((hit & ((lx - ly) % 2 == 1)).sum())
        print(f"{ev} {q:2d} | {same} {opp}")
