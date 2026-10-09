#!/usr/bin/env python3
"""IBEX13/03 bounded height-three absorber transfer and endpoint-grammar audit.

No third-party packages. Exact arithmetic; output is a finite calibration
and does not establish the asymptotic C1 theorem.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product
from math import gcd


def multiply(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    return [
        [sum(a[i][h] * b[h][j] for h in range(4)) for j in range(4)]
        for i in range(4)
    ]


def vector(a: list[list[int]], w: list[Fraction]) -> list[Fraction]:
    return [sum((a[i][j] * w[j] for j in range(4)), Fraction()) for i in range(4)]


def verify_transfer() -> None:
    zero = [[int(j <= i) for j in range(4)] for i in range(4)]
    one = [[int(j <= min(i + 1, 3)) for j in range(4)] for i in range(4)]
    power = [[int(i == j) for j in range(4)] for i in range(4)]
    w = [Fraction(1, 64), Fraction(1, 6), Fraction(1), Fraction(1)]
    for g in range(201):
        if g >= 7:
            v = vector(multiply(one, power), w)
            k = Fraction((g + 3) ** 3, 36)
            if not all(v[i] <= k * w[i] for i in range(4)):
                raise AssertionError(("four-state supersolution", g, v, k))
        power = multiply(power, zero)
    print("TRANSFER exact-rational supersolution: all g=7..200 PASS")


T0 = [[int(j <= i) for j in range(4)] for i in range(4)]
T1 = [[int(j <= min(i + 1, 3)) for j in range(4)] for i in range(4)]


def path_count(word: tuple[int, ...]) -> int:
    row = [1, 1, 1, 1]
    for bit in word:
        mat = T1 if bit else T0
        row = [sum(row[i] * mat[i][j] for i in range(4)) for j in range(4)]
    return sum(row)


def services(p: list[int], u: int):
    """Enumerate exactly the sorted IAQH service tuples."""
    current: list[int] = []

    def go(j: int, lower: int):
        if j == len(p):
            yield tuple(current)
            return
        for t in range(max(lower, p[j]), u + 1):
            current.append(t)
            yield from go(j + 1, t)
            current.pop()

    yield from go(0, 0)


def depth(u: int, n: int, a: int, D: int):
    mechanical_numerator = sum(
        2 ** (t * n // u) * 3 ** (u - 1 - t) for t in range(u)
    )
    rhs = 2 ** (4 * a) * mechanical_numerator
    s = 0
    power = 1
    while power * D < rhs:
        s += 1
        power *= 3
    return s, Fraction(mechanical_numerator, D)


def row_check(u: int, k: int, a: int) -> tuple:
    n, z = u + a * k, a * k
    D = 2**n - 3**u
    if D <= 0 or not (0 < z < u):
        raise AssertionError("bad row filter")
    s, mechanical = depth(u, n, a, D)
    p = [((j + 1) * u + k - 1) // k for j in range(k)]
    q = [t * k // u for t in range(u + 1)]
    c = [q[t + 1] - q[t] for t in range(u)]

    max_factors, total, integer_hits, gcd_one = 0, 0, 0, 0
    exemplar = None
    for v in services(p, u):
        total += 1
        if total > 100_000:
            raise RuntimeError(("row profile cap reached", u, k))
        H = [q[t] - sum(service <= t for service in v) for t in range(u + 1)]
        if H[0] != 0 or H[-1] != 0 or min(H) < 0 or max(H) > 3:
            raise AssertionError(("invalid height trace", u, k, v, H))
        b = [c[t] + H[t] - H[t + 1] for t in range(u)]
        if min(b) < 0 or sum(b) != k:
            raise AssertionError(("invalid quotient gap", u, k, v, b))
        if gcd(*b) == 1:
            gcd_one += 1
        if s < u:
            count = len({
                tuple(b[(t + j) % u] for j in range(s))
                for t in range(u)
            })
            if count > max_factors:
                max_factors, exemplar = count, v
        numerator = sum(
            2 ** (t + a * (q[t] - H[t])) * 3 ** (u - 1 - t)
            for t in range(u)
        )
        if numerator % D == 0:
            integer_hits += 1
    local_max = 0
    if s < u:
        factor_words = {
            tuple(c[(t + j) % u] for j in range(s))
            for t in range(u)
        }
        local_max = max(path_count(w) for w in factor_words)
        for w in factor_words:
            ones = sum(w)
            interior = ones - 1
            if interior >= 1:
                t = interior
                bound = Fraction(32 * (s + 4)**6) * (
                    Fraction((s + 3*t)**3, 36*t**3)**t
                )
            else:
                bound = Fraction(32 * (s + 4)**6)
            if path_count(w) > bound:
                raise AssertionError(("local word factor envelope",u,k,s,w))
    return (u,k,n,D,s,str(mechanical),total,gcd_one,max_factors,
            integer_hits,local_max,exemplar)


def main() -> None:
    verify_transfer()
    rows = 0
    for u in range(9, 36):
        for k in range(1, 5):
            if not (Fraction(1, 10) <= Fraction(k, u) <= Fraction(1, 8)):
                continue
            n = u + 5*k
            if 2**n <= 3**u or 5*k >= u:
                continue
            result = row_check(u,k,5)
            print("ROW",result)
            rows += 1
    print("COMPLETE finite rows:",rows)


if __name__ == "__main__":
    main()
