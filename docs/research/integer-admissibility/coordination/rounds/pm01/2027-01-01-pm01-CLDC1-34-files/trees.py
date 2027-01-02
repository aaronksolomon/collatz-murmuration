"""Leaf counts of the pruned inverse trees of the shortcut map T(n) = n/2 or (3n+1)/2.

A node a (not divisible by 3) has the child 2a and, when a = 2 mod 3 and (2a-1)/3 is
not divisible by 3, the child (2a-1)/3.  The number N_k(a) of nodes at depth k depends
only on a modulo 3^(k+1).  For each depth: the mean, the standard deviation, and the
least and greatest counts over the residues prime to 3, with the first residues that
attain them.  Usage: trees.py KMAX
"""
import sys
import numpy as np

kmax = int(sys.argv[1])
prev = np.array([0, 1, 1], dtype=np.int64)          # N_0 on the residues modulo 3
for k in range(1, kmax + 1):
    m = 3 ** (k + 1)
    a = np.arange(m, dtype=np.int64)
    cur = prev[(2 * a) % (m // 3)].copy()
    two = a % 3 == 2
    b = (2 * a[two] - 1) // 3
    cur[two] += prev[b % (m // 3)]                   # zero where b is divisible by 3
    cur[a % 3 == 0] = 0
    units = cur[a % 3 != 0]
    lo, hi, mean = int(units.min()), int(units.max()), units.mean()
    amin = a[(cur == lo) & (a % 3 != 0)]
    amax = a[cur == hi]
    print(f"k={k:2d} mean={mean:9.4f} sd/mean={units.std() / mean:.4f} "
          f"min={lo:4d} ({lo / mean:.3f}) on {len(amin):5d} residues, first {list(map(int, amin[:3]))} | "
          f"max={hi:4d} ({hi / mean:.3f}) on {len(amax):3d}, first {list(map(int, amax[:3]))}")
    prev = cur
