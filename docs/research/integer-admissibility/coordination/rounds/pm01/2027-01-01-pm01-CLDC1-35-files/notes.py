"""The notes of the divisibility law.  For a critical row of 3x+1 (v odd steps, m the
nearest integer to v log2 3, G = 2^m + 3^v) let c_U = sum_{j=1..v} 3^(v-j) 2^(a_j) over
the K = C(m,v) words U with odd steps at a_1 < ... < a_v < m, and
    S(h) = sum_U e(h c_U / G).
The number of ordered pairs U != V with G | c_U - c_V is (1/G) sum_h |S(h)|^2 - K.
Printed: that count against K^2/G; the mean of |S(h)|^2/K over h != 0; the largest
|S(h)|/sqrt(K) against sqrt(ln G), its value for G independent uniform phases sums; the
loudest h with h/G; and the share of h != 0 with |S(h)|^2/K above 4 (exp(-4) = 0.0183
for a Gaussian sum).  Usage: notes.py VMIN VMAX
"""
import sys, math
import numpy as np
from fractions import Fraction
vmin, vmax = int(sys.argv[1]), int(sys.argv[2])
for v in range(vmin, vmax + 1):
    m = round(v * math.log2(3)); G = 2 ** m + 3 ** v
    L = [np.zeros(1, dtype=np.int64)] + [np.zeros(0, dtype=np.int64) for _ in range(v)]
    for a in range(m - 1, -1, -1):                   # the i-th step chosen from the top carries 3^(i-1)
        for i in range(v, 0, -1):
            if len(L[i - 1]):
                L[i] = np.concatenate([L[i], (L[i - 1] + pow(3, i - 1, G) * pow(2, a, G)) % G])
    c = L[v]; K = len(c); assert K == math.comb(m, v)
    hist = np.bincount(c, minlength=G).astype(np.float64)
    P = np.abs(np.fft.rfft(hist)) ** 2                # |S(h)|^2 for 0 <= h <= G/2
    pairs = int(round((hist * (hist - 1)).sum()))
    body = P[1:]
    hmax = int(body.argmax()) + 1
    fr = Fraction(hmax, G).limit_denominator(64)
    print(f"v={v:2d} m={m:2d} G={G:9d} K={K:8d} pairs={pairs:8d} ratio={pairs * G / K**2:.3f} "
          f"mean|S|^2/K={body.mean() / K:.4f} max|S|/sqrt(K)={math.sqrt(body.max() / K):.3f} "
          f"sqrt(lnG)={math.sqrt(math.log(G)):.3f} at h={hmax} (h/G={hmax / G:.5f}~{fr}) "
          f"share>4: {(body > 4 * K).mean():.4f}")
