#!/usr/bin/env python3
"""Exact finite base regression for ORCA13 height-three uniform upper cone.

Preregistered in ORCA13/06-files/run.md Phase C.  Test g up to 100,
then use polynomial-growth induction in the mathematical proof.
"""
from __future__ import annotations

from math import comb


W = (10, 63, 244, 244)


def t0_power_times_vector(g: int, v: tuple[int, ...]) -> tuple[int, ...]:
    if g < 0:
        raise ValueError("g must be nonnegative")
    if g == 0:
        return v
    return tuple(
        sum(comb(g + i - j - 1, i - j) * v[j] for j in range(i + 1))
        for i in range(4)
    )


def t1_times_vector(v: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(v[: min(i + 2, 4)]) for i in range(4))


def leq_scaled(actual: tuple[int, ...], weight: tuple[int, ...], g: int) -> bool:
    """Compare actual <= (5/3)^g weight by exact integer arithmetic."""
    return all(a * 3**g <= b * 5**g for a, b in zip(actual, weight))


def main() -> None:
    assert t0_power_times_vector(0, W) == W
    count = 0
    weakest: tuple[int, str, int, int, int] | None = None

    def check(label: str, g: int, actual: tuple[int, ...],
              weight: tuple[int, ...], exponent: int) -> None:
        nonlocal count, weakest
        count += len(actual)
        for idx, (a, b) in enumerate(zip(actual, weight)):
            lhs, rhs = a * 3**exponent, b * 5**exponent
            if lhs > rhs:
                print("SMALLEST FALSIFIER:", label, g, "coordinate", idx,
                      "lhs=", lhs, "rhs=", rhs, "actual=", actual)
                raise AssertionError("claimed universal upper cone has a finite counterexample")
            if weakest is None or lhs * weakest[4] > weakest[3] * rhs:
                weakest = (g, label, idx, lhs, rhs)

    for g in range(101):
        wg = t0_power_times_vector(g, W)
        ones_g = t0_power_times_vector(g, (1, 1, 1, 1))
        ag_w = t1_times_vector(wg)
        ag_ones = t1_times_vector(ones_g)
        if g >= 4:
            check("internal", g, ag_w, W, g + 1)
        check("right", g, ag_ones, W, g)
        check("left", g, (sum(wg),), (600,), g)
        if g in (0, 1, 4, 5, 8, 20, 100):
            print("g=", g, "A_g*w=", ag_w, "A_g*ones=", ag_ones,
                  "left=", sum(wg), flush=True)
    print("PYTHON_CHECK: exact rational inequalities all passed")
    print("COUNTERS: g=0..100, internal g>=4; component_checks=", count)
    if weakest:
        print("LEAST_SLACK_COMPARISON:", weakest)
    print("INFINITE_EXTENSION: not inferred from computation;"
          " requires positive-coefficient degree-three induction for g>=8")


if __name__ == "__main__":
    main()
