"""Run D: search for second-level families gamma * C^q + delta in the parameter sequence of the orbit of b."""
import sys
from collections import Counter

from f2 import M, deg, mul, power, show
from runB import closure

N = int(sys.argv[1])
states, order, edges, closed = closure((1, 0))
idx = {s: i for i, s in enumerate(order)}


def G(i: int, A: int) -> tuple[int, int]:
    t, u, e, q = edges[(order[i], A & 1)]
    return idx[t], mul(power(M, e), A >> 1) ^ q


def residue(A: int, gamma: int, q: int) -> int:
    dg = deg(gamma)
    d = deg(A)
    while d >= dg:
        if (A >> d) & 1 and (d - dg) % q == 0:
            A ^= gamma << (d - dg)
            # gamma * x^(d-dg) is gamma * (x^((d-dg)/q))^q
        d -= 1
    return A


gammas = [g for g in range(1, 256, 2)]
hits: Counter = Counter()
i, A = 0, 0b10
for k in range(1, N + 1):
    i, A = G(i, A)
    if deg(A) < 40:
        continue
    for q in (2, 4):
        for g in gammas:
            r = residue(A, g, q)
            if deg(r) <= 6:
                hits[(i, k % q, q, g, r)] += 1
print("blocks with deg A >= 40 examined; distinct small-residue keys:", len(hits))
for key, c in hits.most_common(60):
    if c < 20:
        break
    print(f"S{key[0]} k mod q = {key[1]} q={key[2]} gamma={show(key[3])} residue={show(key[4])}: {c}")
tot = Counter()
for key, c in hits.items():
    tot[(key[2], key[3])] += c
print("totals by (q, gamma):", [(q, show(g), c) for (q, g), c in tot.most_common(12)])
