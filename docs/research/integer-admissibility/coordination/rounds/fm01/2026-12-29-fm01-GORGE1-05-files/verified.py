"""Exact lower counts for plus-one pairs. Python 3, integer arithmetic only."""
import sys
import time
import resource
from collections import defaultdict

start = time.monotonic()
WIDTH = 128
MASK = (1 << WIDTH) - 1


def direct(n):
    hits = defaultdict(int)
    for x in range(1 << n):
        y = x + 1
        u = v = 0
        for _ in range(n):
            u += x % 2
            v += y % 2
            x = (3*x+1)//2 if x % 2 else x//2
            y = (3*y+1)//2 if y % 2 else y//2
            gap = v - u
            z = 3**max(0, -gap)*y - 3**max(0, gap)*x
            if abs(gap) > 6 or abs(z) > 512 or (gap, z) == (0, 0):
                break
        else:
            hits[v-u, y*3**max(0, u-v)-x*3**max(0, v-u)] += 1 << (WIDTH*min(u, v))
    return hits


def step(g, z, e):
    f = (z + e) % 2
    u, v = max(0, -g) + e, max(0, g) + f
    h, c = v-u, min(u, v)
    new = 3**(e+f-c)*z + 3**(u-c)*f - 3**(v-c)*e
    assert new % 2 == 0
    return h, new//2, c


counts = {(0, 1): 1}
print("n,weight,keep,reverse")
for n in range(126):
    assert time.monotonic() - start < 1650
    if n <= 12:
        truth = direct(n)
        assert truth == counts, (n, set(truth.items()) ^ set(counts.items()))
    if n <= 12 or n % 20 == 0 or n >= 124:
        print(n, "states", len(counts), "rss", resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
              "ms", int((time.monotonic()-start)*1000), file=sys.stderr)
        for w in range(n+1):
            if n > 12 and not 5*n <= 10*w <= 7*n:
                continue
            vals = [(counts.get((0, sign), 0) >> (WIDTH*w)) & MASK for sign in (1, -1)]
            print(n, w, *vals, sep=",")
            if n >= 124 and w in (78, 79):
                print(n, w, vals, "tests", [(a**5 > 2**(4*n), a**5 > 2**(3*n))
                                            for a in vals], file=sys.stderr)
    if n == 125:
        break
    dest = defaultdict(int)
    for (g, z), poly in counts.items():
        for e in (0, 1):
            h, a, c = step(g, z, e)
            if abs(h) <= 6 and abs(a) <= 512 and (h or a):
                dest[h, a] += poly << (WIDTH*c)
    # Each word has one successor per digit. No coefficient can exceed 2^(n+1).
    assert sum(dest.values()) % MASK <= 2**(n+1)
    counts = dest
