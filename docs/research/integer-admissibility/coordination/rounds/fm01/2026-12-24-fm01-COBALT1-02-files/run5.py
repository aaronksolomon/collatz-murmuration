# COBALT1 run 5: cycles and open orbits of T_+, T_- on Z[tau]; resonant rows; survival above a cut against the fair walk.
import sys, time
from math import lgamma, log, comb
from collections import Counter
def norm(z): return z[0] * z[0] + z[0] * z[1] + 2 * z[1] * z[1]
def step(z, eps):
    a, b = z
    if a & 1 == 0: return (a // 2 + b, -(a // 2))
    a2 = eps * (-a + 2 * b) + 1; b2 = eps * (-a - 2 * b)
    return (a2 // 2 + b2, -(a2 // 2))
def cycle_data(z, eps):
    cur = z; n = 0; u = 0; lo = z; hi = 0
    while True:
        u += cur[0] & 1; nn = norm(cur)
        if nn > hi: hi = nn
        if (nn, cur) < (norm(lo), lo): lo = cur
        cur = step(cur, eps); n += 1
        if cur == z: break
    return lo, n, u, norm(lo), hi.bit_length()
R = 20000; CAP1 = 20000; CAP2 = 5 * 10 ** 6
pts = []
B = int((R * 4 / 7) ** 0.5) + 2
for b in range(-B, B + 1):
    A = int(R ** 0.5) + abs(b) + 2
    for a in range(-A, A + 1):
        if (a, b) != (0, 0) and norm((a, b)) <= R: pts.append((a, b))
pts.sort(key=lambda z: (norm(z), z)); idx = {z: i for i, z in enumerate(pts)}
for eps in (1, -1):
    t0 = time.time(); fate = {}; opens = []
    for i, z in enumerate(pts):
        cur = z; k = 0; res = None
        while k < CAP1:
            cur = step(cur, eps); k += 1
            if abs(cur[0]) < 400 and abs(cur[1]) < 200:
                j = idx.get(cur)
                if j is not None and j < i: res = ("ref", cur); break
                if cur == z: res = ("cyc", z); break
        if res is None: opens.append(z); res = ("open", z)
        fate[z] = res
    print("a: eps=%+d first pass %.0f s, open at cap %d: %d" % (eps, time.time() - t0, CAP1, len(opens)))
    dp = {}; tfate = {}; unresolved = 0; cyc_found = {}
    for tid, z in enumerate(opens):
        if time.time() - t0 > 360: tfate[tid] = "unrun"; continue
        cur = z; k = 0; res = None
        while k < CAP2:
            if cur[0] & 255 == 0:
                hit = dp.get(cur)
                if hit is not None:
                    if hit[0] == tid:
                        lo, n, u, mn, hb = cycle_data(cur, eps); cyc_found[lo] = (n, u, mn, hb); res = lo
                    else: res = ("t", hit[0])
                    break
                dp[cur] = (tid, k)
            cur = step(cur, eps); k += 1
        tfate[tid] = res if res is not None else "open"
    def resolve_t(tid):
        seen = 0
        while isinstance(tfate[tid], tuple) and tfate[tid][0] == "t" and seen < 10 ** 4: tid = tfate[tid][1]; seen += 1
        return tfate[tid]
    final = {}
    for z in pts:
        f = fate[z]
        if f[0] == "cyc": final[z] = z
        elif f[0] == "open": final[z] = resolve_t(opens.index(z))
        else: final[z] = final[f[1]]
    for z in set(v for v in final.values() if isinstance(v, tuple) and len(v) == 2 and isinstance(v[0], int)):
        if z not in cyc_found:
            lo, n, u, mn, hb = cycle_data(z, eps); cyc_found[lo] = (n, u, mn, hb)
    # relabel by least point
    lab = {}
    for z in set(v for v in final.values() if isinstance(v, tuple) and isinstance(v[0], int)):
        lab[z] = cycle_data(z, eps)[0]
    basin = Counter(lab.get(v, v) if not isinstance(v, str) else v for v in final.values())
    print("a: eps=%+d total %.0f s; distinct walks left open at %d steps: %d ; not run for time: %d" % (eps, time.time() - t0, CAP2, sum(1 for v in tfate.values() if v == "open"), sum(1 for v in tfate.values() if v == "unrun")))
    for lo, (n, u, mn, hb) in sorted(cyc_found.items(), key=lambda t: t[1][2]):
        print("   cycle least point %s: length %d, odd steps %d, least norm %d, greatest norm %d bits, basin in box %d" % (lo, n, u, mn, hb, basin.get(lo, 0)))
    print("   starts in the box with fate open: %d, unrun: %d" % (basin.get("open", 0), basin.get("unrun", 0)))
    sys.stdout.flush()

# ---------- (b) resonant rows ----------
UMAX = 20000
U = [0, 1]; V = [2, 1]
for n in range(2, 2 * UMAX + 1):
    U.append(U[-1] - 2 * U[-2]); V.append(V[-1] - 2 * V[-2])
def biglog(x):
    x = abs(x); return log(x) if x.bit_length() < 900 else log(x >> (x.bit_length() - 800)) + (x.bit_length() - 800) * log(2)
def logE(u, eps):
    lw = lgamma(2 * u + 1) - 2 * lgamma(u + 1) - log(2 * u)
    if eps == 1 or u % 2 == 0: ln = log(7) + 2 * biglog(U[2 * u])
    else: ln = 2 * biglog(V[2 * u])
    return lw - ln
from math import exp
for eps in (1, -1):
    tot = 0.0; big = []; marks = {}
    for u in range(1, UMAX + 1):
        e = exp(logE(u, eps)); tot += e
        if e >= 0.2: big.append((u, round(e, 3)))
        if u in (10, 30, 100, 300, 1000, 3000, 10000, 20000): marks[u] = round(tot, 3)
    print("b: eps=%+d rows u with E(u)>=0.2: %s" % (eps, big))
    print("   running sum of E over critical rows:", marks)
print("b: |U_n| = 1 for n in", [n for n in range(1, 2 * UMAX + 1) if abs(U[n]) == 1], "; |V_n| = 1 for n in", [n for n in range(1, 2 * UMAX + 1) if abs(V[n]) == 1])
sys.stdout.flush()

# ---------- (c) survival above a cut ----------
ks = list(range(4, 18)); H2 = 2 ** 16
def Fn(n): return comb(n, n // 2) / 2 ** n
for eps in (1, -1):
    t0 = time.time(); src = 0; surv = Counter(); reach = 2 ** 17
    BB = int((H2 * 4 / 7) ** 0.5) + 2; srcs = []
    for b in range(-BB, BB + 1):
        AA = int(H2 ** 0.5) + abs(b) + 2
        for a in range(-AA, AA + 1):
            if a & 1 and norm((a, b)) <= H2 and norm(step((a, b), eps)) > H2: srcs.append((a, b))
    alive = [step(z, eps) for z in srcs]; n = 0; src = len(srcs)
    while n < 2 ** 17 and alive:
        if time.time() - t0 > 240: reach = n; break
        nxt = []
        for z in alive:
            w = step(z, eps)
            if norm(w) > H2: nxt.append(w)
        alive = nxt; n += 1
        if n & (n - 1) == 0 and n >= 16: surv[n] = len(alive)
    print("c: Z[tau] eps=%+d sources %d, reached n=%d in %.0f s" % (eps, src, min(n, reach), time.time() - t0))
    print("   n, survivors, S/F:", [(m, surv[m], round(surv[m] / src / Fn(m), 3)) for m in sorted(surv)])
    sys.stdout.flush()
def pstep(f, M):
    if f & 1 == 0: return f >> 1
    g = f ^ (f << 2) if M == 5 else f ^ (f << 1) ^ (f << 2)
    return (g ^ 1) >> 1
for M in (5, 7):
    t0 = time.time(); d = 13; srcs = [f for f in range(1 << d, 1 << (d + 1)) if f & 1]
    alive = [pstep(f, M) for f in srcs]; n = 0; surv = Counter(); reach = 2 ** 16
    while n < 2 ** 16 and alive:
        if time.time() - t0 > 240: reach = n; break
        alive = [g for g in (pstep(f, M) for f in alive) if g.bit_length() - 1 > d]; n += 1
        if n & (n - 1) == 0 and n >= 16: surv[n] = len(alive)
    print("c: F_2[x] mask %d sources %d, reached n=%d in %.0f s" % (M, len(srcs), min(n, reach), time.time() - t0))
    print("   n, survivors, S/F:", [(m, surv[m], round(surv[m] / len(srcs) / Fn(m), 3)) for m in sorted(surv)])
    sys.stdout.flush()
