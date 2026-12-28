# COBALT1 wave 2 run 7: the two half-word events on the integers, (B,M) = (2,3).
from itertools import combinations
from collections import Counter
for m, v in ((11, 7), (13, 8), (14, 9), (16, 10), (17, 11), (19, 12), (21, 13)):
    A, Q = 2 ** m, 3 ** v; F, G = abs(A - Q), A + Q
    cs = []
    for pos in combinations(range(m), v):
        c = 0
        for i in pos: c = 3 * c + 2 ** i
        cs.append(c)
    K = len(cs); s1 = sum(cs); s2 = sum(c * c for c in cs)
    mean_diff2 = (2 * K * s2 - 2 * s1 * s1) / K ** 2 / G ** 2     # mean of ((c_U - c_V)/G)^2 over ordered pairs
    mean_sum2 = (2 * K * s2 + 2 * s1 * s1) / K ** 2 / F ** 2
    # difference event
    byG = {}
    for c in cs: byG.setdefault(c % G, []).append(c)
    dq = Counter(); dp = 0
    for lst in byG.values():
        if len(lst) > 1:
            for x in lst:
                for y in lst:
                    if x != y: dp += 1; dq[abs(x - y) // G] += 1
    cntF = Counter(c % F for c in cs); sp = 0
    for c in cs: sp += cntF.get((-c) % F, 0)
    sq = Counter()
    if sp < 200000:
        byF = {}
        for c in cs: byF.setdefault(c % F, []).append(c)
        for c in cs:
            for y in byF.get((-c) % F, []): sq[(c + y) // F] += 1
    print("(m,v)=(%d,%d) K=%d F=%d G=%d | difference: pairs %d, uniform %.1f, ratio %.3f, mean xi^2 %.1f, quotients %s | sum: pairs %d, uniform %.1f, ratio %.3f, mean xi^2 %.3g, least quotients %s" % (
        m, v, K, F, G, dp, K * K / G, dp * G / K / K, mean_diff2, sorted(dq.items())[:6], sp, K * K / F, sp * F / K / K, mean_sum2, sorted(sq.items())[:4]))
