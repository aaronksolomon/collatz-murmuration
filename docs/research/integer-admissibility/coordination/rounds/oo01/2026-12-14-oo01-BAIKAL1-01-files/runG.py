"""Run G: distinct H-cycles among the cycles of the induced map, by row."""
import sys
from collections import Counter

from f2 import deg, fourth, mul, step_h
from runB import ALPHA, closure

D = int(sys.argv[1])
states, order, edges, closed = closure((1, 0))
idx = {s: i for i, s in enumerate(order)}
PHI = [0, 1, 0, 1, 0, -1]
TAB = {}
for s in order:
    for a in (0, 1):
        t, u, e, q = edges[(s, a)]
        TAB[(idx[s], a)] = (idx[t], e, q)


def G(i, A):
    a = A & 1
    j, e, q = TAB[(i, a)]
    B = A >> 1
    if e:
        B = B ^ (B << 1) ^ (B << 2)
    return (j, B ^ q), (i == 0 and a == 0)


def point(i, A):
    s = order[i]
    return mul(ALPHA[s[0]], fourth(A)) ^ s[1]


status = {}
reps = []
for d in range(1, D + 1):
    for A in range(1 << d, 1 << (d + 1)):
        for i in range(6):
            x = (i, A)
            if x in status:
                continue
            path, onpath, res = [], set(), None
            while True:
                if x in status:
                    res = status[x]
                    break
                if x in onpath:
                    res = 1
                    reps.append((x, len(path) - path.index(x)))
                    break
                onpath.add(x)
                path.append(x)
                y, loop = G(*x)
                if loop:
                    res = 0
                    break
                x = y
            for y in path:
                status[y] = res
hc = {}
for (i, A), n in reps:
    level = A.bit_length() - 1 - PHI[i]
    if level > D - 1:
        continue
    h0 = point(i, A)
    h, u, per, least, mind = h0, 0, 0, h0, deg(h0)
    while True:
        h, p = step_h(h)
        u += p
        per += 1
        least = min(least, h)
        mind = min(mind, deg(h))
        if h == h0:
            break
    hc.setdefault(least, [u, per, mind - 2, 0, set()])
    hc[least][3] += 1
    hc[least][4].add(level)
byrow = Counter()
mult = Counter()
mind = {}
for least, (u, per, md, k, lv) in hc.items():
    byrow[u] += 1
    mult[(u, k)] += 1
    mind.setdefault(u, []).append(md)
print("induced cycles:", len(reps), "distinct H-cycles:", len(hc))
for u in sorted(byrow):
    print("row", u, ": distinct H-cycles", byrow[u], "| induced cycles per H-cycle:", {k: c for (uu, k), c in mult.items() if uu == u},
          "| least degree of f: min", min(mind[u]), "max", max(mind[u]), "| bound 2^k-2 =", u - 2)
