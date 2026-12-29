"""Run L8: first returns of the M0 pair (x, x+1) to equal weights with difference 1; renewal check."""
import numpy as np

N = 22
x = np.arange(1 << N, dtype=np.int64); y = x ^ 1
wx = np.zeros_like(x); wy = np.zeros_like(x)
first = np.zeros(1 << N, dtype=np.int64)
occ = [1.0]
for t in range(1, N + 1):
    ox, oy = x & 1, y & 1
    wx += ox; wy += oy
    x = np.where(ox == 1, (x ^ (x << 1) ^ (x << 2)) >> 1, x >> 1)
    y = np.where(oy == 1, (y ^ (y << 1) ^ (y << 2)) >> 1, y >> 1)
    hit = (wx == wy) & ((x ^ y) == 1)
    occ.append(float(hit.mean()))
    first[(first == 0) & hit] = t
F = [0.0] + [float((first == t).mean()) for t in range(1, N + 1)]
print("t  F_t  occupation  renewal_rhs  cumulative_R")
R = 0.0
for t in range(1, N + 1):
    rhs = sum(F[s] * occ[t - s] for s in range(1, t + 1)); R += F[t]
    print(f"{t:2d} {F[t]:.6f} {occ[t]:.6f} {rhs:.6f} {R:.6f}")
