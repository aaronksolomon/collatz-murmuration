"""Fast cyclic-numerator and floor evaluation for integer-encoded words.

Words use the same fixed-width, most-significant-bit-first convention as
``collatz.cycles.parity_vector_to_int``.  The log engine summarizes bytes and
combines them as a balanced tree, so its work scales with the encoded length
rather than with the size of the resulting exact integer.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class _Summary:
    length: int
    odd_steps: int
    rho: int


@dataclass(frozen=True)
class _LogSummary:
    length: int
    odd_steps: int
    log2_rho: float


@dataclass(frozen=True)
class LogFloorRecord:
    """Log-coordinate cyclic-floor data for one fixed-width word."""

    log2_root_rho_over_d: float
    log2_floor: float
    closure_error: float


def _validate_word(word: int, length: int) -> None:
    if length <= 0:
        raise ValueError("length must be positive")
    if word < 0:
        raise ValueError("word must be non-negative")
    if word.bit_length() > length:
        raise ValueError("word does not fit in length bits")


def _byte_summary(value: int, *, multiplier: int = 3) -> _Summary:
    rho = 0
    denominator = 1
    odd_steps = 0
    for shift in range(7, -1, -1):
        if (value >> shift) & 1:
            rho = multiplier * rho + denominator
            odd_steps += 1
        denominator <<= 1
    return _Summary(8, odd_steps, rho)


_BYTE_SUMMARIES = tuple(_byte_summary(value) for value in range(256))


def _logaddexp2(left: float, right: float) -> float:
    if left == -math.inf:
        return right
    if right == -math.inf:
        return left
    high = max(left, right)
    return high + math.log2(1.0 + math.exp2(-abs(left - right)))


def _word_bytes(word: int, length: int) -> tuple[bytes, int]:
    byte_length = (length + 7) // 8
    padding = 8 * byte_length - length
    return word.to_bytes(byte_length, "big"), padding


def _log_summary_from_int(word: int, length: int, *, multiplier: int = 3) -> _LogSummary:
    _validate_word(word, length)
    if multiplier <= 1:
        raise ValueError("multiplier must be greater than one")
    encoded, padding = _word_bytes(word, length)
    log2_multiplier = math.log2(multiplier)
    level = [
        _LogSummary(
            8,
            summary.odd_steps,
            math.log2(summary.rho) if summary.rho else -math.inf,
        )
        for value in encoded
        for summary in (_byte_summary(value, multiplier=multiplier) if multiplier != 3 else _BYTE_SUMMARIES[value],)
    ]
    while len(level) > 1:
        next_level = []
        for index in range(0, len(level) - 1, 2):
            left = level[index]
            right = level[index + 1]
            next_level.append(
                _LogSummary(
                    left.length + right.length,
                    left.odd_steps + right.odd_steps,
                    _logaddexp2(
                        left.log2_rho + right.odd_steps * log2_multiplier,
                        left.length + right.log2_rho,
                    ),
                )
            )
        if len(level) % 2:
            next_level.append(level[-1])
        level = next_level
    summary = level[0]
    return _LogSummary(length, summary.odd_steps, summary.log2_rho - padding)


def cyclic_numerator_log2_from_int(
    word: int,
    length: int,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> float:
    """Return ``log2(rho)`` without constructing the full numerator."""
    if offset <= 0:
        raise ValueError("offset must be positive")
    summary = _log_summary_from_int(word, length, multiplier=multiplier)
    return summary.log2_rho + math.log2(offset)


def cyclic_numerator_from_int(
    word: int,
    length: int,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> int:
    """Return the exact numerator using balanced byte-summary composition."""
    _validate_word(word, length)
    if multiplier <= 1:
        raise ValueError("multiplier must be greater than one")
    encoded, padding = _word_bytes(word, length)
    level = [
        _byte_summary(value, multiplier=multiplier) if multiplier != 3 else _BYTE_SUMMARIES[value] for value in encoded
    ]
    while len(level) > 1:
        next_level = []
        power_cache: dict[int, int] = {}
        for index in range(0, len(level) - 1, 2):
            left = level[index]
            right = level[index + 1]
            multiplier_power = power_cache.setdefault(right.odd_steps, multiplier**right.odd_steps)
            next_level.append(
                _Summary(
                    left.length + right.length,
                    left.odd_steps + right.odd_steps,
                    multiplier_power * left.rho + (right.rho << left.length),
                )
            )
        if len(level) % 2:
            next_level.append(level[-1])
        level = next_level
    return offset * (level[0].rho >> padding)


def cyclic_numerator_mod_from_int(
    word: int,
    length: int,
    modulus: int,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> int:
    """Return ``rho mod modulus`` by balanced modular composition."""
    _validate_word(word, length)
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    if modulus % 2 == 0:
        raise ValueError("modulus must be odd")
    if multiplier <= 1:
        raise ValueError("multiplier must be greater than one")
    encoded, padding = _word_bytes(word, length)
    level = [
        _byte_summary(value, multiplier=multiplier) if multiplier != 3 else _BYTE_SUMMARIES[value] for value in encoded
    ]
    while len(level) > 1:
        next_level = []
        multiplier_cache: dict[int, int] = {}
        shift_cache: dict[int, int] = {}
        for index in range(0, len(level) - 1, 2):
            left = level[index]
            right = level[index + 1]
            multiplier_power = multiplier_cache.setdefault(
                right.odd_steps,
                pow(multiplier, right.odd_steps, modulus),
            )
            shift_power = shift_cache.setdefault(left.length, pow(2, left.length, modulus))
            next_level.append(
                _Summary(
                    left.length + right.length,
                    left.odd_steps + right.odd_steps,
                    (multiplier_power * left.rho + shift_power * right.rho) % modulus,
                )
            )
        if len(level) % 2:
            next_level.append(level[-1])
        level = next_level
    inverse_padding = pow(pow(2, padding, modulus), -1, modulus) if padding else 1
    return (offset * level[0].rho * inverse_padding) % modulus


def denominator_log2(length: int, odd_steps: int, *, multiplier: int = 3) -> float:
    """Return ``log2(2**length - multiplier**odd_steps)`` stably."""
    if length <= 0:
        raise ValueError("length must be positive")
    if not 0 <= odd_steps <= length:
        raise ValueError("odd_steps must be between zero and length")
    gap = length - odd_steps * math.log2(multiplier)
    if gap <= 0:
        raise ValueError("denominator must be positive")
    return length + math.log1p(-math.exp2(-gap)) / math.log(2.0)


def cyclic_floor_record_from_int(word: int, length: int, *, multiplier: int = 3) -> LogFloorRecord:
    """Return root, cyclic-floor, and closure logs in one pass setup.

    The rotation recurrence is evaluated entirely in log coordinates.  The
    closure error is the final minus initial log coordinate after one word and
    is a useful numerical audit for very long rows.
    """
    summary = _log_summary_from_int(word, length, multiplier=multiplier)
    log2_denominator = denominator_log2(length, summary.odd_steps, multiplier=multiplier)
    initial = summary.log2_rho - log2_denominator
    current = initial
    minimum = initial
    log2_multiplier = math.log2(multiplier)
    encoded, padding = _word_bytes(word, length)
    bit_index = 0
    for value in encoded:
        for shift in range(7, -1, -1):
            if bit_index < padding:
                bit_index += 1
                continue
            if (value >> shift) & 1:
                current = _logaddexp2(current + log2_multiplier, 0.0) - 1.0
            else:
                current -= 1.0
            minimum = min(minimum, current)
            bit_index += 1
    return LogFloorRecord(
        log2_root_rho_over_d=initial,
        log2_floor=minimum,
        closure_error=current - initial,
    )


def cyclic_floor_log2_from_int(word: int, length: int, *, multiplier: int = 3) -> tuple[float, float]:
    """Return ``(min_rotation log2(rho/D), closure_error)``."""
    record = cyclic_floor_record_from_int(word, length, multiplier=multiplier)
    return record.log2_floor, record.closure_error
