# BI01 COPPER1/09 run 6: replication of GALENA1/06 22:23 (two lists for the eight masks) and 22:25 (seed of length 2048).
# Control, y = 1+x. Exact integers. No input from GALENA1's code, only from its prose.
g = 0x135f
masks = [0x444c, 0x1e1e, 0x132f, 0xa60e, 0xfe19, 0x1357, 0x5991, 0x1346]
M32 = (1 << 32) - 1
lifts = masks + [m ^ g for m in masks]
l = []; S = []                       # S[u][n] = sum over the 16 lifts of the sign at high position n, time u
for u in range(32):
    row = [0] * 16; low = None
    for R in lifts:
        x = g | (R << 16)
        for _ in range(u): x = (x ^ (x << 1)) & M32
        assert low is None or low == x & 0xffff
        low = x & 0xffff
        for n in range(16): row[n] += 1 - 2 * ((x >> (16 + n)) & 1)
    l.append(bin(low).count("1")); S.append(row)
assert all(l[u] == l[u + 16] and S[u] == S[u + 16] for u in range(16))
# signs are sums over 16 lifts, so b = S/16; lists are 8(...) = (128 - 16 l + S/2 ...) keep integers times 2
first = [16 * (16 - 2 * l[u]) + sum(S[u]) for u in range(16)]                       # = 16(16-2l_u+sum b), GALENA1 prints half
second = [16 * (16 - l[(u + 1) % 32]) - sum(max(abs(a), abs(b)) for a, b in zip(S[u], S[(u + 1) % 32])) for u in range(16)]
print("low weights l_u:", l[:16])
print("first list  x2 :", first)
print("second list x2 :", second)
G1 = [8, 10, 6, 16, 2, 2, 6, 16, 14, 2, 6, 4, 8, 4, 2, 4]
G2 = [28, 28, 18, 20, 2, 12, 30, 12, 18, 18, 32, 26, 14, 10, 18, 20]
print("first list agrees :", first == [2 * a for a in G1])
print("second list agrees:", second == [2 * a for a in G2])
print("b_{u,0} = 0 for all u:", all(S[u][0] == 0 for u in range(32)))
# the seed of 22:25
s = 1114; K = 64; q = 32 * K; G = 0; R_list = []
for i in range(K):
    s ^= (s << 13) & M32; s ^= s >> 17; s ^= (s << 5) & M32
    R = masks[s % 8] ^ (g if (s >> 3) & 1 else 0)
    R_list.append(R)
    w = g | (R << 16)
    for n in range(32):
        if (w >> n) & 1: G |= 1 << (K * n + i)
Mq = (1 << q) - 1
P = G; W = []
for t in range(q):
    W.append(bin(P).count("1")); P = (P ^ (P << 1)) & Mq
print("period closed:", P == G, "| unit:", G & 1)
mx = max(W); print("q =", q, "| maximum", mx, "first at t =", W.index(mx), "| q/2 =", q // 2)
print("critical rows (t = 64u):", [W[64 * u] for u in range(32)])
print("largest row with v != 0:", max(W[t] for t in range(q) if t % K))
print("largest W(t)+W(t+q/2):", max(W[t] + W[t + q // 2] for t in range(q // 2)), "| q =", q)
P = G; best_top = 0
for t in range(q):
    if (P >> (q - 1)) & 1: best_top = max(best_top, W[t])
    P = (P ^ (P << 1)) & Mq
print("largest weight on a row with top coefficient 1 (H1):", best_top)
print("lifts used:", " ".join("%x" % r for r in R_list))
