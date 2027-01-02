"""Basins of the shortcut map of 3x-1, and where in the binary digits the basin is decided.

The map: x -> x/2 for even x, (3x-1)/2 for odd x. Its known cycles have least elements 1, 5, 17.
For every n in the band [2^L, 2^(L+1)) the program finds the cycle that the orbit enters.
For each level r it cuts the band into 2^r equal blocks and prints, for each cycle, the mean
over blocks of p(B)(1-p(B)), where p(B) is the share of the block that enters the cycle,
divided by its value at r = 0. For colours drawn independently that ratio is 1 - 2^(r-L).

Usage, from this directory: python3 basins.py 16 19 22
"""

import sys

import numpy as np

LEAST: tuple[int, ...] = (1, 5, 17)
SMALL_LIMIT: int = 136


def small_table() -> np.ndarray:
    """The cycle entered from each start up to SMALL_LIMIT, by direct iteration."""
    table = np.zeros(SMALL_LIMIT + 1, dtype=np.int8)
    for start in range(1, SMALL_LIMIT + 1):
        x: int = start
        while x not in LEAST:
            x = (3 * x - 1) // 2 if x % 2 else x // 2
        table[start] = LEAST.index(x)
    return table


def band_fates(level: int, table: np.ndarray) -> np.ndarray:
    """Index in LEAST of the cycle entered from each n in [2^level, 2^(level+1))."""
    x = np.arange(2**level, 2 ** (level + 1), dtype=np.int64)
    fate = np.full(len(x), -1, dtype=np.int8)
    idx = np.arange(len(x))
    steps: int = 0
    while len(idx):
        v = x[idx]
        v = np.where((v & 1) == 1, (3 * v - 1) >> 1, v >> 1)
        x[idx] = v
        done = v <= SMALL_LIMIT
        fate[idx[done]] = table[v[done]]
        idx = idx[~done]
        steps += 1
    print(f"band 2^{level}: {len(x)} starts, all decided within {steps} steps")
    return fate


def profile(level: int, fate: np.ndarray) -> None:
    shares: list[float] = [float((fate == c).mean()) for c in range(len(LEAST))]
    print("  shares entering the cycles of 1, 5, 17: " + ", ".join(f"{s:.4f}" for s in shares))
    print("  level r, block size, V_r/V_0 for the cycles of 1, 5, 17, and for independent colours")
    for r in range(level + 1):
        size: int = 2 ** (level - r)
        row: list[str] = []
        for c in range(len(LEAST)):
            p = (fate == c).reshape(2**r, size).mean(axis=1)
            base: float = shares[c] * (1 - shares[c])
            row.append(f"{float((p * (1 - p)).mean()) / base:.3f}")
        print(f"  {r:3d} {size:8d}   " + "  ".join(row) + f"   {1 - 1 / size:.3f}")


def main() -> None:
    levels: list[int] = [int(a) for a in sys.argv[1:]] or [16, 19, 22]
    table = small_table()
    for level in levels:
        profile(level, band_fates(level, table))


if __name__ == "__main__":
    main()
