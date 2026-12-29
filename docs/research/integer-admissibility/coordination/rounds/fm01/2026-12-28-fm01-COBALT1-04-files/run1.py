# FM01 COBALT1/04 run 1: calibration for the two towers. Exact integers; real comparisons with 50 digits.
import sys, math
from mpmath import mp, mpf, sqrt, log, floor
mp.dps = 50
P4 = mpf(2) ** (mpf(1) / 4); P2 = sqrt(mpf(2))

# ---------- square-root tower, z = a + b*pi, pi^2 = 2 ----------
def T2(z):
    a, b = z
    return (b, a // 2) if a % 2 == 0 else (a + b, (a + 1) // 2 + b)
def s2(z): return z[0] + z[1] * P2
def w2(z): return z[0] - z[1] * P2
def strip2(z): return -1 <= w2(z) <= 1 / P2
def cyc(T, z, cap):
    o = [z]; y = T(z)
    while y != z and len(o) < cap:
        o.append(y); y = T(y)
    return o if y == z else None

print("A. square-root tower")
seen = set(); found = []
for b in range(0, 512):
    for a in range(max(0, int(b * P2) - 2), int(b * P2) + 3):
        z = (a, b)
        if z == (0, 0) or a >= 512 or not strip2(z) or z in seen: continue
        o = [z]; y = T2(z); ok = True
        while y != z:
            if max(y) >= 512: ok = False; break
            o.append(y); y = T2(y)
        seen.update(o)
        if ok: found.append(o)
for o in sorted(found, key=len):
    m = min(o, key=s2)
    print("  cycle length %d, odd steps %d, least point %s, norms %s" % (len(o), sum(z[0] & 1 for z in o), m, sorted(set(z[0] ** 2 - 2 * z[1] ** 2 for z in o))))
eps = (1, 1); cur = (1, 0)
def mul2(x, y): return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
for j in range(1, 9):
    cur = mul2(cur, eps); o = cyc(T2, cur, 20000)
    print("  unit (1+pi)^%d = %s: %s" % (j, cur, ("on a cycle of length %d" % len(o)) if o else "no return within 20000 steps"))

# ---------- fourth-root tower ----------
def T4(z):
    a0, a1, a2, a3 = z
    if a0 % 2 == 0: return (a1, a2, a3, a0 // 2)
    return (a0 + a1, a1 + a2, a2 + a3, (a0 + 1) // 2 + a3)
def s4(z): return z[0] + z[1] * P4 + z[2] * P4 ** 2 + z[3] * P4 ** 3
def w4(z): return z[0] - z[1] * P4 + z[2] * P4 ** 2 - z[3] * P4 ** 3
def v4(z): return (z[0] - z[2] * P4 ** 2, z[1] * P4 - z[3] * P4 ** 3)
def av(z):
    x, y = v4(z); return sqrt(x * x + y * y)
def strip4(z): return -1 <= w4(z) <= 1 / P4
def inv4(y):
    # the unique predecessor in the ring strip
    if w4(y) > -1 / P4 ** 2: return (2 * y[3], y[0], y[1], y[2])
    t = (2 * y[3] - 1, y[0], y[1], y[2])
    x0 = 2 * (t[3] - t[2] + t[1]) - t[0]
    return (x0, t[1] - x0, t[2] - t[1] + x0, t[3] - t[2] + t[1] - x0)
# self-test of the inverse on random strip points
import random
random.seed(1); n = 0
while n < 2000:
    z = tuple(random.randrange(0, 60) for _ in range(4))
    if z == (0, 0, 0, 0) or not strip4(z): continue
    y = T4(z); assert strip4(y) and inv4(y) == z; n += 1
print("B. fourth-root tower: inverse checked on 2000 random strip points")

lam4 = log(1 + P4) / log(P4); lam2 = log(1 + P2) / log(P2)
r = sqrt(1 + P4 ** 2) / (1 + P4)
c1 = 1 / (1 + P4 - sqrt(1 + P4 ** 2))
c0 = sum(sqrt(1 + P4 ** 2) ** (i - 1) * P4 ** (-(int(mp.ceil(i * lam4)))) for i in range(1, 400))
print("  lambda4 = log(1+p)/log p = %s; ratio r = %s" % (mp.nstr(lam4, 15), mp.nstr(r, 12)))
print("  c1 = 1/(1+p-sqrt(1+p^2)) = %s; c0 (with ceilings, 399 terms, tail below 1e-50) = %s" % (mp.nstr(c1, 12), mp.nstr(c0, 12)))
def cf(x, n):
    out = []
    for _ in range(n):
        a = int(floor(x)); out.append(a); x = 1 / (x - a)
    return out
print("  continued fraction of lambda4:", cf(lam4, 22))
print("  lambda2 = %s; continued fraction:" % mp.nstr(lam2, 15), cf(lam2, 22))

# brute force: every native strip point with s <= 100, forward at most 300 steps, abandoned above 1e12
P4f = float(P4); XS = 100.0
pts = []
for a3 in range(0, int(XS / P4f ** 3) + 1):
    for a2 in range(0, int(XS / P4f ** 2) + 1):
        for a1 in range(0, int(XS / P4f) + 1):
            base = a1 * P4f - a2 * P4f ** 2 + a3 * P4f ** 3
            for a0 in range(max(0, int(math.floor(base - 1 - 1e-9))), int(math.floor(base + 1 / P4f + 1e-9)) + 1):
                z = (a0, a1, a2, a3)
                if z != (0, 0, 0, 0) and float(s4(z)) <= XS and strip4(z): pts.append(z)
print("  native strip points with s <= 100:", len(pts))
def sf(z): return z[0] + z[1] * P4f + z[2] * P4f ** 2 + z[3] * P4f ** 3
per = set()
for z in pts:
    if z in per: continue
    o = [z]; y = T4(z); k = 1
    while y != z and k < 300 and sf(y) < 1e12:
        o.append(y); y = T4(y); k += 1
    if y == z: per.update(o)
cycles = []
left = set(per)
while left:
    z = next(iter(left)); o = cyc(T4, z, 1000); left -= set(o); cycles.append(o)
print("  brute force: periodic points among them: %d, in %d cycle(s)" % (len(per & set(pts)), len(cycles)))
for o in cycles:
    m = min(o, key=s4); i = o.index(m); o = o[i:] + o[:i]
    print("  cycle of length %d, odd steps %d:" % (len(o), sum(z[0] & 1 for z in o)))
    S0 = s4(m) + 1
    for z in o:
        print("    %s  s=%s w=%s |v|=%s  |v|*S0/S=%s  %s" % (z, mp.nstr(s4(z), 8), mp.nstr(w4(z), 6), mp.nstr(av(z), 6), mp.nstr(av(z) * S0 / (s4(z) + 1), 6), "odd" if z[0] & 1 else "even"))

# the tube method in Python, for comparison with the brute force and with the C++ program
def tube(X, verbose=False):
    c0f = float(c0) * (1 + 1e-9); c1f = float(c1)
    stats = dict(cand=0, notmin=0, cone=0, env=0, cyc=0, steps=0, maxk=0); res = []
    A3 = int(X / P4f ** 3) + 1
    for a3 in range(0, A3 + 1):
        ce = a3 * P4f ** 2
        for a1 in range(max(0, int(math.ceil(ce - c0f / P4f - 1e-9))), int(math.floor(ce + c0f / P4f + 1e-9)) + 1):
            q0 = a1 * P4f + a3 * P4f ** 3
            lo2 = (q0 - 0.5 - c0f) / 2 / P4f ** 2; hi2 = (q0 + 0.5 / P4f + c0f) / 2 / P4f ** 2
            for a2 in range(max(0, int(math.ceil(lo2 - 1e-9))), int(math.floor(hi2 + 1e-9)) + 1):
                e = a2 * P4f ** 2
                lo0 = max(q0 - 0.5 - e, e - c0f); hi0 = min(q0 + 0.5 / P4f - e, e + c0f)
                for a0 in range(max(0, int(math.ceil(lo0 - 1e-9))), int(math.floor(hi0 + 1e-9)) + 1):
                    if a0 % 2 == 0: continue
                    z0 = (a0, a1, a2, a3)
                    if sf(z0) > X: continue
                    if not (-0.5 <= w4(z0) <= 1 / (2 * P4) and av(z0) <= c0): continue
                    stats["cand"] += 1
                    S0 = s4(z0) + 1; y = z0; k = 0
                    while True:
                        y = inv4(y); k += 1; stats["steps"] += 1
                        if y == z0: stats["cyc"] += 1; res.append((z0, k)); break
                        if min(y) < 0: stats["cone"] += 1; break
                        sy = s4(y)
                        if sy < S0 - 1: stats["notmin"] += 1; break
                        if av(y) * S0 > c1 * (sy + 1): stats["env"] += 1; break
                    stats["maxk"] = max(stats["maxk"], k)
    return stats, res
for X in (100, 3000):
    st, res = tube(X)
    print("  tube method, X = %d: %s" % (X, st))
    for z0, k in res: print("    cycle of length %d with least point %s" % (k, z0))

# bounds on the least point of a cycle of length n
def Bn(P, n):
    lp = log(P); l1 = log(1 + P); u = int(floor(n * lp / l1))
    if u < 1: return mpf(0), 0
    d = n * lp - u * l1
    return 1 / ((1 + P) * (mp.exp(d / u) - 1)), u
print("C. least point of a cycle of length n is at most B_n = 1/((1+p)(exp(delta/u)-1)), u the largest admissible weight")
for name, P in (("square root", P2), ("fourth root", P4)):
    best = mpf(0); rec = []
    for n in range(1, 20001):
        b, u = Bn(P, n)
        if b > best: best = b; rec.append((n, u, mp.nstr(b, 8)))
    print("  %s tower, record values of B_n up to n = 20000: %s" % (name, rec))
    for L in (100, 300, 1000, 3000, 10000, 20000):
        print("    max over n <= %d: %s" % (L, mp.nstr(max(Bn(P, n)[0] for n in range(1, L + 1)), 8)))

# the frame: |sigma(B)| = 1 + |sigma(M)| at a real place
print("D. the frame")
import numpy as np
for name, coef in (("x^3 - x^2 + x - 2", [1, -1, 1, -2]), ("x^2 - 4x + 2", [1, -4, 2]), ("x^4 - 2", [1, 0, 0, 0, -2]), ("x^2 - 2", [1, 0, -2]), ("x^3 - 2", [1, 0, 0, -2])):
    roots = np.roots(coef); Pm = np.polyval(coef, 1); Pp = np.polyval(coef, -1)
    out = []
    for rt in roots:
        if abs(rt.imag) < 1e-12:
            x = rt.real
            for M, lab in ((x - 1, "B-1"), (x + 1, "B+1")):
                out.append("root %.6f, M=%s: 1/|B|+|M|/|B| = %.6f" % (x, lab, 1 / abs(x) + abs(M) / abs(x)))
    print("  B a root of %s: N(B-1) = %d, N(B+1) = %d (up to sign); moduli of the roots %s" % (name, abs(round(Pm)), abs(round(Pp)), [round(abs(x), 4) for x in roots]))
    for o in out: print("    " + o)
