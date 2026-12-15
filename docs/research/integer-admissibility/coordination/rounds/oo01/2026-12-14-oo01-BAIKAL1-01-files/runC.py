"""Run C: exhaustive checks of the transducer, the potential, and cycles inside the six cosets."""
from f2 import B as B_POLY
from f2 import M, deg, fourth, mul, power, show, step_h, to_h
from runB import ALPHA, closure, transition

states, order, edges, closed = closure((1, 0))
assert closed and len(order) == 6
PHI = [0, 1, 0, 1, 0, -1]
idx = {s: i for i, s in enumerate(order)}


def G(i: int, A: int) -> tuple[int, int, int]:
    s = order[i]
    a = A & 1
    t, u, e, q = edges[(s, a)]
    return idx[t], mul(power(M, e), A >> 1) ^ q, u


def point(i: int, A: int) -> int:
    s = order[i]
    return mul(ALPHA[s[0]], fourth(A)) ^ s[1]


# (4) table
print("== twelve transitions ==")
for i, s in enumerate(order):
    for a in (0, 1):
        c = s[1] ^ (ALPHA[s[0]] if a else 0)
        path = [c]
        word = ""
        for _ in range(4):
            c, p = step_h(c)
            path.append(c)
            word += str(p)
        t, u, e, q = edges[(s, a)]
        print(f"S{i} a={a} word(odd=1)={word} u={u} e={e} B={show(q)} -> S{idx[t]}")
        print("     " + "  ->  ".join(show(p) for p in path))

# (1), (2)
D = 13
bad1 = bad2 = 0
for i in range(6):
    for A in range(1 << (D + 1)):
        h = point(i, A)
        for _ in range(4):
            h, _ = step_h(h)
        i2, A2, _ = G(i, A)
        if h != point(i2, A2):
            bad1 += 1
        if deg(A) >= 1:
            d = (deg(A2) - PHI[i2]) - (deg(A) - PHI[i])
            want = 1 if (i == 0 and A & 1 == 0) else 0
            if d != want:
                bad2 += 1
print("== exhaustive, deg A <=", D, ": transition failures", bad1, "potential failures", bad2)

# (3) periodic points of G with deg A <= D
print("== periodic (S, A) ==")
seen = {}
cycles = []
for i in range(6):
    for A in range(1 << 11):
        x = (i, A)
        path = []
        pos = {}
        while x not in seen and x not in pos and deg(x[1]) <= 40:
            pos[x] = len(path)
            path.append(x)
            i2, A2, _ = G(*x)
            x = (i2, A2)
        if x in pos:
            cyc = path[pos[x]:]
            cycles.append(cyc)
            for y in path:
                seen[y] = len(cycles) - 1
        else:
            tag = seen.get(x, -1)
            for y in path:
                seen[y] = tag
for cyc in cycles:
    psi = sorted({deg(A) - PHI[i] for i, A in cyc if A})
    hs = [point(i, A) for i, A in cyc]
    u = 0
    h = hs[0]
    n = 0
    while True:
        h, p = step_h(h)
        u += p
        n += 1
        if h == hs[0]:
            break
    print(f"G-period {len(cyc)}, H-period {n}, u={u}, Psi={psi}, points:", [(f"S{i}", show(A)) for i, A in cyc][:6])
fate = {}
for (i, A), tag in seen.items():
    if deg(A) <= 10:
        fate[tag] = fate.get(tag, 0) + 1
print("fates of (S,A), deg A <= 10 (cycle index or -1 = left degree 40):", fate)

# (5) orbit of b
h = to_h(B_POLY)
h, _ = step_h(h)
i, A = 0, 0b10
assert h == point(i, A)
mind = 10**9
hits = []
for k in range(1, 50001):
    if i == 0 and A & 1 == 0 and len(hits) < 40:
        hits.append(k - 1)
    i, A, _ = G(i, A)
    mind = min(mind, deg(point(i, A)))
print("deg h_1 =", deg(point(0, 0b10)), "; least deg h_{1+4k}, 1<=k<=50000:", mind)
print("blocks with S0 and A(0)=0:", hits)
print("after 50000 blocks: deg A =", deg(A), "state", i)
