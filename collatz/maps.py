"""Core Collatz and generalized affine map helpers."""

from __future__ import annotations

from collections.abc import Callable
from typing import TypeVar

from collatz.math_utils import are_relatively_prime, even

T = TypeVar("T")


def collatz_function(m: int, k: int) -> Callable[[int], int]:
    """Return the accelerated map using `(m*x+k)//2` on odd values."""

    def transform(x: int) -> int:
        if even(x):
            return x >> 1
        return (m * x + k) >> 1

    return transform


def accelerated_collatz_step(x: int) -> int:
    """Return one accelerated Collatz step.

    Odd values use `(3*x+1)//2`; even values use `x//2`.
    """
    return collatz_function(3, 1)(x)


def accelerated_collatz_sequence(x: int, n: int = -1) -> list[int]:
    """Return accelerated Collatz iterates until `n` steps or the first repeat."""
    sequence = [x]

    while n > 0 or n < 0:
        x = accelerated_collatz_step(x)

        if x in sequence:
            return sequence

        sequence.append(x)
        n -= 1

    return sequence


def inv_collatz_map(m: int, k: int) -> Callable[[int], tuple[int, int | None]]:
    """Return the two inverse branches for an accelerated `mx+k` map."""

    def inverse(x: int) -> tuple[int, int | None]:
        even_branch = 2 * x
        numerator = 2 * x - k
        odd_branch = numerator // m if numerator % m == 0 else None
        return even_branch, odd_branch

    return inverse


def general_coll_map(d: int, m_vals: list[int], r_vals: list[int]) -> Callable[[int], int]:
    """Return a generalized residue-class Collatz map."""
    if len(m_vals) != d or len(r_vals) != d:
        raise ValueError("The lengths of m_vals and r_vals must both be equal to d.")

    if not are_relatively_prime(m_vals, d):
        raise ValueError("Multipliers m_vals are not relatively prime to d.")

    for i in range(d):
        if r_vals[i] % d != (i * m_vals[i]) % d:
            raise ValueError(f"r_vals[{i}] does not satisfy r_i = i * m_i (mod d)")

    def transform(x: int) -> int:
        i = x % d
        return (m_vals[i] * x - r_vals[i]) // d

    return transform


def generate_iterates(transform: Callable[[T], T], x: T, n: int) -> tuple[list[T], bool]:
    """Generate up to `n` iterates, stopping before a repeated value."""
    iterates: list[T] = []
    seen: set[T] = set()

    for _ in range(n + 1):
        if x in seen:
            return iterates, True
        seen.add(x)
        iterates.append(x)
        x = transform(x)

    return iterates, False
