"""Exact bounded certificate for IBEX13 H5/H6 Beatty-gap transfer.

Uses Python stdlib; only checks finite rational matrix inequalities.
Global factor theorem still needs the separate analytic Beatty/Jensen
and actual-integer-state factor-injection argument.
"""
from fractions import Fraction as F
from math import log, log2


def matrix(h: int, bit: int) -> list[list[int]]:
    return [
        [int(j <= min(i + bit, h)) for j in range(h + 1)]
        for i in range(h + 1)
    ]


def multiply(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    n = len(a)
    return [
        [sum(a[i][j] * b[j][k] for j in range(n)) for k in range(n)]
        for i in range(n)
    ]


def power(a: list[list[int]], exponent: int) -> list[list[int]]:
    n = len(a)
    out = [[int(i == j) for j in range(n)] for i in range(n)]
    for _ in range(exponent):
        out = multiply(out, a)
    return out


def mv(a: list[list[int]], w: list[F]) -> list[F]:
    return [
        sum((a[i][j] * w[j] for j in range(len(w))), F(0))
        for i in range(len(w))
    ]


def verify(
    h: int, w: list[F], k4: F, k5: F
) -> None:
    assert len(w) == h + 1
    assert all(0 < v <= 1 for v in w)
    t0, t1 = matrix(h, 0), matrix(h, 1)
    for g, cap in [(4, k4), (5, k5)]:
        y = mv(multiply(t1, power(t0, g)), w)
        ratios = [v / wi for v, wi in zip(y, w)]
        assert all(v <= cap for v in ratios), (h, g, ratios)
        print(f"h={h}, gap={g}, max ratio={max(ratios)}, cap={cap}")
    assert k4**6 > k5**5
    beta = (log2(3) - 1) / 3
    chi = beta * log(float(k4)) + (1 - 5 * beta) * log(float(k5 / k4))
    baseline_beta = (1 + beta) * log(1 + beta) - beta * log(beta)
    print(f"h={h}, chi(beta3)={chi:.12f}, baseline={baseline_beta:.12f}")
    print(f"h={h}, kappa={log(3)/chi-1:.12f}")


if __name__ == "__main__":
    verify(
        5,
        [F(3, 2500), F(93, 10000), F(23, 400), F(1411, 5000), F(1), F(1)],
        F(66, 5), F(18),
    )
    verify(
        6,
        [F(1, 5000), F(1, 625), F(109, 10000), F(123, 2000),
         F(36, 125), F(1), F(1)],
        F(69, 5), F(19),
    )
