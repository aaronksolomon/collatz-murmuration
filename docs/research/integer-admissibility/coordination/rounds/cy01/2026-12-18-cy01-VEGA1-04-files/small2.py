"""VEGA1/04 Run 8: Run 7 (a) and (c) with the two errors removed."""

import math
import time
from fractions import Fraction

T0 = time.time()

V03 = {2: (2, 1), 3: (2, 1), 4: (7, 4), 5: (7, 4), 6: (12, 7), 7: (12, 7), 8: (53, 31), 9: (53, 31), 10: (94, 55), 11: (253, 148),
       12: (412, 241), 13: (665, 389), 14: (971, 568), 15: (665, 389), 16: (665, 389), 17: (665, 389), 18: (665, 389), 19: (665, 389),
       20: (15601, 9126), 21: (15601, 9126), 22: (31867, 18641)}
ok = True
for ell in range(2, 23):
    N = 1 << (ell - 1)
    seen, kap = {}, []
    n, t = N, 0
    while n not in seen:
        seen[n] = t
        v = 3 * n + 1
        k = 1 if v >= 4 * N else 0
        kap.append(k)
        n = v >> (1 + k)
        t += 1
    ok &= (t - seen[n], sum(kap[seen[n]:])) == V03[ell]
print("(a) recomputed (q, p) equals the table of VEGA1/03 section 1.4 for every level 2..22:", ok)

worstA = 0.0
for c in (-1, 0, 1, 2, 3, 5):
    rowA, rowB = [], []
    for ell in range(10, 19):
        N = 1 << (ell - 1)
        exact = ell <= 14
        A = Fraction(0) if exact else 0.0
        num = den = 0.0
        for n in range(N, 2 * N):
            v = 3 * n + c
            k = 1 if v >= 4 * N else 0
            r = v & ((1 << (1 + k)) - 1)
            A += Fraction(c - r, n * n) if exact else (c - r) / (n * n)
            num += math.log2(1 + (c - r) / (3 * n)) / n
            den += 1.0 / n
        A = float(2 * N * A)
        dev = N * abs(A - (c - 1))
        worstA = max(worstA, dev / (4 * (abs(c) + 2)))
        rowA.append(round(dev, 3))
        B = N * num / den
        rowB.append(round(B, 4))
        if ell >= 14:
            assert abs(B - (c - 1) / (6 * math.log(2) ** 2)) <= 0.002 * (abs(c) + 1), (c, ell, B)
    print(f"(c) c = {c}: N |A - (c-1)| for ell = 10..18: {rowA}")
    print(f"        B for ell = 10..18: {rowB}; predicted {(c - 1) / (6 * math.log(2) ** 2):+.4f}")
print(f"    largest N |A - (c-1)| / (4 (|c| + 2)): {worstA:.3f} (prediction: at most 1)")
print(f"wall time {time.time() - T0:.1f} s")
