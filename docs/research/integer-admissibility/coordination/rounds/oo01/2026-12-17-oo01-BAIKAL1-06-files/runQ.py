"""Run Q: census of closed coset systems for m = x^2+x+1."""
from coset import System
from f2 import M, deg, divmod2, show

for K0, j0, q, want in ((13, 1, 4, 6), (1, 1, 4, 4), (1, 3, 4, 5), (11, 0, 4, 8), (1, 0, 1, 1)):
    S = System(K0, j0, q)
    print("check", K0, j0, q, "states", len(S.states), "expected", want, "closed", S.closed,
          "lower potential", S.potential(1) is not None, "upper", S.potential(-1) is not None)
print("q | j0 | K0 (mask) | states | lower potential | upper potential")
tot = {}
for q in (1, 2, 4, 8):
    for K0 in range(1, 256, 2):
        if divmod2(K0, M)[1] == 0:
            continue
        for j0 in range(q):
            S = System(K0, j0, q)
            key = (q, S.closed)
            tot[key] = tot.get(key, 0) + 1
            if S.closed:
                lo, up = S.potential(1) is not None, S.potential(-1) is not None
                print(q, j0, K0, len(S.states), "L" if lo else "-", "U" if up else "-")
                k2 = (q, "closed", lo, up)
                tot[k2] = tot.get(k2, 0) + 1
print("totals:", sorted(tot.items(), key=str))
