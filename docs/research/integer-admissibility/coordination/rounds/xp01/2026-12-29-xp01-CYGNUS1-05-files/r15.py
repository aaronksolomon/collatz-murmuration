import itertools
import sys
import time
sys.path.insert(0, ".")
from towerlib import make_step as tower_step, norm as tnorm
from census import SYSTEMS, make_step as quartic_step
from ok import norm as qnorm

STEPS, CAP = 10 ** 5, 10 ** 60


def census(name, step, norm, Rmax):
    cycles = {}
    print("##", name, flush=True)
    for R in range(1, Rmax + 1):
        t0 = time.time()
        f = {"cycle": 0, "escape": 0, "undecided": 0}
        new = 0
        for z0 in itertools.product(range(-R, R + 1), repeat=4):
            if not any(z0) or max(abs(v) for v in z0) != R:
                continue
            z, seen, t, fate = z0, {}, 0, "undecided"
            while t < STEPS:
                if z in seen:
                    fate = "cycle"
                    break
                if max(abs(v) for v in z) > CAP:
                    fate = "escape"
                    break
                seen[z] = t
                z = step(z)[0]
                t += 1
            f[fate] += 1
            if fate == "cycle":
                cyc, y = [], z
                while True:
                    cyc.append(y)
                    y = step(y)[0]
                    if y == z:
                        break
                key = min(cyc)
                if key not in cycles:
                    cycles[key] = (R, len(cyc))
                    new += 1
        n = sum(f.values())
        print(f"  shell R={R}: starts {n}, periodic {f['cycle']}, escaped {f['escape']}, undecided {f['undecided']}, "
              f"non-periodic share {(n - f['cycle']) / n:.4f}, new cycles {new}, cumulative {len(cycles)}, {time.time() - t0:.0f} s", flush=True)
    lens = sorted(v[1] for v in cycles.values())
    print(f"  cycle lengths: {lens[:40]}{' ...' if len(lens) > 40 else ''}; longest {max(lens) if lens else None}", flush=True)


T0 = time.time()
for s in (1, -1):
    census(f"tower mu={'+' if s > 0 else '-'}conj(tau)", tower_step(s), tnorm, 6)
for name, mu in SYSTEMS[:2]:
    if time.time() - T0 > 1300:
        print("control skipped by the time limit")
        break
    census("control " + name, quartic_step(mu), qnorm, 4)
print("total", round(time.time() - T0))
