"""Run 21 (wave 5, live): census panel for the family P_n = x^n - 2x^(n-1) - 2x + 2 at n = 17, 18, 19.

Ring Z[B], B a root of P_n; basis 1, B, ..., B^(n-1); exact integer vectors.
Map: x even (c_0 even) -> x/B; x odd -> x - (x-1)/B.  Here 2/B = 2 + 2B^(n-2) - B^(n-1).
Fixed points 0 and 1.  Starts: 3000 seeded random vectors with entries in {-1,0,1}, the same seeds for every n.
Each start is followed for at most 20000 steps; a repeated state ends it in a cycle (recorded by its least state);
coefficient size above 10^12 ends it as "escaped"; otherwise "open".
Also printed: for each place other than the tiling one (the largest real root), the fair-parity drift
(1/2)(log|1/r| + log|(r-1)/r|), and the aggregate.
"""
import random
import numpy as np


def div_B(c, n):  # c[0] even
    h = c[0] // 2
    y = c[1:] + [0]
    y[0] += 2 * h
    y[n - 2] += 2 * h
    y[n - 1] -= h
    return y


def step(c, n):
    if c[0] % 2 == 0:
        return div_B(c, n)
    d = c[:]; d[0] -= 1
    q = div_B(d, n)
    return [a - b for a, b in zip(c, q)]


random.seed(20261229)
starts = [[random.choice((-1, 0, 1)) for _ in range(19)] for _ in range(3000)]
for n in (17, 18, 19):
    poly = [1, -2] + [0] * (n - 3) + [-2, 2]
    roots = np.roots(poly)
    b = max(r.real for r in roots if abs(r.imag) < 1e-12)
    drifts = []
    for r in roots:
        if abs(r - b) < 1e-9 or r.imag < -1e-12:
            continue
        dr = 0.5 * (np.log(1 / abs(r)) + np.log(abs(r - 1) / abs(r)))
        drifts.append((round(abs(r), 4), round(float(dr), 4), "pair" if abs(r.imag) > 1e-12 else "real"))
    agg = sum(d * (2 if k == "pair" else 1) for _, d, k in drifts)
    cyc = {}; esc = 0; opn = 0
    for s in starts:
        c = s[:n]; seen = {}
        for t in range(20000):
            key = tuple(c)
            if key in seen:
                lo = min(k for k, v in seen.items() if v >= seen[key])
                cyc[lo] = cyc.get(lo, 0) + 1
                break
            seen[key] = t
            if max(abs(a) for a in c) > 10 ** 12:
                esc += 1; break
            c = step(c, n)
        else:
            opn += 1
    print(f"n={n}: b={b:.12f}; other places (|r|, drift, kind): {sorted(drifts)}; aggregate drift {agg:.3e}")
    lens = {}
    for k in cyc:
        # cycle length
        c = list(k); L = 0
        while True:
            c = step(c, n); L += 1
            if tuple(c) == k:
                break
        lens[k] = L
    print(f"  starts 3000: cycles reached by {sum(cyc.values())} starts, {len(cyc)} distinct cycles "
          f"(lengths {sorted(lens.values())[:20]}{'...' if len(lens) > 20 else ''}); escaped {esc}; open {opn}", flush=True)
