"""Run M1: equal-weight visits of (x, x+a) to -1 and +1 under 3x+1, and fusion by N."""
import sys
import numpy as np


def run(a: int, N: int) -> None:
    base = np.int64(1) << N
    x = np.arange(base, 2 * base, dtype=np.int64)   # one lift per class mod 2^N, kept positive
    y = x + a
    w = np.zeros(x.size, dtype=np.int16)            # weight(y) - weight(x)
    S_minus = 0.0
    S_plus = 0.0
    for n in range(1, N + 1):
        ox = x & 1
        oy = y & 1
        x = np.where(ox == 1, (3 * x + 1) >> 1, x >> 1)
        y = np.where(oy == 1, (3 * y + 1) >> 1, y >> 1)
        w += (oy - ox).astype(np.int16)
        eq = w == 0
        d = y - x
        hm = int(np.count_nonzero(eq & (d == -1)))
        hp = int(np.count_nonzero(eq & (d == 1)))
        S_minus += hm / float(base)
        S_plus += hp / float(base)
        if a == 1:
            fz = np.count_nonzero(eq & (d == 0)) / float(base)
            print(f"  n={n} Phi_n={fz:.6f} eqshare={np.count_nonzero(eq)/float(base):.6f}", flush=True)
    phi = np.count_nonzero((w == 0) & (y == x)) / float(x.size)
    print(f"a={a:+d} N={N} S_minus={S_minus:.6f} S_plus={S_plus:.6f} "
          f"Phi={phi:.6f} bound_minus={S_minus + 8 * (1 - phi):.6f}", flush=True)


if __name__ == "__main__":
    N_one = int(sys.argv[1])
    N_rest = int(sys.argv[2])
    run(1, N_one)
    for a in [-1, 2, -2, 3, -3, 5, -5, 7, -7, 15, -15]:
        run(a, N_rest)
