"""CINDER1 g2, BI01: signed trade-off LP for tripling in base 2.

max lambda s.t. F(3N)-F(N) >= lambda*b(N) - a(N) for every N >= 0,
F = sum of f over length-W windows (zero padding, f(0^W)=0).
Steps: 1 = one tripling, b = births in 3N vs N.
       2 = two triplings, F(9N)-F(N) >= lambda*b_surv - a(N) - a(3N),
           b_surv = births in 3N (vs N) whose window is still present in 9N.
"""
import sys
from fractions import Fraction as Fr
from itertools import product
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix, csr_matrix

def tri(bits, c):
    out = []
    for x in bits:
        t = 3 * x + c
        out.append(t & 1)
        c = t >> 1
    return out

def birth_pattern(W, orient):
    pats = []
    for c in (0, 1):
        if orient == "up":   # low bit c, then W-1 copies of 1-c above
            pats.append(tuple([c] + [1 - c] * (W - 1)))
        else:                # W-1 copies of 1-c, then c on top
            pats.append(tuple([1 - c] * (W - 1) + [c]))
    return set(pats)

def idx(w):
    return sum(b << i for i, b in enumerate(w))

def build(W, orient, steps):
    """States: (carries entering the window start, last W-1 input bits).
    Edge on new input bit: window = stored bits + new bit (low..high)."""
    pats = birth_pattern(W, orient)
    ncar = 1 if steps == 1 else 2
    start = (tuple([0] * ncar), tuple([0] * (W - 1)))
    states = {start: 0}
    order = [start]
    edges = []
    k = 0
    while k < len(order):
        (cs, ib) = order[k]
        for x in (0, 1):
            win = list(ib) + [x]
            o1 = tri(win, cs[0])
            A = 1 if win[-1] != win[-2] else 0
            if steps == 1:
                fo, fi = idx(o1), idx(win)
                B = 1 if (tuple(o1) in pats and tuple(win) != tuple(o1)) else 0
                ncs = ((3 * win[0] + cs[0]) >> 1,)
            else:
                o2 = tri(o1, cs[1])
                A += 1 if o1[-1] != o1[-2] else 0
                fo, fi = idx(o2), idx(win)
                B = 1 if (tuple(o1) in pats and tuple(win) != tuple(o1)
                          and tuple(o2) == tuple(o1)) else 0
                ncs = ((3 * win[0] + cs[0]) >> 1, (3 * o1[0] + cs[1]) >> 1)
            ns = (ncs, tuple(win[1:]))
            if ns not in states:
                states[ns] = len(order)
                order.append(ns)
            edges.append((k, states[ns], fo, fi, A, B, x))
        k += 1
    # trim to states that return to start
    n = len(order)
    radj = [[] for _ in range(n)]
    for (s, t, *_r) in edges:
        radj[t].append(s)
    good = {0}
    stack = [0]
    while stack:
        u = stack.pop()
        for v in radj[u]:
            if v not in good:
                good.add(v)
                stack.append(v)
    edges = [e for e in edges if e[0] in good and e[1] in good]
    return order, edges, good

def solve(W, orient, steps, freeF=True, eps=0.0):
    order, edges, good = build(W, orient, steps)
    S = len(order)
    nf = 2 ** W
    # variables: lambda, f[1..nf-1], p[0..S-1]  (f[0]=0, p[0]=0 fixed by bounds)
    nv = 1 + (nf - 1) + S
    Aub = lil_matrix((len(edges), nv))
    bub = np.zeros(len(edges))
    # constraint: -(f[fo]-f[fi] - lam*B + A + p[s]-p[t]) <= 0
    for r, (s, t, fo, fi, A, B, x) in enumerate(edges):
        Aub[r, 0] += B
        if freeF:
            if fo: Aub[r, fo] -= 1
            if fi: Aub[r, fi] += 1
        Aub[r, nf + s] -= 1
        Aub[r, nf + t] += 1
        bub[r] = A * (1 - eps)
    c = np.zeros(nv); c[0] = -1
    bounds = [(None, None)] * nv
    bounds[nf + 0] = (0, 0)
    if not freeF:
        for j in range(1, nf):
            bounds[j] = (0, 0)
    res = linprog(c, A_ub=csr_matrix(Aub), b_ub=bub, bounds=bounds, method="highs")
    assert res.status == 0, res.message
    lam = res.x[0]
    flow = -res.ineqlin.marginals  # dual >= 0 per edge
    return dict(order=order, edges=edges, lam=lam, x=res.x, flow=flow, nf=nf)

# ---------- exact checks ----------
def min_cycle_ok(edges, nstates, weight):
    """Exact Bellman-Ford: True iff no negative cycle (weights Fractions)."""
    dist = [Fr(0)] * nstates
    for _ in range(nstates + 1):
        ch = False
        for e in edges:
            w = weight(e)
            if dist[e[0]] + w < dist[e[1]]:
                dist[e[1]] = dist[e[0]] + w
                ch = True
        if not ch:
            return True
    return False

def lower_cert(sol, lam_q, freeF, den=720720):
    """Exact check that (f, lam_q) has no negative cycle; tries finer roundings,
    then backs lam off by 1e-6 relative. Returns (certified lam, ok, f)."""
    edges, nf = sol["edges"], sol["nf"]
    for lam_try in (lam_q,):
        for d in (den, 10 ** 9):
            f = [Fr(0)] * nf
            if freeF:
                for j in range(1, nf):
                    f[j] = Fr(sol["x"][j]).limit_denominator(d)
            wt = lambda e: f[e[2]] - f[e[3]] - lam_try * e[5] + e[4]
            if min_cycle_ok(edges, len(sol["order"]), wt):
                return lam_try, True, f
    return lam_q, False, f

def cycles_from_flow(sol, tol=1e-9):
    """Decompose dual flow into simple cycles (float), returned as edge lists."""
    edges = sol["edges"]
    flow = sol["flow"].copy()
    out = {}
    for r, e in enumerate(edges):
        if flow[r] > tol:
            out.setdefault(e[0], []).append(r)
    cyc = []
    for _ in range(10000):
        live = [r for r in range(len(edges)) if flow[r] > tol]
        if not live:
            break
        r0 = live[0]
        path = [r0]; seen = {edges[r0][0]: 0}
        u = edges[r0][1]
        while u not in seen:
            seen[u] = len(path)
            nxt = [r for r in out.get(u, []) if flow[r] > tol]
            if not nxt:
                break
            path.append(nxt[0]); u = edges[nxt[0]][1]
        if u not in seen:
            flow[r0] = 0; continue
        cyc_edges = path[seen[u]:]
        m = min(flow[r] for r in cyc_edges)
        for r in cyc_edges:
            flow[r] -= m
        cyc.append((m, cyc_edges))
    return cyc

def exact_upper(sol, cycles, freeF):
    """Exact LP over found cycles via enumeration of small supports:
    min sum mu*A s.t. sum mu*v = 0 (windows), sum mu*B = 1, mu >= 0."""
    edges, nf = sol["edges"], sol["nf"]
    data = []
    for m, ce in cycles:
        v = [0] * nf
        A = B = 0
        for r in ce:
            e = edges[r]
            v[e[2]] += 1; v[e[3]] -= 1
            A += e[4]; B += e[5]
        data.append((A, B, v, m, ce))
    # exact: solve using float weights m as the candidate, then exact nullspace on support
    supp = [d for d in data if d[3] > 1e-9]
    if not supp:
        return None
    # rational solve: unknown mu_j, equations: windows (if freeF), B-normalization
    rows = []
    if freeF:
        for w in range(1, nf):
            row = [Fr(d[2][w]) for d in supp]
            if any(row):
                rows.append(row + [Fr(0)])
    rows.append([Fr(d[1]) for d in supp] + [Fr(1)])
    k = len(supp)
    # least-norm exact: use float mu as guide, find exact solution with same support via elimination
    M = [r[:] for r in rows]
    piv = []
    ri = 0
    for cj in range(k):
        pr = next((i for i in range(ri, len(M)) if M[i][cj] != 0), None)
        if pr is None: continue
        M[ri], M[pr] = M[pr], M[ri]
        pv = M[ri][cj]
        M[ri] = [x / pv for x in M[ri]]
        for i in range(len(M)):
            if i != ri and M[i][cj] != 0:
                fct = M[i][cj]
                M[i] = [a - fct * b for a, b in zip(M[i], M[ri])]
        piv.append(cj); ri += 1
    if any(all(x == 0 for x in r[:-1]) and r[-1] != 0 for r in M):
        return None
    free = [j for j in range(k) if j not in piv]
    guide = np.array([d[3] for d in supp])
    guide = guide / sum(d[1] * d[3] for d in supp)
    mu = [Fr(0)] * k
    for j in free:
        mu[j] = Fr(guide[j]).limit_denominator(10 ** 6)
    for i, cj in enumerate(piv):
        mu[cj] = M[i][-1] - sum(M[i][j] * mu[j] for j in free)
    if any(x < 0 for x in mu):
        return None
    val = sum(mu[j] * supp[j][0] for j in range(k))
    return val, [(mu[j], supp[j]) for j in range(k) if mu[j] != 0]

def cycle_rational(sol, ce):
    """Input bits along a cycle, low first, period r -> 2-adic rational a/(1-2^r)."""
    bits = [sol["edges"][r][6] for r in ce]
    rr = len(bits)
    a = sum(b << i for i, b in enumerate(bits))
    return bits, Fr(a, 1 - 2 ** rr)

def mean_bound(W, orient, steps):
    """Exact lambda upper bound from fair-bit means: E[a]/E[b] per position."""
    pats = birth_pattern(W, orient)
    tot = Fr(0)
    n = 0
    if steps == 1:
        for c0 in range(3):
            for win in product((0, 1), repeat=W):
                o = tri(win, c0)
                if tuple(o) in pats and tuple(win) != tuple(o):
                    tot += Fr(1, 3 * 2 ** W)
        Ea = Fr(1, 2)
    else:
        # joint carry chain for (N, 3N) under fair bits: enumerate stationary dist
        # carries (c1,c2): compute stationary numerically exact by power iteration on Fractions
        st = {(a, b): Fr(1, 9) for a in range(3) for b in range(3)}
        for _ in range(200):
            ns = {k: Fr(0) for k in st}
            for (c1, c2), pr in st.items():
                for x in (0, 1):
                    t = 3 * x + c1; y = t & 1
                    u = 3 * y + c2
                    ns[(t >> 1, u >> 1)] += pr / 2
            if ns == st: break
            st = ns
        for (c1, c2), pr in st.items():
            if pr == 0: continue
            for win in product((0, 1), repeat=W):
                o1 = tri(win, c1); o2 = tri(o1, c2)
                if tuple(o1) in pats and tuple(win) != tuple(o1) and tuple(o2) == tuple(o1):
                    tot += pr / 2 ** W
        Ea = Fr(1)  # a(N)+a(3N): each 1/2 per position
    return Ea / tot if tot else None, tot

if __name__ == "__main__":
    W = int(sys.argv[1]); orient = sys.argv[2]; steps = int(sys.argv[3])
    for freeF in (False, True):
        s = solve(W, orient, steps, freeF)
        print(W, orient, steps, freeF, len(s["order"]), len(s["edges"]), s["lam"])
    print("mean", mean_bound(W, orient, steps))


def lower_cert_margin(W, orient, steps, lam_up, eps=Fr(1, 10 ** 6)):
    """Certify (1-eps)*lam_up exactly: LP with changes scaled by (1-eps) leaves a
    margin eps*a on every edge; round f and check exactly with the true weights."""
    sol = solve(W, orient, steps, True, float(eps))
    lam_try = (1 - eps) * lam_up
    for d in (10 ** 9, 10 ** 12):
        f = [Fr(0)] + [Fr(sol["x"][j]).limit_denominator(d) for j in range(1, sol["nf"])]
        wt = lambda e: f[e[2]] - f[e[3]] - lam_try * e[5] + e[4]
        if min_cycle_ok(sol["edges"], len(sol["order"]), wt):
            return lam_try, True, f
    return lam_try, False, f
