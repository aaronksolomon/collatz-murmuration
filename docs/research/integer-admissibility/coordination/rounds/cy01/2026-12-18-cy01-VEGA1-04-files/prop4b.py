"""VEGA1/04 Run 6: Proposition 4 at m = 32, 48, 64, with v found by lifting instead of search."""

import itertools
import time

import prop4

T0 = time.time()
search_v = prop4.find_v


def lift_v(m, branch):
    res = 0
    for k in range(m):
        y = res + (3 << m)
        for _ in range(k):
            y = prop4.T(y)
        if (y & 1) != branch[k]:
            res += 1 << k
    for cmul in range(3):
        v = res + cmul * (1 << m)
        if v > 0 and v % 3:
            return v
    raise AssertionError


cnt = 0
for m in range(1, 11):
    for branch in itertools.product((0, 1), repeat=m):
        assert lift_v(m, list(branch)) == search_v(m, list(branch)), (m, branch)
        cnt += 1
print(f"lifted v = searched v for all {cnt} branch words with m <= 10: PASS", flush=True)
prop4.find_v = lift_v
for m in (32, 48, 64):
    P = -((-2 * 3 ** (m + 3)) // (1 << m))
    lead = [prop4.trits((1 << (m - s)) * P)[-1] for s in range(m)]
    branch = [0 if t == 1 else 1 for t in lead]
    for val in (0, 1):
        n, l = prop4.check(m, branch, [val] * m)
        print(f"m = {m}, branches opposite to the leading indicator, carry parity all {val}: PASS; n = {n}, n / m = {n / m:.1f}", flush=True)
print(f"wall time {time.time() - T0:.1f} s")
