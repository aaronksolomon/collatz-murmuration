# BI01 COPPER1/07 run 6.  Proof check of Lemma 3 (the history of a birth) and of the count of changes in one period.
# If a run with top v, bottom g and residue s is born at row b of the orbit of an odd seed, then for 1 <= j <= b the
# digits of row b-j at the places i = v-1, v-2, ..., g are the digits number 1, 2, ..., v-g after the binary point of
# rho/3^j, where rho = ((3^j * (row b-j mod 2^(v+1)) - s) / 2^v) mod 3^j is prime to 3.
import random
random.seed(20261228)
def e(n, i): return ((n >> i) & 1) ^ (((n >> (i - 1)) & 1) if i > 0 else 0)
def runs(n):
    L = n.bit_length(); out = {}; i = 1
    while i < L:
        if e(n, i) == 0:
            g = i
            while e(n, i) == 0: i += 1
            out[i] = g
        else: i += 1
    return out
seeds = [1, 5, 7, 11, 13, 17, 85, 341]
for a in (9, 17, 33, 65): seeds += [(1 << a) + 1, (1 << a) - 1, ((1 << a) + 1) // 3]
for a in (27, 81): seeds.append(((1 << a) + 1) // 27)
for bits in list(range(2, 97)) * 2: seeds.append(random.getrandbits(bits) | 1 | (1 << (bits - 1)))
births = checks = fails = notunit = 0; M = 36
for N in seeds:
    rows = [N * 3 ** t for t in range(M)]; R = [runs(x) for x in rows]
    for b in range(1, M):
        for v, g in R[b].items():
            if v in R[b - 1]: continue
            births += 1
            s = (rows[b] % (1 << (v + 1))) - (1 << v)
            for j in range(1, min(b, 14) + 1):
                y = rows[b - j] % (1 << (v + 1)); num = 3 ** j * y - s
                if num % (1 << v): fails += 1; continue
                rho = (num >> v) % 3 ** j
                if rho % 3 == 0: notunit += 1
                for i in range(g, v):
                    checks += 1
                    if (y >> i) & 1 != (rho << (v - i)) // 3 ** j & 1: fails += 1
print(f"# run6: seeds {len(seeds)}, rows < {M}; births {births}; digit comparisons {checks}; failures {fails}; rho divisible by 3: {notunit}")
print("# j  period 2*3^(j-1)  changes in one period of 1/3^j  3^(j-1)+(-1)^(j-1)  longest run of equal digits in the period  floor(theta j)+1")
import math
for j in range(1, 13):
    P = 2 * 3 ** (j - 1); m = 3 ** j; u = 1; d = []
    for _ in range(P):
        u = 2 * u; d.append(u // m); u %= m
    ch = sum(d[i] != d[i - 1] for i in range(P))
    best = cur = 1
    dd = d + d
    for i in range(1, len(dd)):
        cur = cur + 1 if dd[i] == dd[i - 1] else 1; best = max(best, cur)
    print(j, P, ch, 3 ** (j - 1) + (-1) ** (j - 1), best, math.floor(math.log2(3) * j) + 1)
