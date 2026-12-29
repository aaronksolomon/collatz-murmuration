# FM01 COBALT1/06 run 2. Two cubic members of the frame with a unit multiplier. Exact integer arithmetic
# for the map on Z[B]; the three real embeddings are evaluated with 60 digits for the printout only.
# Element (c0,c1,c2) = c0 + c1 B + c2 B^2, with B^3 = -a B^2 - b B - c.
from mpmath import mp, mpf, polyroots
mp.dps = 60
def system(a, b, c, sh):
    roots = sorted(polyroots([1, a, b, c], maxsteps=200, extraprec=200), key=lambda r: r.real)
    roots = [r.real for r in roots]
    def mulB(z): return (-c * z[2], z[0] - b * z[2], z[1] - a * z[2])
    def divB(y):
        assert y[0] % 2 == 0
        x2 = -y[0] // c
        return (y[1] + b * x2, y[2] + a * x2, x2)
    def T(z):
        if z[0] % 2 == 0: return divB(z), 0
        w = mulB(z); w = (w[0] + sh * z[0] + 1, w[1] + sh * z[1], w[2] + sh * z[2])   # (B+sh) z + 1
        return divB(w), 1
    def ev(z, r): return z[0] + z[1] * r + z[2] * r * r
    # inverse of the unit M = B + sh: solve (B+sh) x = y by Cramer on the 3x3 integer matrix
    def mulM(x):
        w = mulB(x); return (w[0] + sh * x[0], w[1] + sh * x[1], w[2] + sh * x[2])
    cols = [mulM(e) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1))]
    import fractions
    def solveM(y):
        A = [[fractions.Fraction(cols[j][i]) for j in range(3)] + [fractions.Fraction(y[i])] for i in range(3)]
        for i in range(3):
            piv = next(k for k in range(i, 3) if A[k][i] != 0); A[i], A[piv] = A[piv], A[i]
            A[i] = [v / A[i][i] for v in A[i]]
            for k in range(3):
                if k != i: A[k] = [vk - A[k][i] * vi for vk, vi in zip(A[k], A[i])]
        x = [A[i][3] for i in range(3)]
        assert all(v.denominator == 1 for v in x)
        return tuple(int(v) for v in x)
    return roots, T, ev, mulB, solveM

print("A. GROVE1's cubic X^3+4X^2+2X-2, M = 1+B, strip at the root in (-2,-1), start 1+B")
roots, T, ev, mulB, solveM = system(4, 2, -2, 1)
rb, ra, rt = roots
print("  roots %s, %s, %s" % tuple(mp.nstr(r, 12) for r in roots))
P = -ra; lo, hi, cut = mpf(-1), 1 / P, -1 / P ** 2
z = (1, 1, 0); ok = True; prev = ev(z, rt)
for k in range(1, 41):
    z, e = T(z); x = ev(z, ra); t = ev(z, rt)
    ok &= (lo <= x <= hi) and t > prev; prev = t
print("  forward 40 steps: in the strip and the value at the root in (0,1) increasing at every step: %s; last value about 10^%d" % (ok, int(mp.log10(prev))))
y = (1, 1, 0); ok = True; prev = abs(ev(y, rb)); back = True
for k in range(1, 41):
    x = ev(y, ra)
    if x > cut: y2 = mulB(y)
    else: y2 = solveM((mulB(y)[0] - 1, mulB(y)[1], mulB(y)[2]))
    back &= (T(y2)[0] == y) and (lo <= ev(y2, ra) <= hi)
    y = y2; d = abs(ev(y, rb)); ok &= d > prev and (ev(y, rb) < -1 or ev(y, rb) > -1 / rb); prev = d
print("  backward 40 steps: each predecessor maps forward to its successor and lies in the strip: %s; outside the second strip with modulus increasing at every step: %s; last modulus about 10^%d" % (back, ok, int(mp.log10(prev))))

print("B. X^3-4X^2+2, M = B-1, strip [0,1] at the root in (3,4), start B-3")
roots, T, ev, mulB, solveM = system(-4, 0, 2, -1)
r2, r3, r1 = roots
print("  roots %s, %s, %s" % tuple(mp.nstr(r, 12) for r in roots))
z = (-3, 1, 0); ok = True; prev = abs(ev(z, r2)); odd = 0
print("  start: value at the tiling place %s, at the root in (-1,0) %s, at the root in (0,1) %s" % (mp.nstr(ev(z, r1), 8), mp.nstr(ev(z, r2), 8), mp.nstr(ev(z, r3), 8)))
for k in range(1, 201):
    z, e = T(z); odd += e; x = ev(z, r1); t = abs(ev(z, r2))
    ok &= (0 <= x <= 1) and t > prev and t > 1; prev = t
print("  forward 200 steps: in the strip and the modulus at the root in (-1,0) above 1 and increasing at every step: %s; %d odd steps; last modulus about 10^%d; value at the third place %s" % (ok, odd, int(mp.log10(prev)), mp.nstr(ev(z, r3), 8)))
# cycles of system B among strip points with the two bounded coordinates in the window and small third coordinate
pts = []
R = 40
for c2 in range(-R, R + 1):
    for c1 in range(-4 * R, 4 * R + 1):
        base = c1 * r1 + c2 * r1 * r1
        for c0 in range(int(mp.floor(-base)), int(mp.floor(-base)) + 2):
            zz = (c0, c1, c2)
            if 0 <= ev(zz, r1) <= 1 and abs(ev(zz, r2)) <= 1: pts.append(zz)
per = set()
for zz in pts:
    w = zz; seen = [w]
    for k in range(60):
        w, e = T(w)
        if abs(ev(w, r2)) > 1: break
        if w == zz: per.update(seen); break
        seen.append(w)
cyc = []
left = set(per)
while left:
    w = next(iter(left)); o = [w]; x, e = T(w)
    while x != w: o.append(x); x, e = T(x)
    left -= set(o); cyc.append(o)
print("  strip points with modulus at most 1 at the expanding place, |c2| <= %d: %d; periodic among them (period <= 60): %d, in %d cycles of lengths %s" % (R, len(pts), len(per), len(cyc), sorted(len(o) for o in cyc)))
for o in sorted(cyc, key=len)[:6]: print("    cycle %s" % (o[:6],))
