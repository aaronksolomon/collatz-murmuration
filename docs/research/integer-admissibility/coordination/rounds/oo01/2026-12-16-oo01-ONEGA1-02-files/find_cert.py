"""ONEGA1/02 run F: search three classes of certificate on each transducer.

Usage: python3 find_cert.py systems.json certs.json

A transducer has edges (s, a) -> (s', e, B): reading the digit a = A(0),
    A' = M^e (A + a)/x + B.
For deg A large the degree of the parameter changes by g = e deg M - 1.

Class P (a potential at the place infinity). phi: states -> Z with
    g - (phi(s') - phi(s)) >= 0 on every edge      ("lower": deg A - phi never decreases)
or  g - (phi(s') - phi(s)) <= 0 on every edge      ("upper": deg A - phi never increases).
Exists iff there is no cycle of negative (resp. positive) gain. The edges on
cycles of gain zero are tight for every such phi; they form the neutral part N.

Class V (a countdown at the place x). If a strongly connected component of N
is a single cycle, it has one periodic point c per state, c = rho/(x^r + M^l),
and the x-adic valuation of A - c falls by exactly one per block while the run
stays on the cycle.

Class RM (reversible with a mark). An integer k, a section of states, a
partition of it, and a table w -> c_w such that k blocks of N act on
A = w + x^k D by A -> c_w + M^E D whatever the state, the residues c_w mod M^E
are distinct, k = E deg M, the classes move injectively for each w, and no
neutral k-block move arrives at the root class with c_w = 0 mod M.
"""
import itertools
import json
import sys

import numpy as np

from poly import deg, divmod2, mod, mul, power


def load(sysd):
    cells = {}
    for key, (s2, e, B, u) in sysd["cells"].items():
        s, a = map(int, key.split(","))
        cells[(s, a)] = (s2, e, B)
    return sysd["M"], len(sysd["states"]), cells


def potential(n, cells, gain, sign):
    """Bellman-Ford for phi(s') <= phi(s) + sign*g. Returns (phi, None) or (None, cycle)."""
    phi = [0] * n
    pred = [None] * n
    last = None
    for _ in range(n + 1):
        last = None
        for (s, a), (s2, e, B) in sorted(cells.items()):
            w = sign * gain[(s, a)]
            if phi[s] + w < phi[s2]:
                phi[s2] = phi[s] + w
                pred[s2] = (s, a)
                last = s2
        if last is None:
            return phi, None
    v = last
    for _ in range(n):
        v = pred[v][0]
    cyc, cur = [], v
    while True:
        cyc.append(pred[cur])
        cur = pred[cur][0]
        if cur == v:
            break
    return None, list(reversed(cyc))


def sccs(n, edges):
    """Tarjan. edges: list of (s, s2). Returns component index per vertex."""
    adj = [[] for _ in range(n)]
    for s, s2 in edges:
        adj[s].append(s2)
    index, low, comp, stack, on = [None] * n, [0] * n, [None] * n, [], [False] * n
    counter, ncomp = [0], [0]

    def visit(v):
        index[v] = low[v] = counter[0]
        counter[0] += 1
        stack.append(v)
        on[v] = True
        for w in adj[v]:
            if index[w] is None:
                visit(w)
                low[v] = min(low[v], low[w])
            elif on[w]:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            while True:
                w = stack.pop()
                on[w] = False
                comp[w] = ncomp[0]
                if w == v:
                    break
            ncomp[0] += 1

    for v in range(n):
        if index[v] is None:
            visit(v)
    return comp


def neutral_part(n, cells, gain, phi, sign):
    red = {ed: sign * gain[ed] - (phi[cells[ed][0]] - phi[ed[0]]) for ed in cells}
    zero = [ed for ed in cells if red[ed] == 0]
    comp = sccs(n, [(s, cells[(s, a)][0]) for (s, a) in zero])
    return sorted(ed for ed in zero if comp[ed[0]] == comp[cells[ed][0]]), comp


def countdown(M, cells, cycle):
    """Periodic point of a simple cycle [(s, a), ...]: x^r c = M^l c + rho."""
    r = len(cycle)
    es = [cells[ed][1] for ed in cycle]
    rho = 0
    for i, (s, a) in enumerate(cycle):
        _, e, B = cells[(s, a)]
        cst = (power(M, e) if a else 0) ^ mul(0b10, B)
        rho ^= mul(1 << i, mul(power(M, sum(es[i + 1:])), cst))
    D = (1 << r) ^ power(M, sum(es))
    return rho, D


def kblock(M, cells, s, w, k):
    """k blocks from state s on A = w + x^k D. Returns (end state, edges, E, c)."""
    p0, E, path = w, 0, []
    for _ in range(k):
        a = p0 & 1
        path.append((s, a))
        s2, e, B = cells[(s, a)]
        p0 = (mul(power(M, e), p0 >> 1)) ^ B
        E += e
        s = s2
    return s, path, E, p0


def find_rm(M, n, cells, N, root, kmax=4):
    Nset = set(N)
    report = []
    for k in range(1, kmax + 1):
        words = range(1 << k)
        sect, todo, info = {root}, [root], {}
        while todo:
            s = todo.pop()
            for w in words:
                s2, path, E, c = kblock(M, cells, s, w, k)
                neutral = all(ed in Nset for ed in path)
                info[(s, w)] = (s2, neutral, E, c)
                if neutral and s2 not in sect:
                    sect.add(s2)
                    todo.append(s2)
        # C1: one affine map per word, one E
        byw, Es = {}, set()
        bad = None
        for (s, w), (s2, neutral, E, c) in sorted(info.items()):
            if not neutral:
                continue
            Es.add(E)
            if w in byw and byw[w][:2] != (E, c):
                bad = f"word {format(w, f'0{k}b')[::-1]}: from state {byw[w][2]} the map is c={byw[w][1]}, E={byw[w][0]}; from state {s} it is c={c}, E={E}"
            byw.setdefault(w, (E, c, s))
        if bad is None and len(Es) > 1:
            ws = {E: next(w for w in byw if byw[w][0] == E) for E in Es}
            bad = "the number of multiplying blocks depends on the word: " + ", ".join(
                f"E={E} on word {format(ws[E], f'0{k}b')[::-1]}" for E in sorted(Es))
        if bad:
            report.append(f"k={k}: fails C1 (one affine map): {bad}")
            continue
        E = Es.pop() if Es else 0
        if k != E * deg(M):
            report.append(f"k={k}: fails C3 (levels): k = {k} but E deg M = {E * deg(M)}")
            continue
        modulus = power(M, E)
        res = {}
        for w, (E_, c, _) in byw.items():
            r = mod(c, modulus)
            if r in res or deg(c) >= k:
                bad = f"residues not distinct or deg c >= k: words {res.get(r)} and {w}"
            res[r] = w
        if bad:
            report.append(f"k={k}: fails C3 (injective residues): {bad}")
            continue
        # C2: coarsest partition, root alone, compatible with (kill?, target class)
        cls = {s: (0 if s == root else 1) for s in sect}
        while True:
            sig = {s: (cls[s], tuple((info[(s, w)][1], cls[info[(s, w)][0]] if info[(s, w)][1] else -1)
                                     for w in words)) for s in sect}
            ids = {}
            new = {s: ids.setdefault(sig[s], len(ids)) for s in sorted(sect)}
            if len(ids) == len(set(cls.values())):
                break
            cls = new
        cls = new
        # renumber with the root class first
        order = {}
        for s in [root] + sorted(sect - {root}):
            order.setdefault(cls[s], len(order))
        cls = {s: order[cls[s]] for s in sect}
        ncls = len(order)
        tau = {}
        for s in sect:
            for w in words:
                s2, neutral, E_, c = info[(s, w)]
                tau[(cls[s], w)] = cls[s2] if neutral else None
        # C4: classes move injectively for each word
        for w in words:
            tg = [tau[(c_, w)] for c_ in range(ncls) if tau[(c_, w)] is not None]
            if len(tg) != len(set(tg)):
                bad = f"word {format(w, f'0{k}b')[::-1]} sends two classes to one"
        if bad:
            report.append(f"k={k}: fails C4 (classes injective): {bad}")
            continue
        # C5: the mark
        for (c_, w), t in tau.items():
            if t == 0 and mod(byw[w][1], M) == 0:
                bad = f"class {c_} on word {format(w, f'0{k}b')[::-1]} arrives at the root with residue 0"
        if bad:
            report.append(f"k={k}: fails C5 (mark): {bad}")
            continue
        cert = {"k": k, "E": E, "root": root, "section": sorted(sect),
                "classes": {str(s): cls[s] for s in sorted(sect)},
                "words": {format(w, f"0{k}b")[::-1]: byw[w][1] for w in sorted(byw)},
                "tau": {f"{c_},{format(w, f'0{k}b')[::-1]}": t for (c_, w), t in sorted(tau.items())}}
        report.append(f"k={k}: certificate found; section {sorted(sect)}, {ncls} classes, E={E}")
        return cert, report
    return None, report


def main():
    systems = json.load(open(sys.argv[1]))
    certs = {}
    for name in ["xp1", "x2p1", "m35", "m7", "m107", "m403", "m11"]:
        sysd = systems[name]
        M, n, cells = load(sysd)
        gain = {ed: cells[ed][1] * deg(M) - 1 for ed in cells}
        print(f"== {name}: M={M}, {n} states")
        out = {"system": name}
        lower, neg = potential(n, cells, gain, +1)
        upper, pos = potential(n, cells, gain, -1)
        which = None
        if lower is not None:
            which, phi, sign = "lower", lower, +1
            print(f"   P: lower potential phi = {phi}: deg A - phi(state) never decreases")
        else:
            print(f"   P: no lower potential; cycle of negative gain {neg}, gains {[gain[e] for e in neg]}")
            out["negative_cycle"] = neg
        if upper is not None:
            print(f"   P: upper potential phi = {[-v for v in upper]}: deg A - phi(state) never increases")
            if which is None:
                which, phi, sign = "upper", upper, -1
        else:
            print(f"   P: no upper potential; cycle of positive gain {pos}, gains {[gain[e] for e in pos]}")
        if which is None:
            N = sorted(ed for ed in cells if ed != (0, 0))
            print("   no potential of either kind; the neutral part is taken to be every edge but the root loop")
        else:
            N, comp = neutral_part(n, cells, gain, phi, sign)
            phi_true = [sign * v for v in phi]
            out["potential"] = {"kind": which, "phi": phi_true}
            moving = sorted(set(cells) - set(N))
            print(f"   neutral part N (edges on cycles of gain zero): {len(N)} edges; the other edges: {moving}")
        out["neutral_edges"] = N
        # entropy of N and its components
        A = np.zeros((n, n))
        for (s, a) in N:
            A[s, cells[(s, a)][0]] += 1
        lam = max(abs(np.linalg.eigvals(A))) if N else 0.0
        comp2 = sccs(n, [(s, cells[(s, a)][0]) for (s, a) in N])
        outdeg = {}
        for (s, a) in N:
            if comp2[s] == comp2[cells[(s, a)][0]]:
                outdeg[s] = outdeg.get(s, 0) + 1
        branching = sorted(s for s, d_ in outdeg.items() if d_ > 1)
        print(f"   N: spectral radius {lam:.6f} per block; states with two neutral digits inside one component: {branching}")
        out["branching_states"] = branching
        # class V
        if not branching and N:
            cds = []
            seen = set()
            for (s, a) in N:
                if s in seen or comp2[s] != comp2[cells[(s, a)][0]]:
                    continue
                cyc, cur = [], s
                while cur not in seen:
                    seen.add(cur)
                    ed = next(ed for ed in N if ed[0] == cur and comp2[cells[ed][0]] == comp2[cur])
                    cyc.append(ed)
                    cur = cells[ed][0]
                rho, D = countdown(M, cells, cyc)
                q_, r_ = divmod2(rho, D)
                cds.append({"cycle": cyc, "rho": rho, "D": D, "c": q_ if r_ == 0 else None})
                print(f"   V: single cycle {cyc}: periodic point c = rho/D with rho={rho}, D={D}"
                      + (f", the polynomial {q_}" if r_ == 0 else ", not a polynomial"))
            out["countdowns"] = cds
        elif N:
            print("   V: not applicable, N branches; two neutral cycles through one state exist")
        # class RM
        cert, rep = find_rm(M, n, cells, N, 0)
        for line in rep:
            print("   RM:", line)
        if cert:
            out["rm"] = cert
        certs[name] = out
    json.dump(certs, open(sys.argv[2], "w"), indent=1, sort_keys=True)


if __name__ == "__main__":
    main()
