"""Exact fixed-path diagnostics for the SR04 conceptual illustrations; no search."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import log, log1p, log2

from collatz.closure_geometry import native_path
from collatz.cycles import affine_for_parity_vector


@dataclass(frozen=True)
class AlignmentExample:
    states: tuple[int, ...]
    word: str
    roots: tuple[Fraction, ...]
    cut: int
    seam: int

    @property
    def ratio(self) -> Fraction:
        return self.roots[0] / self.states[0]

    @property
    def bonus(self) -> float:
        return alignment_bits(self.ratio)


def alignment_bits(ratio: Fraction) -> float:
    """Root-alignment bits, without cancellation for a tiny positive root ratio."""
    gap = abs(1 - ratio)
    if gap == 0:
        return float("inf")
    if 0 < ratio < Fraction(1, 2):
        return -log1p(-float(ratio)) / log(2)
    return -log2(gap)


def _prescribed_profile(word: str, start: Fraction) -> tuple[Fraction, ...]:
    """Evaluate only the bounded word already validated by the fixed-path caller."""
    values = [start]
    for bit in word:
        values.append((3 * values[-1] + 1) / 2 if bit == "1" else values[-1] / 2)
    return tuple(values)


def alignment_example(start: int = 11750041759) -> AlignmentExample:
    path = native_path(start, 485)
    if len(path.word) != 485 or path.word.count("1") != 306 or min(path.values) <= 2:
        raise ValueError("Illustrations require a surviving actual 485/306 window.")
    affine = affine_for_parity_vector(tuple(int(bit) for bit in path.word))
    roots = _prescribed_profile(path.word, affine.fixed_point())
    a = 0
    walk = []
    for j, bit in enumerate(path.word):
        walk.append(306 * j - 485 * a)
        a += int(bit)
    cut = max(range(485), key=walk.__getitem__)
    miss = abs(path.values[0] - path.values[-1])
    if miss == 0:
        raise ValueError("The displayed seam requires a nonzero integer miss.")
    valuation = (miss & -miss).bit_length() - 1
    return AlignmentExample(path.values, path.word, roots, cut, min(485, 485 - cut + valuation))


def seam_paths(example: AlignmentExample, steps: int = 70) -> tuple[tuple[int, ...], tuple[Fraction, ...]]:
    """Actual continuation versus prescribed rotation from the same integer cut."""
    if not 1 <= steps <= 485:
        raise ValueError("Use 1 through 485 rotated steps.")
    word = example.word[example.cut :] + example.word[: example.cut]
    actual = native_path(example.states[example.cut], steps)
    if len(actual.values) != steps + 1:
        raise ValueError("This view stops before a repeated native state.")
    return actual.values, _prescribed_profile(word[:steps], Fraction(example.states[example.cut]))


def phase_windows() -> tuple[dict[str, int | float | None], ...]:
    """The fixed published seed, offsets 0..16; no candidate selection or search."""
    path = native_path(9780657630, 501)
    if len(path.word) != 501:
        raise ValueError("Saved orbit did not reach the required horizon.")
    g = Fraction(2**485 - 3**306, 2**485)
    rows = []
    for j in range(17):
        x, y = path.values[j], path.values[j + 485]
        count = path.word[j : j + 485].count("1")
        ratio = 1 - Fraction(x - y, x) / g if count == 306 else None
        rows.append(
            {
                "offset": j,
                "count": count,
                "start": x,
                "end": y,
                "bonus_microbits": alignment_bits(ratio) * 1e6 if ratio is not None else None,
            }
        )
    return tuple(rows)
