"""Step-to-step surprise of the tree count: z = (3 N_k(a) - 4 N_{k-1}(a)) / sqrt(2 N_{k-1}(a)).
Were the leaves independent and uniform modulo 9, z would have mean 0 and standard
deviation 1.  Printed: z at every fourth depth, then the root mean square and the
greatest |z| over the depths above 12.  Usage: innovation.py KMAX a ..."""
import sys, math
from collections import Counter
kmax = int(sys.argv[1])
for a in map(int, sys.argv[2:]):
    level = Counter({a: 1}); n_prev = 1; zs = []; row = []
    for k in range(1, kmax + 1):
        nxt = Counter()
        for v, c in level.items():
            nxt[2 * v] += c
            if v % 3 == 2:
                w = (2 * v - 1) // 3
                if w % 3:
                    nxt[w] += c
        level = nxt; n = sum(level.values())
        z = (3 * n - 4 * n_prev) / 3 / (math.sqrt(2 / 9) * math.sqrt(n_prev))
        if k > 12: zs.append(z)
        if k % 4 == 0: row.append(f"{z:+.2f}")
        n_prev = n
    rms = math.sqrt(sum(z * z for z in zs) / len(zs))
    print(f"a={a:3d} N_{kmax}={n_prev:9d} z every 4th k: {' '.join(row)} | rms(k>12)={rms:.2f} max|z|={max(map(abs, zs)):.2f}")
