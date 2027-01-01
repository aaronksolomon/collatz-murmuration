"""Finite connections in dyadic bands of the native square-root strip."""

import csv
import sys
from math import isqrt
from time import monotonic

type Point = tuple[int, int]


def level(z: Point) -> int:
    """Least k with a + b sqrt(2) < 2**k, for nonzero native points."""
    a, b = z
    return (a + isqrt(2 * b * b)).bit_length()


def forward(z: Point) -> Point:
    a, b = z
    if a % 2:
        return a + b, (a + 2 * b + 1) // 2
    return b, a // 2


def backward(z: Point) -> Point:
    a, b = z
    if (2 * a + 1) ** 2 > 8 * b * b:
        return 2 * b, a
    return 2 * a - 2 * b + 1, 2 * b - 1 - a


def band(n: int) -> list[Point]:
    points = []
    for b in range(1, 1 << n):
        q = isqrt(2 * b * b)
        for a in (q, q + 1):
            if 2 * a * a <= (2 * b + 1) ** 2 and level((a, b)) == n + 1:
                points.append((a, b))
    return points


class Components:
    """Union by size, retaining the largest size and unordered pair count."""

    def __init__(self, size: int):
        self.parent = list(range(size))
        self.size = [1] * size
        self.largest = 1
        self.pairs = 0
        self.closures = 0

    def find(self, i: int) -> int:
        while self.parent[i] != i:
            i = self.parent[i]
        return i

    def join(self, i: int, j: int) -> None:
        i, j = self.find(i), self.find(j)
        if i == j:
            self.closures += 1
            return
        if self.size[i] < self.size[j]:
            i, j = j, i
        self.parent[j] = i
        self.pairs += self.size[i] * self.size[j]
        self.size[i] += self.size[j]
        self.largest = max(self.largest, self.size[i])


def census(n: int, deadline: float) -> None:
    points = band(n)
    index = {z: i for i, z in enumerate(points)}
    top = n + 6
    eligible = [set() for _ in range(top + 1)]
    edges = []
    used = set()
    steps = 0
    for i, z in enumerate(points):
        if i % 512 == 0:
            print("checkpoint", n, i, steps, len(edges), file=sys.stderr, flush=True)
            if monotonic() > deadline:
                raise TimeoutError((n, i))
        x = z
        maximum = n + 1
        for k in range(1, top + 1):
            prev = backward(x)
            if min(prev) < 0 or forward(prev) != x:
                raise ValueError(("inverse", x, prev))
            x = prev
            maximum = max(maximum, level(x))
            if maximum <= k:
                eligible[k].add(i)
        x = z
        maximum = n + 1
        for lag in range(1, 2 ** (top + 1) + 1):
            prev, x = x, forward(x)
            steps += 1
            if backward(x) != prev:
                raise ValueError(("forward", prev, x))
            maximum = max(maximum, level(x))
            if maximum > top:
                break
            if x in index:
                j = index[x]
                if j in used:
                    raise ValueError(("duplicate", z, x))
                used.add(j)
                edges.append((maximum, lag, i, j))
                break
        else:
            raise ValueError(("path limit", z))
    print("completed band", n, len(points), steps, file=sys.stderr, flush=True)
    for k in range(n + 1, top + 1):
        short = Components(len(points))
        full = Components(len(points))
        count = late = 0
        for peak, lag, i, j in edges:
            if peak > k:
                continue
            count += 1
            full.join(i, j)
            if lag < k:
                short.join(i, j)
            else:
                if j not in eligible[k]:
                    raise ValueError(("ineligible", n, k, points[i], points[j], lag))
                late += 1
        emit(
            [
                n,
                k,
                len(points),
                len(eligible[k]),
                count,
                late,
                short.largest,
                full.largest,
                short.pairs,
                full.pairs,
                full.closures,
            ]
        )


def emit(fields: list[int] | list[str]) -> None:
    csv.writer(sys.stdout, lineterminator="\n").writerow(fields)
    sys.stdout.flush()


if __name__ == "__main__":
    end = monotonic() + 180
    emit(
        "n,k,points,eligible,edges,late,max_short,max_full,pairs_short,pairs_full,cycles".split(
            ","
        )
    )
    for exponent in (10, 13, 16):
        census(exponent, end)
