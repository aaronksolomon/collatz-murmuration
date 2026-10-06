"""Prefix no-drop ceiling helpers for finite Collatz parity words."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from typing import Iterator, Literal, Sequence

from collatz.cycles import (
    ParityVector,
    affine_for_parity_vector,
    cyclic_denominator_from_counts,
    one_count,
    parity_vector_to_int,
    rotate_parity_vector,
    uniform_ab_parity_vector,
)

WindowKind = Literal["prefix", "suffix", "window"]


@dataclass(frozen=True)
class PrefixCeiling:
    """Exact no-drop ceiling data for one finite parity word."""

    word: tuple[int, ...]
    length: int
    odd_steps: int
    numerator: int
    denominator: int
    ceiling: Fraction

    @property
    def word_int(self) -> int:
        """Return the fixed-width integer label for this word."""
        return parity_vector_to_int(self.word)


@dataclass(frozen=True)
class CeilingWindow:
    """A scanned prefix/suffix/window with exact ceiling data."""

    kind: WindowKind
    start: int
    stop: int
    ceiling: PrefixCeiling


@dataclass(frozen=True)
class EffectiveNoDropCeiling:
    """Effective no-drop ceiling imposed by internal subcritical prefixes."""

    word: tuple[int, ...]
    length: int
    odd_steps: int
    limiting_prefix: PrefixCeiling

    @property
    def ceiling(self) -> Fraction:
        """Return the tightest internal prefix ceiling."""
        return self.limiting_prefix.ceiling

    @property
    def word_int(self) -> int:
        """Return the fixed-width integer label for the full word."""
        return parity_vector_to_int(self.word)


@dataclass(frozen=True)
class EffectiveCeilingWindow:
    """A scanned window with its effective no-drop ceiling."""

    kind: WindowKind
    start: int
    stop: int
    ceiling: EffectiveNoDropCeiling


def prefix_no_drop_ceiling(parity_vector: ParityVector) -> PrefixCeiling | None:
    """Return ``C_w / (2**n - 3**u)`` for a positive-denominator word.

    The returned value is defined only when ``2**n > 3**u``.  For
    non-subcritical words this function returns ``None``.
    """
    affine = affine_for_parity_vector(parity_vector)
    odd_steps = one_count(parity_vector)
    denominator = affine.denominator - affine.coefficient
    if denominator <= 0:
        return None
    return PrefixCeiling(
        word=tuple(int(bit) for bit in parity_vector),
        length=len(parity_vector),
        odd_steps=odd_steps,
        numerator=affine.offset,
        denominator=denominator,
        ceiling=Fraction(affine.offset, denominator),
    )


def effective_no_drop_ceiling(parity_vector: ParityVector) -> EffectiveNoDropCeiling | None:
    """Return the minimum ceiling over all subcritical internal prefixes.

    If a positive trajectory is to avoid dropping below its window start, then
    every subcritical internal prefix imposes its own upper bound on that start.
    The usable ceiling is therefore the minimum of these prefix ceilings.
    """
    best_prefix: PrefixCeiling | None = None
    for prefix in incremental_prefix_ceilings(parity_vector):
        if best_prefix is None or (prefix.ceiling, prefix.length) < (
            best_prefix.ceiling,
            best_prefix.length,
        ):
            best_prefix = prefix
    if best_prefix is None:
        return None
    bits = tuple(int(bit) for bit in parity_vector)
    return EffectiveNoDropCeiling(
        word=bits,
        length=len(bits),
        odd_steps=one_count(bits),
        limiting_prefix=best_prefix,
    )


def incremental_prefix_ceilings(parity_vector: ParityVector) -> Iterator[PrefixCeiling]:
    """Yield positive-denominator prefix ceilings in one left-to-right pass."""
    bits = tuple(int(bit) for bit in parity_vector)
    coefficient = 1
    additive = 0
    denominator = 1
    odd_steps = 0

    for stop, bit in enumerate(bits, start=1):
        if bit:
            coefficient *= 3
            additive = 3 * additive + denominator
            odd_steps += 1
        denominator *= 2
        fixed_denominator = denominator - coefficient
        if fixed_denominator > 0:
            yield PrefixCeiling(
                word=bits[:stop],
                length=stop,
                odd_steps=odd_steps,
                numerator=additive,
                denominator=fixed_denominator,
                ceiling=Fraction(additive, fixed_denominator),
            )


def ending_zero_prefixes(parity_vector: ParityVector) -> Iterator[CeilingWindow]:
    """Yield subcritical prefixes whose final bit is zero."""
    bits = tuple(int(bit) for bit in parity_vector)
    for stop, bit in enumerate(bits, start=1):
        if bit != 0:
            continue
        ceiling = prefix_no_drop_ceiling(bits[:stop])
        if ceiling is not None:
            yield CeilingWindow(kind="prefix", start=0, stop=stop, ceiling=ceiling)


def ending_zero_suffixes(parity_vector: ParityVector) -> Iterator[CeilingWindow]:
    """Yield subcritical suffixes when the full word ends in zero."""
    bits = tuple(int(bit) for bit in parity_vector)
    if not bits or bits[-1] != 0:
        return
    for start in range(len(bits)):
        ceiling = prefix_no_drop_ceiling(bits[start:])
        if ceiling is not None:
            yield CeilingWindow(kind="suffix", start=start, stop=len(bits), ceiling=ceiling)


def ending_zero_windows(
    parity_vector: ParityVector,
    *,
    max_length: int | None = None,
) -> Iterator[CeilingWindow]:
    """Yield all subcritical contiguous windows ending in zero.

    This is intentionally simple and exact.  Use ``max_length`` for long
    trajectory probes until an incremental implementation is needed.
    """
    bits = tuple(int(bit) for bit in parity_vector)
    for stop, bit in enumerate(bits, start=1):
        if bit != 0:
            continue
        min_start = 0 if max_length is None else max(0, stop - max_length)
        for start in range(min_start, stop):
            ceiling = prefix_no_drop_ceiling(bits[start:stop])
            if ceiling is not None:
                yield CeilingWindow(kind="window", start=start, stop=stop, ceiling=ceiling)


def effective_ending_zero_windows(
    parity_vector: ParityVector,
    *,
    max_length: int | None = None,
) -> Iterator[EffectiveCeilingWindow]:
    """Yield all ending-zero windows with effective no-drop ceilings."""
    bits = tuple(int(bit) for bit in parity_vector)
    length = len(bits)
    for start in range(length):
        coefficient = 1
        additive = 0
        denominator = 1
        odd_steps = 0
        limiting_prefix: PrefixCeiling | None = None
        max_stop = length if max_length is None else min(length, start + max_length)
        for stop in range(start + 1, max_stop + 1):
            bit = bits[stop - 1]
            if bit:
                coefficient *= 3
                additive = 3 * additive + denominator
                odd_steps += 1
            denominator *= 2
            fixed_denominator = denominator - coefficient
            if fixed_denominator > 0:
                prefix_word = bits[start:stop]
                prefix_ceiling = PrefixCeiling(
                    word=prefix_word,
                    length=len(prefix_word),
                    odd_steps=odd_steps,
                    numerator=additive,
                    denominator=fixed_denominator,
                    ceiling=Fraction(additive, fixed_denominator),
                )
                if limiting_prefix is None or (
                    prefix_ceiling.ceiling,
                    prefix_ceiling.length,
                ) < (
                    limiting_prefix.ceiling,
                    limiting_prefix.length,
                ):
                    limiting_prefix = prefix_ceiling
            if bit == 0 and limiting_prefix is not None:
                word = bits[start:stop]
                yield EffectiveCeilingWindow(
                    kind="window",
                    start=start,
                    stop=stop,
                    ceiling=EffectiveNoDropCeiling(
                        word=word,
                        length=len(word),
                        odd_steps=one_count(word),
                        limiting_prefix=limiting_prefix,
                    ),
                )


def best_ceiling(windows: Sequence[CeilingWindow]) -> CeilingWindow | None:
    """Return the window with largest exact ceiling, if any."""
    if not windows:
        return None
    return max(
        windows,
        key=lambda item: (
            item.ceiling.ceiling,
            item.ceiling.length,
            -item.start,
            item.ceiling.word_int,
        ),
    )


def best_effective_ceiling(
    windows: Sequence[EffectiveCeilingWindow],
) -> EffectiveCeilingWindow | None:
    """Return the window with largest effective no-drop ceiling, if any."""
    if not windows:
        return None
    return max(
        windows,
        key=lambda item: (
            item.ceiling.ceiling,
            item.ceiling.length,
            -item.start,
            item.ceiling.word_int,
        ),
    )


def words_with_odd_steps(length: int, odd_steps: int) -> Iterator[tuple[int, ...]]:
    """Yield all binary words of fixed length and one-count."""
    if length <= 0:
        raise ValueError("length must be positive")
    if odd_steps < 0 or odd_steps > length:
        raise ValueError("odd_steps must be between 0 and length")
    for one_positions in combinations(range(length), odd_steps):
        bits = [0] * length
        for position in one_positions:
            bits[position] = 1
        yield tuple(bits)


def best_synthetic_row_ceiling(
    length: int,
    odd_steps: int,
    *,
    ending_zero_only: bool = False,
) -> CeilingWindow | None:
    """Return the best full-word ceiling among all words in a fixed row."""
    if cyclic_denominator_from_counts(length, odd_steps) <= 0:
        return None
    windows: list[CeilingWindow] = []
    for word in words_with_odd_steps(length, odd_steps):
        if ending_zero_only and word[-1] != 0:
            continue
        ceiling = prefix_no_drop_ceiling(word)
        if ceiling is not None:
            windows.append(CeilingWindow(kind="window", start=0, stop=length, ceiling=ceiling))
    return best_ceiling(windows)


def best_effective_synthetic_row_ceiling(
    length: int,
    odd_steps: int,
    *,
    ending_zero_only: bool = False,
) -> EffectiveCeilingWindow | None:
    """Return the best effective no-drop full-word ceiling in a fixed row."""
    if cyclic_denominator_from_counts(length, odd_steps) <= 0:
        return None
    windows: list[EffectiveCeilingWindow] = []
    for word in words_with_odd_steps(length, odd_steps):
        if ending_zero_only and word[-1] != 0:
            continue
        ceiling = effective_no_drop_ceiling(word)
        if ceiling is not None:
            windows.append(EffectiveCeilingWindow(kind="window", start=0, stop=length, ceiling=ceiling))
    return best_effective_ceiling(windows)


def best_ab_row_ceiling(
    length: int,
    odd_steps: int,
    *,
    ending_zero_only: bool = False,
) -> CeilingWindow | None:
    """Return the best full-word ceiling among rotations of the AB word."""
    if cyclic_denominator_from_counts(length, odd_steps) <= 0:
        return None
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    windows: list[CeilingWindow] = []
    for shift in range(length):
        word = rotate_parity_vector(ab_word, shift)
        if ending_zero_only and word[-1] != 0:
            continue
        ceiling = prefix_no_drop_ceiling(word)
        if ceiling is not None:
            windows.append(CeilingWindow(kind="window", start=0, stop=length, ceiling=ceiling))
    return best_ceiling(windows)


def best_effective_ab_row_ceiling(
    length: int,
    odd_steps: int,
    *,
    ending_zero_only: bool = False,
) -> EffectiveCeilingWindow | None:
    """Return the best effective no-drop ceiling among AB rotations."""
    if cyclic_denominator_from_counts(length, odd_steps) <= 0:
        return None
    ab_word = uniform_ab_parity_vector(length, odd_steps)
    windows: list[EffectiveCeilingWindow] = []
    for shift in range(length):
        word = rotate_parity_vector(ab_word, shift)
        if ending_zero_only and word[-1] != 0:
            continue
        ceiling = effective_no_drop_ceiling(word)
        if ceiling is not None:
            windows.append(EffectiveCeilingWindow(kind="window", start=0, stop=length, ceiling=ceiling))
    return best_effective_ceiling(windows)
