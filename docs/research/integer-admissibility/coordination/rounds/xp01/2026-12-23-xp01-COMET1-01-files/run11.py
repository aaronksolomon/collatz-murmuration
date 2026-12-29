"""Run 11 (wave 3): translated pairs at a clock, F_2[x], B = x (GORGE1/04 22:09-22:11 event, characteristic 2).

For words U of length m and weight v, c_U = sum_{i: e_i=1} M^{w_i} x^i, w_i = number of 1s of U after position i
(GORGE1's recursion c <- M^e c + e B^i, read left to right).  N(t) = #{(U, V), U != V : c_U + c_V = t}.
Target t_q = (x^m + M^v) q.  Controls: (a) t_{q'} for 16 random q' of degree 4 or 5; (b) 16 uniformly random t of
the same degree as t_1.  Seeded, so reproducible.
"""
import random, sys, time
from itertools import combinations


def clmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def cpow(a, n):
    r = 1
    while n:
        if n & 1:
            r = clmul(r, a)
        a = clmul(a, a)
        n >>= 1
    return r


MULTS = {"1+x": 0b11, "1+x^2": 0b101, "1+x+x^2": 0b111, "1+x+x^3": 0b1011}
random.seed(20261228)
T0 = time.time()
rows = []
for name, M in MULTS.items():
    for m in range(8, 17):
        pw = [cpow(M, w) for w in range(m + 1)]
        for v in range(2, m - 1):
            cnt = {}
            for pos in combinations(range(m), v):
                c = 0
                for k, i in enumerate(pos):
                    c ^= pw[v - 1 - k] << i
                cnt[c] = cnt.get(c, 0) + 1

            def N(t):
                return sum(n * cnt.get(c ^ t, 0) for c, n in cnt.items())

            base = (1 << m) ^ pw[v]
            real = {q: N(clmul(base, q)) for q in (1, 0b10, 0b11, 0b111)}
            ca = [N(clmul(base, random.randrange(16, 64))) for _ in range(16)]
            dg = base.bit_length() - 1
            cb = [N((1 << dg) | random.randrange(1 << dg)) for _ in range(16)]
            ma, mb = sum(ca) / 16, sum(cb) / 16
            rows.append((name, m, v, real, ma, mb, len(cnt)))
            print(f"{name} m={m} v={v} distinct={len(cnt)} N(q=1,x,1+x,1+x+x^2)={[real[q] for q in (1, 2, 3, 7)]} "
                  f"ctrl_a={ma:.2f} ctrl_b={mb:.2f}")
            sys.stdout.flush()
print("== prediction test: pool m in 8..16, 2<=v<=m-2, ctrl_a mean >= 0.5")
for name in MULTS:
    pool = [r for r in rows if r[0] == name and r[4] >= 0.5]
    hit = sum(1 for r in pool if r[3][1] >= 2 * r[4])
    print(f"{name}: pool {len(pool)}, N(1) >= 2*ctrl_a in {hit} ({hit / max(len(pool), 1):.2f})")
print(f"wall {time.time() - T0:.1f}s")
