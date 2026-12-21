import sys, time
import numpy as np
from fractions import Fraction
from digitsub import matrices, start_vector, apply, verify_certificate, pstr

T0 = time.time()
CLOCKS = {0b100, 0b101, 0b1000, 0b1001, 0b1111, 0b10000, 0b10001, 0b100000, 0b100001, 0b110011}

def fast_certificate(h, p, q, max_nodes=3000):
    Ms = matrices(h)
    lam = p / q
    nodes = [(start_vector(h), 0)]
    norm = [np.array(nodes[0][0], dtype=float)]
    edges = {}
    i = 0
    while i < len(nodes):
        v, L = nodes[i]
        for b in (0, 1):
            w = apply(Ms[b], v)
            wn = np.array(w, dtype=float) / lam ** (L + 1)
            A = np.array(norm)
            cand = np.nonzero(np.all(A <= wn * (1 + 1e-9) + 1e-12, axis=1))[0]
            tgt = None
            for j in cand:
                u, Lu = nodes[j]
                a = q ** (L + 1) * p ** Lu
                c = p ** (L + 1) * q ** Lu
                if all(w[t] * a >= u[t] * c for t in range(len(w))):
                    tgt = int(j)
                    break
            if tgt is None:
                nodes.append((w, L + 1))
                norm.append(wn)
                tgt = len(nodes) - 1
                if len(nodes) > max_nodes:
                    return None
            edges[(i, b)] = tgt
        i += 1
    return nodes, edges

def least_counts(h, K):
    Ms = [np.array(M, dtype=np.int64) for M in matrices(h)]
    level = np.array([start_vector(h)], dtype=np.int64)
    out = []
    arg = None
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

for D in (2, 3, 4, 5):
    for low in range(1 << D):
        h = (1 << D) | low
        if h in CLOCKS:
            continue
        if time.time() - T0 > 1500:
            print(f"{pstr(h)}: NOT REACHED")
            continue
        lc, arg = least_counts(h, 16)
        line = f"{pstr(h)}: least k=10..16 {lc[10:]} ratio {lc[16] / lc[15]:.3f} argmin {bin(arg)[2:]}"
        found = False
        for p, q in ((6, 5), (11, 10)):
            res = fast_certificate(h, p, q)
            if res is not None:
                nodes, edges = res
                c = verify_certificate(h, p, q, nodes, edges)
                line += f" | CERT rate {p}/{q} nodes {len(nodes)} c={float(c):.4f} verified"
                found = True
                break
        if not found:
            line += " | no certificate within limits"
        print(line)
        sys.stdout.flush()
