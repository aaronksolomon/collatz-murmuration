# COBALT1 run 4: the critical two-branch system in Z[tau], tau=(1+sqrt(-7))/2, against its carry-free partners.
import sys, time
from fractions import Fraction
from collections import Counter
sys.setrecursionlimit(10000)
def mul(x, y):
    a, b = x; c, d = y  # (a+b t)(c+d t), t^2 = t-2
    return (a * c - 2 * b * d, a * d + b * c + b * d)
def norm(z): return z[0] * z[0] + z[0] * z[1] + 2 * z[1] * z[1]
def conj(z): return (z[0] + z[1], -z[1])
def divtau(z):
    a, b = z; assert a % 2 == 0
    return (a // 2 + b, -(a // 2))
TAU = (0, 1); MU = (-1, -1)
assert mul(conj(TAU), conj(TAU)) == MU and norm(MU) == 4 and mul(TAU, conj(TAU)) == (2, 0)
def step(z, eps):
    a, b = z
    if a % 2 == 0: return (a // 2 + b, -(a // 2))
    # eps*mu*z + 1 = eps*((-a+2b) + (-a-2b) t) + 1
    a2 = eps * (-a + 2 * b) + 1; b2 = eps * (-a - 2 * b)
    return (a2 // 2 + b2, -(a2 // 2))
for z in [(1, 0), (3, 5), (-7, 2)]:
    for eps in (1, -1):
        w = mul((eps * MU[0], eps * MU[1]), z); w = (w[0] + 1, w[1])
        assert step(z, eps) == divtau(w) and mul(step(z, eps), TAU) == w
def lyndon(n):
    a = [0] * (n + 1); out = []
    def gen(t, p):
        if t > n:
            if p == n: out.append(tuple(a[1:]))
        else:
            a[t] = a[t - p]; gen(t + 1, p)
            if a[t - p] == 0:
                a[t] = 1; gen(t + 1, t)
    gen(1, 1); return out
NMAX = 22
taupow = [(1, 0)]
for i in range(NMAX + 1): taupow.append(mul(taupow[-1], TAU))
allcycles = {1: {}, -1: {}}
for eps in (1, -1):
    em = (eps * MU[0], eps * MU[1]); base = Fraction(0); rows = {}
    mupow = [(1, 0)]
    for i in range(NMAX + 1): mupow.append(mul(mupow[-1], em))
    for n in range(1, NMAX + 1):
        for wd in lyndon(n):
            u = sum(wd); c = (0, 0)
            for k, d in enumerate(wd):
                if d:
                    c = mul(em, c); c = (c[0] + taupow[k][0], c[1] + taupow[k][1])
            D = (taupow[n][0] - mupow[u][0], taupow[n][1] - mupow[u][1]); ND = norm(D)
            r = rows.setdefault((n, u), [ND, 0, 0]); r[1] += 1
            num = mul(c, conj(D))
            if num[0] % ND or num[1] % ND: continue
            z = (num[0] // ND, num[1] // ND)
            if z == (0, 0): continue
            cur = z; ok = True; orb = []
            for d in wd:
                if cur[0] % 2 != d: ok = False; break
                orb.append(cur); cur = step(cur, eps)
            if ok and cur == z and len(set(orb)) == n:
                r[2] += 1; allcycles[eps][(n, u, min(orb, key=lambda q: (norm(q), q)))] = orb
    exp_tot = sum(Fraction(r[1], r[0]) for r in rows.values()); act_tot = sum(r[2] for r in rows.values())
    print("a: eps=%+d cycles with n<=%d: %d ; baseline sum words/N(D) = %.3f" % (eps, NMAX, act_tot, float(exp_tot)))
    for (n, u, zmin), orb in sorted(allcycles[eps].items()):
        print("   (n,u)=(%d,%d) N(D)=%d words=%d min point %s norm %d max norm %d" % (n, u, rows[(n, u)][0], rows[(n, u)][1], zmin, norm(zmin), max(norm(q) for q in orb)))
    crit = [(u, rows[(2 * u, u)][0], rows[(2 * u, u)][1], rows[(2 * u, u)][2]) for u in range(1, NMAX // 2 + 1)]
    print("   critical rows (u, N(D), words, cycles):", crit)
    off = sorted(((float(Fraction(r[1], r[0])), k, r[0], r[1], r[2]) for k, r in rows.items()), reverse=True)[:12]
    print("   rows with the largest words/N(D):", [(k, nd, w, cyc, round(e, 3)) for e, k, nd, w, cyc in off])
    sys.stdout.flush()

# ---------- (b) fates ----------
R = 20000; CAP = 10 ** 6
pts = []
B = int((R * 4 / 7) ** 0.5) + 2
for b in range(-B, B + 1):
    A = int((R) ** 0.5) + abs(b) + 2
    for a in range(-A, A + 1):
        if (a, b) != (0, 0) and a * a + a * b + 2 * b * b <= R: pts.append((a, b))
pts.sort(key=lambda z: (norm(z), z))
print("b: points with N<=%d: %d" % (R, len(pts)))
for eps in (1, -1):
    t0 = time.time(); idx = {z: i for i, z in enumerate(pts)}; fate = {}; cyc_id = {}; hist = Counter(); openpts = []; maxn = 0; done = 0
    stops = []
    for i, z in enumerate(pts):
        if time.time() - t0 > 720: break
        cur = z; k = 0; seen_self = False; mx = norm(z)
        while k < CAP:
            cur = step(cur, eps); k += 1
            nn = cur[0] * cur[0] + cur[0] * cur[1] + 2 * cur[1] * cur[1]
            if nn > mx: mx = nn
            if nn <= R:
                j = idx.get(cur)
                if j is not None and j < i: fate[z] = fate[cur]; break
                if cur == z:
                    cyc_id[z] = len(cyc_id); fate[z] = z; break
        else:
            fate[z] = None; openpts.append(z)
        if z not in fate:  # cur==(0,0) cannot occur; safety
            fate[z] = None; openpts.append(z)
        stops.append(k); done += 1
        if mx > maxn: maxn, maxz = mx, z
    basin = Counter(fate[z] for z in pts[:done])
    print("b: eps=%+d processed %d of %d in %.0f s; open after cap: %d %s" % (eps, done, len(pts), time.time() - t0, len(openpts), openpts[:10]))
    print("   basins (cycle min point: size):", sorted(((str(k), v) for k, v in basin.items()), key=lambda t: -t[1]))
    st = sorted(stops)
    print("   stopping time to an earlier point: median %d, 99%% %d, max %d; tail counts >1e2,1e3,1e4,1e5: %s" % (st[len(st) // 2], st[int(len(st) * .99)], st[-1], [sum(1 for s in st if s > t) for t in (100, 1000, 10 ** 4, 10 ** 5)]))
    print("   largest excursion: start %s reaches norm of %d bits" % (maxz, maxn.bit_length()))
    sys.stdout.flush()

# ---------- (c) carry-free partners ----------
def pstep(f, M):
    if f & 1 == 0: return f >> 1
    g = f ^ (f << 2) if M == 5 else f ^ (f << 1) ^ (f << 2)
    return (g ^ 1) >> 1
for M in (5, 7):
    t0 = time.time(); Nf = 1 << 15; fate = [None] * Nf; openl = []; stops = []; done = 0; maxdeg = 0
    fate[0] = 0
    for f in range(1, Nf):
        if time.time() - t0 > 720: break
        cur = f; k = 0; res = "open"
        while k < CAP:
            cur = pstep(cur, M); k += 1
            if cur < f: res = fate[cur]; break
            if cur == f: res = f; break
            if cur.bit_length() > maxdeg: maxdeg = cur.bit_length()
        fate[f] = res; stops.append(k); done += 1
        if res == "open": openl.append(f)
    basin = Counter(fate[f] for f in range(1, done + 1))
    st = sorted(stops)
    print("c: mask %d processed %d of %d in %.0f s; open after cap %d: %d (first %s)" % (M, done, Nf - 1, time.time() - t0, CAP, len(openl), openl[:8]))
    print("   basins:", sorted(((str(k), v) for k, v in basin.items()), key=lambda t: -t[1])[:10])
    print("   stopping: median %d, 99%% %d; tail counts >1e2,1e3,1e4,1e5: %s ; largest degree seen %d" % (st[len(st) // 2], st[int(len(st) * .99)], [sum(1 for s in st if s > t) for t in (100, 1000, 10 ** 4, 10 ** 5)], maxdeg))
    sys.stdout.flush()
