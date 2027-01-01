"""Independent integer checks for the two BI01 digit-law tables."""

from math import isqrt
from random import Random
from sys import argv
from time import monotonic
from typing import Iterator

Q = 10**22
START = monotonic()


def decimal(n: int, d: int = Q, places: int = 7) -> str:
    scale = 10**places
    z = (2 * abs(n) * scale + d) // (2 * d)
    return f"{'-' if n < 0 else ''}{z // scale}.{z % scale:0{places}d}"


def standard(e: int, v: int) -> int:
    z = isqrt((Q * e) ** 2 // v)
    return -z if e < 0 else z


def read_word(n: int) -> tuple[int, int, int]:
    # Each maximal string of ones has one fewer internal edge than vertices.
    ones = n.bit_count()
    runs = ones - (n & (2 * n)).bit_count()
    return n.bit_length(), ones, 2 * runs


def words(a: int, count: int) -> Iterator[tuple[int, int, int]]:
    n = 1
    for _ in range(count):
        yield read_word(n)
        n *= a


def progress(*record: object) -> None:
    print(*record, flush=True)
    if monotonic() - START > 1200:
        raise TimeoutError("stop at checkpoint")


def spread(z: list[int]) -> int:
    return len(z) * sum(t * t for t in z) - sum(z) ** 2


def variance(z: list[int], factor: int = 1) -> str:
    return decimal(spread(z), factor * (len(z) * Q) ** 2)


def describe(z: list[int], lags: int) -> None:
    size, total, mass = len(z), sum(z), spread(z)
    if mass * 10 < (size * Q) ** 2:
        raise ValueError("check scaling")
    values = []
    for h in range(1, lags + 1):
        # Center both truncated columns at the full-series mean.
        count = size - h
        dot = sum(z[i] * z[i + h] for i in range(count))
        edges = sum(z[:h]) + sum(z[-h:])
        num = size**2 * dot - size * total * (2 * total - edges) + count * total**2
        values.append(decimal(num, count * mass))
    progress(size, "mean", decimal(total, size * Q), "var", variance(z), "lags", *values)


def controls() -> None:
    gen = Random(1)
    columns: list[list[int]] = [[] for _ in range(5)]
    for j in range(20000):
        base = gen.getrandbits(4000) | (2**3999 + 1)
        for u, factor in enumerate((1, 3, 9, 27, 81)):
            width, _, changes = read_word(base * factor)
            columns[u].append(standard(2 * changes - width - 3, width - 1))
        if j % 5000 == 4999:
            progress("control", j + 1, *(sum(z) for z in columns))
    x = columns[0]
    for h, y in enumerate(columns[1:], 1):
        num = len(x) * sum(p * q for p, q in zip(x, y)) - sum(x) * sum(y)
        progress("control lag", h, decimal(standard(num, spread(x) * spread(y))))


def audit29() -> None:
    total = error = weight = 0
    z: list[int] = []
    partial = {100: (0, 0), 1000: (0, 0)}
    blocks: dict[int, list[int]] = {b: [] for b in partial}
    worst = {101: (0, 1, 0), 102: (0, 1, 0)}
    low = (9, 1)
    for j, (width, _, changes) in enumerate(words(3, 400000), 1):
        e, v = 2 * changes - width - 3, width - 1
        total += changes
        error += e
        weight += v
        if 4 * total * low[1] ** 2 < low[0] * j**2:
            low = (4 * total, j)
        for start, (p, q, _) in worst.items():
            if j >= start and error**2 * q > p**2 * weight:
                worst[start] = error, weight, j
        if j > 200:
            z.append(standard(e, v))
            for b, (u, w) in partial.items():
                if (j - 200) % b == 0:
                    blocks[b].append(standard(u + e, w + v))
                    partial[b] = 0, 0
                else:
                    partial[b] = u + e, w + v
        if j in (1000, 10000) or j % 10000 == 0:
            progress("prefix", j, total, error, weight, decimal(standard(error, weight)),
                     decimal(4 * total, j * j), worst[101], low)
    for start, (p, q, j) in worst.items():
        progress("max", start, j, p, q, decimal(standard(abs(p), q)))
    describe(z, 6)
    for b, series in blocks.items():
        progress("raw blocks", b, len(series), variance(series))
    controls()


def audit30() -> None:
    for a in (3, 5, 7):
        digit: list[int] = []
        edge: list[int] = []
        for t, (width, ones, changes) in enumerate(words(a, 150000)):
            if t < 300:
                continue
            digit.append(standard(2 * ones - width - 2, width - 2))
            edge.append(standard(2 * changes - width - 3, width - 1))
            if t % 10000 == 9999:
                progress("prefix", a, t + 1, len(digit), sum(digit), sum(edge))
        for label, series in (("ones", digit), ("changes", edge)):
            progress(a, label)
            describe(series, 3)
            chunks = [sum(series[i - 500:i]) for i in range(500, len(series) + 1, 500)]
            progress("row blocks", 500, len(chunks), variance(chunks, 500))


if __name__ == "__main__":
    {"29": audit29, "30": audit30}[argv[1]]()
    progress("complete", argv[1])
