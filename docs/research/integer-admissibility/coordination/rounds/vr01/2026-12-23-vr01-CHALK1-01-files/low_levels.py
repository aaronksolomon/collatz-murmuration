"""Conjecture B of VEGA1/04 s.7 on the low levels 2..29 (23..29 never computed, VEGA1/05). CHALK1, VR01."""
from math import log
from level import ceil_log, chain, pieces

for l in range(2, 30):
    n = 1 << (l - 1)
    h = ceil_log(3, n)
    w = max((d for d, _, _ in pieces(l, 3, 1, 10**9)), default=0)
    lo, hi = h - 3 - log(log(l)) / log(3), h + 2 + 2 * log(l) / log(3)
    wb = max(chain(x, n, 3, 1)[0] for x in range(n, 2 * n)) if l <= 22 else "-"
    print(f"level {l} h {h} w {w} brute {wb} window [{lo:.2f}, {hi:.2f}] inside {lo <= w <= hi}", flush=True)
