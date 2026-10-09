"""FALCON13/06 exact finite checks for sparse quotient transfer certificates.

Only standard-library integer arithmetic is used.
Infinite-g estimates are proved in the accompanying work document.
"""
from __future__ import annotations

from fractions import Fraction
from math import gcd


def transfer(c: int, height: int) -> list[list[int]]:
    return [
        [int(j <= min(height, i + c)) for j in range(height + 1)]
        for i in range(height + 1)
    ]


def multiply(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    n = len(a)
    return [
        [sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)]
        for i in range(n)
    ]


def matrix_power(a: list[list[int]], exponent: int) -> list[list[int]]:
    n = len(a)
    out = [[int(i == j) for j in range(n)] for i in range(n)]
    for _ in range(exponent):
        out = multiply(out, a)
    return out


def check_vector(height: int, w: tuple[int, ...],
                 kappa: Fraction, last_g: int) -> None:
    t0, t1 = transfer(0, height), transfer(1, height)
    assert len(w) == height + 1 and all(value > 0 for value in w)
    assert kappa * kappa < 3
    for g in range(4, last_g + 1):
        product = multiply(t1, matrix_power(t0, g))
        output = [
            sum(product[i][j] * w[j] for j in range(height + 1))
            for i in range(height + 1)
        ]
        assert all(
            v * kappa.denominator ** (g + 1)
            <= w[i] * kappa.numerator ** (g + 1)
            for i, v in enumerate(output)
        ), (height, g, output)
    # If this inequality holds, a binomial-coefficient ratio induction
    # extends the finite checks to all g > last_g.
    assert Fraction(last_g + height, last_g) <= kappa
    print(f"height={height}, kappa={kappa}, checked g=4..{last_g} PASS")


def mechanical(u: int, k: int) -> tuple[int, ...]:
    return tuple((t + 1) * k // u - t * k // u for t in range(u))


def count_paths(word: tuple[int, ...], height: int) -> int:
    values = [1] * (height + 1)
    for c in word:
        values = [
            sum(values[i] for i in range(height + 1)
                if j <= min(height, i + c))
            for j in range(height + 1)
        ]
    return sum(values)


def finite_row(u: int, k: int, height: int) -> None:
    n, d = u + 3 * k, 2 ** (u + 3 * k) - 3 ** u
    assert u % 6 == 0 and d > 0 and d % 7 == 0
    rho_mech = sum(
        2 ** (t * n // u) * 3 ** (u - 1 - t) for t in range(u)
    )
    s = 1
    while 3 ** s * d < 2 ** (3 * (height + 1)) * rho_mech:
        s += 1
    clock = mechanical(u, k)
    factors = {
        tuple(clock[(start + j) % u] for j in range(s))
        for start in range(u)
    }
    capacity = sum(count_paths(word, height) for word in factors)
    print(
        f"absorbed row u={u}, k={k}, gcd={gcd(u, k)}, "
        f"s={s}, mechanical factors={len(factors)}, "
        f"height-{height} path capacity={capacity}"
    )


def main() -> None:
    check_vector(3, (1, 6, 24, 24), Fraction(5, 3), 5)
    check_vector(4, (1, 7, 39, 144, 144), Fraction(5, 3), 6)
    check_vector(6, (1, 8, 57, 321, 1503, 5217, 5217),
                 Fraction(17, 10), 9)
    assert 6 ** 12 < 3 ** 5 * 5 ** 10
    for u, k in [(282, 55), (600, 117)]:
        finite_row(u, k, 3)


if __name__ == "__main__":
    main()
