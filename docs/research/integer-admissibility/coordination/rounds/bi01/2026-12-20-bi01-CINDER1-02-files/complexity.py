"""complexity.py -- BI01 CINDER1/02, run W6.  Block complexity of the parity word of one orbit.

A block of m parities of the orbit of M(n) = ceil(3n/2) starting at x_n is the same thing as the
residue of x_n modulo 2^m, so P(m) = number of distinct blocks of length m = number of residue
classes modulo 2^m that the orbit visits.  For a start x_0 and the first N orbit points this prints,
for m = 1..40: P_N(m); r(m), the least n such that the block at n repeats an earlier block (so the
first r(m) blocks are distinct); and for m <= 18 the time by which every class modulo 2^m has been
visited, if it has.  Control: the carry-free map A -> xA + A + floor(A/x) on F_2[x].

Usage: python3 complexity.py KIND START N outfile      KIND = int or poly
"""
import sys

import numpy as np

KIND, START, N = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
WMAX = 40

par = np.zeros(N + WMAX, dtype=np.uint8)
x = START
for i in range(N + WMAX):
    par[i] = x & 1
    if KIND == "int":
        x = x + (x >> 1) + (x & 1)
    else:
        x = (x << 1) ^ x ^ (x >> 1)

codes = np.zeros(N, dtype=np.uint64)
for j in range(WMAX):
    codes |= par[j : j + N].astype(np.uint64) << np.uint64(j)

with open(sys.argv[4], "w") as out:
    out.write(f"# kind {KIND} start {START} points {N}\n# m P_N(m) r(m) cover_time\n")
    for m in range(1, WMAX + 1):
        vals = codes & np.uint64((1 << m) - 1)
        order = np.argsort(vals, kind="stable")
        sv = vals[order]
        same = sv[1:] == sv[:-1]
        newgroup = np.concatenate(([True], ~same))
        p = int(newgroup.sum())
        # second occurrence of each value: positions where the previous sorted entry is equal and
        # the one before it (if any) is different
        second = same & newgroup[:-1]
        r = int(order[1:][second].min()) if second.any() else -1
        cover = int(order[newgroup].max()) if (m <= 18 and p == 1 << m) else -1
        out.write(f"{m} {p} {r} {cover}\n")
