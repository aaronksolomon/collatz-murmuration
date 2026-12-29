# FM01 COBALT1/04. Square-root tower: every cycle of length at most L.
# A cycle of length n with u odd steps has delta = n log p - u log(1+p) > 0 and least point
# s0 <= B_n = 1/((1+p)(exp(delta/u)-1)), the bound at the largest admissible u (04 section 2).
# Every odd strip point z0 with s0 <= max B_n is followed forward until it returns, falls below z0,
# reaches the largest length n <= L with B_n >= s0, or rises so far that it cannot be back by then
# (one step lowers the height by at most the factor p).
# usage: sq2len.py L [blo bhi]
import sys, math, bisect
from mpmath import mp, mpf, sqrt, log, exp, floor
mp.dps = 40
L = int(sys.argv[1]); BLO = int(sys.argv[2]) if len(sys.argv) > 2 else 0; BHI = int(sys.argv[3]) if len(sys.argv) > 3 else -1; P = sqrt(mpf(2)); lp = log(P); l1 = log(1 + P)
Bn = []
for n in range(1, L + 1):
    u = int(floor(n * lp / l1))
    Bn.append((float(1 / ((1 + P) * (exp((n * lp - u * l1) / u) - 1))) * (1 + 1e-12) if u >= 1 else 0.0, n))
Bmax = max(b for b, n in Bn)
srt = sorted(Bn); keys = [b for b, n in srt]; sufmax = [0] * (len(srt) + 1)
for i in range(len(srt) - 1, -1, -1): sufmax[i] = max(sufmax[i + 1], srt[i][1])
def nmax(s0): return sufmax[bisect.bisect_left(keys, s0)]
r2 = math.sqrt(2.0)
def instrip(a, b): return (a + 1) ** 2 >= 2 * b * b and 2 * a * a <= (2 * b + 1) ** 2
def below(a, b, a0, b0):
    da, db = a - a0, b - b0
    if da >= 0 and db >= 0: return False
    if da <= 0 and db <= 0: return True
    return da * da < 2 * db * db if da > 0 else da * da > 2 * db * db
st = dict(cand=0, ret=0, notleast=0, length=0, high=0, steps=0)
if BHI < 0: BHI = int(Bmax / r2 / 2) + 3
for b0 in range(BLO, BHI):
    c = int(b0 * r2)
    for a0 in range(c - 2, c + 3):
        if a0 < 1 or a0 % 2 == 0 or not instrip(a0, b0): continue
        s0 = a0 + b0 * r2
        if s0 > Bmax: continue
        N = nmax(s0)
        if N == 0: continue
        st["cand"] += 1; a, b, k = a0, b0, 0; l0 = math.log2(s0)
        while True:
            if a & 1: a, b = a + b, (a + 1) // 2 + b
            else: a, b = b, a // 2
            k += 1
            if a == a0 and b == b0:
                st["ret"] += 1; print("cycle length %d least point %d %d" % (k, a0, b0)); break
            if k >= N: st["length"] += 1; break
            if a < (1 << 60):
                if below(a, b, a0, b0): st["notleast"] += 1; break
            elif (k & 15) == 0 and a.bit_length() - 1 > l0 + (N - k) / 2 + 2: st["high"] += 1; break
        st["steps"] += k
print("L %d b [%d,%d) max B_n %.3f %s" % (L, BLO, BHI, Bmax, st))
