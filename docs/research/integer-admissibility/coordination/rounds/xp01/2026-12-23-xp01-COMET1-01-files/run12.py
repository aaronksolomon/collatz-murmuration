"""Run 12 (wave 3): degree-2 bases over F_7 and F_11, multiplier x; the rate (q+1)/2 (CLOVER1/02 §3.2)."""
import sys, time
from fractions import Fraction
import numpy as np
from census import *

T0 = time.time()


def bm(seq):
    s = [Fraction(v) for v in seq]
    C, B = [Fraction(1)], [Fraction(1)]
    L, m, b = 0, 1, Fraction(1)
    for n in range(len(s)):
        d = s[n] + sum(C[i] * s[n - i] for i in range(1, L + 1))
        if d == 0:
            m += 1; continue
        T = list(C); coef = d / b
        C = C + [Fraction(0)] * (len(B) + m - len(C))
        for i in range(len(B)):
            C[i + m] -= coef * B[i]
        if 2 * L <= n:
            L, B, b, m = n + 1 - L, T, d, 1
        else:
            m += 1
    return C[:L + 1], L


def irreducible2(h, q):
    a0, a1 = h[0], h[1]
    return all((r * r + a1 * r + a0) % q for r in range(q))


for q, K in ((7, 5), (11, 4)):
    tally = {}
    for h in monics(q, 2):
        S = x_system(h, q)
        if is_clock((0, 1), h, q):
            tally["clock"] = tally.get("clock", 0) + 1
            continue
        lc = [t[0] for t in least_counts(S, K)]
        M0 = S.mats[0].tocoo()
        v = [int(u) for u in S.lead[1]]
        a = [sum(v)]
        for _ in range(2 * S.N + 4):
            w = [0] * S.N
            for r_, c_, val in zip(M0.row, M0.col, M0.data):
                w[r_] += int(val) * v[c_]
            v = w
            a.append(sum(v))
        C, L = bm(a)
        rho0 = max(abs(r) for r in np.roots([float(c) for c in C]))
        ratio = lc[K] / lc[K - 1]
        res = power_certificate(S, (q + 1) * 9, 20, scale=36, cap=2, max_rows=6000)  # rate 0.9 (q+1)/2
        cert = res is not None and res[1] > 0
        key = ("irreducible" if irreducible2(h, q) else "split")
        tally[key] = tally.get(key, 0) + 1
        print(f"F_{q} {pstr(h)} | {key} | least k=0..{K} {lc} | ratio {ratio:.4f} | rho0 {rho0:.5f} (rec. order {L}) | cert at 0.9(q+1)/2: {cert}")
        sys.stdout.flush()
    print(f"F_{q} tally", tally)
print(f"wall {time.time() - T0:.1f}s")
