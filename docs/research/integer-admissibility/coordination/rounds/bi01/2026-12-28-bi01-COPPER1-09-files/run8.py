# BI01 COPPER1/09 run 8: second implementation for the seed of length 256 found in run 5 (control, y = 1+x).
g = 0x135f; K = 8; q = 256
lifts = [0x8, 0x1357, 0x24e, 0x1111, 0x99e1, 0x8abe, 0xaab9, 0xb9e6]
assert sorted(lifts) == sorted(r ^ g for r in lifts)
G = 0
for i, R in enumerate(lifts):
    w = g | (R << 16)
    for n in range(32):
        if (w >> n) & 1: G |= 1 << (K * n + i)
Mq = (1 << q) - 1
P = G; W = []
for t in range(q):
    W.append(bin(P).count("1")); P = (P ^ (P << 1)) & Mq
print("seed (hex, bit n = coefficient of x^n):", "%064x" % G)
print("unit:", G & 1, "| period closed:", P == G, "| weight of the seed:", W[0])
print("maximum over all 256 rows:", max(W), "first at t =", W.index(max(W)), "| rows at the maximum:", [t for t in range(q) if W[t] == max(W)], "| q/2 =", q // 2)
print("critical rows t = 8u:", [W[8 * u] for u in range(32)])
print("largest row with t not a multiple of 8:", max(W[t] for t in range(q) if t % 8))
# independent route: coefficient of x^n in (1+x)^t G is the sum of G_k with (n-k) a submask of t
def row(t): return sum(1 for n in range(q) if sum(((G >> k) & 1) for k in range(n + 1) if ((n - k) & t) == (n - k)) & 1)
print("binomial-coefficient route agrees on rows 0, 8, 37, 104, 255:", all(row(t) == W[t] for t in (0, 8, 37, 104, 255)))
