"""Run R: group closed coset systems by their root return map on odd parameters."""
from collections import defaultdict

from coset import System
from f2 import M, divmod2

DMAX = 9


def ret(S, A, cap=400):
    s, n = S.step(0, A)[0], 1
    A = S.step(0, A)[1]
    while s != 0:
        if n >= cap or A.bit_length() > 200:
            return None
        s, A = S.step(s, A)
        n += 1
    return (A, n)


groups = defaultdict(list)
groups_t = defaultdict(list)
info = {}
for q in (2, 4, 8):
    for K0 in range(1, 256, 2):
        if divmod2(K0, M)[1] == 0:
            continue
        for j0 in range(q):
            S = System(K0, j0, q)
            if not S.closed:
                continue
            vals = []
            for A in range(3, 1 << (DMAX + 1), 2):
                vals.append(ret(S, A))
            key = tuple(None if v is None else v[0] for v in vals)
            groups[key].append((K0, j0, q))
            groups_t[tuple(vals)].append((K0, j0, q))
            info[(K0, j0, q)] = (len(S.states), S.potential(1) is not None, sum(v is None for v in vals))
print("systems:", len(info), "| distinct return maps:", len(groups), "| distinct maps with block counts:", len(groups_t))
big = sorted(groups.values(), key=lambda g: -len(g))
for g in big[:14]:
    pot = sorted({info[x][1] for x in g})
    print(len(g), "systems, potential:", pot, "no-return counts:", sorted({info[x][2] for x in g}), "members (K0,j0,q):", g[:14])
for name, sysid in (("base 35", (13, 1, 4)), ("base 7", (1, 1, 4)), ("base 107", (1, 3, 4)), ("base 11 q=4", (11, 0, 4)), ("base 11 q=8", (11, 0, 8)),
                    ("H itself q=4", (1, 0, 4)), ("H itself q=2", (1, 0, 2))):
    for g in groups.values():
        if sysid in g:
            print(name, sysid, "states/potential/no-return:", info[sysid], "| group size", len(g), "| same-time group:",
                  [len(h) for h in groups_t.values() if sysid in h], "| members:", g[:10])
