"""Run M2: first visit / return to displacement -1 versus equal-weight fusion, 3x+1, pairs (x, x+a), a = +1, -1."""
import numpy as np

N = 26


def run(a: int) -> None:
    base = np.int64(1) << N
    x = np.arange(base, 2 * base, dtype=np.int64)
    y = x + a
    w = np.zeros(x.size, dtype=np.int16)
    done_visit = np.zeros(x.size, dtype=bool)
    done_fuse = np.zeros(x.size, dtype=bool)
    for n in range(1, N + 1):
        ox = x & 1
        oy = y & 1
        x = np.where(ox == 1, (3 * x + 1) >> 1, x >> 1)
        y = np.where(oy == 1, (3 * y + 1) >> 1, y >> 1)
        w += (oy - ox).astype(np.int16)
        eq = w == 0
        d = y - x
        live = ~done_visit & ~done_fuse
        done_visit |= live & eq & (d == -1)
        done_fuse |= live & eq & (d == 0)
        V = np.count_nonzero(done_visit) / float(base)
        F = np.count_nonzero(done_fuse) / float(base)
        print(f"a={a:+d} n={n} V={V:.6f} F={F:.6f} open={1 - V - F:.6f}", flush=True)


run(1)
run(-1)
