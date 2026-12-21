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
                assert z == V[data]
            else:
                assert sum(data.values()) == 1 and all(x >= 0 for x in data.values())
                for c in range(n):
                    assert z[c] >= sum(t * V[j][c] for j, t in data.items())
    return min(sum(v) for v in V)

def slow_family(h):
    Ms = matrices(h)
    N = len(Ms[0])
    best = None
    for r in (1, 2, 3):
        for w in itertools.product((0, 1), repeat=r):
            for m in range(1, 32):
                v = start_vector(h)
                for ch in bin(m)[3:]:
                    v = apply(Ms[int(ch)], v)
                seq = []
                for j in range(3 * N + 40):
                    seq.append(sum(v))
                    for b in w:
                        v = apply(Ms[b], v)
                for p in (1, 2, 3, 4, 6):
                    for d in (1, 2, 3, 4, 5):
                        s = seq[:]
                        for _ in range(d):
                            s = [s[j + p] - s[j] for j in range(len(s) - p)]
                        tail = s[N + 10: 2 * N + 12]
                        if len(tail) >= N and all(x == 0 for x in tail):
                            cand = (d - 1, r, m, w, p, seq[2 * N + 30])
                            if best is None or cand < best:
                                best = cand
                            break
                    else:
                        continue
                    break
    return best

for D in (2, 3, 4, 5):
    for low in range(1 << D):
        h = (1 << D) | low
        if h in CLOCKS:
            continue
        if time.time() - T0 > 1440:
            print(f"{pstr(h)}: NOT REACHED")
            continue
        lc, arg = least_counts(h, 16)
        line = f"{pstr(h)}: least k=12..16 {lc[12:]} argmin {bin(arg)[2:]}"
        found = False
        for rho in (F(6, 5), F(11, 10)):
            res = polytope(h, rho)
            if res is not None:
                V, cert = res
                c = verify(h, rho, V, cert)
                line += f" | POWER: rate {rho}, {len(V)} nodes, c={float(c):.4f}, verified exactly"
                found = True
                break
        if not found:
            sf = slow_family(h)
            if sf is None:
                line += " | UNDECIDED: no certificate, no polynomial family"
            else:
                deg, r, m, w, p, val = sf
                line += f" | SLOW: degree {deg} along n = {bin(m)[2:]} then ({''.join(map(str, w))})^j, period {p}"
        print(line)
        sys.stdout.flush()
