"""Compressed affine evaluation of lower-mechanical parity words.

The lower-mechanical gap-increment word is a power of a primitive lower
Christoffel word.  Its Stern--Brocot path can be evaluated in batched Euclidean
steps, so the number of affine-word compositions depends on the continued
fraction depth rather than the expanded word length.

Exact numerators still contain a number of bits proportional to the row
length.  Compression removes explicit word expansion; it does not remove that
output-size lower bound.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import gcd


@dataclass(frozen=True)
class AffineWordSummary:
    """Summary of ``2**n T_w(x) = 3**u x + numerator`` for one word."""

    length: int
    odd_steps: int
    numerator: int


@dataclass(frozen=True)
class SingletonMinimum:
    """Minimum eligible singleton phase, weight, and half-weight loss."""

    phase: int
    weight: int
    loss: int


@dataclass(frozen=True)
class _WeightSummary:
    """Min-plus summary for mechanical weight ratios over an increment word."""

    length: int
    ones: int
    minimum_internal: tuple[int, int, int] | None
    ends_in_one: bool


@dataclass(frozen=True)
class _IncrementProgram:
    """Compressed concatenation/repetition program for mechanical increments."""

    increment_length: int
    summary: AffineWordSummary
    left: _IncrementProgram | None = None
    right: _IncrementProgram | None = None
    repeated: _IncrementProgram | None = None
    repeat_count: int = 1


_EMPTY = AffineWordSummary(length=0, odd_steps=0, numerator=0)
_ODD = AffineWordSummary(length=1, odd_steps=1, numerator=1)
_ODD_EVEN = AffineWordSummary(length=2, odd_steps=1, numerator=1)
_WEIGHT_ZERO = _WeightSummary(1, 0, None, False)
_WEIGHT_ONE = _WeightSummary(1, 1, None, True)


def _increment_leaf(increment: int) -> _IncrementProgram:
    if increment == 0:
        return _IncrementProgram(increment_length=1, summary=_ODD)
    if increment == 1:
        return _IncrementProgram(increment_length=1, summary=_ODD_EVEN)
    raise ValueError("mechanical increment must be zero or one")


def _concatenate_increment_programs(
    left: _IncrementProgram,
    right: _IncrementProgram,
    *,
    modulus: int | None,
) -> _IncrementProgram:
    return _IncrementProgram(
        increment_length=left.increment_length + right.increment_length,
        summary=concatenate_summaries(left.summary, right.summary, modulus=modulus),
        left=left,
        right=right,
    )


def _repeat_increment_program(
    program: _IncrementProgram,
    count: int,
    *,
    modulus: int | None,
) -> _IncrementProgram:
    if count <= 0:
        raise ValueError("increment-program repeat count must be positive")
    if count == 1:
        return program
    return _IncrementProgram(
        increment_length=count * program.increment_length,
        summary=repeat_summary(program.summary, count, modulus=modulus),
        repeated=program,
        repeat_count=count,
    )


def concatenate_summaries(
    left: AffineWordSummary,
    right: AffineWordSummary,
    *,
    modulus: int | None = None,
) -> AffineWordSummary:
    """Return the affine summary for the concatenated word ``left + right``."""
    if modulus is not None and modulus <= 0:
        raise ValueError("modulus must be positive")

    if modulus is None:
        numerator = 3**right.odd_steps * left.numerator + 2**left.length * right.numerator
    else:
        numerator = (
            pow(3, right.odd_steps, modulus) * left.numerator + pow(2, left.length, modulus) * right.numerator
        ) % modulus
    return AffineWordSummary(
        length=left.length + right.length,
        odd_steps=left.odd_steps + right.odd_steps,
        numerator=numerator,
    )


def repeat_summary(
    summary: AffineWordSummary,
    count: int,
    *,
    modulus: int | None = None,
) -> AffineWordSummary:
    """Return the affine summary for ``count`` concatenated copies."""
    if count < 0:
        raise ValueError("count must be nonnegative")

    result = _EMPTY
    power = summary
    remaining = count
    while remaining:
        if remaining & 1:
            result = concatenate_summaries(result, power, modulus=modulus)
        remaining >>= 1
        if remaining:
            power = concatenate_summaries(power, power, modulus=modulus)
    return result


def _lower_mechanical_increment_program(
    odd_steps: int,
    zero_steps: int,
    *,
    modulus: int | None,
) -> _IncrementProgram:
    """Build a compressed program for the lower-mechanical gap increments."""
    if odd_steps <= 0:
        raise ValueError("odd_steps must be positive")
    if not 0 < zero_steps <= odd_steps:
        raise ValueError("zero_steps must satisfy 0 < zero_steps <= odd_steps")
    if modulus is not None and modulus <= 0:
        raise ValueError("modulus must be positive")

    one = _increment_leaf(1)
    if zero_steps == odd_steps:
        return _repeat_increment_program(one, odd_steps, modulus=modulus)

    repetitions = gcd(odd_steps, zero_steps)
    vertical = zero_steps // repetitions
    horizontal = (odd_steps - zero_steps) // repetitions
    left = _increment_leaf(0)
    right = one
    left_coefficient = horizontal
    right_coefficient = vertical

    while left_coefficient != right_coefficient:
        if left_coefficient > right_coefficient:
            moves = (left_coefficient - 1) // right_coefficient
            right = _concatenate_increment_programs(
                _repeat_increment_program(left, moves, modulus=modulus),
                right,
                modulus=modulus,
            )
            left_coefficient -= moves * right_coefficient
        else:
            moves = (right_coefficient - 1) // left_coefficient
            left = _concatenate_increment_programs(
                left,
                _repeat_increment_program(right, moves, modulus=modulus),
                modulus=modulus,
            )
            right_coefficient -= moves * left_coefficient

    primitive = _concatenate_increment_programs(left, right, modulus=modulus)
    result = _repeat_increment_program(primitive, repetitions, modulus=modulus)
    if result.increment_length != odd_steps:
        raise ArithmeticError("compressed increment program has wrong length")
    if result.summary.odd_steps != odd_steps:
        raise ArithmeticError("compressed increment program has wrong odd-step count")
    if result.summary.length != odd_steps + zero_steps:
        raise ArithmeticError("compressed increment program has wrong parity length")
    return result


def _increment_program_slice(
    program: _IncrementProgram,
    start: int,
    stop: int,
    *,
    modulus: int | None,
) -> AffineWordSummary:
    """Return the affine summary of ``program[start:stop]``."""
    if not 0 <= start <= stop <= program.increment_length:
        raise ValueError("increment-program slice is out of range")
    if start == stop:
        return _EMPTY
    if start == 0 and stop == program.increment_length:
        return program.summary
    if program.increment_length == 1:
        raise ArithmeticError("nontrivial slice of increment leaf")

    if program.left is not None and program.right is not None:
        split = program.left.increment_length
        left_summary = (
            _increment_program_slice(
                program.left,
                start,
                min(stop, split),
                modulus=modulus,
            )
            if start < split
            else _EMPTY
        )
        right_summary = (
            _increment_program_slice(
                program.right,
                max(0, start - split),
                stop - split,
                modulus=modulus,
            )
            if stop > split
            else _EMPTY
        )
        return concatenate_summaries(left_summary, right_summary, modulus=modulus)

    if program.repeated is not None:
        return _repeated_increment_program_slice(
            program.repeated,
            start,
            stop,
            modulus=modulus,
        )
    raise ArithmeticError("increment program has no decomposition")


def _repeated_increment_program_slice(
    base: _IncrementProgram,
    start: int,
    stop: int,
    *,
    modulus: int | None,
) -> AffineWordSummary:
    """Return a slice from a positive repetition of ``base``."""
    base_length = base.increment_length
    if start // base_length == (stop - 1) // base_length:
        return _increment_program_slice(
            base,
            start % base_length,
            (stop - 1) % base_length + 1,
            modulus=modulus,
        )
    result = _EMPTY
    first_full = start // base_length
    start_offset = start % base_length
    if start_offset:
        result = _increment_program_slice(
            base,
            start_offset,
            base_length,
            modulus=modulus,
        )
        first_full += 1

    full_stop = stop // base_length
    full_count = max(0, full_stop - first_full)
    if full_count:
        result = concatenate_summaries(
            result,
            repeat_summary(base.summary, full_count, modulus=modulus),
            modulus=modulus,
        )

    stop_offset = stop % base_length
    if stop_offset:
        result = concatenate_summaries(
            result,
            _increment_program_slice(base, 0, stop_offset, modulus=modulus),
            modulus=modulus,
        )
    return result


def lower_mechanical_parity_summary(
    odd_steps: int,
    zero_steps: int,
    *,
    modulus: int | None = None,
) -> AffineWordSummary:
    """Evaluate the lower-mechanical parity word without expanding it.

    The word has one-bits at positions
    ``floor(t * (odd_steps + zero_steps) / odd_steps)``.  This function covers
    the IA binary-gap strip ``0 < zero_steps <= odd_steps``.
    """
    if odd_steps <= 0:
        raise ValueError("odd_steps must be positive")
    if not 0 < zero_steps <= odd_steps:
        raise ValueError("zero_steps must satisfy 0 < zero_steps <= odd_steps")
    if modulus is not None and modulus <= 0:
        raise ValueError("modulus must be positive")

    if zero_steps == odd_steps:
        return repeat_summary(_ODD_EVEN, odd_steps, modulus=modulus)

    repetitions = gcd(odd_steps, zero_steps)
    vertical = zero_steps // repetitions
    horizontal = (odd_steps - zero_steps) // repetitions

    # In the lower Christoffel increment word, horizontal symbols are 0 and
    # vertical symbols are 1.  Mapping 0 -> parity block "1" and
    # 1 -> parity block "10" reconstructs the lower-mechanical parity word.
    left = _ODD
    right = _ODD_EVEN

    # The target vector is horizontal * left + vertical * right.  Batched
    # Stern--Brocot moves are the subtractive Euclidean algorithm on these
    # coefficients.  Word updates preserve the Christoffel concatenation law.
    left_coefficient = horizontal
    right_coefficient = vertical
    while left_coefficient != right_coefficient:
        if left_coefficient > right_coefficient:
            moves = (left_coefficient - 1) // right_coefficient
            left_power = repeat_summary(left, moves, modulus=modulus)
            right = concatenate_summaries(left_power, right, modulus=modulus)
            left_coefficient -= moves * right_coefficient
        else:
            moves = (right_coefficient - 1) // left_coefficient
            right_power = repeat_summary(right, moves, modulus=modulus)
            left = concatenate_summaries(left, right_power, modulus=modulus)
            right_coefficient -= moves * left_coefficient

    primitive = concatenate_summaries(left, right, modulus=modulus)
    result = repeat_summary(primitive, repetitions, modulus=modulus)
    expected_length = odd_steps + zero_steps
    if result.length != expected_length or result.odd_steps != odd_steps:
        raise ArithmeticError("compressed Christoffel construction has wrong counts")
    return result


def mechanical_ab_numerator(odd_steps: int, zero_steps: int) -> int:
    """Return the exact lower-mechanical AB translation numerator."""
    return lower_mechanical_parity_summary(odd_steps, zero_steps).numerator


def mechanical_ab_numerator_mod(odd_steps: int, zero_steps: int, modulus: int) -> int:
    """Return the lower-mechanical AB numerator modulo ``modulus``."""
    return lower_mechanical_parity_summary(
        odd_steps,
        zero_steps,
        modulus=modulus,
    ).numerator


def mechanical_interval_weight_sum(
    odd_steps: int,
    zero_steps: int,
    start: int,
    stop: int,
    *,
    modulus: int | None = None,
) -> int:
    """Return ``sum(omega_t for t in range(start, stop))`` compressed.

    The interval is sliced from a compressed Christoffel increment program;
    the mechanical word is never expanded.  When ``modulus`` is supplied, all
    affine compositions and the returned weight sum are reduced modulo it.
    """
    if not 0 <= start < stop <= odd_steps:
        raise ValueError("interval must satisfy 0 <= start < stop <= odd_steps")
    if modulus is not None and modulus <= 0:
        raise ValueError("modulus must be positive")

    program = _lower_mechanical_increment_program(
        odd_steps,
        zero_steps,
        modulus=modulus,
    )
    factor = _increment_program_slice(program, start, stop, modulus=modulus)
    total_steps = odd_steps + zero_steps
    two_exponent = (start * total_steps) // odd_steps
    three_exponent = odd_steps - stop
    if modulus is None:
        return 2**two_exponent * 3**three_exponent * factor.numerator
    return (pow(2, two_exponent, modulus) * pow(3, three_exponent, modulus) * factor.numerator) % modulus


def _minimum_ratio(
    *candidates: tuple[int, int, int] | None,
) -> tuple[int, int, int] | None:
    available = [candidate for candidate in candidates if candidate is not None]
    if not available:
        return None

    def is_better(
        candidate: tuple[int, int, int],
        current: tuple[int, int, int],
    ) -> bool:
        two_candidate, three_candidate, phase_candidate = candidate
        two_current, three_current, phase_current = current
        left = 2**two_candidate * 3**three_current
        right = 2**two_current * 3**three_candidate
        return left < right or (left == right and phase_candidate < phase_current)

    best = available[0]
    for candidate in available[1:]:
        if is_better(candidate, best):
            best = candidate
    return best


def _concatenate_weight_summaries(
    left: _WeightSummary,
    right: _WeightSummary,
) -> _WeightSummary:
    left_endpoint = (left.length + left.ones, left.length, left.length) if left.ends_in_one else None
    shifted_right_internal = None
    if right.minimum_internal is not None:
        two_exponent, three_exponent, phase = right.minimum_internal
        shifted_right_internal = (
            left.length + left.ones + two_exponent,
            left.length + three_exponent,
            left.length + phase,
        )
    return _WeightSummary(
        length=left.length + right.length,
        ones=left.ones + right.ones,
        minimum_internal=_minimum_ratio(
            left.minimum_internal,
            left_endpoint,
            shifted_right_internal,
        ),
        ends_in_one=right.ends_in_one,
    )


def _repeat_weight_summary(summary: _WeightSummary, count: int) -> _WeightSummary:
    result = _WeightSummary(0, 0, None, False)
    power = summary
    remaining = count
    while remaining:
        if remaining & 1:
            result = _concatenate_weight_summaries(result, power)
        remaining >>= 1
        if remaining:
            power = _concatenate_weight_summaries(power, power)
    return result


def minimum_eligible_singleton(odd_steps: int, zero_steps: int) -> SingletonMinimum:
    """Return the exact rooted singleton minimum from the Christoffel word.

    Eligible phases satisfy ``1 <= p < odd_steps`` and the preceding
    mechanical increment is one.  The returned weight is ``c_p`` and the loss
    is ``c_p / 2``.
    """
    if odd_steps <= 0:
        raise ValueError("odd_steps must be positive")
    if not 0 < zero_steps <= odd_steps:
        raise ValueError("zero_steps must satisfy 0 < zero_steps <= odd_steps")

    if zero_steps == odd_steps:
        if odd_steps == 1:
            raise ArithmeticError("mechanical row has no eligible singleton phase")
        weight = 4 * 3 ** (odd_steps - 2)
        return SingletonMinimum(phase=1, weight=weight, loss=weight // 2)

    repetitions = gcd(odd_steps, zero_steps)
    vertical = zero_steps // repetitions
    horizontal = (odd_steps - zero_steps) // repetitions
    left = _WEIGHT_ZERO
    right = _WEIGHT_ONE
    left_coefficient = horizontal
    right_coefficient = vertical

    while left_coefficient != right_coefficient:
        if left_coefficient > right_coefficient:
            moves = (left_coefficient - 1) // right_coefficient
            right = _concatenate_weight_summaries(
                _repeat_weight_summary(left, moves),
                right,
            )
            left_coefficient -= moves * right_coefficient
        else:
            moves = (right_coefficient - 1) // left_coefficient
            left = _concatenate_weight_summaries(
                left,
                _repeat_weight_summary(right, moves),
            )
            right_coefficient -= moves * left_coefficient

    primitive = _concatenate_weight_summaries(left, right)
    profile = _repeat_weight_summary(primitive, repetitions)
    if profile.length != odd_steps or profile.ones != zero_steps:
        raise ArithmeticError("compressed weight construction has wrong counts")
    if profile.minimum_internal is None:
        raise ArithmeticError("mechanical row has no eligible singleton phase")

    two_exponent, three_exponent, phase = profile.minimum_internal
    weight = 2**two_exponent * 3 ** (odd_steps - 1 - three_exponent)
    return SingletonMinimum(phase=phase, weight=weight, loss=weight // 2)
