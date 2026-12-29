# FM01 COBALT1/04 run 4: bounds, chance counts and the backward walks. Integers exact; reals with 60 digits.
import sys, math
from mpmath import mp, mpf, mpc, sqrt, log, exp, floor, ceil, loggamma, fabs
mp.dps = 60
P2 = sqrt(mpf(2)); P4 = mpf(2) ** (mpf(1) / 4)

print("A. shortest possible further cycle of the fourth-root tower, if its least point is above X")
lp, l1 = log(P4), log(1 + P4); lam = l1 / lp
for X in (mpf(10) ** 8, mpf(10) ** 10):
    # a cycle with u odd steps and length n has n > u*lam, and least point <= 1/((1+p)(exp(delta/u)-1)), delta = (n - u lam) log p
    best = None; thr = log(1 + 1 / ((1 + P4) * X))
    for u in range(1, 4000001):
        n = int(ceil(u * lam)); d = (n - u * lam) * lp
        if d <= u * thr: best = (u, n, d); break
    print("  X = 1e%d: first weight u = %d, length n = %d, delta = %s, bound %s" % (round(float(log(X, 10))), best[0], best[1], mp.nstr(best[2], 6), mp.nstr(1 / ((1 + P4) * (exp(best[2] / best[0]) - 1)), 8)))

def mobius(n):
    r = 1; q = 2
    while q * q <= n:
        if n % q == 0:
            n //= q
            if n % q == 0: return 0
            r = -r
        q += 1
    return -r if n > 1 else r
def lognecklaces(n, u):
    g = math.gcd(n, u); tot = mpf(0)
    for d in range(1, g + 1):
        if g % d == 0 and mobius(d) != 0:
            tot += mobius(d) * exp(loggamma(n // d + 1) - loggamma(u // d + 1) - loggamma((n - u) // d + 1))
    return tot / n
def chance(places, P, NMAX):
    # places: list of (sigma(pi), sigma(M), multiplicity). Rows (n,u) with u >= 1 and p^n > (1+p)^u.
    lam = log(1 + P) / log(P); rows = []
    for n in range(2, NMAX + 1):
        for u in range(1, int(floor(n / lam)) + 1):
            ln = mpf(0)
            for b, m, k in places:
                ln += k * (n * log(fabs(b)) + log(fabs(1 - exp(u * log(mpc(m)) - n * log(mpc(b))))))
            rows.append((n, u, lognecklaces(n, u) / exp(ln)))
    return rows
print("B. chance counts: primitive necklaces of a row over the norm of its determinant, rows with p^n > (1+p)^u")
for name, P, places, NMAX in (("square root", P2, [(P2, 1 + P2, 1), (-P2, 1 - P2, 1)], 1200),
                              ("fourth root", P4, [(P4, 1 + P4, 1), (-P4, 1 - P4, 1), (mpc(0, P4), mpc(1, P4), 2)], 400)):
    rows = chance(places, P, NMAX)
    tot = sum(r[2] for r in rows)
    print("  %s tower: sum over lengths 2..%d = %s" % (name, NMAX, mp.nstr(tot, 6)))
    for a, b in ((2, 10), (11, 30), (31, 100), (101, 300), (301, NMAX)):
        print("    lengths %d..%d: %s" % (a, b, mp.nstr(sum(r[2] for r in rows if a <= r[0] <= b), 6)))
    top = sorted(rows, key=lambda r: -r[2])[:10]
    print("    largest rows (n, u, expected): " + ", ".join("(%d,%d) %s" % (n, u, mp.nstr(e, 4)) for n, u, e in top))

print("C. square-root tower: backward walks of the units, and the defect")
def sgn2(x, y):  # sign of x + y sqrt2
    if x >= 0 and y >= 0: return 1 if (x or y) else 0
    if x <= 0 and y <= 0: return -1
    return (1 if x * x > 2 * y * y else -1) if x > 0 else (1 if 2 * y * y > x * x else -1)
le, lp2 = log(1 + P2), log(P2)
def back2(z, K, marks):
    a, b = z; u = 0; out = []
    for k in range(1, K + 1):
        if sgn2(2 * a + 1, -2 * b) > 0: a, b = 2 * b, a            # w > -1/2: the even branch, y -> pi*y
        else: a, b = 2 * a - 2 * b + 1, 2 * b - a - 1; u += 1       # y -> (pi*y - 1)/(1+pi)
        if (a, b) == z: return out, u, k, True
        if k in marks:
            out.append((k, u, exp(log(mpf(a) + mpf(b) * P2) + u * le - k * lp2)))
    return out, u, K, False
def mul(x, y): return (x[0] * y[0] + 2 * x[1] * y[1], x[0] * y[1] + x[1] * y[0])
z = (1, 0)
for j in range(1, 9):
    z = mul(z, (1, 1))
    K = 300000 if j == 3 else 100000
    out, u, k, back = back2(z, K, {10 ** 2, 10 ** 3, 10 ** 4, 10 ** 5, 3 * 10 ** 5})
    if back: print("  (1+pi)^%d = %s: backward walk returns after %d steps, %d by the short branch" % (j, z, k, u)); continue
    print("  (1+pi)^%d = %s: no return in %d backward steps; short branch %d times, frequency %.5f (Lebesgue value %.5f)" % (j, z, k, u, u / k, float(1 - 1 / P2)))
    for kk, uu, rho in out: print("    k = %d: s(z_-k) (1+p)^u / p^k = %s" % (kk, mp.nstr(rho, 25)))

print("D. fourth-root tower: backward walk of 4 + 4 pi in the ring strip")
def sgn4(c0, c1, c2, c3):  # sign of c0 + c1 p + c2 p^2 + c3 p^3, p = 2^(1/4): (c0 + c2 r) + p (c1 + c3 r), r = sqrt2
    sU, sV = sgn2(c0, c2), sgn2(c1, c3)
    if sU == 0 or sV == 0 or sU == sV: return sU if sU else sV
    # compare U^2 with r V^2: U^2 = (c0^2 + 2 c2^2) + 2 c0 c2 r; r V^2 = 4 c1 c3 + (c1^2 + 2 c3^2) r
    t = sgn2(c0 * c0 + 2 * c2 * c2 - 4 * c1 * c3, 2 * c0 * c2 - c1 * c1 - 2 * c3 * c3)
    return sU if t > 0 else sV
y = (4, 4, 0, 0); odd = 0; K = 100000; firstneg = None
for k in range(1, K + 1):
    # w(y) > -1/p^2  <=>  p^2 w + 1 > 0, and p^2 w + 1 = (2 y2 + 1) - 2 y3 p + y0 p^2 - y1 p^3
    if sgn4(2 * y[2] + 1, -2 * y[3], y[0], -y[1]) > 0: y = (2 * y[3], y[0], y[1], y[2])
    else:
        t = (2 * y[3] - 1, y[0], y[1], y[2]); x0 = 2 * (t[3] - t[2] + t[1]) - t[0]
        y = (x0, t[1] - x0, t[2] - t[1] + x0, t[3] - t[2] + t[1] - x0); odd += 1
    if firstneg is None and min(y) < 0: firstneg = k
    if k in (1000, 10000, 100000): print("  k = %d: odd branch %d times, frequency %.5f (Lebesgue value %.5f); bits of the largest coefficient %d" % (k, odd, odd / k, float(1 - 1 / P4), max(abs(c) for c in y).bit_length()))
print("  first step with a negative coefficient: %s" % firstneg)

print("E. real quadratic bases of norm +-2 with a unit multiplier B-1 or B+1 and the tiling identity")
for t in range(-6, 7):
    for nrm in (2, -2):
        disc = t * t - 4 * nrm
        if disc <= 0 or int(math.isqrt(disc)) ** 2 == disc: continue
        for sg in (1, -1):
            B = (t + sg * math.sqrt(disc)) / 2
            for M, lab, val in ((B - 1, "B-1", 1 - t + nrm), (B + 1, "B+1", 1 + t + nrm)):
                if abs(val) == 1 and abs(B) > 1 and abs(abs(B) - 1 - abs(M)) < 1e-12:
                    print("  x^2 %+d x %+d: B = %.6f, M = %s = %.6f (unit), 1/|B| + |M|/|B| = 1; the other root %.6f" % (-t, nrm, B, lab, M, (t - sg * math.sqrt(disc)) / 2))

print("F. mean logarithmic rates per step: forward with fair parities, backward with the Lebesgue weights 1/p and 1-1/p")
for name, P, cplx in (("square root", P2, False), ("fourth root", P4, True)):
    fo = 1 - 1 / P
    fs = (log((1 + P) / P) - log(P)) / 2; fw = (-log(P) + log((P - 1) / P)) / 2
    bs = (1 - fo) * log(P) + fo * log(P / (1 + P)); bw = (1 - fo) * log(P) + fo * log(P / (P - 1))
    line = "  %s: odd share on a cycle below 1/lambda = %s; forward s %s, w %s; backward (odd share %s) s %s, w %s" % (name, mp.nstr(log(P) / log(1 + P), 6), mp.nstr(fs, 5), mp.nstr(fw, 5), mp.nstr(fo, 5), mp.nstr(bs, 5), mp.nstr(bw, 5))
    if cplx:
        m = sqrt(1 + P * P)
        line += "; |v| forward %s, backward %s" % (mp.nstr((log(m / P) - log(P)) / 2, 5), mp.nstr((1 - fo) * log(P) + fo * log(P / m), 5))
    print(line)
