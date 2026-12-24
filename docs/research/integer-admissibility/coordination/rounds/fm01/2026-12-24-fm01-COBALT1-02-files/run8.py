# COBALT1 run 8: placement table (drift, balance deficit, theta_0) and the baseline on off-critical rows.
from mpmath import mp, mpf, log, sqrt, findroot
from math import lgamma, exp, log as flog
mp.dps = 50
def place(name, slopes):  # slopes: list of (probability, size ratio)
    L = lambda th: log(sum(p * r ** (-th) for p, r in slopes))
    drift = sum(p * log(r) for p, r in slopes) / log(2)
    # minimum of Lambda by ternary search on [-60, 60]
    lo, hi = mpf(-60), mpf(60)
    for _ in range(300):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if L(a) < L(b): hi = b
        else: lo = a
    ts = (lo + hi) / 2; deficit = -L(ts) / log(2)
    allup = all(r >= 1 for p, r in slopes); alldown = all(r <= 1 for p, r in slopes)
    if allup or alldown: th0 = "none (one-sided)"
    elif abs(drift) < mpf(10) ** -30: th0 = "0"
    else:
        s = 1 if drift > 0 else -1; a, b = s * mpf(10) ** -6, s * mpf(60)
        for _ in range(200):
            m = (a + b) / 2
            if (L(m) < 0) == (L(a) < 0): a = m
            else: b = m
        th0 = mp.nstr((a + b) / 2, 6)
    print("a: %-34s drift %8s bits/step; deficit %s bits/step; theta_0 %s" % (name, mp.nstr(drift, 5), mp.nstr(deficit, 5) if not (allup or alldown) else "n/a", th0))
h = mpf(1) / 2; p2 = sqrt(2); p4 = mpf(2) ** (mpf(1) / 4)
place("3x+1, 3x-1", [(h, h), (h, mpf(3) / 2)])
place("5x+1", [(h, h), (h, mpf(5) / 2)])
place("7x+1", [(h, h), (h, mpf(7) / 2)])
place("tower k=1, real place", [(h, 1 / p2), (h, (1 + p2) / p2)])
place("tower k=1, conjugate place", [(h, 1 / p2), (h, (p2 - 1) / p2)])
place("tower k=2, real place", [(h, 1 / p4), (h, (1 + p4) / p4)])
place("Z[tau], mu or -mu (norm)", [(h, h), (h, mpf(2))])
place("F_2[x], deg M = 1 (size 2^deg)", [(h, h), (h, mpf(1))])
place("F_2[x], deg M = 2", [(h, h), (h, mpf(2))])
place("F_2[x], deg M = 3", [(h, h), (h, mpf(4))])
place("F_3[x], deg M = 1 (size 3^deg)", [(mpf(1) / 3, mpf(1) / 3), (mpf(2) / 3, mpf(1))])
place("F_3[x], deg M = 2", [(mpf(1) / 3, mpf(1) / 3), (mpf(2) / 3, mpf(3))])
# (b)
def mul(x, y):
    a, b = x; c, d = y
    return (a * c - 2 * b * d, a * d + b * c + b * d)
def norm(z): return z[0] * z[0] + z[0] * z[1] + 2 * z[1] * z[1]
def biglog(x):
    return flog(x) if x.bit_length() < 900 else flog(x >> (x.bit_length() - 800)) + (x.bit_length() - 800) * flog(2)
NM = 600
tp = [(1, 0)]
for i in range(NM): tp.append(mul(tp[-1], (0, 1)))
for eps in (1, -1):
    mp_ = [(1, 0)]
    for i in range(NM): mp_.append(mul(mp_[-1], (-eps, -eps)))
    small = big = 0.0; top = []
    for n in range(1, NM + 1):
        for u in range(0, n + 1):
            if n == 2 * u: continue
            D = (tp[n][0] - mp_[u][0], tp[n][1] - mp_[u][1]); ND = norm(D)
            lw = lgamma(n + 1) - lgamma(u + 1) - lgamma(n - u + 1) - flog(n)  # primitive words ~ C(n,u)/n
            e = exp(lw - biglog(ND))
            if n <= 22: small += e
            else:
                big += e
                if e > 0.02: top.append((n, u, round(e, 3)))
    print("b: eps=%+d off-critical rows: sum for n<=22: %.3f ; for 22<n<=600: %.3f ; rows above 0.02 beyond n=22: %s" % (eps, small, big, top))
