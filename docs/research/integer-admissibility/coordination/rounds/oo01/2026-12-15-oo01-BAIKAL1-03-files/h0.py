"""Run H0: first return at S0 from the Python table of BAIKAL1/01, for comparison with rd.c."""
import sys

sys.path.insert(0, "../2026-12-14-oo01-BAIKAL1-01-files")
from f2 import M, mul, power  # noqa: E402
from runB import closure  # noqa: E402

states, order, edges, closed = closure((1, 0))
idx = {s: i for i, s in enumerate(order)}
D = int(sys.argv[1])
for d in range(2, D + 1):
    for A0 in range((1 << d) | 1, 2 << d, 2):
        i, A, n = 0, A0, 0
        while True:
            t, u, e, q = edges[(order[i], A & 1)]
            A = mul(power(M, e), A >> 1) ^ q
            i = idx[t]
            n += 1
            if i == 0:
                break
        print(A0, A, n)
