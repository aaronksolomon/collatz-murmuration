"""CLOVER1, VR01 wave 2, item 18. GCR2/01 section 3: window weights under tripling.

Definitions (written from GCR2/01 section 3; no other program consulted). For L >= 1 and
f: {0,1}^L -> Q with f(0^L) = 0, F(N) = sum of f over all length-L windows of the binary word of
N >= 0, padded by zeros on both sides (finitely many nonzero terms). A window is read in position
order (b_t, ..., b_{t+L-1}), lowest position first.

Transducer for N -> 3N, low bits first: state (h, last L-1 input bits, last L-1 output bits),
input bit x, output bit y and new carry h' from 3x + h = y + 2h'. The edge weight is
w_f = f(output window) - f(input window). A walk from the zero state back to it is a padded integer,
and its weight is F(3N) - F(N).

Computed exactly over Q, for each L:
  (a) the trimmed graph (reachable from zero; every reachable state is checked to return to zero);
  (b) the stationary edge flow pi of fair input bits, its positivity on every edge, and
      sum_e pi_e w_e(f) = 0 for every f (input and output windows equidistributed);
  (c) I = {f : every cycle sum of w_f vanishes} (invariant weights: F(3N) = F(N) for all N),
      T = {f : F(N) = 0 for all N} (telescoping weights), by cycle bases and exact rank;
  (d) control: a floating LP maximising and minimising each cycle functional over the cone
      {f in [-1,1]^(2^L), f(0)=0, exists p with w_e(f) >= p(head) - p(tail)};
  (e) control: F(3N) - F(N) on random integers for a basis of I.
Usage: python3 -I item18.py LMAX
"""

import random
import sys
from fractions import Fraction as Fr
from itertools import product

import sympy
from scipy.optimize import linprog

random.seed(20261227)


def windows_index(bits: tuple[int, ...]) -> int:
    return sum(b << i for i, b in enumerate(bits))


def build(L: int):
    zero = (0, (0,) * (L - 1), (0,) * (L - 1))
    states = {zero: 0}
    order = [zero]
    edges = []  # (tail, head, in_window_index, out_window_index)
    i = 0
    while i < len(order):
        h, ins, outs = order[i]
        for x in (0, 1):
            t = 3 * x + h
            y, h2 = t & 1, t >> 1
            win_in = ins + (x,)
            win_out = outs + (y,)
            nxt = (h2, win_in[1:], win_out[1:])
            if nxt not in states:
                states[nxt] = len(order)
                order.append(nxt)
            edges.append((i, states[nxt], windows_index(win_in), windows_index(win_out)))
        i += 1
    return order, edges


def returns_to_zero(order, edges) -> bool:
    n = len(order)
    succ0 = {}
    for t, hd, wi, wo in edges:
        if wi >> (len(order[0][1])) & 1 == 0:  # input bit 0
            pass
    # follow zero inputs from every state
    nxt0 = {}
    for t, hd, wi, wo in edges:
        L1 = len(order[0][1])
        x = (wi >> L1) & 1
        if x == 0:
            nxt0[t] = hd
    for s in range(n):
        cur, steps = s, 0
        while cur != 0 and steps < 50:
            cur = nxt0[cur]
            steps += 1
        if cur != 0:
            return False
    return True


def solve_exact(A: list[list[Fr]], b: list[Fr]) -> list[Fr]:
    """Gaussian elimination over Q for a square nonsingular system."""
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        inv = 1 / M[c][c]
        M[c] = [v * inv for v in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                fac = M[r][c]
                M[r] = [a - fac * bb for a, bb in zip(M[r], M[c])]
    return [M[r][n] for r in range(n)]


def stationary(order, edges):
    n = len(order)
    # pi_s = sum over edges into s of pi_tail / 2 ; sum pi = 1
    A = [[Fr(0)] * n for _ in range(n)]
    for s in range(n):
        A[s][s] -= 1
    for t, hd, wi, wo in edges:
        A[hd][t] += Fr(1, 2)
    A[0] = [Fr(1)] * n
    b = [Fr(0)] * n
    b[0] = Fr(1)
    pi = solve_exact(A, b)
    return pi, [pi[t] / 2 for t, hd, wi, wo in edges]


def cycle_functionals(nstates: int, edges_tail_head: list[tuple[int, int]], weights: list[dict[int, int]], dim: int):
    """Rows: one per fundamental cycle of a spanning tree, as a vector over the dim window weights.
    weights[e] maps window index -> coefficient in the edge weight."""
    # spanning tree by BFS on the undirected graph
    adj: dict[int, list[tuple[int, int, int]]] = {s: [] for s in range(nstates)}
    for e, (t, h) in enumerate(edges_tail_head):
        adj[t].append((h, e, 1))
        adj[h].append((t, e, -1))
    pot = {0: [Fr(0)] * dim}  # potential of each state as a linear form
    tree = set()
    queue = [0]
    while queue:
        s = queue.pop()
        for nb, e, sgn in adj[s]:
            if nb not in pot:
                # edge e oriented tail->head; if sgn=1, s is tail: pot[head] = pot[tail] + w
                vec = [Fr(0)] * dim
                for k, c in weights[e].items():
                    vec[k] += c
                pot[nb] = [a + sgn * v for a, v in zip(pot[s], vec)]
                tree.add(e)
                queue.append(nb)
    rows = []
    for e, (t, h) in enumerate(edges_tail_head):
        if e in tree:
            continue
        vec = [Fr(0)] * dim
        for k, c in weights[e].items():
            vec[k] += c
        rows.append([pot[t][i] + vec[i] - pot[h][i] for i in range(dim)])
    return rows


def kernel_basis(rows: list[list[Fr]], dim: int, fixed_zero: int = 0):
    """Kernel of rows restricted to f with f[fixed_zero] = 0."""
    cols = [i for i in range(dim) if i != fixed_zero]
    M = sympy.Matrix([[sympy.Rational(r[i].numerator, r[i].denominator) for i in cols] for r in rows]) if rows else sympy.zeros(0, len(cols))
    ns = M.nullspace() if rows else [sympy.eye(len(cols))[:, j] for j in range(len(cols))]
    basis = []
    for v in ns:
        full = [Fr(0)] * dim
        for j, i in enumerate(cols):
            q = sympy.Rational(v[j])
            full[i] = Fr(int(q.p), int(q.q))
        basis.append(full)
    return basis


def rank(vectors: list[list[Fr]]) -> int:
    if not vectors:
        return 0
    return sympy.Matrix([[sympy.Rational(x.numerator, x.denominator) for x in v] for v in vectors]).rank()


def F(N: int, f: list[Fr], L: int) -> Fr:
    bits = [0] * (L - 1) + [(N >> i) & 1 for i in range(N.bit_length())] + [0] * (L - 1)
    return sum((f[windows_index(tuple(bits[i:i + L]))] for i in range(len(bits) - L + 1)), Fr(0))


def main() -> None:
    LMAX = int(sys.argv[1])
    for L in range(1, LMAX + 1):
        dim = 1 << L
        order, edges = build(L)
        ok_ret = returns_to_zero(order, edges)
        pi, flow = stationary(order, edges)
        pos = all(p > 0 for p in flow)
        # equidistribution: sum_e flow_e (1[out=k] - 1[in=k]) for every window k
        bal = [Fr(0)] * dim
        for (t, h, wi, wo), fl in zip(edges, flow):
            bal[wo] += fl
            bal[wi] -= fl
        equi = all(v == 0 for v in bal)
        inw = [Fr(0)] * dim
        for (t, h, wi, wo), fl in zip(edges, flow):
            inw[wi] += fl
        uniform = all(v == Fr(1, dim) for v in inw)
        # invariant weights I
        th = [(t, h) for t, h, wi, wo in edges]
        wts = []
        for t, h, wi, wo in edges:
            d: dict[int, int] = {}
            d[wo] = d.get(wo, 0) + 1
            d[wi] = d.get(wi, 0) - 1
            wts.append(d)
        rowsI = cycle_functionals(len(order), th, wts, dim)
        I = kernel_basis(rowsI, dim)
        # telescoping weights T: de Bruijn graph on L-1 input bits, edge weight f(window)
        if L == 1:
            dbn = 1
            dbe = [(0, 0)]
            dbw = [{1: 1}]  # window "1"; the window "0" is fixed at zero
            # the all-zero loop carries f(0)=0; the loop for window 1 is the single edge
            rowsT = cycle_functionals(1, [(0, 0), (0, 0)], [{0: 1}, {1: 1}], dim)
        else:
            dbn = 1 << (L - 1)
            dbe, dbw = [], []
            for s in range(dbn):
                for x in (0, 1):
                    bits = tuple((s >> i) & 1 for i in range(L - 1)) + (x,)
                    nxt = windows_index(bits[1:])
                    dbe.append((s, nxt))
                    dbw.append({windows_index(bits): 1})
            rowsT = cycle_functionals(dbn, dbe, dbw, dim)
        T = kernel_basis(rowsT, dim)
        rI, rT, rIT = rank(I), rank(T), rank(I + T)
        print(f"L={L}: states {len(order)}, edges {len(edges)}; every state returns to zero under zeros: {ok_ret}")
        print(f"  stationary flow positive on every edge: {pos}; input windows uniform: {uniform}; input and output windows equidistributed: {equi}")
        print(f"  dim I (invariant) = {rI}; dim T (telescoping) = {rT}; dim(I+T) = {rIT}; I == T: {rI == rT == rIT}")
        # (d) floating LP control: max/min of each cycle functional over the cone, box [-1,1]
        nS = len(order)
        nv = dim + nS
        Aub, bub = [], []
        for (t, h, wi, wo) in edges:
            row = [0.0] * nv
            row[wi] += 1.0
            row[wo] -= 1.0
            row[dim + h] += 1.0
            row[dim + t] -= 1.0
            Aub.append(row)  # -(w_e - p_h + p_t) <= 0
            bub.append(0.0)
        bounds = [(0, 0)] + [(-1, 1)] * (dim - 1) + [(None, None)] * nS
        bounds[dim] = (0, 0)
        worst = 0.0
        for r in rowsI:
            c = [float(v) for v in r] + [0.0] * nS
            for sgn in (1, -1):
                res = linprog([sgn * v for v in c], A_ub=Aub, b_ub=bub, bounds=bounds, method="highs")
                worst = max(worst, abs(res.fun))
        print(f"  LP control: largest |cycle functional| over the cone with |f| <= 1: {worst:.2e} ({len(rowsI)} functionals)")
        # (e) integer control
        okF = all(F(3 * N, b, L) == F(N, b, L) for b in I for N in [random.randrange(1, 1 << 60) for _ in range(200)])
        okT = all(F(N, b, L) == 0 for b in T for N in [random.randrange(1, 1 << 60) for _ in range(200)])
        print(f"  control on 200 random N < 2^60: basis of I satisfies F(3N)=F(N): {okF}; basis of T satisfies F(N)=0: {okT}")
        if rI and L <= 3:
            print("  basis of I (f over windows indexed low bit first):", [[str(v) for v in b] for b in I])


if __name__ == "__main__":
    main()
