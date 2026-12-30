"""Run M3: pair-state mass propagation for 3x+1, first visit/return to -1 versus equal-weight fusion."""
import sys
import time
from collections import defaultdict

HMAX = 20
ZMAX = 1 << 17


def step(h: int, z: int, s: int, e: int):
    f = (e + z) & 1
    if h == 0 and e == 1 and f == 0:
        z, s = -z, -s            # swap the two paths: now e = 0, f = 1
        e, f = 0, 1
    h2 = h + f - e
    z2 = (3 ** f * z + f - 3 ** h2 * e)
    assert z2 % 2 == 0
    return h2, z2 // 2, s


def run(a: int, nmax: int) -> None:
    states = {(0, a, 1): 1}       # integer masses; true mass = value / 2^n
    visit = fuse = undecided = 0  # integer masses at scale 2^n
    t0 = time.time()
    for n in range(1, nmax + 1):
        new = defaultdict(int)
        visit *= 2
        fuse *= 2
        undecided *= 2
        for (h, z, s), m in states.items():
            for e in (0, 1):
                h2, z2, s2 = step(h, z, s, e)
                if h2 == 0 and s2 * z2 == -1:
                    visit += m
                elif h2 == 0 and z2 == 0:
                    fuse += m
                elif h2 > HMAX or abs(z2) > ZMAX:
                    undecided += m
                else:
                    new[(h2, z2, s2)] += m
        states = new
        if n <= 30 or n % 25 == 0:
            sc = 2 ** n
            print(f"a={a:+d} n={n} V={visit / sc:.6f} F={fuse / sc:.6f} "
                  f"cut={undecided / sc:.6f} states={len(states)} t={time.time() - t0:.0f}s", flush=True)
        if time.time() - t0 > 170:
            print(f"a={a:+d} stopped at n={n} (time)", flush=True)
            break


run(1, int(sys.argv[1]))
run(-1, int(sys.argv[1]))
