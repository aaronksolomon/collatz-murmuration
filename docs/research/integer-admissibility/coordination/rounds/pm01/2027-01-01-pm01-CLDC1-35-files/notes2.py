"""Where the loud notes of notes.py sit.  A fraction k/q with q = 2^i 3^j is called local.
Printed: the twelve loudest notes, each with the local fraction of least denominator
q <= 2^8 3^7 within 1.5/G of h/G; then, for growing Q, the largest |S(h)|/sqrt(K) over
the h farther than W/G from every local fraction of denominator at most Q (the minor
arcs), with the share of h kept.  Usage: notes2.py V W"""
import sys, math
import numpy as np
from fractions import Fraction
v = int(sys.argv[1]); W = float(sys.argv[2]); m = round(v * math.log2(3)); G = 2 ** m + 3 ** v
L = [np.zeros(1, dtype=np.int64)] + [np.zeros(0, dtype=np.int64) for _ in range(v)]
for a in range(m - 1, -1, -1):
    for i in range(v, 0, -1):
        if len(L[i - 1]):
            L[i] = np.concatenate([L[i], (L[i - 1] + pow(3, i - 1, G) * pow(2, a, G)) % G])
c = L[v]; K = len(c)
P = np.abs(np.fft.rfft(np.bincount(c, minlength=G).astype(np.float64))) ** 2
h = np.arange(len(P)); A = np.sqrt(P / K)
dens = sorted(2 ** i * 3 ** j for i in range(9) for j in range(8))
print(f"v={v} m={m} G={G} K={K} sqrt(lnG)={math.sqrt(math.log(G)):.2f}")
for x in (np.argsort(-A[1:])[:12] + 1):
    tag = "none"
    for q in dens:
        k = round(int(x) * q / G); off = int(x) - k * G / q
        if abs(off) <= 1.5:
            tag = f"{Fraction(k, q)} (offset {off:+.2f})"; break
    print(f"  h={int(x):9d} |S|/K={A[x] / math.sqrt(K):.3f} |S|/sqrt(K)={A[x]:7.2f}  {tag}")
keep = np.ones(len(P), dtype=bool); keep[0] = False
done = 0
for Q in (1, 8, 32, 128, 512, 2048, 8192, 32768):
    for q in dens:
        if done < q <= Q:
            keep &= np.abs(h - np.round(h * q / G) * G / q) > W
    done = Q
    if keep.any():
        print(f"  minor arcs for Q={Q:6d}: kept {keep.mean():.3f}; max |S|/sqrt(K) = {A[keep].max():6.2f}; "
              f"mean |S|^2/K = {(P[keep] / K).mean():.3f}; share above 4: {(P[keep] > 4 * K).mean():.4f}")
