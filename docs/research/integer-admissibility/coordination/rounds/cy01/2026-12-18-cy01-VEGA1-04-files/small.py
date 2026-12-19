"""VEGA1/04 Run 7: (a) Tremblay's node rule against the level table, (b) native cycles in low levels, (c) the mean of VEGA1/03 section 1.5."""

import math
import time

T0 = time.time()

# (a)
lo, hi = (0, 1), (1, 0)  # lambda < 1, lambda > 1
nodes = {lo, hi}
while True:
    k1, k2 = lo[0] + hi[0], lo[1] + hi[1]
    if k1 > 40000:
        break
    nodes.add((k1, k2))
    if 3**k1 < 2 ** (k1 + k2):  # (3/2)^k1 / 2^k2 < 1
        lo = (k1, k2)
    else:
        hi = (k1, k2)
V03 = [(2, 1), (7, 4), (12, 7), (53, 31), (94, 55), (253, 148), (412, 241), (665, 389), (971, 568)] + [(665, 389)] * 5 + [(15601, 9126)] * 2 + [(31867, 18641)]
table = []
for ell in range(2, 23):
    N = 1 << (ell - 1)
    seen = {}
    n, t = N, 0
    kap = []
    while n not in seen:
        seen[n] = t
        v = 3 * n + 1
        k = 1 if v >= 4 * N else 0
        kap.append(k)
        n = v >> (1 + k)
        assert N <= n < 2 * N
        t += 1
    q = t - seen[n]
    p = sum(kap[seen[n]:])
    table.append((ell, q, p))
print("(a) level table (ell, q, p):", table)
tail = [(q, p) for _, q, p in table][-len(V03):]
print("    last", len(V03), "rows equal the table of VEGA1/03:", tail == V03, "; first of them is level", table[-len(V03)][0])
# Tremblay's k1 is the number of odd steps, k2 the number of further halvings: (k1, k2) = (q, p)
missing = sorted({(q, p) for _, q, p in table if (q, p) not in nodes})
print("    pairs (q, p) not among Tremblay's pairs:", missing)
print("    (15601, 9126) among them:", (15601, 9126) in nodes, "; k =", 15601 + 9126)

# (b)
def block(x, N, M, c, e0):
    if not x & 1:
        return None
    v = M * x + c
    k = e0 + (1 if v >= (1 << (e0 + 1)) * N else 0)
    if v <= 0 or v & ((1 << k) - 1):
        return None
    y = v >> k
    return y if N <= y < 2 * N else None

for M, c in ((3, 1), (3, -1), (3, 5), (3, 7), (5, 1)):
    e0 = M.bit_length() - 1
    found = []
    for ell in range(1, 17):
        N = 1 << (ell - 1)
        nxt = {}
        for x in range(N, 2 * N):
            y = block(x, N, M, c, e0)
            if y is not None:
                nxt[x] = y
        done = set()
        for x in nxt:
            path, y = [], x
            while y in nxt and y not in path and y not in done:
                path.append(y)
                y = nxt[y]
            if y in path:
                cyc = path[path.index(y):]
                found.append((ell, cyc))
            done.update(path)
    print(f"(b) (M, c) = ({M}, {c}): native cycles in levels 1..16: {found}")

# (c)
for c in (-1, 1, 3, 5):
    row = []
    for ell in range(10, 19):
        N = 1 << (ell - 1)
        num = den = 0.0
        for n in range(N, 2 * N):
            k = 1 if 3 * n + c >= 4 * N else 0
            k1 = 1 if 3 * n + 1 >= 4 * N else 0
            a = (3 * n + c) >> (1 + k)
            num += (math.log2((3 * n + 1) / (1 << (1 + k1))) - math.log2(a)) / n
            den += 1.0 / n
        E = num / den
        row.append((ell, round(N * E, 4)) if c != 1 else (ell, round(N * E, 5), round(N * N * E, 3)))
    print(f"(c) c = {c}: (ell, N E{', N^2 E' if c == 1 else ''}): {row}; predicted limit of N E: {-(c - 1) / (6 * math.log(2) ** 2):.4f}")
print(f"wall time {time.time() - T0:.1f} s")
