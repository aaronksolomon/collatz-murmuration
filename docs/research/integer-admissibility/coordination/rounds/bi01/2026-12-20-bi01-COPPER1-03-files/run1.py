import numpy as np
from digitsub import *

def part_a():
    bad = tot = 0
    for D in (2, 3, 4, 5):
        for low in range(1 << D):
            h = (1 << D) | low
            Ms = matrices(h)
            vs = {1: start_vector(h)}
            for n, w in direct_weights(h, 2047):
                if n > 1:
                    vs[n] = apply(Ms[n & 1], vs[n >> 1])
                tot += 1
                bad += sum(vs[n]) != w
    print(f"(a) comparisons={tot} disagreements={bad}")

def part_b(K):
    h = 0b1011
    Ms = [np.array(M, dtype=np.int64) for M in matrices(h)]
    lam = 1.5213797068045676
    level = np.array([start_vector(h)], dtype=np.int64)  # exponents 1
    print("(b) k, least count, least/lambda^k, count at 2^k, minimising n in binary (up to 3)")
    for k in range(0, K + 1):
        w = level.sum(axis=1)
        m = int(w.min())
        idx = np.nonzero(w == m)[0][:3]
        print(f"  {k:2d} {m:7d} {m / lam ** k:.4f} {int(w[0]):8d} {[bin((1 << k) + int(i))[2:] for i in idx]}")
        if k < K:
            nxt = np.empty((2 * level.shape[0], level.shape[1]), dtype=np.int64)
            nxt[0::2] = level @ Ms[0].T
            nxt[1::2] = level @ Ms[1].T
            level = nxt

def part_c():
    h = 0b1011
    for p, q in ((7, 5), (3, 2), (151, 100), (38, 25)):
        res = certificate(h, p, q)
        if res is None:
            print(f"(c) rate {p}/{q}: no certificate within the node limit")
            continue
        nodes, edges = res
        c = verify_certificate(h, p, q, nodes, edges)
        print(f"(c) rate {p}/{q}: certificate with {len(nodes)} nodes, deepest level {max(L for _, L in nodes)}, verified; constant c = {c} = {float(c):.6f}")

print("substitution for x^3+x+1 (digit -> digits at places 0,1):", substitution(0b1011))
part_a()
part_c()
part_b(21)
