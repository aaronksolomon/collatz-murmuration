# COBALT1 run 6: exact critical rows of T_+, T_-; E(u) on observed rows; continued fraction of omega; integer survival to d^3.
import sys, time
from math import lgamma, log, exp, comb
sys.setrecursionlimit(100000)
def mul(x, y):
    a, b = x; c, d = y
    return (a * c - 2 * b * d, a * d + b * c + b * d)
def norm(z): return z[0] * z[0] + z[0] * z[1] + 2 * z[1] * z[1]
def conj(z): return (z[0] + z[1], -z[1])
def step(z, eps):
    a, b = z
    if a & 1 == 0: return (a // 2 + b, -(a // 2))
    a2 = eps * (-a + 2 * b) + 1; b2 = eps * (-a - 2 * b)
    return (a2 // 2 + b2, -(a2 // 2))
TAU = (0, 1); MU = (-1, -1)
def lyndon_w(n, u):
    a = [0] * (n + 1); out = []
    def gen(t, p, wt):
        if wt > u or wt + (n - t + 1) < u: return
        if t > n:
            if p == n: out.append(tuple(i for i in range(n) if a[i + 1]))
            return
        a[t] = a[t - p]; gen(t + 1, p, wt + a[t])
        if a[t - p] == 0:
            a[t] = 1; gen(t + 1, t, wt + 1)
    gen(1, 1, 0); return out
for u in (12, 13, 14):
    n = 2 * u; t0 = time.time(); words = lyndon_w(n, u)
    for eps in (1, -1):
        em = (eps * MU[0], eps * MU[1])
        tp = [(1, 0)]
        for i in range(n): tp.append(mul(tp[-1], TAU))
        mp = [(1, 0)]
        for i in range(u): mp.append(mul(mp[-1], em))
        D = (tp[n][0] - mp[u][0], tp[n][1] - mp[u][1]); ND = norm(D); cD = conj(D)
        tab = [[mul(mp[u - 1 - j], tp[p]) for p in range(n)] for j in range(u)]
        found = []
        for pos in words:
            ca = cb = 0
            for j, p in enumerate(pos):
                x = tab[j][p]; ca += x[0]; cb += x[1]
            num = mul((ca, cb), cD)
            if num[0] % ND or num[1] % ND: continue
            z = (num[0] // ND, num[1] // ND); cur = z; orb = set(); ok = True; ps = set(pos)
            for k in range(n):
                if (cur[0] & 1) != (1 if k in ps else 0): ok = False; break
                orb.add(cur); cur = step(cur, eps)
            if ok and cur == z and len(orb) == n: found.append(min(orb, key=lambda q: (norm(q), q)))
        print("a: u=%d eps=%+d words %d N(D)=%d E=%.3f cycles %d %s" % (u, eps, len(words), ND, len(words) / ND, len(found), [(f, norm(f)) for f in found]))
        sys.stdout.flush()
# ---------- (b) ----------
UMAX = 20000; U = [0, 1]; V = [2, 1]
for k in range(2, 2 * UMAX + 1):
    U.append(U[-1] - 2 * U[-2]); V.append(V[-1] - 2 * V[-2])
def biglog(x):
    x = abs(x); return log(x) if x.bit_length() < 900 else log(x >> (x.bit_length() - 800)) + (x.bit_length() - 800) * log(2)
def E(u, eps):
    lw = lgamma(2 * u + 1) - 2 * lgamma(u + 1) - log(2 * u)
    ln = log(7) + 2 * biglog(U[2 * u]) if (eps == 1 or u % 2 == 0) else 2 * biglog(V[2 * u])
    return exp(lw - ln)
print("b: T_+ rows of the cycles found:", [(u, round(E(u, 1), 4)) for u in (26, 113, 213, 226, 652, 752, 1504, 2256, 5051, 7307)])
print("b: T_- rows of the cycles found:", [(u, round(E(u, -1), 4)) for u in (63, 163, 589, 752, 1667, 5427, 6179, 6931)])
from mpmath import mp, atan, sqrt, pi, floor
mp.dps = 60
om = 2 * atan(sqrt(7)) / pi
x = om; pq = []; h0, h1, k0, k1 = 0, 1, 1, 0; den = []
for i in range(16):
    a = int(floor(x)); pq.append(a); h0, h1 = h1, a * h1 + h0; k0, k1 = k1, a * k1 + k0; den.append(k1)
    x = 1 / (x - a)
print("b: omega = %s ; partial quotients %s ; convergent denominators %s" % (mp.nstr(om, 20), pq, den))
sys.stdout.flush()
# ---------- (c) ----------
import numpy as np
def bracket(q, nmax, cps):
    cells = 256; res = {n: [0.0, 0.0] for n in cps}
    for k in range(cells + 1):
        num = 512 + k * (q - 2); den_ = 512  # v = num/512 in [1, q/2]
        p = np.zeros(nmax + 2);
        if num > den_: p[0] = 1.0
        umin = 0
        for i in range(1, nmax + 1):
            p[1:] = 0.5 * (p[1:] + p[:-1]); p[0] *= 0.5
            while num * q ** umin <= den_ * 2 ** i: umin += 1
            if umin > 0: p[:umin] = 0.0
            if i in res:
                s = float(p.sum())
                if k >= 1: res[i][1] += s / cells
                if k <= cells - 1: res[i][0] += s / cells
    return res
t0 = time.time(); fails = 0
for q in (5, 7):
    for d in range(8, 17):
        if time.time() - t0 > 720: print("c: stopped before q=%d d=%d for time" % (q, d)); break
        H = 2 ** d; cps = sorted(set([d, 2 * d, d * d, d ** 3])); br = bracket(q, d ** 3, cps)
        alive = [(q * x + 1) >> 1 for x in range(1, H + 1, 2) if (q * x + 1) >> 1 > H]; X = len(alive); row = []
        for n in range(1, d ** 3 + 1):
            alive = [y for y in (((q * y + 1) >> 1) if y & 1 else (y >> 1) for y in alive) if y > H]
            if n in br:
                S = len(alive) / X; lo, hi = br[n]; tol = 2 / X ** 0.5; ok = lo - tol <= S <= hi + tol
                fails += (not ok); row.append((n, len(alive), round(S, 5), round(lo, 5), round(hi, 5), "ok" if ok else "FAIL"))
        print("c: q=%d d=%d X=%d tol=%.4f %s" % (q, d, X, 2 / X ** 0.5, row)); sys.stdout.flush()
print("c: checkpoints outside the band:", fails)
