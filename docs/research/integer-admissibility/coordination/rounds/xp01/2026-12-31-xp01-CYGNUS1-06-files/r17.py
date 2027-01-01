import math
import numpy as np

C = 3.1159
R2 = math.sqrt(2.0)


def in_band(x, y, X):
    """Exact test X <= x + y*sqrt2 < 2X, valid for x, y < 2X (int64 arrays)."""
    out = np.zeros(x.shape, dtype=bool)
    small = (x < 2 * X) & (y < 2 * X)
    xs, ys = x[small], y[small]
    hi = 2 * X - xs
    below_hi = (hi > 0) & (2 * ys * ys < hi * hi)
    lo = X - xs
    at_least_lo = (lo <= 0) | (2 * ys * ys >= lo * lo)
    out[small] = below_hi & at_least_lo
    return out


def band_points(X):
    xs, ys = [], []
    for y in range(0, int(2 * X / R2) + 2):
        # conjugate x - y*sqrt2 in [-1, 1/sqrt2], and X <= x + y*sqrt2 < 2X
        lo = math.floor(y * R2 - 1) - 1
        hi = math.ceil(y * R2 + 1 / R2) + 1
        for x in range(max(lo, 0), hi + 1):
            w2 = x - y * R2
            if -1 - 1e-9 <= w2 <= 1 / R2 + 1e-9:
                xs.append(x)
                ys.append(y)
    x = np.array(xs, dtype=np.int64)
    y = np.array(ys, dtype=np.int64)
    # exact conjugate test: -1 <= x - y*sqrt2 <= 1/sqrt2
    # x + 1 >= y*sqrt2  <=>  (x+1)^2 >= 2 y^2  (x+1 >= 0)
    c1 = (x + 1) ** 2 >= 2 * y * y
    # y*sqrt2 >= x - 1/sqrt2  <=>  2y >= sqrt2 x - 1 <=> (2y+1)^2 >= 2x^2 when 2y+1>0
    c2 = (2 * y + 1) ** 2 >= 2 * x * x
    keep = c1 & c2 & ((x > 0) | (y > 0))
    x, y = x[keep], y[keep]
    b = in_band(x, y, X)
    return x[b], y[b]


def step(x, y):
    odd = (x & 1) == 1
    nx = np.where(odd, x + y, y)
    ny = np.where(odd, (x + 2 * y + 1) // 2, x // 2)
    return nx, ny


for k in (12, 14, 16, 18, 20, 22):
    X = 1 << k
    T = math.log(X)
    steps = math.ceil((C + 0.5) * T)
    x0, y0 = band_points(X)
    n = len(x0)
    x, y = x0.copy(), y0.copy()
    alive = np.ones(n, dtype=bool)
    first = np.full(n, -1, dtype=np.int64)
    flags = {}
    for eps in (0.25, 0.5):
        flags[("short", eps)] = np.zeros(n, dtype=bool)
        flags[("forbid", eps)] = np.zeros(n, dtype=bool)
        flags[("long", eps)] = np.zeros(n, dtype=bool)
    for l in range(1, steps + 1):
        idx = np.nonzero(alive)[0]
        nx, ny = step(x[idx], y[idx])
        x[idx], y[idx] = nx, ny
        vis = in_band(nx, ny, X)
        hit = idx[vis]
        first[hit[first[hit] < 0]] = l
        for eps in (0.25, 0.5):
            if l < eps * T:
                flags[("short", eps)][hit] = True
            elif l <= (C - eps) * T:
                flags[("forbid", eps)][hit] = True
            else:
                flags[("long", eps)][hit] = True
        m = steps - l
        sf = nx.astype(np.float64) + R2 * ny.astype(np.float64)
        dead = sf > 2.0 * X * (R2 ** m) * 1.0001
        alive[idx[dead]] = False
    hist = np.zeros(8, dtype=np.int64)
    fr = first[first > 0]
    for v in fr:
        hist[min(int(v / T / 0.5), 7)] += 1
    print(f"k={k} X=2^{k} T={T:.3f} steps={steps} band_points={n}")
    for eps in (0.25, 0.5):
        print(f"  eps={eps}: short(<{eps*T:.1f}) {flags[('short', eps)].mean():.5f}  "
              f"forbidden[{eps*T:.1f},{(C-eps)*T:.1f}] {flags[('forbid', eps)].mean():.5f}  "
              f"long(>{(C-eps)*T:.1f}) {flags[('long', eps)].mean():.5f}")
    print("  first-return lag histogram in half-units of T (0-0.5,0.5-1,...,>=3.5):", list(hist), "none:", int((first < 0).sum()))
