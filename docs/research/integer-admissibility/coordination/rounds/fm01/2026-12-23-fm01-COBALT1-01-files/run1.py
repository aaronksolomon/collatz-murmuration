# COBALT1 run 1: independent reproduction of GROVE1/01 claims. Exact arithmetic.
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import product
import sys
getcontext().prec = 80
MARG = Decimal(10) ** -30

def tower(m):
    p = Decimal(2) ** (Decimal(1) / Decimal(m))
    lo, hi = Decimal(-1), 1 / p
    def w(z):  # evaluation at -p
        return sum(Decimal(c) * (-p) ** i for i, c in enumerate(z))
    def instrip(z):
        x = w(z)
        assert abs(x - lo) > MARG and abs(x - hi) > MARG
        return lo < x < hi
    def step(z):
        a0 = z[0]
        if a0 % 2 == 0:  # divide by pi: (a0, a1, ..)-> (a1, ..., a_{m-1}, a0/2)
            return tuple(z[1:]) + (a0 // 2,)
        # ((1+pi) z + 1)/pi : numerator n = z + pi z + 1
        n = [0] * m
        for i, c in enumerate(z):
            n[i] += c
            if i + 1 < m: n[i + 1] += c
            else: n[0] += 2 * c
        n[0] += 1
        assert n[0] % 2 == 0
        return tuple(n[1:]) + (n[0] // 2,)
    def mul(x, y):
        r = [0] * m
        for i, a in enumerate(x):
            for j, b in enumerate(y):
                k = i + j
                if k < m: r[k] += a * b
                else: r[k - m] += 2 * a * b
        return tuple(r)
    inv1 = tuple((-1) ** (i + 1) for i in range(m))  # (1+pi)^(-1) = -1+pi-...+pi^(m-1)
    one = tuple([1] + [0] * (m - 1)); pi = tuple([0, 1] + [0] * (m - 2))
    assert mul(tuple([1, 1] + [0] * (m - 2)), inv1) == one
    thr = -1 / (p * p)
    def ringpred(y):  # unique predecessor inside the ring strip
        x = w(y)
        assert abs(x - thr) > MARG
        if x > thr:
            return mul(pi, y)
        t = list(mul(pi, y)); t[0] -= 1
        return mul(tuple(t), inv1)
    return w, instrip, step, ringpred, mul

# ---------- (a) quadratic box ----------
w, instrip, step, ringpred, mul = tower(2)
N = 512
S = set(z for z in product(range(N), repeat=2) if z != (0, 0) and instrip(z))
print("a: quadratic strip states in [0,512)^2:", len(S))
inbox = lambda z: all(0 <= c < N for c in z)
succ = {z: step(z) for z in S}
for z in S: assert instrip(succ[z])
for z in S: assert step(ringpred(z)) == z and instrip(ringpred(z)) and min(ringpred(z)) >= 0
pred_in = {}
for z in S:
    if succ[z] in S: pred_in[succ[z]] = z
heads = [z for z in S if z not in pred_in]
# cycles
seen = set(); cycles = []
for z in S:
    if z in seen: continue
    path = []; cur = z
    while cur in S and cur not in seen and cur not in path:
        path.append(cur); cur = succ[cur]
    if cur in path:
        cyc = path[path.index(cur):]; cycles.append(cyc); seen.update(cyc)
cyc_pts = set(c for cyc in cycles for c in cyc)
print("a: cycles (length, odd first coords):", sorted((len(c), sorted(z[0] for z in c if z[0] % 2)) for c in cycles))
chains = {}
for h in heads:
    L = 1; cur = h
    while succ[cur] in S: cur = succ[cur]; L += 1
    chains[h] = (L, succ[cur])
print("a: heads:", len(heads), " states on chains:", sum(L for L, _ in chains.values()), " longest incl exit:", max(L for L, _ in chains.values()) + 1)
assert len(cyc_pts) + sum(L for L, _ in chains.values()) == len(S)
# mark (7,5)
def chain_of(pt):
    cur = pt
    while cur in pred_in: cur = pred_in[cur]
    return cur
hd = chain_of((7, 5)); cur = hd; k = 0
while cur != (7, 5): cur = succ[cur]; k += 1
print("a: (7,5) lies on chain with head", hd, "after", k, "steps")
cur = (7, 5); k = 0
while cur in S: cur = step(cur); k += 1
print("a: (7,5) exits after", k, "steps to", cur)
r = step(cur); print("a: next:", r, "in box:", r in S, " head:", r in chains)
if r in chains:
    cur = r; k = 0
    while cur in S: cur = step(cur); k += 1
    print("a: second exit after", k, "steps to", cur)
    k = 0
    while k < 2048 and not inbox(cur): cur = step(cur); k += 1
    print("a: after second exit, re-entry within 2048:", inbox(cur), " bit length of first coord:", cur[0].bit_length())
# first re-entries of all exits
ret = 0; rheads = set(); latest = 0; latest_w = None
for h, (L, ex) in chains.items():
    cur = ex; k = 0
    while k < 2048 and not inbox(cur): cur = step(cur); k += 1
    if inbox(cur):
        ret += 1; rheads.add(cur)
        assert cur in chains
        if k > latest: latest, latest_w = k, (ex, cur)
print("a: exits returning within 2048:", ret, " distinct return heads:", len(rheads), " latest step:", latest, latest_w)
# closed components of joins
nxt = {}
for h, (L, ex) in chains.items():
    cur = ex; k = 0
    while k < 2048 and not inbox(cur): cur = step(cur); k += 1
    if inbox(cur): nxt[h] = cur
closed = 0
for h in chains:
    cur = h; vis = set()
    while cur in nxt and cur not in vis: vis.add(cur); cur = nxt[cur]
    if cur in vis: closed += 1
print("a: heads on closed join components:", closed)
sys.stdout.flush()

# ---------- (b) fourth-root box ----------
w, instrip, step, ringpred, mul = tower(4)
y = (4, 4, 0, 0)
print("b: w(4+4pi) =", float(w(y)), " ring-strip predecessor:", ringpred(y), " even source in strip:", instrip(mul((0, 1, 0, 0), y)))
N = 16
S = set(z for z in product(range(N), repeat=4) if z != (0, 0, 0, 0) and instrip(z))
print("b: strip states in [0,16)^4:", len(S))
succ = {z: step(z) for z in S}
for z in S: assert instrip(succ[z]) and step(ringpred(z)) == z
pred_in = {succ[z]: z for z in S if succ[z] in S}
heads = [z for z in S if z not in pred_in]
seen = set(); cycles = []
for z in S:
    if z in seen: continue
    path = []; cur = z
    while cur in S and cur not in seen and cur not in path:
        path.append(cur); cur = succ[cur]
    if cur in path:
        cyc = path[path.index(cur):]; cycles.append(cyc); seen.update(cyc)
print("b: cycles:", [(len(c), min(c)) for c in cycles])
nopred = [h for h in heads if min(ringpred(h)) < 0]
tot = 0; mx = 0; certv = 0
for h in heads:
    L = 1; cur = h
    while succ[cur] in S: cur = succ[cur]; L += 1
    tot += L; mx = max(mx, L + 1)
    if min(ringpred(h)) < 0: certv += L
print("b: heads:", len(heads), " longest incl exit:", mx, " heads with no native strip predecessor:", len(nopred), " vertices on those chains:", certv)
sys.stdout.flush()

# ---------- (c) scalar starts ----------
mxk = 0; mxa = None; bad = 0; first = None
for a in range(1, 416, 2):
    z = (a, 0, 0, 0)
    for _ in range(4):
        assert z[0] % 2 == 1; z = step(z)
    h = (a + 1) // 2
    assert z == (3 * h - 1, 4 * h, 6 * h, 4 * h)
    assert instrip(z)
    cur = z; k = 0
    while min(cur) >= 0 and k < 10000:
        nx = ringpred(cur); assert step(nx) == cur and instrip(nx); cur = nx; k += 1
    if min(cur) >= 0: bad += 1
    if a == 1: first = (k, cur)
    if k > mxk: mxk, mxa, mxend = k, a, cur
print("c: scalar starts tested: 208, unresolved:", bad, " max inverse steps:", mxk, "at a =", mxa, "ending", mxend, "; a=1:", first)
# forward sanity: orbit of 1 for 3000 steps, no return to strip-box and growth
z = (1, 0, 0, 0);
for _ in range(3000): z = step(z)
print("c: forward orbit of 1 after 3000 steps has a0 bit length", z[0].bit_length())
sys.stdout.flush()

# ---------- (d) cycles by necklaces ----------
def necklaces(n):  # primitive binary necklaces (Lyndon words) of length n, FKM
    a = [0] * (n + 1); out = []
    def gen(t, p):
        if t > n:
            if p == n: out.append(tuple(a[1:]))
        else:
            a[t] = a[t - p]; gen(t + 1, p)
            for j in range(a[t - p] + 1, 2):
                a[t] = j; gen(t + 1, t)
    gen(1, 1); return out
def solve(Mrows, c):  # Gaussian elimination over Q
    m = len(c); A = [[Fraction(x) for x in row] + [Fraction(c[i])] for i, row in enumerate(Mrows)]
    for col in range(m):
        piv = next((r for r in range(col, m) if A[r][col] != 0), None)
        if piv is None: return None
        A[col], A[piv] = A[piv], A[col]
        pv = A[col][col]; A[col] = [x / pv for x in A[col]]
        for r in range(m):
            if r != col and A[r][col] != 0:
                f = A[r][col]; A[r] = [x - f * yv for x, yv in zip(A[r], A[col])]
    return [A[i][m] for i in range(m)]
def tower_cycles(m, maxn):
    w, instrip, step, ringpred, mul = tower(m)
    one = tuple([1] + [0] * (m - 1)); pi = tuple([0, 1] + [0] * (m - 2)); M = tuple([1, 1] + [0] * (m - 2))
    found = {}; cnt = 0
    for n in range(1, maxn + 1):
        for wd in necklaces(n):
            cnt += 1
            lin, const, k = one, tuple([0] * m), 0
            for d in wd:  # state = (lin z + const)/pi^k ; odd: (M s + 1)/pi ; even: s/pi
                if d:
                    lin = mul(M, lin); const = mul(M, const)
                    pk = one
                    for _ in range(k): pk = mul(pi, pk)
                    const = tuple(x + yv for x, yv in zip(const, pk))
                k += 1
            pk = one
            for _ in range(n): pk = mul(pi, pk)
            D = tuple(x - yv for x, yv in zip(pk, lin))
            rows = [[0] * m for _ in range(m)]
            for j in range(m):
                e = tuple(1 if i == j else 0 for i in range(m)); col = mul(D, e)
                for i in range(m): rows[i][j] = col[i]
            sol = solve(rows, const)
            if sol is None or any(x.denominator != 1 for x in sol): continue
            z = tuple(int(x) for x in sol)
            if min(z) < 0 or max(z) == 0: continue
            cur = z; ok = True; orb = []
            for d in wd:
                if cur[0] % 2 != d: ok = False; break
                orb.append(cur); cur = step(cur)
            if ok and cur == z and len(set(orb)) == n: found[(n, sum(wd))] = found.get((n, sum(wd)), 0) + 1; print("   cycle", (n, sum(wd)), "min point", min(orb))
    return cnt, found
print("d: quadratic tower:", tower_cycles(2, 18))
print("d: fourth-root tower:", tower_cycles(4, 18))
def int_cycles(q, r, maxn):
    found = []
    for n in range(1, maxn + 1):
        for wd in necklaces(n):
            u = sum(wd); D = 2 ** n - q ** u; c = 0; k = 0; lin = 1
            for d in wd:
                if d: lin *= q; c = q * c + r * 2 ** k
                k += 1
            if D == 0 or c % D: continue
            x = c // D
            if x <= 0: continue
            cur = x; orb = []; ok = True
            for d in wd:
                if cur % 2 != d: ok = False; break
                orb.append(cur); cur = (q * cur + r) // 2 if d else cur // 2
            if ok and cur == x and len(set(orb)) == n: found.append((n, u, min(orb)))
    return found
print("d: 7x+1 cycles to 18:", int_cycles(7, 1, 18))
print("d: 5x+1 cycles to 18:", int_cycles(5, 1, 18), " 3x-1:", int_cycles(3, -1, 18), " 3x+1:", int_cycles(3, 1, 18))
sys.stdout.flush()

# ---------- (e) inverse chains ----------
def inv_counts(q, r, B, depth, y0=1):
    level = {y0: 1}; out = []; acc = []
    grp = set(); g = 1
    while True:
        g = g * 2 % q; grp.add(g * r % q)
        if g == 1: break
    for d in range(depth):
        new = {}
        for y, mult in level.items():
            for a in range(1, B + 1):
                num = 2 ** a * y - r
                if num > 0 and num % q == 0:
                    x = num // q; new[x] = new.get(x, 0) + mult
        level = new; out.append(sum(level.values())); acc.append(sum(v for x, v in level.items() if x % q in grp))
    return out, acc
for q, r in [(3, 1), (3, -1), (5, 1), (5, -1), (7, 1), (7, -1)]:
    print("e: B=30 depth 3", (q, r), inv_counts(q, r, 30, 3))
for q, r, B, dep in [(3, 1, 5, 12), (3, -1, 5, 12), (5, 1, 19, 6), (5, -1, 19, 6), (7, 1, 20, 7)]:
    out, acc = inv_counts(q, r, B, dep)
    ok = all(Fraction(B, q) ** (d + 1) / 2 <= acc[d] <= 2 * Fraction(B, q) ** (d + 1) for d in range(dep))
    print("e: sec 9", (q, r, B), "accessible counts", acc, " within [1/2,2](B/q)^d:", ok)
