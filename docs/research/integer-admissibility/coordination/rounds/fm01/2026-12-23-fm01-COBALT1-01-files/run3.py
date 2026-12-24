# COBALT1 run 3: independent reproduction of GORGE1/01 claims. Polynomials over F_p as tuples, low degree first.
import sys
from itertools import product
sys.setrecursionlimit(10000)
def trim(a):
    a = list(a)
    while a and a[-1] == 0: a.pop()
    return tuple(a)
def frommask(m, p):
    out = []
    while m: out.append(m % p); m //= p
    return tuple(out)
def tomask(a, p):
    return sum(c * p ** i for i, c in enumerate(a))
def add(a, b, p):
    n = max(len(a), len(b)); return trim([((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)])
def sub(a, b, p):
    n = max(len(a), len(b)); return trim([((a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)) % p for i in range(n)])
def mul(a, b, p):
    if not a or not b: return ()
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
    return trim(r)
def scal(a, c, p): return trim([(x * c) % p for x in a])
def shift(a, k): return ((0,) * k + tuple(a)) if a else ()
def divmod_(a, b, p):
    a = list(a); q = [0] * max(1, len(a) - len(b) + 1); inv = pow(b[-1], p - 2, p)
    while len(a) >= len(b) and any(a):
        while a and a[-1] == 0: a.pop()
        if len(a) < len(b): break
        c = a[-1] * inv % p; k = len(a) - len(b); q[k] = c
        for i, y in enumerate(b): a[k + i] = (a[k + i] - c * y) % p
    return trim(q), trim(a)
def ppow(a, e, p):
    r = (1,)
    for _ in range(e): r = mul(r, a, p)
    return r
deg = lambda a: len(a) - 1

# ---------- (a) section 1 hand tables (binary) ----------
p = 2; t = (1, 1)
def Hbin(h, M):
    if h and h[0] == 1: return divmod_(add(h, t, 2), (0, 1), 2)[0], 0
    return divmod_(mul(M, h, 2), (0, 1), 2)[0], 1
def cell(M, q, K, j, beta, a):
    c = add(beta, scal(mul(K, ppow(M, j, 2), 2), a, 2), 2); h = c; u = 0
    for _ in range(q):
        h, e = Hbin(h, M); u += e
    return tomask(c, 2), tomask(h, 2), u, (j + u) % q, (j + u) // q
print("a: cells (c, H^q c, u, j', e):")
M = (1, 0, 1); K = (1, 1)
for name, (j, beta) in [("U", (0, 0)), ("V", (1, 0))]:
    print("   t^2", name, [cell(M, 2, K, j, frommask(beta, 2), a) for a in (0, 1)])
M = (1, 1, 1); K = (1,)
for name, (j, beta) in [("0", (1, 0)), ("1", (3, 7)), ("2", (2, 7)), ("3", (0, 6))]:
    print("   m  ", name, [cell(M, 4, K, j, frommask(beta, 2), a) for a in (0, 1)])
sys.stdout.flush()

# ---------- (b) native primitive cycles ----------
def lyndon(n, k, maxw):
    a = [0] * (n + 1); out = []
    def gen(t_, pp, wt):
        if wt > maxw: return
        if t_ > n:
            if pp == n and wt == maxw: out.append(tuple(a[1:]))
            return
        a[t_] = a[t_ - pp]; gen(t_ + 1, pp, wt + (a[t_] != 0))
        for j in range(a[t_ - pp] + 1, k):
            a[t_] = j; gen(t_ + 1, t_, wt + 1)
    gen(1, 1, 0); return out
def T(f, M, p):
    a = f[0] if f else 0
    if a == 0: return f[1:] if f else ()
    return trim(sub(mul(M, f, p), (M[0] * a % p,), p)[1:])
def count_cycles(mask, p, umax, keep=None):
    M = frommask(mask, p); r = deg(M); res = []
    for u in range(1, umax + 1):
        n = r * u; D = sub(shift((1,), n), ppow(M, u, p), p); cnt = 0
        for wd in lyndon(n, p, u):
            C = ()
            for k, d in enumerate(wd):
                if d: C = sub(mul(M, C, p), shift((M[0] * d % p,), k), p)
            qf, rem = divmod_(C, D, p)
            if rem: continue
            f = qf; cur = f; ok = True; orb = set()
            for d in wd:
                if (cur[0] if cur else 0) != d: ok = False; break
                orb.add(cur); cur = T(cur, M, p)
            if ok and cur == f and len(orb) == n and f:
                cnt += 1
                if keep is not None: keep.append((u, tomask(f, p)))
        res.append(cnt)
    return res
for mask in (3, 5, 7, 9, 11, 13, 15):
    print("b: binary", mask, count_cycles(mask, 2, 8)); sys.stdout.flush()
for mask in (4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19, 20, 22, 23, 25, 26):
    kp = [] if mask in (13, 26) else None
    print(*(["b: ternary", mask, count_cycles(mask, 3, 6, kp)] + (["points " + str(kp)] if kp else []))); sys.stdout.flush()
# scalar comparison: the two period-6 cycles of 13 seen under 26
M13, M26 = frommask(13, 3), frommask(26, 3)
for f0 in (None,):
    kp = []; count_cycles(13, 3, 3, kp)
    for u, fm in kp:
        f = frommask(fm, 3); cur = f; k = 0
        while True:
            cur = T(cur, M26, 3); k += 1
            if cur == f or k > 100: break
        print("b: point", fm, "of the 13-cycle on u=3 has period", k, "under 26")
sys.stdout.flush()

# ---------- (c) chart closure ----------
def Hgen(h, M, p):
    b = h[0] if h else 0
    s = h[1:] if h else ()
    if b != (-M[0]) % p: return add((b,), mul(M, s, p), p), 1
    return add((b,), s, p), 0
def normal(c, lead, q, p):
    c = list(c); d0 = deg(lead); inv = pow(lead[-1], p - 2, p)
    if len(c) - 1 < d0: return trim(c)
    imax = (len(c) - 1 - d0) // q
    for i in range(imax, -1, -1):
        pos = d0 + i * q
        if pos < len(c) and c[pos]:
            v = c[pos] * inv % p
            for k, y in enumerate(lead): c[k + i * q] = (c[k + i * q] - v * y) % p
    return trim(c)
def closure(mask, p, j0, cap):
    M = frommask(mask, p); q = p; leads = [ppow(M, j, p) for j in range(q)]
    start = (j0, ()); seen = {start: 0}; frontier = [start]; levels = [1]
    while frontier:
        nf = []
        for (j, beta) in frontier:
            for a in range(p):
                h = add(beta, scal(leads[j], a, p), p); u = 0
                for _ in range(q):
                    h, e = Hgen(h, M, p); u += e
                j2 = (j + u) % q; st = (j2, normal(h, leads[j2], q, p))
                if st not in seen:
                    seen[st] = 1; nf.append(st)
                    if len(seen) > cap: return None, levels
        frontier = nf; levels.append(len(nf))
    return len(seen), levels
closed = over = 0; overs = []
for p, masks in ((2, (3, 5, 7, 9, 11, 13, 15)), (3, (4, 5, 7, 8, 10, 11, 13, 14, 16, 17, 19, 20, 22, 23, 25, 26))):
    for mask in masks:
        row = []
        for j in range(p):
            n, lv = closure(mask, p, j, 128)
            row.append(n)
            if n is None: over += 1; overs.append((p, mask, j))
            else: closed += 1
        print("c: p=%d mask %d states by j: %s" % (p, mask, row))
print("c: closed by 128:", closed, " overflow:", over)
still = 0
for (p, mask, j) in overs:
    n, lv = closure(mask, p, j, 3000)
    if n is None: still += 1
    else: print("c: closes late:", (p, mask, j), n)
print("c: of the overflowing charts, still open at 3000 states:", still)
sys.stdout.flush()
# ---------- (d) cubic level sizes ----------
n, lv = closure(9, 2, 1, 20000)
cum = 0; out = []
for i, x in enumerate(lv):
    cum += x
    if i % 6 == 0: out.append((i, cum))
print("d: mask 9, j=1: (depth, cumulative states):", out)
sys.stdout.flush()
# ---------- (e) two-step reader ----------
def passes(k, Q, s):
    e = k & 1
    if k % 4 not in (0, (-s) % 4): return None
    return (Q * k + s * e) // 4
def prefix_set(Q, s, d):
    S = [k for k in range(4) if k % 4 in (0, (-s) % 4)]
    for i in range(1, d):
        nS = []
        for r in S:
            for tt in range(4):
                k = r + 4 ** i * tt; x = k; ok = True
                for _ in range(i + 1):
                    x = passes(x, Q, s)
                    if x is None: ok = False; break
                if ok: nS.append(k)
        S = nS
    return S
def extra(k, Q, s, d):
    x = k
    for _ in range(d): x = passes(x, Q, s)
    c = 0
    while True:
        x = passes(x, Q, s)
        if x is None: return c
        c += 1
def J(q, d, cap=10 ** 6):
    Q = q * q; S = Q ** d; c = 0; res = ""
    while c < cap:
        r = S % 4; res += str(r)
        if r == 2: return c, res
        S = (Q * S + (0, -1, 0, 1)[r]) // 4; c += 1
    return None, res
d = 16
for q in (3, 5, 7, 9):
    Q = q * q
    P = [k for k in prefix_set(Q, 1, d) if k > 0]; Mi = set(prefix_set(Q, -1, d))
    assert all((4 ** d - k) in Mi for k in P) and len(Mi) - 1 == len(P)
    ep = {k: extra(k, Q, 1, d) for k in P}; em = {k: extra(4 ** d - k, Q, -1, d) for k in P}
    print("e: q=%d prefixes %d; one more: plus %d minus %d both %d; max extra plus %d minus %d joint %d; J=%s" % (
        q, len(P), sum(v >= 1 for v in ep.values()), sum(v >= 1 for v in em.values()), sum(ep[k] >= 1 and em[k] >= 1 for k in P),
        max(ep.values()), max(em.values()), max(min(ep[k], em[k]) for k in P), J(q, d)[0]))
    sys.stdout.flush()
print("e: (7,3):", J(7, 3))
Q = 49; P = [k for k in prefix_set(Q, 1, 3) if k > 0]
best = max(P, key=lambda k: min(extra(k, Q, 1, 3), extra(64 - k, Q, -1, 3)))
print("e: (7,3) best joint:", best, 64 - best, min(extra(best, Q, 1, 3), extra(64 - best, Q, -1, 3)))
mx = -10 ** 9; ratio = 0
for q in (3, 5, 7, 9):
    for dd in range(1, 13):
        Q = q * q
        for s in (1, -1):
            m_ = max(extra(k, Q, s, dd) for k in prefix_set(Q, s, dd) if k > 0)
            if m_ + dd > 3 * dd + 6: print("e: conjecture 3d+6 violated", q, s, dd, m_)
            mx = max(mx, (m_ + dd) - (3 * dd + 6))
            if dd >= 6: ratio = max(ratio, (m_ + dd) / dd)
print("e: max of (passes - (3d+6)) over q in 3,5,7,9, both signs, d<=12: %d ; max of passes/d for 6<=d<=12: %.3f" % (mx, ratio))
