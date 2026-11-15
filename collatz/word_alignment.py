"""Exact root/native-placement measurements for contracting parity words."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import log, log1p, log2


@dataclass(frozen=True)
class Placement:
    word: str
    numerator: int
    determinant: int
    residue: int
    start: int
    end: int
    lift: int

    @property
    def relative_error(self) -> Fraction:
        return Fraction(abs(self.end - self.start), self.start)

    def metrics(self) -> dict[str, float | int | bool | None]:
        height = log2(self.start)
        root_height = log2(self.numerator) - log2(self.determinant)
        error = abs(self.end - self.start)
        scaled = self.determinant * self.start
        # Exact ranking never uses these display floats. log1p preserves small
        # gains until underflow; the root/start log ratio remains available.
        ratio = self.numerator / scaled if self.numerator < scaled else None
        if error == 0:
            bonus = None
            precision = None
        else:
            bonus = (
                -log1p(-ratio) / log(2)
                if ratio is not None and ratio < 1
                else -log2(abs(scaled - self.numerator)) + log2(scaled)
            )
            precision = len(self.word) - log2(self.determinant) + bonus
        return dict(
            start_bits=height,
            root_bits=root_height,
            root_gap_bits=height - root_height,
            p_end=precision,
            q_end=precision / height if precision is not None else None,
            alignment_bonus=bonus,
            bonus_underflow=ratio == 0,
            exact_closure=error == 0,
            lift=self.lift,
            precision_gate=error * 1_000_000 <= self.start and error**10 <= self.start**9,
        )


def placement(word: str) -> Placement:
    """Optimize relative endpoint miss over positive native starts >2.

    The relative miss decreases below the root and increases above it, so
    the two admissible starts bracketing the root suffice. This optimizes P,
    not an independent all-lifts objective for normalized Q.
    """
    if not word or set(word) - {"0", "1"} or "1" not in word:
        raise ValueError("A nonempty binary word with an odd step is required.")
    coefficient, numerator = 1, 0
    for i, ch in enumerate(word):
        if ch == "1":
            numerator = 3 * numerator + (1 << i)
            coefficient *= 3
    modulus = 1 << len(word)
    determinant = modulus - coefficient
    if determinant <= 0:
        raise ValueError("Require a contracting row.")
    residue = -numerator * pow(coefficient, -1, modulus) % modulus
    first_lift = max(0, (3 - residue + modulus - 1) // modulus)
    below = max(first_lift, (numerator - determinant * residue) // (determinant * modulus))
    starts = [(residue + k * modulus, k) for k in (below, below + 1)]
    start, lift = min(starts, key=lambda pair: (Fraction(abs(determinant * pair[0] - numerator), pair[0]), pair[0]))
    end, remainder = divmod(coefficient * start + numerator, modulus)
    if remainder:
        raise ArithmeticError("Native endpoint is not integral.")
    return Placement(word, numerator, determinant, residue, start, end, lift)


def replay(result: Placement) -> tuple[list[int], dict[str, float | int | bool]]:
    """Check every actual parity; measure low state and descent/recovery."""
    values = [result.start]
    minimum_odd = result.start * (1 << len(result.word))
    for bit in result.word:
        x = values[-1]
        if x % 2 != int(bit):
            raise ArithmeticError("Native parity failed.")
        if bit == "1":
            minimum_odd = min(minimum_odd, x)
        values.append((3 * x + 1) // 2 if bit == "1" else x // 2)
    if values[-1] != result.end:
        raise ArithmeticError("Endpoint replay failed.")
    low = min(values)
    at = values.index(low)
    return values, dict(
        minimum_bits=log2(low),
        minimum_at=at,
        minimum_odd_bits=log2(minimum_odd),
        maximum_bits=log2(max(values)),
        descent_bits=log2(result.start) - log2(low),
        recovery_bits=log2(result.end) - log2(low),
        hit_one=1 in values,
        low_gate=minimum_odd < 1_333_000,
    )


def edit_diagnostic(parent: Placement, child: Placement) -> dict[str, float | int | bool]:
    """Check first changed bit against exact native-residue displacement."""
    if len(parent.word) != len(child.word) or parent.word == child.word:
        raise ValueError("Distinct words of equal length required.")
    at = next(i for i, (a, b) in enumerate(zip(parent.word, child.word)) if a != b)
    delta = abs(child.residue - parent.residue)
    valuation = (delta & -delta).bit_length() - 1
    if at != valuation:
        raise ArithmeticError("First differing parity/lift valuation failed.")
    a, b = parent.metrics(), child.metrics()
    return dict(
        first_changed=at,
        residue_delta_v2=valuation,
        residue_delta_bits=log2(delta),
        delta_start_bits=b["start_bits"] - a["start_bits"],
        delta_root_bits=b["root_bits"] - a["root_bits"],
        delta_gap_bits=b["root_gap_bits"] - a["root_gap_bits"],
        improved=child.relative_error < parent.relative_error,
    )
