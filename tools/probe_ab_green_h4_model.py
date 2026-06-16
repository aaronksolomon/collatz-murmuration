"""One-pass H4 Green-model probe with barrier/overlap observables."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
import sys
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_ab_green_h4_superposition import (
    cached_h2_response,
    fraction_log2,
    h4_word,
    profile_loss_bits,
)
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class H4ModelRecord:
    """One H4 sample with model-facing observables."""

    status: str
    removed_a: int
    inserted_a: int
    removed_b: int
    inserted_b: int
    exact_loss_bits: float
    predicted_loss_bits: float
    error_bits: float
    exact_well: int
    predicted_well: int
    h2_loss_a_bits: float
    h2_loss_b_bits: float
    h2_well_sep: int
    cross_sep: int
    min_event_to_exact_well: int
    min_event_to_predicted_well: int
    lowering_overlap_count: int
    lowering_overlap_near_predicted_well: int
    predicted_floor_margin_bits: float
    floor_fragility: float
    lowering_overlap_fraction: float
    h2_well_sep_fraction: float
    event_to_predicted_well_fraction: float
    cross_sep_fraction: float
    fragility_overlap: float
    correction_at_predicted_well_bits: float
    oracle_corrected_loss_bits: float
    oracle_error_bits: float
    residual_linf_log2: float


def cyclic_gap(start: int, end: int, length: int) -> int:
    """Return forward cyclic gap from start to end."""
    return (end - start) % length


def cyclic_distance(first: int, second: int, length: int) -> int:
    """Return undirected cyclic distance."""
    gap = cyclic_gap(first, second, length)
    return min(gap, length - gap)


def floor_margin_bits(values: tuple[Fraction, ...]) -> float:
    """Return log2 gap between the two lowest positive coordinates."""
    ordered = sorted(values)
    if len(ordered) < 2 or ordered[0] <= 0 or ordered[1] <= 0:
        return float("nan")
    return fraction_log2(ordered[1]) - fraction_log2(ordered[0])


def log2_ratio(numerator: Fraction, denominator: Fraction) -> float:
    """Return approximate log2(numerator / denominator), if positive."""
    if numerator <= 0 or denominator <= 0:
        return float("nan")
    return fraction_log2(numerator) - fraction_log2(denominator)


def capped_fragility(margin_bits: float) -> float:
    """Return a bounded reciprocal floor-margin feature."""
    if not isfinite(margin_bits):
        return float("nan")
    return min(50.0, 1.0 / (margin_bits + 0.02))


def nearby_indices(center: int, *, radius: int, length: int) -> set[int]:
    """Return cyclic indices in a radius around center."""
    return {(center + offset) % length for offset in range(-radius, radius + 1)}


def status_for(
    *,
    predicted_loss_bits: float,
    error_bits: float,
    exact_well: int,
    predicted_well: int,
    high_error: float,
) -> str:
    """Classify one H4 model row."""
    if not isfinite(predicted_loss_bits):
        return "invalid"
    if abs(error_bits) >= high_error:
        return "high_error"
    if exact_well != predicted_well:
        return "well_miss"
    return "ordinary"


def sampled_model_records(
    *,
    row: tuple[int, int],
    samples: int,
    seed: int,
    high_error: float,
    well_radius: int,
    progress_every: int,
    response_cache_limit: int | None,
) -> tuple[H4ModelRecord, ...]:
    """Sample H4 records and compute model-facing coordinates in one pass."""
    rng = random.Random(seed)
    ab_word = uniform_ab_parity_vector(*row)
    ab_profile = cyclic_cocycle_profile(ab_word).fixed_points
    ab_floor = min(ab_profile)
    length = row[0]
    ones = tuple(index for index, bit in enumerate(ab_word) if bit == 1)
    zeros = tuple(index for index, bit in enumerate(ab_word) if bit == 0)
    response_cache = {}
    records = []
    for sample_index in range(1, samples + 1):
        removed_a, removed_b = rng.sample(ones, 2)
        inserted_a, inserted_b = rng.sample(zeros, 2)
        first = cached_h2_response(
            response_cache,
            ab_word,
            removed=removed_a,
            inserted=inserted_a,
            reference_profile=ab_profile,
            cache_limit=response_cache_limit,
        )
        second = cached_h2_response(
            response_cache,
            ab_word,
            removed=removed_b,
            inserted=inserted_b,
            reference_profile=ab_profile,
            cache_limit=response_cache_limit,
        )
        word = h4_word(
            ab_word,
            removed_a=removed_a,
            inserted_a=inserted_a,
            removed_b=removed_b,
            inserted_b=inserted_b,
        )
        exact_values = cyclic_cocycle_profile(word).fixed_points
        predicted_values = tuple(
            base + first_delta + second_delta
            for base, first_delta, second_delta in zip(
                ab_profile,
                first.response,
                second.response,
                strict=True,
            )
        )
        first_values = tuple(
            base + delta for base, delta in zip(ab_profile, first.response, strict=True)
        )
        second_values = tuple(
            base + delta for base, delta in zip(ab_profile, second.response, strict=True)
        )
        h2_loss_a, h2_well_a = profile_loss_bits(first_values, ab_floor)
        h2_loss_b, h2_well_b = profile_loss_bits(second_values, ab_floor)
        exact_loss, exact_well = profile_loss_bits(exact_values, ab_floor)
        predicted_loss, predicted_well = profile_loss_bits(predicted_values, ab_floor)
        error = predicted_loss - exact_loss
        residual = tuple(
            exact - predicted
            for exact, predicted in zip(exact_values, predicted_values, strict=True)
        )
        predicted_neighborhood = nearby_indices(
            predicted_well,
            radius=well_radius,
            length=length,
        )
        lowering_overlap = [
            index
            for index, (first_delta, second_delta) in enumerate(
                zip(first.response, second.response, strict=True)
            )
            if first_delta < 0 and second_delta < 0
        ]
        event_positions = (removed_a, inserted_a, removed_b, inserted_b)
        min_event_to_predicted_well = min(
            cyclic_distance(position, predicted_well, length) for position in event_positions
        )
        cross_sep = min(
            cyclic_distance(removed_a, inserted_b, length),
            cyclic_distance(removed_b, inserted_a, length),
        )
        margin = floor_margin_bits(predicted_values)
        fragility = capped_fragility(margin)
        correction = log2_ratio(
            exact_values[predicted_well],
            predicted_values[predicted_well],
        )
        oracle_loss = (
            max(0.0, predicted_loss - correction)
            if isfinite(predicted_loss) and isfinite(correction)
            else float("nan")
        )
        residual_linf = max(abs(value) for value in residual)
        records.append(
            H4ModelRecord(
                status=status_for(
                    predicted_loss_bits=predicted_loss,
                    error_bits=error,
                    exact_well=exact_well,
                    predicted_well=predicted_well,
                    high_error=high_error,
                ),
                removed_a=removed_a,
                inserted_a=inserted_a,
                removed_b=removed_b,
                inserted_b=inserted_b,
                exact_loss_bits=exact_loss,
                predicted_loss_bits=predicted_loss,
                error_bits=error,
                exact_well=exact_well,
                predicted_well=predicted_well,
                h2_loss_a_bits=h2_loss_a,
                h2_loss_b_bits=h2_loss_b,
                h2_well_sep=cyclic_distance(h2_well_a, h2_well_b, length),
                cross_sep=cross_sep,
                min_event_to_exact_well=min(
                    cyclic_distance(position, exact_well, length)
                    for position in event_positions
                ),
                min_event_to_predicted_well=min_event_to_predicted_well,
                lowering_overlap_count=len(lowering_overlap),
                lowering_overlap_near_predicted_well=sum(
                    index in predicted_neighborhood for index in lowering_overlap
                ),
                predicted_floor_margin_bits=margin,
                floor_fragility=fragility,
                lowering_overlap_fraction=len(lowering_overlap) / length,
                h2_well_sep_fraction=cyclic_distance(h2_well_a, h2_well_b, length)
                / length,
                event_to_predicted_well_fraction=min_event_to_predicted_well / length,
                cross_sep_fraction=cross_sep / length,
                fragility_overlap=fragility
                * sum(index in predicted_neighborhood for index in lowering_overlap)
                if isfinite(fragility)
                else float("nan"),
                correction_at_predicted_well_bits=correction,
                oracle_corrected_loss_bits=oracle_loss,
                oracle_error_bits=oracle_loss - exact_loss
                if isfinite(oracle_loss)
                else float("nan"),
                residual_linf_log2=fraction_log2(residual_linf),
            )
        )
        if progress_every and sample_index % progress_every == 0:
            print(
                f"progress row={row[0]},{row[1]} samples={sample_index}/{samples} "
                f"h2_cache={len(response_cache)}",
                file=sys.stderr,
                flush=True,
            )
    return tuple(records)


def quantile(values: list[float], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        return float("nan")
    ordered = sorted(values)
    index = min(len(ordered) - 1, round(fraction * (len(ordered) - 1)))
    return ordered[index]


def print_report(records: tuple[H4ModelRecord, ...]) -> None:
    """Print compact model-probe report."""
    from collections import Counter

    status_counts = Counter(record.status for record in records)
    finite = [record for record in records if isfinite(record.predicted_loss_bits)]
    raw_errors = [abs(record.error_bits) for record in finite]
    oracle_errors = [
        abs(record.oracle_error_bits)
        for record in finite
        if isfinite(record.oracle_error_bits)
    ]
    print("# H4 Green Model Probe")
    print()
    print("| status | count |")
    print("|---|---:|")
    for status, count in status_counts.most_common():
        print(f"| {status} | {count} |")
    print()
    print("| metric | value |")
    print("|---|---:|")
    print(f"| finite rows | `{len(finite)}` |")
    print(f"| raw abs error q50 | `{quantile(raw_errors, 0.5):.6f}` |")
    print(f"| raw abs error q90 | `{quantile(raw_errors, 0.9):.6f}` |")
    print(f"| raw abs error max | `{max(raw_errors) if raw_errors else float('nan'):.6f}` |")
    print(f"| oracle abs error q90 | `{quantile(oracle_errors, 0.9):.6f}` |")
    print(
        f"| oracle abs error max | "
        f"`{max(oracle_errors) if oracle_errors else float('nan'):.6f}` |"
    )


def write_csv(path: Path, records: tuple[H4ModelRecord, ...]) -> None:
    """Write model-probe records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = tuple(H4ModelRecord.__dataclass_fields__)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow(tuple(getattr(record, field) for field in fields))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--samples", type=int, default=1000)
    parser.add_argument("--seed", type=int, default=20260615)
    parser.add_argument("--high-error", type=float, default=1.0)
    parser.add_argument("--well-radius", type=int, default=4)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument(
        "--response-cache-limit",
        type=int,
        default=0,
        help="maximum H2 response vectors to cache; use 0 to disable caching",
    )
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if args.samples <= 0:
        raise SystemExit("--samples must be positive")
    if args.high_error <= 0:
        raise SystemExit("--high-error must be positive")
    if args.well_radius < 0:
        raise SystemExit("--well-radius must be nonnegative")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")
    if args.response_cache_limit is not None and args.response_cache_limit < 0:
        raise SystemExit("--response-cache-limit must be nonnegative")

    records = sampled_model_records(
        row=args.row,
        samples=args.samples,
        seed=args.seed,
        high_error=args.high_error,
        well_radius=args.well_radius,
        progress_every=args.progress_every,
        response_cache_limit=args.response_cache_limit,
    )
    print_report(records)
    if args.csv is not None:
        write_csv(args.csv, records)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
