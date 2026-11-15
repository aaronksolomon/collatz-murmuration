"""Exact native-row and endpoint gates for a bounded SR candidate search."""

from __future__ import annotations

from dataclasses import dataclass
from math import log2

N = 10456
U = 6597
RELATIVE_DENOMINATOR = 1_000_000
LOW_CAP_EXCLUSIVE = 1_333_000
MAX_START_BITS = 3880


@dataclass(frozen=True)
class RowTrace:
    start: int
    end: int
    word: str
    odd_count: int
    minimum_odd: int
    maximum: int
    hit_one: bool

    @property
    def error(self) -> int:
        return abs(self.end - self.start)

    @property
    def precision(self) -> tuple[float, float]:
        if not self.error:
            return float("inf"), float("inf")
        height = log2(self.start)
        bits = height - log2(self.error)
        return bits, bits / height


def trace(start: int, steps: int = N) -> RowTrace:
    """Stop at 1: subsequent endpoints cannot meet the specified relative gate."""
    if start <= 2 or steps < 1:
        raise ValueError("Require start > 2 and positive steps.")
    x = start
    minimum_odd = start if start & 1 else start + 1
    maximum = start
    word: list[str] = []
    odd_count = 0
    for _ in range(steps):
        bit = x & 1
        if bit:
            minimum_odd = min(minimum_odd, x)
            odd_count += 1
        word.append(str(bit))
        x = (3 * x + 1) // 2 if bit else x // 2
        maximum = max(maximum, x)
        if x == 1:
            break
    return RowTrace(start, x, "".join(word), odd_count, minimum_odd, maximum, x == 1)


def endpoint_gate(start: int, end: int) -> bool:
    """Exact relative error <= 1e-6 AND Q_end >= 1/10; closure retained."""
    if start <= 2 or end < 1:
        return False
    error = abs(end - start)
    return error * RELATIVE_DENOMINATOR <= start and error**10 <= start**9


def source_interval(endpoint: int) -> tuple[int, int]:
    """All integer sources capable of the relative-error gate at this endpoint."""
    if endpoint < 1:
        raise ValueError("Positive endpoint required.")
    d = RELATIVE_DENOMINATOR
    return max(3, (d * endpoint + d) // (d + 1)), d * endpoint // (d - 1)


def verify_finite_caps() -> None:
    """Exact certificates: any target-row success visits an odd state < cap.

    The correction product bounds y/x from above if all odd states >= cap.
    Recovery from that state bounds y+1 <= (3/2)^U * cap.
    These are finite inequalities, without a convergence-basin import.
    """
    m, d = LOW_CAP_EXCLUSIVE, RELATIVE_DENOMINATOR
    if not (3**U * (3 * m + 1) ** U * d < 2**N * (3 * m) ** U * (d - 1)):
        raise ValueError("Low-source certificate failed.")
    if not (3**U * m * d < 2 ** (U + MAX_START_BITS) * (d - 1)):
        raise ValueError("Start-height certificate failed.")


def verify_word(result: RowTrace) -> dict[str, int | float | bool]:
    """Independent affine composition, native residue, and exact root alignment."""
    coefficient, numerator = 1, 0
    for i, bit in enumerate(result.word):
        if bit == "1":
            coefficient *= 3
            numerator = 3 * numerator + (1 << i)
    modulus = 1 << len(result.word)
    if coefficient * result.start + numerator != modulus * result.end:
        raise ValueError("Affine replay failed.")
    residue = (-numerator * pow(coefficient, -1, modulus)) % modulus
    if result.start % modulus != residue:
        raise ValueError("Native entrance mismatch.")
    determinant = modulus - coefficient
    if determinant <= 0:
        raise ValueError("This witness has no positive contracting-row determinant.")
    if determinant * result.start - numerator != modulus * (result.start - result.end):
        raise ValueError("Root/error identity failed.")
    p, q = result.precision
    return dict(
        numerator=numerator,
        determinant=determinant,
        native_residue=residue,
        least_native=result.start == (residue or modulus),
        p_end=p,
        q_end=q,
        root_bits=log2(numerator) - log2(determinant),
    )
