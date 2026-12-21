import sys, time, itertools
import numpy as np
from fractions import Fraction as F
from scipy.optimize import linprog
from digitsub import matrices, start_vector, apply, pstr

T0 = time.time()
CLOCKS = {0b100, 0b101, 0b1000, 0b1001, 0b1111, 0b10000, 0b10001, 0b100000, 0b100001, 0b110011}

def least_counts(h, K):
    Ms = [np.array(M, dtype=np.int64) for M in matrices(h)]
    level = np.array([start_vector(h)], dtype=np.int64)
    out, arg = [], None
    for k in range(K + 1):
        w = level.sum(axis=1)
        out.append(int(w.min()))
        arg = (1 << k) + int(np.argmin(w))
        if k < K:
            nxt = np.empty((2 * level.shape[0], level.shape[1]), dtype=np.int64)
            nxt[0::2] = level @ Ms[0].T
            nxt[1::2] = level @ Ms[1].T
            level = nxt
    return out, arg

def polytope(h, rho, max_nodes=400, max_depth=300):
    """Nodes: normalised count vectors (Fractions).  Returns (nodes, cert) or None.
    cert[(i,b)] = ('node', j) or ('comb', {j: weight})."""
    Ms = matrices(h)
    n = len(Ms[0])
    V = [tuple(F(t) for t in start_vector(h))]
    Vf = [np.array(V[0], dtype=float)]
    depth = [0]
    cert = {}
    i = 0
    while i < len(V):
        for b in (0, 1):
            z = tuple(sum(Ms[b][r][c] * V[i][c] for c in range(n) if V[i][c]) / rho for r in range(n))
            if z in V:
                cert[(i, b)] = ("node", V.index(z))
                continue
            zf = np.array([float(t) for t in z])
            A = np.array(Vf)
            k = len(V)
            pos = zf > 0
            bounds = [((0, 0) if np.any(A[j][~pos] > 0) else (0, None)) for j in range(k)]
            res = linprog(np.r_[np.zeros(k), -1.0], A_ub=np.hstack([A.T[pos], np.ones((int(pos.sum()), 1))]), b_ub=zf[pos],
                          A_eq=np.r_[np.ones(k), 0.0].reshape(1, -1), b_eq=[1.0], bounds=bounds + [(None, None)], method="highs")
            done = False
            if res.status == 0 and res.x[k] > 1e-7 * max(1.0, zf.max()):
                t = [F(round(x * 10 ** 9), 10 ** 9) if x > 1e-10 else F(0) for x in res.x[:k]]
                jm = max(range(k), key=lambda j: t[j])
                t[jm] += 1 - sum(t)
                if all(x >= 0 for x in t) and all(z[c] >= sum(t[j] * V[j][c] for j in range(k) if t[j]) for c in range(n)):
                    cert[(i, b)] = ("comb", {j: t[j] for j in range(k) if t[j]})
                    done = True
            if not done:
                zmax = max(z)
                z = tuple(t if t >= DELTA * zmax else F(0) for t in z)
                zf = np.array([float(t) for t in z])
                V.append(z)
                Vf.append(zf)
                depth.append(depth[i] + 1)
                cert[(i, b)] = ("node", len(V) - 1)
                if len(V) > max_nodes or depth[-1] > max_depth:
                    return None
        i += 1
    return V, cert

def verify(h, rho, V, cert):
    Ms = matrices(h)
    n = len(Ms[0])
    assert V[0] == tuple(F(t) for t in start_vector(h))
    for i in range(len(V)):
        for b in (0, 1):
            z = tuple(sum(Ms[b][r][c] * V[i][c] for c in range(n)) / rho for r in range(n))
            kind, data = cert[(i, b)]
            if kind == "node":
                assert all(z[c] >= V[data][c] for c in range(n))
            else:
                assert sum(data.values()) == 1 and all(x >= 0 for x in data.values())
                for c in range(n):
                    assert z[c] >= sum(t * V[j][c] for j, t in data.items())
    return min(sum(v) for v in V)


DELTA = F(1, 20)
BASES = ["x^3+x^2", "x^3+x^2+1", "x^3+x^2+x", "x^4+x^3+1", "x^4+x^3+x+1", "x^4+x^3+x^2+x+1", "x^5+x^4", "x^5+x^4+1", "x^5+x^4+x",
         "x^5+x^4+x^2+1", "x^5+x^4+x^2+x", "x^5+x^4+x^3", "x^5+x^4+x^3+x^2", "x^5+x^4+x^3+x^2+1", "x^5+x^4+x^3+x^2+x", "x^5+x^4+x^3+x^2+x+1"]
for D in (3, 4, 5):
    for low in range(1 << D):
        h = (1 << D) | low
        if pstr(h) not in BASES:
            continue
        line = f"{pstr(h)}:"
        found = False
        for delta in (F(1, 20), F(1, 5)):
            DELTA = delta
            for rho in (F(6, 5), F(11, 10)):
                res = polytope(h, rho)
                if res is not None:
                    V, cert = res
                    c = verify(h, rho, V, cert)
                    line += f" POWER: rate {rho}, threshold {delta}, {len(V)} nodes, c={float(c):.4f}, verified exactly"
                    found = True
                    break
            if found:
                break
        if not found:
            line += " UNDECIDED"
        print(line)
        sys.stdout.flush()
