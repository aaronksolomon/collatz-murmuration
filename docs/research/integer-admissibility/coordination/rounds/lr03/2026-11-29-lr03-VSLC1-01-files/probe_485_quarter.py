"""Build the registered cover and independently check the native replay with eight-step blocks."""

import csv
import json
import sys
from fractions import Fraction
from math import log2
from pathlib import Path

import numpy as np

M = 1 << 485
D = M - 3**306
FLOOR = 2256663
HERE = Path.cwd()


def primary_cover() -> None:
    intervals = []
    with Path("../run-01/endpoints.csv").open() as source:
        for row in csv.DictReader(source):
            y = int(row["Y"])
            lo, hi = max(FLOOR, y + 1), 4 * M * y // (4 * M - D)
            if lo <= hi:
                intervals.append((lo, hi))
    merged = []
    for lo, hi in sorted(intervals):
        if merged and lo <= merged[-1][1] + 1:
            merged[-1][1] = max(hi, merged[-1][1])
        else:
            merged.append([lo, hi])
    if (len(intervals), len(merged), sum(b - a + 1 for a, b in merged)) != (2165, 1710, 6137423):
        raise ArithmeticError("primary cover")
    with Path("domain.tsv").open("x") as f:
        f.writelines(f"{a}\t{b}\n" for a, b in merged)


def independent_starts() -> np.ndarray:
    layer = set(range(3, 99832, 2))
    ends = set()
    for _ in range(485):
        layer = {((3 * x + 1) if x % 2 else x) // 2 for x in layer} - {1, 2}
        ends.update(layer)
        if not layer:
            break
    if len(ends) != 120804:
        raise ArithmeticError("reconstructed future cover")
    # Parameterize by the positive integer miss e=x-y.
    parts = []
    for y in ends:
        least = max(1, FLOOR - y)
        greatest = (D * y) // (4 * M - D)
        if least <= greatest:
            parts.append(np.arange(y + least, y + greatest + 1, dtype=np.uint64))
    return np.unique(np.concatenate(parts))


def block_table(bits: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    residues = np.arange(1 << bits, dtype=np.uint64)
    v = residues.copy()
    odds = np.zeros_like(v)
    for _ in range(bits):
        odd = v & 1
        v = (v + (2 * v + 1) * odd) >> 1
        odds += odd
    return 3**odds, v, odds


def block_replay(starts: np.ndarray, n: int) -> tuple[np.ndarray, np.ndarray]:
    # For x=2^k*q+r, T^k(x)=3^u*q+T^k(r). A state that hit 2 stays in {1,2}.
    v = starts.copy()
    odds = np.zeros_like(v)
    for k in (8, n % 8):
        if not k:
            continue
        factors, tails, counts = block_table(k)
        for _ in range(n // 8 if k == 8 else 1):
            q = v >> k
            if int(q.max()) > ((1 << 64) - 1 - int(tails.max())) // 3**k:
                raise ArithmeticError("block representation too narrow")
            r = v & ((1 << k) - 1)
            v = q * factors[r] + tails[r]
            odds += counts[r]
    return v, odds


def in_band(x: int, y: int, n: int, u: int) -> bool:
    return x > y and 4 * (1 << n) * (x - y) <= ((1 << n) - 3**u) * x


def witness(x: int, y: int) -> dict:
    v = x
    states = [v]
    for _ in range(485):
        v = (3 * v + 1) // 2 if v % 2 else v // 2
        states.append(v)
    word = "".join(str(z % 2) for z in states[:-1])
    root = Fraction(M * y - 3**306 * x, D)
    gap = abs(x - root)
    if min(states) <= 2 or v != y or word.count("1") != 306 or gap * 4 > x:
        raise ArithmeticError("witness failed")
    return dict(
        x=x,
        y=y,
        word=word,
        root=str(root),
        gap=str(gap),
        minimum=min(states),
        minimum_time=states.index(min(states)),
        alignment_bits=-log2(gap / x),
        normalized_endpoint_quality=log2(x / (x - y)) / log2(x),
    )


def verify() -> None:
    for x, n, end, u in [(41, 62, 40, 39), (11750041759, 485, 11738036600, 306)]:
        v, c = block_replay(np.array([x], dtype=np.uint64), n)
        if (int(v[0]), int(c[0])) != (end, u) or in_band(x, end, n, u) != (x == 41):
            raise ArithmeticError("calibration")
    starts = independent_starts()
    chunks = np.loadtxt("intervals.tsv", skiprows=1, dtype=np.uint64, ndmin=2)
    if not np.array_equal(
        starts, np.concatenate([np.arange(int(lo), int(hi) + 1, dtype=np.uint64) for lo, hi, *_ in chunks])
    ):
        raise ArithmeticError("coverage discrepancy")
    with Path("survivors.tsv").open() as f:
        primary = {tuple(map(int, row)) for row in list(csv.reader(f, delimiter="\t"))[1:]}
    survivors = set()
    winners = []
    for i in range(0, len(starts), 16384):
        xs = starts[i : i + 16384]
        ys, cs = block_replay(xs, 485)
        for x, y, c in zip(xs[ys > 2], ys[ys > 2], cs[ys > 2], strict=True):
            row = int(x), int(y), int(c)
            survivors.add(row)
            if c == 306 and in_band(row[0], row[1], 485, 306):
                winners.append(witness(row[0], row[1]))
        if i % 524288 == 0:
            print("Verified through", i + len(xs), flush=True)
    if survivors != primary or len(survivors) != sum(int(row[3]) for row in chunks):
        raise ArithmeticError("survivor discrepancy")
    summary = dict(
        starts=len(starts),
        intervals=len(chunks),
        surviving=len(survivors),
        count306=sum(c == 306 for x, y, c in survivors),
        quarter=len(winners),
        longest=int(chunks[:, 4].max()),
        witnesses=winners,
    )
    with Path("verification.json").open("x") as f:
        json.dump(summary, f, indent=2)
    print(summary, flush=True)


if __name__ == "__main__":
    {"cover": primary_cover, "verify": verify}[sys.argv[1]]()
