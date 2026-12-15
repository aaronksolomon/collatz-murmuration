"""Run F: tails of the cycles inside each level of the induced map."""
import sys
from collections import Counter

from f2 import M, divmod2, show
from runB import closure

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


for c in range(0, D):
    pts = [(i, A) for i in range(6) if c + PHI[i] >= 1 for A in range(1 << (c + PHI[i]), 1 << (c + PHI[i] + 1))]
    nxt = {}
    for p in pts:
        q, loop = G(*p)
        nxt[p] = None if loop else q
    # trapped: iterate removal of points leading to None
    dist = {}
    trapped = set(p for p in pts if nxt[p] is not None)
    changed = True
    while changed:
        changed = False
        for p in list(trapped):
            if nxt[p] not in trapped:
                trapped.discard(p)
                changed = True
    if not trapped:
        print(c, "no trapped pairs")
        continue
    # cycle points: those in the eventual image
    cyc = set(trapped)
    while True:
        img = set(nxt[p] for p in cyc)
        if img == cyc:
            break
        cyc = img
    preds = {}
    for p in trapped:
        preds.setdefault(nxt[p], []).append(p)
    tail = trapped - cyc
    distc = Counter()
    for p in tail:
        d, q = 0, p
        while q not in cyc:
            q = nxt[q]
            d += 1
        distc[d] += 1
    starts = [p for p in tail if not any(r in tail for r in preds.get(p, []))]
    res = Counter((f"S{i}", show(divmod2(A, M)[1])) for i, A in starts)
    entry = sum(1 for i, A in trapped if i == 0 and divmod2(A, M)[1] == 0)
    print(c, "trapped", len(trapped), "on cycles", len(cyc), "tail", len(tail), "distance to cycle:", dict(sorted(distc.items())),
          "| tail starts by (state, A mod m):", dict(res), "| entry-form trapped:", entry)
