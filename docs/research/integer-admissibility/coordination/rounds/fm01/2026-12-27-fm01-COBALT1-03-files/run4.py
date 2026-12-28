# COBALT1 wave 2 run 4: replay of two cycles, phase distances, and residues of c_W modulo small ideals.
from itertools import combinations
from collections import Counter
from mpmath import mp, atan, sqrt, pi, nint, mpf
def norm(z): return z[0]*z[0] + z[0]*z[1] + 2*z[1]*z[1]
def step(z, eps):
    a, b = z
    if a & 1 == 0: return (a // 2 + b, -(a // 2))
    a2 = eps * (-a + 2 * b) + 1; b2 = eps * (-a - 2 * b)
    return (a2 // 2 + b2, -(a2 // 2))
mp.dps = 40; om = 2 * atan(sqrt(7)) / pi
for eps, z0 in ((1, (-395, 230)), (-1, (381, -136))):
    cur = z0; n = 0; u = 0; lo = norm(z0); hi = 0
    while True:
        u += cur[0] & 1; nn = norm(cur)
        if nn < lo: lo = nn
        if nn > hi: hi = nn
        cur = step(cur, eps); n += 1
        if cur == z0: break
        if n > 10 ** 7: n = None; break
    al = om if eps == 1 else om + mpf(1) / 2
    x = u * al; d = abs(x - nint(x))
    print("a: eps=%+d start %s: least period %s, odd steps %d, least norm %d (start norm %d), greatest norm %d bits; ||u alpha|| = %s ; 1/(4 sqrt u) = %s ; conjectured cut holds: %s" % (eps, z0, n, u, lo, norm(z0), hi.bit_length(), mp.nstr(d, 6), mp.nstr(1 / (4 * sqrt(u)), 6), d < 1 / (4 * sqrt(u))))
def mul(x, y): return (x[0]*y[0] - 2*x[1]*y[1], x[0]*y[1] + x[1]*y[0] + x[1]*y[1])
def conj(z): return (z[0] + z[1], -z[1])
n, u = 20, 10
for eps in (1, -1):
    M = (-eps, -eps); Bp = [(1, 0)]
    for i in range(n): Bp.append(mul(Bp[-1], (0, 1)))
    cs = []
    for pos in combinations(range(n), u):
        c = (0, 0)
        for i in pos:
            c = mul(M, c); c = (c[0] + Bp[i][0], c[1] + Bp[i][1])
        cs.append(c)
    for name, h in (("(sqrt-7), 7", (-1, 2)), ("(3), 9", (3, 0)), ("(1+2tau), 11", (1, 2)), ("(3+2tau), 23", (3, 2)), ("(5), 25", (5, 0))):
        N = norm(h); hb = conj(h); cnt = Counter()
        for c in cs:
            y = mul(c, hb); cnt[(y[0] % N, y[1] % N)] += 1
        dev = max(abs(v * N / len(cs) - 1) for v in cnt.values())
        print("b: eps=%+d ideal %s: classes seen %d of %d; largest |r P - 1| = %.4f ; sampling scale sqrt(r/#words) = %.4f" % (eps, name, len(cnt), N, max(dev, 1.0 if len(cnt) < N else 0), (N / len(cs)) ** 0.5))
