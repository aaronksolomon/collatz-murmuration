"""Check stopped cylinders and block coupling by direct residues."""

from collections import Counter
from fractions import Fraction as Q
from math import comb


def require(test: bool) -> None:
    if not test:
        raise ArithmeticError("finite identity failed")


def trace(x: int, shift: int, n: int) -> tuple[int, int, int, int]:
    y = x + shift
    word = left = right = 0
    for k in range(1, n + 1):
        a, b = x % 2, y % 2
        word = 2 * word + a
        left += a
        right += b
        x = (3 * x + 1) // 2 if a else x // 2
        y = (3 * y + 1) // 2 if b else y // 2
        if left == right and abs(y - x) <= 1:
            return k, word, left, (y - x) * shift
    return n, word, left, 2


def census(shift: int, n: int) -> Counter:
    prefixes = Counter(trace(x, shift, n) for x in range(1 << n))
    counts = Counter()
    for (k, _, w, result), copies in prefixes.items():
        require(copies == 1 << (n - k))
        counts[k, w, result] += 1
    return counts


def variation(p: Q, size: int) -> Q:
    return sum(
        comb(size, w) * abs(p**w * (1 - p)**(size - w) - Q(1, 2**size))
        for w in range(size + 1)
    ) / 2


def main() -> None:
    n = 16
    u, v = Q(199, 181), Q(161, 181)
    require(u * u + v * v == 2)
    rho = u * v
    biases = [u * u / 2, v * v / 2]
    words = census(1, n)
    require(words == census(-1, n))
    print("swapped histograms agree", 2 * (1 << n), flush=True)
    outcomes = [Counter() for _ in range(3)]
    square = [Q(0), Q(0)]
    tv = [Q(0), Q(0)]
    cost = Q(0)
    for (k, w, event), count in words.items():
        mass = Q(count, 2**k)
        outcomes[0][event] += mass
        cost += mass * (1 - rho**k)
        roots = [u**w * v**(k - w), v**w * u**(k - w)]
        require(roots[0] * roots[1] == rho**k)
        for j, root in enumerate(roots):
            p = biases[j]
            actual = count * p**w * (1 - p)**(k - w)
            require(actual == mass * root**2)
            outcomes[j + 1][event] += actual
            square[j] += mass * (root - 1)**2
            tv[j] += abs(actual - mass) / 2
    require(all(sum(row.values()) == 1 for row in outcomes))
    require(sum(square) <= 4 * cost)
    for event in [-1, 0, 1, 2]:
        number = outcomes[0][event] * 2**n
        require(number.denominator == 1)
        print("outcome", event, number, flush=True)
    for j, p in enumerate(biases):
        bound = Q(0)
        start = 0
        for size in [1, 1, 2, 4, 8]:
            reach = sum(
                Q(count, 2**k) for (k, _, _), count in words.items() if k > start
            )
            bound += reach * variation(p, size)
            start += size
        require(start == n and tv[j] <= bound < 1)
        print("TV and block charge, floor per million", j,
              int(tv[j] * 10**6), int(bound * 10**6), flush=True)
    print("completed", len(words), flush=True)


if __name__ == "__main__":
    main()
