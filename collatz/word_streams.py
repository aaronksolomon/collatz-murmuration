"""Position-stream word samplers for large fixed Collatz rows."""

from __future__ import annotations

import random
from collections.abc import Iterable
from dataclasses import dataclass


@dataclass(frozen=True)
class PositionSample:
    """A sampled fixed-row word represented by one-bit positions."""

    family: str
    length: int
    odd_steps: int
    positions: tuple[int, ...]
    seed: int | None = None
    parameters: str = ""


def validate_row(length: int, odd_steps: int) -> None:
    """Validate fixed-row dimensions."""
    if length <= 0:
        raise ValueError("length must be positive")
    if odd_steps < 0 or odd_steps > length:
        raise ValueError("odd_steps must be between 0 and length")


def validate_positions(
    positions: Iterable[int],
    *,
    length: int,
    odd_steps: int,
) -> tuple[int, ...]:
    """Return sorted validated one-bit positions."""
    validate_row(length, odd_steps)
    ordered = tuple(sorted(int(position) for position in positions))
    if len(ordered) != odd_steps:
        raise ValueError("position count must equal odd_steps")
    if len(set(ordered)) != len(ordered):
        raise ValueError("positions must be unique")
    if ordered and (ordered[0] < 0 or ordered[-1] >= length):
        raise ValueError("positions must lie in [0, length)")
    return ordered


def positions_to_word(positions: Iterable[int], *, length: int) -> tuple[int, ...]:
    """Expand positions to a tuple word for small-row tests."""
    position_set = set(positions)
    return tuple(int(index in position_set) for index in range(length))


def positions_to_mpz(positions: Iterable[int]):
    """Pack one-bit positions into a ``gmpy2.mpz`` bitset."""
    from gmpy2 import mpz

    value = mpz(0)
    for position in positions:
        value |= mpz(1) << position
    return value


def balanced_positions(length: int, odd_steps: int) -> tuple[int, ...]:
    """Return a balanced fixed-row position set.

    This is the position-stream analogue of the most-even support placement:
    the ``k``-th one is placed at ``floor(k * length / odd_steps)``.
    """
    validate_row(length, odd_steps)
    if odd_steps == 0:
        return ()
    return tuple((k * length) // odd_steps for k in range(odd_steps))


def uniform_fixed_row_positions(
    length: int,
    odd_steps: int,
    *,
    rng: random.Random,
) -> tuple[int, ...]:
    """Return uniformly sampled fixed-row one-bit positions."""
    validate_row(length, odd_steps)
    return tuple(sorted(rng.sample(range(length), odd_steps)))


def exchange_shell_positions(
    length: int,
    odd_steps: int,
    *,
    rng: random.Random,
    exchanges: int,
    radius: int = 8,
) -> tuple[int, ...]:
    """Return a small perturbation of the balanced positions."""
    if exchanges < 0:
        raise ValueError("exchanges must be non-negative")
    if radius <= 0:
        raise ValueError("radius must be positive")

    positions = list(balanced_positions(length, odd_steps))
    occupied = set(positions)
    if not positions:
        return ()

    for _ in range(exchanges):
        source_index = rng.randrange(len(positions))
        old_position = positions[source_index]
        for _attempt in range(2 * radius + 1):
            delta = rng.randint(-radius, radius)
            if delta == 0:
                continue
            new_position = old_position + delta
            if 0 <= new_position < length and new_position not in occupied:
                occupied.remove(old_position)
                occupied.add(new_position)
                positions[source_index] = new_position
                break
    return tuple(sorted(positions))


def _move_positions(
    positions: list[int],
    *,
    sources: list[int],
    targets: list[int],
    moves: int,
    rng: random.Random,
) -> list[int]:
    """Move up to ``moves`` occupied source positions into empty targets."""
    occupied = set(positions)
    source_pool = [position for position in sources if position in occupied]
    target_pool = [position for position in targets if position not in occupied]
    rng.shuffle(source_pool)
    rng.shuffle(target_pool)
    for old_position, new_position in zip(source_pool[:moves], target_pool[:moves], strict=False):
        occupied.remove(old_position)
        occupied.add(new_position)
    return sorted(occupied)


def discrepancy_band_positions(
    length: int,
    odd_steps: int,
    *,
    rng: random.Random,
    moves: int,
    band_width: int,
) -> tuple[int, ...]:
    """Return a balanced word with an overdense interval band."""
    if moves < 0:
        raise ValueError("moves must be non-negative")
    if band_width <= 0:
        raise ValueError("band_width must be positive")
    positions = list(balanced_positions(length, odd_steps))
    start = rng.randrange(max(1, length - band_width + 1))
    end = min(length, start + band_width)
    sources = [position for position in positions if not start <= position < end]
    targets = list(range(start, end))
    moved = _move_positions(positions, sources=sources, targets=targets, moves=moves, rng=rng)
    return validate_positions(moved, length=length, odd_steps=odd_steps)


def run_defect_positions(
    length: int,
    odd_steps: int,
    *,
    rng: random.Random,
    moves: int,
    run_width: int,
) -> tuple[int, ...]:
    """Return a balanced word with a forced low-density/zero-run window."""
    if moves < 0:
        raise ValueError("moves must be non-negative")
    if run_width <= 0:
        raise ValueError("run_width must be positive")
    positions = list(balanced_positions(length, odd_steps))
    start = rng.randrange(max(1, length - run_width + 1))
    end = min(length, start + run_width)
    sources = [position for position in positions if start <= position < end]
    targets = [position for position in range(length) if position < start or position >= end]
    moved = _move_positions(positions, sources=sources, targets=targets, moves=moves, rng=rng)
    return validate_positions(moved, length=length, odd_steps=odd_steps)


def integer_itinerary_suffix_bits(start: int, suffix_length: int) -> tuple[int, ...]:
    """Return accelerated Collatz parity bits from an integer start."""
    if start <= 0:
        raise ValueError("integer itinerary start must be positive")
    if suffix_length < 0:
        raise ValueError("suffix_length must be non-negative")
    value = start
    bits = []
    for _ in range(suffix_length):
        bit = value & 1
        bits.append(bit)
        value = (3 * value + 1) // 2 if bit else value // 2
        if value <= 0:
            value = 1
    return tuple(bits)


def integer_suffix_positions(
    length: int,
    odd_steps: int,
    *,
    rng: random.Random,
    suffix_length: int,
    start_value: int,
) -> tuple[int, ...]:
    """Return a word with a high suffix from an integer parity itinerary."""
    if suffix_length <= 0 or suffix_length > length:
        raise ValueError("suffix_length must be in [1, length]")
    prefix_length = length - suffix_length
    suffix_bits = integer_itinerary_suffix_bits(start_value, suffix_length)
    suffix_ones = sum(suffix_bits)
    prefix_ones = odd_steps - suffix_ones
    if prefix_ones < 0:
        suffix_one_positions = [index for index, bit in enumerate(suffix_bits) if bit]
        rng.shuffle(suffix_one_positions)
        remove_count = -prefix_ones
        suffix_bits_list = list(suffix_bits)
        for index in suffix_one_positions[:remove_count]:
            suffix_bits_list[index] = 0
        suffix_bits = tuple(suffix_bits_list)
        suffix_ones = sum(suffix_bits)
        prefix_ones = odd_steps - suffix_ones
    if prefix_ones > prefix_length:
        suffix_zero_positions = [index for index, bit in enumerate(suffix_bits) if not bit]
        rng.shuffle(suffix_zero_positions)
        add_count = prefix_ones - prefix_length
        suffix_bits_list = list(suffix_bits)
        for index in suffix_zero_positions[:add_count]:
            suffix_bits_list[index] = 1
        suffix_bits = tuple(suffix_bits_list)
        suffix_ones = sum(suffix_bits)
        prefix_ones = odd_steps - suffix_ones
    prefix_positions = balanced_positions(prefix_length, prefix_ones)
    suffix_positions = tuple(prefix_length + index for index, bit in enumerate(suffix_bits) if bit)
    return validate_positions(prefix_positions + suffix_positions, length=length, odd_steps=odd_steps)


def sample_positions(
    *,
    family: str,
    length: int,
    odd_steps: int,
    seed: int,
    exchanges: int = 4,
    radius: int = 8,
    defect_size: int = 64,
    band_width: int | None = None,
    suffix_length: int | None = None,
) -> PositionSample:
    """Return one replayable position-stream sample."""
    rng = random.Random(seed)
    if family == "balanced":
        positions = balanced_positions(length, odd_steps)
        return PositionSample(family, length, odd_steps, positions, None)
    if family == "uniform_fixed_row":
        positions = uniform_fixed_row_positions(length, odd_steps, rng=rng)
        return PositionSample(family, length, odd_steps, positions, seed)
    if family == "exchange_shell":
        positions = exchange_shell_positions(
            length,
            odd_steps,
            rng=rng,
            exchanges=exchanges,
            radius=radius,
        )
        return PositionSample(
            family,
            length,
            odd_steps,
            positions,
            seed,
            parameters=f"exchanges={exchanges};radius={radius}",
        )
    if family == "discrepancy_band":
        width = band_width or max(1, length // 20)
        positions = discrepancy_band_positions(
            length,
            odd_steps,
            rng=rng,
            moves=defect_size,
            band_width=width,
        )
        return PositionSample(
            family,
            length,
            odd_steps,
            positions,
            seed,
            parameters=f"moves={defect_size};band_width={width}",
        )
    if family == "run_defect":
        width = band_width or max(1, length // 20)
        positions = run_defect_positions(
            length,
            odd_steps,
            rng=rng,
            moves=defect_size,
            run_width=width,
        )
        return PositionSample(
            family,
            length,
            odd_steps,
            positions,
            seed,
            parameters=f"moves={defect_size};run_width={width}",
        )
    if family == "integer_suffix":
        actual_suffix_length = suffix_length or min(length, 512)
        start_value = rng.randrange(1, 1 << 32) | 1
        positions = integer_suffix_positions(
            length,
            odd_steps,
            rng=rng,
            suffix_length=actual_suffix_length,
            start_value=start_value,
        )
        return PositionSample(
            family,
            length,
            odd_steps,
            positions,
            seed,
            parameters=f"suffix_length={actual_suffix_length};start_value={start_value}",
        )
    raise ValueError(f"unknown sampler family: {family}")
