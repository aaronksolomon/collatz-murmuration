# FM01 COBALT1/06 run 6. (a) The balance deficit of members of the frame: the least value over the odd
# share x of  sum over places of log max(|sigma B|, |sigma M|^x)  -  H(x) log 2   (per step, natural logs).
# The chance count of cycles on rows of share x decays like exp(-deficit * n). Zero means critical.
# (b) Cycles of the cubic x^3-2x^2-2x+2, M = B-1, among strip points in a box, exact integers.
import math, sympy as sp, mpmath as mp
mp.mp.dps = 30
x = sp.symbols("x")
def deficit(poly, sh):
    P = sp.Poly(poly, x)
    roots = mp.polyroots([mp.mpf(int(c)) for c in P.all_coeffs()], maxsteps=500, extraprec=400)
    lb = [float(mp.log(abs(r))) for r in roots]; lm = [float(mp.log(abs(r + sh))) for r in roots]
    best = (1e9, None)
    for k in range(1, 2000):
        t = k / 2000.0
        H = -(t * math.log(t) + (1 - t) * math.log(1 - t))
        v = sum(max(a, t * b) for a, b in zip(lb, lm)) - H
        if v < best[0]: best = (v, t)
    drift = sum(-(a) + 0.5 * b for a, b in zip(lb, lm))  # all places, fair share: equals -(1/2) log 2 + ... reported for the record
    return best
print("(a) balance deficit and the share where it is attained")
for name, poly, sh in [("square-root tower", x**2 - 2, 1), ("fourth-root tower", x**4 - 2, 1), ("x^2-4x+2, B-1", x**2 - 4*x + 2, -1),
                       ("x^3-4x^2+2, B-1", x**3 - 4*x**2 + 2, -1), ("x^3+4x^2+2x-2, B+1", x**3 + 4*x**2 + 2*x - 2, 1)] + \
                      [("x^%d-2x^%d-2x+2, B-1" % (n, n - 1), x**n - 2*x**(n - 1) - 2*x + 2, -1) for n in range(3, 13)]:
    d, t = deficit(poly, sh)
    print("  %-24s deficit %.5f at share %.4f; chance count per step factor %.4f" % (name, d, t, math.exp(-d)))

print("(b) x^3-2x^2-2x+2, M = B-1, strip [0,1] at the root 2.4812")
a, b, c = -2, -2, 2
roots = sorted(mp.polyroots([1, a, b, c], maxsteps=300, extraprec=300), key=lambda r: r.real)
r2, r3, r1 = [float(r.real) for r in roots]
def mulB(z): return (-c * z[2], z[0] - b * z[2], z[1] - a * z[2])
def divB(y): x2 = -y[0] // c; return (y[1] + b * x2, y[2] + a * x2, x2)
def T(z):
    if z[0] % 2 == 0: return divB(z)
    w = mulB(z); return divB((w[0] - z[0] + 1, w[1] - z[1], w[2] - z[2]))
def ev(z, r): return z[0] + z[1] * r + z[2] * r * r
R = 60; pts = []
for c2 in range(-R, R + 1):
    for c1 in range(-R, R + 1):
        base = c1 * r1 + c2 * r1 * r1
        for c0 in (math.floor(-base), math.floor(-base) + 1):
            z = (c0, c1, c2)
            if -1e-12 <= ev(z, r1) <= 1 + 1e-12: pts.append(z)
box = set(pts); seen = set(); cycles = []; openn = 0; cap = 0
for z0 in pts:
    if z0 in seen: continue
    z = z0; orb = [z0]; k = 0; res = None
    while True:
        z = T(z); k += 1
        if z == z0: res = "cycle"; break
        if max(abs(v) for v in z) > 10 ** 30: res = "out"; break
        if k >= 20000: res = "cap"; break
        orb.append(z)
    seen.update(p for p in orb if p in box)
    if res == "cycle": cycles.append(orb)
    elif res == "out": openn += 1
    else: cap += 1
print("  strip points with |c1|,|c2| <= %d: %d; orbits through them: %d cycles, %d leave (a coefficient above 10^30), %d undecided at 20000 steps" % (R, len(pts), len(cycles), openn, cap))
for o in sorted(cycles, key=len):
    odd = sum(p[0] & 1 for p in o); m = max(max(abs(v) for v in p) for p in o)
    print("    length %d, odd steps %d, largest coefficient %d, a point %s" % (len(o), odd, m, min(o, key=lambda p: max(abs(v) for v in p))))
