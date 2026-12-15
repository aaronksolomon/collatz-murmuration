"""Run E: trapped pairs (never take the loop at S0) by level Psi, and those of entry form (S0, m*C)."""
import sys

from f2 import M, deg, divmod2, mul, power, show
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


def G(i: int, A: int) -> tuple[int, int, bool]:
    a = A & 1
    j, e, q = TAB[(i, a)]
    B = A >> 1
    if e:
        B = B ^ (B << 1) ^ (B << 2)
    return j, B ^ q, (i == 0 and a == 0)


status: dict[tuple[int, int], int] = {}  # 1 trapped, 0 escapes
rows = {}
cycles = {}
for d in range(1, D + 1):
    for A in range(1 << d, 1 << (d + 1)):
        for i in range(6):
            x = (i, A)
            if x in status:
                continue
            path = []
            onpath = set()
            res = None
            while True:
                if x in status:
                    res = status[x]
                    break
                if x in onpath:
                    res = 1
                    c = x[1].bit_length() - 1 - PHI[x[0]]
                    k = path.index(x)
                    cycles.setdefault(c, []).append(len(path) - k)
                    break
                onpath.add(x)
                path.append(x)
                j, B, loop = G(*x)
                if loop:
                    res = 0
                    break
                x = (j, B)
            for y in path:
                status[y] = res
for (i, A), r in status.items():
    d = A.bit_length() - 1
    if d < 1 or d > D:
        continue
    c = d - PHI[i]
    row = rows.setdefault(c, [0, 0, 0, 0])
    row[0] += 1
    row[1] += r
    if i == 0 and divmod2(A, M)[1] == 0:
        row[2] += 1
        row[3] += r
print("level Psi | pairs | trapped | entry-form pairs (S0, m*C) | trapped among them | G-periods of cycles at this level")
for c in sorted(rows):
    if c > D - 1:
        continue
    print(c, rows[c], sorted(cycles.get(c, [])))
