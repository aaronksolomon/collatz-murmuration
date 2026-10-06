"""Scan H4 superposition errors for missing locality features."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import sys
from collections import Counter, defaultdict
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
class H4Input:
    """One H4 superposition record."""

    removed_a: int
    inserted_a: int
    removed_b: int
    inserted_b: int
    exact_loss_bits: float
    predicted_loss_bits: float
    error_bits: float
    exact_well: int
    predicted_well: int


@dataclass(frozen=True)
class FeatureRecord:
    """Derived features for one H4 interaction."""

    source: H4Input
    status: str
    cross_sep: int
    min_event_to_exact_well: int
    min_event_to_predicted_well: int
    h2_loss_a_bits: float
    h2_loss_b_bits: float
    h2_well_sep: int
    lowering_overlap_count: int
    lowering_overlap_near_predicted_well: int
    predicted_floor_margin_bits: float
    correction_at_predicted_well_bits: float
    residual_at_predicted_well_log2: float
    residual_linf_log2: float


def read_h4(path: Path) -> tuple[H4Input, ...]:
    """Read H4 superposition CSV."""
    records = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            records.append(
                H4Input(
                    removed_a=int(row["removed_a"]),
                    inserted_a=int(row["inserted_a"]),
                    removed_b=int(row["removed_b"]),
                    inserted_b=int(row["inserted_b"]),
                    exact_loss_bits=float(row["exact_loss_bits"]),
                    predicted_loss_bits=float(row["predicted_loss_bits"]),
                    error_bits=float(row["error_bits"]),
                    exact_well=int(row["exact_well"]),
                    predicted_well=int(row["predicted_well"]),
                )
            )
    return tuple(records)


def cyclic_gap(start: int, end: int, length: int) -> int:
    """Return forward cyclic gap from start to end."""
    return (end - start) % length


def cyclic_distance(first: int, second: int, length: int) -> int:
    """Return undirected cyclic distance."""
    gap = cyclic_gap(first, second, length)
    return min(gap, length - gap)


def status_for(record: H4Input, *, high_error: float) -> str:
    """Classify one record by prediction status."""
    if not isfinite(record.predicted_loss_bits):
        return "invalid"
    if abs(record.error_bits) >= high_error:
        return "high_error"
    if record.exact_well != record.predicted_well:
        return "well_miss"
    return "ordinary"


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


def nearby_indices(center: int, *, radius: int, length: int) -> set[int]:
    """Return cyclic indices in a radius around center."""
    return {(center + offset) % length for offset in range(-radius, radius + 1)}


def scan_features(
    records: tuple[H4Input, ...],
    *,
    row: tuple[int, int],
    high_error: float,
    well_radius: int,
    progress_every: int = 0,
    response_cache_limit: int | None = None,
) -> tuple[FeatureRecord, ...]:
    """Compute candidate missing features for H4 interactions."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_profile = cyclic_cocycle_profile(ab_word).fixed_points
    ab_floor = min(ab_profile)
    length = row[0]
    response_cache = {}
    features = []
    for record_index, record in enumerate(records, start=1):
        first = cached_h2_response(
            response_cache,
            ab_word,
            removed=record.removed_a,
            inserted=record.inserted_a,
            reference_profile=ab_profile,
            cache_limit=response_cache_limit,
        )
        second = cached_h2_response(
            response_cache,
            ab_word,
            removed=record.removed_b,
            inserted=record.inserted_b,
            reference_profile=ab_profile,
            cache_limit=response_cache_limit,
        )
        word = h4_word(
            ab_word,
            removed_a=record.removed_a,
            inserted_a=record.inserted_a,
            removed_b=record.removed_b,
            inserted_b=record.inserted_b,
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
        residual = tuple(
            exact - predicted
            for exact, predicted in zip(exact_values, predicted_values, strict=True)
        )
        predicted_neighborhood = nearby_indices(
            record.predicted_well,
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
        event_positions = (
            record.removed_a,
            record.inserted_a,
            record.removed_b,
            record.inserted_b,
        )
        residual_linf = max(abs(value) for value in residual)
        features.append(
            FeatureRecord(
                source=record,
                status=status_for(record, high_error=high_error),
                cross_sep=min(
                    cyclic_distance(record.removed_a, record.inserted_b, length),
                    cyclic_distance(record.removed_b, record.inserted_a, length),
                ),
                min_event_to_exact_well=min(
                    cyclic_distance(position, record.exact_well, length)
                    for position in event_positions
                ),
                min_event_to_predicted_well=min(
                    cyclic_distance(position, record.predicted_well, length)
                    for position in event_positions
                ),
                h2_loss_a_bits=h2_loss_a,
                h2_loss_b_bits=h2_loss_b,
                h2_well_sep=cyclic_distance(h2_well_a, h2_well_b, length),
                lowering_overlap_count=len(lowering_overlap),
                lowering_overlap_near_predicted_well=sum(
                    index in predicted_neighborhood for index in lowering_overlap
                ),
                predicted_floor_margin_bits=floor_margin_bits(predicted_values),
                correction_at_predicted_well_bits=log2_ratio(
                    exact_values[record.predicted_well],
                    predicted_values[record.predicted_well],
                ),
                residual_at_predicted_well_log2=fraction_log2(
                    abs(residual[record.predicted_well])
                ),
                residual_linf_log2=fraction_log2(residual_linf),
            )
        )
        if progress_every and record_index % progress_every == 0:
            print(
                f"progress row={row[0]},{row[1]} records={record_index}/{len(records)} "
                f"h2_cache={len(response_cache)}",
                file=sys.stderr,
                flush=True,
            )
    return tuple(features)


def write_csv(path: Path, records: tuple[FeatureRecord, ...]) -> None:
    """Write per-record features."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = (
        "status",
        "removed_a",
        "inserted_a",
        "removed_b",
        "inserted_b",
        "exact_loss_bits",
        "predicted_loss_bits",
        "error_bits",
        "exact_well",
        "predicted_well",
        "cross_sep",
        "min_event_to_exact_well",
        "min_event_to_predicted_well",
        "h2_loss_a_bits",
        "h2_loss_b_bits",
        "h2_well_sep",
        "lowering_overlap_count",
        "lowering_overlap_near_predicted_well",
        "predicted_floor_margin_bits",
        "correction_at_predicted_well_bits",
        "residual_at_predicted_well_log2",
        "residual_linf_log2",
    )
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for item in records:
            source = item.source
            writer.writerow(
                (
                    item.status,
                    source.removed_a,
                    source.inserted_a,
                    source.removed_b,
                    source.inserted_b,
                    f"{source.exact_loss_bits:.17g}",
                    f"{source.predicted_loss_bits:.17g}",
                    f"{source.error_bits:.17g}",
                    source.exact_well,
                    source.predicted_well,
                    item.cross_sep,
                    item.min_event_to_exact_well,
                    item.min_event_to_predicted_well,
                    f"{item.h2_loss_a_bits:.17g}",
                    f"{item.h2_loss_b_bits:.17g}",
                    item.h2_well_sep,
                    item.lowering_overlap_count,
                    item.lowering_overlap_near_predicted_well,
                    f"{item.predicted_floor_margin_bits:.17g}",
                    f"{item.correction_at_predicted_well_bits:.17g}",
                    f"{item.residual_at_predicted_well_log2:.17g}",
                    f"{item.residual_linf_log2:.17g}",
                )
            )


def bucket(value: float, width: float) -> str:
    """Return numeric bucket label."""
    if not isfinite(value):
        return "nonfinite"
    start = width * int(value // width)
    return f"{start:g}-{start + width:g}"


def mean(values: list[float]) -> float:
    """Return mean of finite values."""
    finite = [value for value in values if isfinite(value)]
    return sum(finite) / len(finite) if finite else float("nan")


def print_report(records: tuple[FeatureRecord, ...]) -> None:
    """Print high-signal feature scan tables."""
    status_counts = Counter(item.status for item in records)
    print("# H4 Feature Scan")
    print()
    print("| status | count | mean abs error | mean correction at predicted well |")
    print("|---|---:|---:|---:|")
    by_status: dict[str, list[FeatureRecord]] = defaultdict(list)
    for item in records:
        by_status[item.status].append(item)
    for status, count in status_counts.most_common():
        group = by_status[status]
        print(
            f"| {status} | {count} | "
            f"{mean([abs(item.source.error_bits) for item in group]):.6f} | "
            f"{mean([item.correction_at_predicted_well_bits for item in group]):.6f} |"
        )

    print()
    print("## Candidate Feature Buckets")
    print()
    print("| feature | bucket | count | bad rate | mean abs error |")
    print("|---|---|---:|---:|---:|")
    feature_buckets = {
        "event_to_pred_well": [
            (bucket(item.min_event_to_predicted_well, 8), item) for item in records
        ],
        "h2_well_sep": [(bucket(item.h2_well_sep, 8), item) for item in records],
        "lowering_overlap": [
            (bucket(item.lowering_overlap_count, 16), item) for item in records
        ],
        "lowering_overlap_near_well": [
            (str(item.lowering_overlap_near_predicted_well), item) for item in records
        ],
        "predicted_floor_margin": [
            (bucket(item.predicted_floor_margin_bits, 0.25), item) for item in records
        ],
    }
    rows = []
    for feature, pairs in feature_buckets.items():
        grouped: dict[str, list[FeatureRecord]] = defaultdict(list)
        for label, item in pairs:
            grouped[label].append(item)
        for label, group in grouped.items():
            if len(group) < 8:
                continue
            bad = sum(item.status in {"invalid", "high_error"} for item in group)
            rows.append(
                (
                    bad / len(group),
                    mean([abs(item.source.error_bits) for item in group]),
                    feature,
                    label,
                    len(group),
                )
            )
    for bad_rate, mean_error, feature, label, count in sorted(rows, reverse=True)[:18]:
        print(f"| {feature} | {label} | {count} | {bad_rate:.3f} | {mean_error:.6f} |")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--h4-csv", type=Path, required=True)
    parser.add_argument("--high-error", type=float, default=1.0)
    parser.add_argument("--well-radius", type=int, default=4)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument(
        "--response-cache-limit",
        type=int,
        default=None,
        help="maximum H2 response vectors to cache; use 0 to disable caching",
    )
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if args.high_error <= 0:
        raise SystemExit("--high-error must be positive")
    if args.well_radius < 0:
        raise SystemExit("--well-radius must be nonnegative")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")
    if args.response_cache_limit is not None and args.response_cache_limit < 0:
        raise SystemExit("--response-cache-limit must be nonnegative")

    records = scan_features(
        read_h4(args.h4_csv),
        row=args.row,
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
