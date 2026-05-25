"""Small exact diagnostics for Hercher-style admissibility experiments."""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations

import pandas as pd

from collatz.cycle_analysis import as_word, is_ab_candidate, structural_class
from collatz.cycles import (
    CycleAffine,
    affine_for_parity_vector,
    all_words_with_u,
    boundary_run_pairs,
    canonical_parity_vector,
    cycle_coordinate_vector,
    cycle_denominator,
    cyclic_numerator,
    one_count,
)


def local_minimum_count(parity_vector) -> int:
    """Return the number of cyclic local-minimum blocks."""
    return len(boundary_run_pairs(parity_vector))


def parity_from_run_pairs(run_pairs) -> tuple[int, ...]:
    """Build a parity word from cyclic `(one_run, zero_run)` pairs."""
    bits: list[int] = []
    for one_run, zero_run in run_pairs:
        if one_run < 1 or zero_run < 1:
            raise ValueError("run lengths must be positive")
        bits.extend([1] * one_run)
        bits.extend([0] * zero_run)
    if not bits:
        raise ValueError("run_pairs must not be empty")
    return tuple(bits)


def positive_compositions(total: int, parts: int):
    """Yield ordered positive compositions of ``total`` into ``parts``."""
    if total < 1:
        raise ValueError("total must be positive")
    if parts < 1 or parts > total:
        raise ValueError("parts must be between 1 and total")
    for cuts in combinations(range(1, total), parts - 1):
        boundaries = (0, *cuts, total)
        yield tuple(boundaries[index + 1] - boundaries[index] for index in range(parts))


def run_pair_words_with_block_count(length: int, odd_steps: int, block_count: int):
    """Yield canonical words with exactly ``block_count`` local minima."""
    if length <= 0:
        raise ValueError("length must be positive")
    if odd_steps < 0 or odd_steps > length:
        raise ValueError("odd_steps must be between 0 and length")
    zero_count = length - odd_steps
    if block_count < 1 or block_count > min(odd_steps, zero_count):
        raise ValueError("block_count must fit both one and zero counts")

    seen: set[tuple[int, ...]] = set()
    for one_runs in positive_compositions(odd_steps, block_count):
        for zero_runs in positive_compositions(zero_count, block_count):
            word = canonical_parity_vector(
                parity_from_run_pairs(zip(one_runs, zero_runs, strict=True))
            )
            if word in seen:
                continue
            seen.add(word)
            yield word


def extra_zero_count(parity_vector) -> int:
    """Return ``L - m``, the count of zeros beyond isolated descents."""
    pairs = boundary_run_pairs(parity_vector)
    return sum(zero_run - 1 for _, zero_run in pairs)


def zero_run_lengths(parity_vector) -> tuple[int, ...]:
    """Return cyclic zero-run lengths from one local minimum to the next."""
    return tuple(zero_run for _, zero_run in boundary_run_pairs(parity_vector))


def zero_run_profile(parity_vector) -> tuple[int, ...]:
    """Return zero-run lengths sorted from longest to shortest."""
    return tuple(sorted(zero_run_lengths(parity_vector), reverse=True))


def run_pair_profile(parity_vector) -> tuple[tuple[int, int], ...]:
    """Return local `(one_run, zero_run)` pairs sorted from largest to smallest."""
    return tuple(sorted(boundary_run_pairs(parity_vector), reverse=True))


def run_pair_affine(
    one_run: int,
    zero_run: int,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> CycleAffine:
    """Return the affine map for one rise/fall block ``1^k 0^ell``."""
    return affine_for_parity_vector(
        parity_from_run_pairs(((one_run, zero_run),)),
        multiplier=multiplier,
        offset=offset,
    )


def compose_cycle_affines(affines: tuple[CycleAffine, ...]) -> CycleAffine:
    """Compose affine maps represented as ``(a*x+b)/d`` from left to right."""
    if not affines:
        raise ValueError("affines must not be empty")

    coefficient = 1
    additive = 0
    denominator = 1
    for affine in affines:
        coefficient = affine.coefficient * coefficient
        additive = affine.coefficient * additive + affine.offset * denominator
        denominator *= affine.denominator
    return CycleAffine(
        coefficient=coefficient,
        offset=additive,
        denominator=denominator,
    )


def run_pair_cycle_affine(
    run_pairs,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> CycleAffine:
    """Return the full-cycle affine map from rise/fall run pairs."""
    pairs = tuple(run_pairs)
    if not pairs:
        raise ValueError("run_pairs must not be empty")
    return compose_cycle_affines(
        tuple(
            run_pair_affine(
                one_run,
                zero_run,
                multiplier=multiplier,
                offset=offset,
            )
            for one_run, zero_run in pairs
        )
    )


def run_pair_offset_terms(
    run_pairs,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> tuple[int, ...]:
    """Return each block's contribution to the full-cycle numerator.

    For block maps ``f_i(x)=(a_i*x+b_i)/d_i``, the contribution of block ``i``
    to the composed numerator is
    ``b_i * prod_{j<i} d_j * prod_{j>i} a_j``.
    """
    block_affines = tuple(
        run_pair_affine(
            one_run,
            zero_run,
            multiplier=multiplier,
            offset=offset,
        )
        for one_run, zero_run in tuple(run_pairs)
    )
    if not block_affines:
        raise ValueError("run_pairs must not be empty")

    prefix_denominators = [1]
    for affine in block_affines[:-1]:
        prefix_denominators.append(prefix_denominators[-1] * affine.denominator)

    suffix_coefficients = [1] * len(block_affines)
    product = 1
    for index in range(len(block_affines) - 1, -1, -1):
        suffix_coefficients[index] = product
        product *= block_affines[index].coefficient

    return tuple(
        affine.offset * prefix_denominator * suffix_coefficient
        for affine, prefix_denominator, suffix_coefficient in zip(
            block_affines,
            prefix_denominators,
            suffix_coefficients,
            strict=True,
        )
    )


def validate_run_pair_affine_bridge(
    run_pairs,
    *,
    multiplier: int = 3,
    offset: int = 1,
) -> bool:
    """Return whether the run-pair affine map matches the bit-level map."""
    pairs = tuple(run_pairs)
    word = parity_from_run_pairs(pairs)
    bit_affine = affine_for_parity_vector(word, multiplier=multiplier, offset=offset)
    block_affine = run_pair_cycle_affine(pairs, multiplier=multiplier, offset=offset)
    return (
        bit_affine == block_affine
        and block_affine.offset == cyclic_numerator(word, multiplier=multiplier, offset=offset)
        and block_affine.fixed_point_denominator == cycle_denominator(word, multiplier=multiplier)
        and sum(run_pair_offset_terms(pairs, multiplier=multiplier, offset=offset))
        == block_affine.offset
    )


def odd_reciprocal_sum(parity_vector) -> Fraction:
    """Return the reciprocal sum over odd cycle coordinates."""
    bits = canonical_parity_vector(parity_vector)
    coordinates = cycle_coordinate_vector(bits)
    return sum(
        (Fraction(1, coordinate) for bit, coordinate in zip(bits, coordinates, strict=True) if bit),
        start=Fraction(0),
    )


def normalized_odd_reciprocal_load(parity_vector) -> Fraction:
    """Return ``min(x) * sum_{odd x} 1/x / u`` for one positive cycle profile."""
    bits = canonical_parity_vector(parity_vector)
    coordinates = cycle_coordinate_vector(bits)
    minimum = min(coordinates)
    if minimum <= 0:
        raise ValueError("normalized load requires a positive cycle profile")
    return minimum * odd_reciprocal_sum(bits) / one_count(bits)


def row_reciprocal_load_frame(length: int, odd_steps: int) -> pd.DataFrame:
    """Return one exact diagnostic row per parity necklace in a fixed row."""
    necklaces = {canonical_parity_vector(word) for word in all_words_with_u(length, odd_steps)}
    rows = []
    for necklace in necklaces:
        coordinates = cycle_coordinate_vector(necklace)
        rows.append(
            {
                "canonical": as_word(necklace),
                "min_x": min(coordinates),
                "min_x_float": float(min(coordinates)),
                "normalized_odd_reciprocal_load": normalized_odd_reciprocal_load(necklace),
                "load_float": float(normalized_odd_reciprocal_load(necklace)),
                "is_ab_candidate": is_ab_candidate(necklace),
                "structural_class": structural_class(necklace),
                "run_pairs": boundary_run_pairs(necklace),
                "run_pair_profile": run_pair_profile(necklace),
                "zero_run_lengths": zero_run_lengths(necklace),
                "zero_run_profile": zero_run_profile(necklace),
                "local_minimum_count": local_minimum_count(necklace),
                "extra_zero_count": extra_zero_count(necklace),
            }
        )
    return pd.DataFrame(rows).sort_values(
        ["min_x", "normalized_odd_reciprocal_load", "canonical"],
        ascending=[False, True, True],
    )


def best_under_reciprocal_load(
    length: int,
    odd_steps: int,
    *,
    max_load: Fraction = Fraction(3, 4),
) -> pd.Series:
    """Return the highest-floor necklace whose normalized reciprocal load fits."""
    frame = row_reciprocal_load_frame(length, odd_steps)
    feasible = frame[frame["normalized_odd_reciprocal_load"] <= max_load]
    if feasible.empty:
        raise ValueError("no necklace satisfies the requested reciprocal-load bound")
    return feasible.iloc[0]


def best_with_minimum_extra_zeros(
    length: int,
    odd_steps: int,
    *,
    minimum_extra_zeros: int,
) -> pd.Series:
    """Return the highest-floor necklace with ``L-m`` at least the requested value."""
    if minimum_extra_zeros < 0:
        raise ValueError("minimum_extra_zeros must be non-negative")
    frame = row_reciprocal_load_frame(length, odd_steps)
    feasible = frame[frame["extra_zero_count"] >= minimum_extra_zeros]
    if feasible.empty:
        raise ValueError("no necklace satisfies the requested extra-zero bound")
    return feasible.iloc[0]


def best_with_minimum_zero_run(
    length: int,
    odd_steps: int,
    *,
    minimum_zero_run: int,
) -> pd.Series:
    """Return the highest-floor necklace whose zero-runs are all long enough."""
    if minimum_zero_run < 1:
        raise ValueError("minimum_zero_run must be positive")
    frame = row_reciprocal_load_frame(length, odd_steps)
    feasible = frame[
        frame["zero_run_lengths"].map(
            lambda zero_runs: bool(zero_runs) and min(zero_runs) >= minimum_zero_run
        )
    ]
    if feasible.empty:
        raise ValueError("no necklace satisfies the requested minimum zero-run")
    return feasible.iloc[0]


def best_with_block_count(length: int, odd_steps: int, *, block_count: int) -> dict[str, object]:
    """Return the highest-floor word with exactly ``block_count`` local minima."""
    rows = []
    for word in run_pair_words_with_block_count(length, odd_steps, block_count):
        coordinates = cycle_coordinate_vector(word)
        rows.append(
            {
                "canonical": as_word(word),
                "min_x": min(coordinates),
                "run_pairs": boundary_run_pairs(word),
                "run_pair_profile": run_pair_profile(word),
                "zero_run_profile": zero_run_profile(word),
            }
        )
    if not rows:
        raise ValueError("no words generated for requested block count")
    return max(rows, key=lambda row: row["min_x"])


def row_extra_zero_frontier(length: int, odd_steps: int) -> pd.DataFrame:
    """Return the best floor achievable for each lower bound on ``L-m``."""
    frame = row_reciprocal_load_frame(length, odd_steps)
    if frame.empty:
        return frame

    unrestricted_min_x = frame.iloc[0]["min_x"]
    zero_count = length - odd_steps
    rows = []
    for minimum_extra_zeros in range(zero_count):
        winner = frame[frame["extra_zero_count"] >= minimum_extra_zeros].iloc[0]
        zero_runs = winner["zero_run_lengths"]
        rows.append(
            {
                "minimum_extra_zeros": minimum_extra_zeros,
                "extra_zero_fraction": Fraction(minimum_extra_zeros, zero_count),
                "canonical": winner["canonical"],
                "min_x": winner["min_x"],
                "floor_ratio_to_unrestricted": winner["min_x"] / unrestricted_min_x,
                "local_minimum_count": winner["local_minimum_count"],
                "max_zero_run": max(zero_runs) if zero_runs else 0,
                "zero_run_profile": winner["zero_run_profile"],
                "run_pair_profile": winner["run_pair_profile"],
                "run_pairs": winner["run_pairs"],
            }
        )
    return pd.DataFrame(rows)


def row_minimum_zero_run_frontier(length: int, odd_steps: int) -> pd.DataFrame:
    """Return the best floor for each lower bound on every zero-run length."""
    frame = row_reciprocal_load_frame(length, odd_steps)
    if frame.empty:
        return frame

    unrestricted_min_x = frame.iloc[0]["min_x"]
    zero_count = length - odd_steps
    rows = []
    for minimum_zero_run in range(1, zero_count + 1):
        feasible = frame[
            frame["zero_run_lengths"].map(
                lambda zero_runs: bool(zero_runs) and min(zero_runs) >= minimum_zero_run
            )
        ]
        if feasible.empty:
            continue
        winner = feasible.iloc[0]
        rows.append(
            {
                "minimum_zero_run": minimum_zero_run,
                "canonical": winner["canonical"],
                "min_x": winner["min_x"],
                "floor_ratio_to_unrestricted": winner["min_x"] / unrestricted_min_x,
                "zero_run_profile": winner["zero_run_profile"],
                "run_pair_profile": winner["run_pair_profile"],
            }
        )
    return pd.DataFrame(rows)
