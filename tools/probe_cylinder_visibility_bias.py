"""Compare finite-window visibility inside named rooted cylinders.

This probe tests whether the same-cylinder integer bias can be explained by a
one-sided visibility/entry-scale correction.  It compares actual integer
windows matching a Haar-rooted cylinder with symbolic completions of the same
canonical cylinder, oriented either at the Haar root or with integer-observed
root offsets.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import random
from collections import defaultdict
from dataclasses import dataclass
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import accelerated_integer_excursion, minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector
from tools.adversarial_trace_floor import candidate_for_window
from tools.probe_cylinder_extension_tail import CylinderSpec, named_h6_specs, random_completion
from tools.probe_cylinder_residue_supply import bits
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word, rotate
from tools.probe_window_visibility_measure import (
    bits_range,
    ceil_div,
    count_residue_lifts,
    visibility_lower_bound,
)
from tools.profile_parity_cylinders import parity_cylinder_residue
from tools.run_adversarial_trace_grid import chunked
from tools.survey_integer_near_cycles import BitScan, parse_bit_scan, parse_row, seeds_for_scan


@dataclass(frozen=True)
class VisibilityEntry:
    """Exact one-sided entry data for a parity word."""

    lower_bound: int
    floor_entry: int
    interval_count: int


@dataclass(frozen=True)
class CylinderVisibilityRecord:
    """One oriented word record inside a rooted cylinder."""

    source: str
    root_offset: int
    lower_bound_bits: float
    floor_entry_bits: float
    interval_count: int
    interval_count_bits: float
    loss: float
    floor_ratio: float
    actual_start_bits: float | None = None
    entry_matches_actual: bool | None = None


@dataclass(frozen=True)
class CylinderVisibilityStats:
    """Compact report row for one source/cohort."""

    spec: CylinderSpec
    source: str
    count: int
    visible: int
    interval_weight: int
    entry_actual_match_rate: float | None
    root_offset: tuple[float, float, float]
    actual_start_bits: tuple[float, float, float] | None
    lower_bound_bits: tuple[float, float, float]
    floor_entry_bits: tuple[float, float, float]
    interval_count_bits: tuple[float, float, float]
    loss: tuple[float, float, float]
    floor_ratio: tuple[float, float, float]
    loss3_rate: float | None
    floor15_rate: float | None


def first_residue_lift_at_or_above(
    *,
    residue: int,
    modulus: int,
    lower: int,
) -> int:
    """Return the first integer ``>= lower`` in a residue class."""
    if modulus <= 0:
        raise ValueError("modulus must be positive")
    return residue + ceil_div(lower - residue, modulus) * modulus


def visibility_entry(
    word: tuple[int, ...],
    *,
    start_min: int,
    start_max: int,
    floor_value: int,
) -> VisibilityEntry:
    """Return one-sided floor entry and count in the requested start interval."""
    lower_bound = visibility_lower_bound(word, floor_value=floor_value)
    residue = parity_cylinder_residue(word)
    modulus = 1 << len(word)
    floor_entry = first_residue_lift_at_or_above(
        residue=residue,
        modulus=modulus,
        lower=lower_bound,
    )
    interval_count = count_residue_lifts(
        residue=residue,
        modulus=modulus,
        lower=max(start_min, lower_bound),
        upper=start_max,
    )
    return VisibilityEntry(
        lower_bound=lower_bound,
        floor_entry=floor_entry,
        interval_count=interval_count,
    )


def unroot_word(rooted: tuple[int, ...], root_offset: int) -> tuple[int, ...]:
    """Return an observed orientation whose Haar root is at ``root_offset``."""
    if not rooted:
        return rooted
    return rotate(rooted, (-root_offset) % len(rooted))


def log2_positive(value: int) -> float:
    """Return ``log2(value)`` for positive integer values."""
    if value <= 0:
        raise ValueError("value must be positive")
    return log2(value)


def record_for_oriented_word(
    *,
    source: str,
    word: tuple[int, ...],
    root_offset: int,
    loss: float,
    floor_ratio: float,
    start_min: int,
    start_max: int,
    floor_value: int,
    actual_start: int | None = None,
) -> CylinderVisibilityRecord:
    """Score one oriented word by exact finite-window visibility."""
    entry = visibility_entry(
        word,
        start_min=start_min,
        start_max=start_max,
        floor_value=floor_value,
    )
    return CylinderVisibilityRecord(
        source=source,
        root_offset=root_offset,
        lower_bound_bits=log2_positive(entry.lower_bound),
        floor_entry_bits=log2_positive(entry.floor_entry),
        interval_count=entry.interval_count,
        interval_count_bits=log2(entry.interval_count) if entry.interval_count else float("-inf"),
        loss=loss,
        floor_ratio=floor_ratio,
        actual_start_bits=log2(actual_start) if actual_start is not None else None,
        entry_matches_actual=entry.floor_entry == actual_start
        if actual_start is not None
        else None,
    )


def canonical_rooted_word_and_profile(
    word: tuple[int, ...],
    *,
    spec: CylinderSpec,
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
):
    """Return ``(rooted, profile)`` when a word canonicalizes to ``spec``."""
    profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    rooted = rotate(word, profile.minimum_root)
    if rooted[: len(spec.outgoing)] != spec.outgoing:
        return None
    if rooted[-len(spec.incoming) :] != spec.incoming:
        return None
    return rooted, profile


def scan_integer_records_for_specs(  # noqa: C901
    specs: tuple[CylinderSpec, ...],
    *,
    scans: tuple[BitScan, ...],
    max_steps: int,
    stop_floor_bits: int | None,
    start_min: int,
    start_max: int,
    visibility_floor_value: int,
    rng: random.Random,
) -> tuple[int, int, dict[CylinderSpec, tuple[CylinderVisibilityRecord, ...]]]:
    """Scan actual integer windows once and bucket visibility records by spec."""
    if not specs:
        return 0, 0, {}
    row = specs[0].row
    if any(spec.row != row for spec in specs):
        raise ValueError("all specs must use the same row")
    incoming_depth = len(specs[0].incoming)
    outgoing_depth = len(specs[0].outgoing)
    if any(
        len(spec.incoming) != incoming_depth or len(spec.outgoing) != outgoing_depth
        for spec in specs
    ):
        raise ValueError("all specs must use the same cylinder depths")

    spec_by_key = {(spec.incoming, spec.outgoing): spec for spec in specs}
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    stop_below = (1 << stop_floor_bits) if stop_floor_bits is not None else None
    length, _odd_steps = row
    seen = 0
    eligible = 0
    records: dict[CylinderSpec, list[CylinderVisibilityRecord]] = defaultdict(list)
    total_samples = sum(scan.samples or 0 for scan in scans)
    for scan in scans:
        for seed_chunk in chunked(seeds_for_scan(scan, odd_only=True, rng=rng), 10_000):
            for seed in seed_chunk:
                seen += 1
                values, _returned = accelerated_integer_excursion(
                    seed,
                    max_steps=max_steps,
                    stop_below=stop_below,
                )
                if len(values) <= length:
                    continue
                eligible += 1
                for left_index in range(len(values) - length):
                    candidate = candidate_for_window(
                        seed=seed,
                        values=values,
                        left_index=left_index,
                        row=row,
                        ab_word=ab_word,
                        ab_weight=ab_weight,
                    )
                    if candidate is None:
                        continue
                    profile = profile_word(
                        candidate.word,
                        ab_weight=ab_weight,
                        ab_prefixes=ab_prefixes,
                    )
                    rooted = rotate(candidate.word, profile.minimum_root)
                    key = (rooted[-incoming_depth:], rooted[:outgoing_depth])
                    spec = spec_by_key.get(key)
                    if spec is None:
                        continue
                    records[spec].append(
                        record_for_oriented_word(
                            source="integer observed",
                            word=candidate.word,
                            root_offset=profile.minimum_root,
                            loss=profile.weighted_loss_bits,
                            floor_ratio=minimum_reciprocal_prefix_weight(candidate.word)
                            / ab_weight,
                            start_min=start_min,
                            start_max=start_max,
                            floor_value=visibility_floor_value,
                            actual_start=values[left_index],
                        )
                    )
            print(f"PROGRESS {seen}/{total_samples}", flush=True)
    return seen, eligible, {spec: tuple(records[spec]) for spec in specs}


def sample_symbolic_records(
    spec: CylinderSpec,
    *,
    attempts: int,
    integer_root_offsets: tuple[int, ...],
    start_min: int,
    start_max: int,
    visibility_floor_value: int,
    rng: random.Random,
    progress_interval: int | None = None,
) -> tuple[CylinderVisibilityRecord, ...]:
    """Sample symbolic completions and return rooted plus offset-oriented records."""
    ab_word = uniform_ab_parity_vector(*spec.row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    records: list[CylinderVisibilityRecord] = []
    kept = 0
    for index in range(1, attempts + 1):
        word = random_completion(spec, rng=rng)
        canonical = canonical_rooted_word_and_profile(
            word,
            spec=spec,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
        )
        if canonical is not None:
            rooted, profile = canonical
            kept += 1
            floor_ratio = minimum_reciprocal_prefix_weight(word) / ab_weight
            records.append(
                record_for_oriented_word(
                    source="symbolic rooted",
                    word=rooted,
                    root_offset=0,
                    loss=profile.weighted_loss_bits,
                    floor_ratio=floor_ratio,
                    start_min=start_min,
                    start_max=start_max,
                    floor_value=visibility_floor_value,
                )
            )
            if integer_root_offsets:
                root_offset = rng.choice(integer_root_offsets)
                records.append(
                    record_for_oriented_word(
                        source="symbolic offset-matched",
                        word=unroot_word(rooted, root_offset),
                        root_offset=root_offset,
                        loss=profile.weighted_loss_bits,
                        floor_ratio=floor_ratio,
                        start_min=start_min,
                        start_max=start_max,
                        floor_value=visibility_floor_value,
                    )
                )
        if progress_interval is not None and index % progress_interval == 0:
            print(
                f"SYMBOLIC {spec.label} {index}/{attempts} kept={kept}",
                flush=True,
            )
    return tuple(records)


def quantile(values: tuple[float, ...], fraction: float) -> float | None:
    """Return nearest-rank quantile."""
    if not values:
        return None
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def triple(values: tuple[float, ...]) -> tuple[float, float, float] | None:
    """Return q50/q90/top triple."""
    if not values:
        return None
    return (
        quantile(values, 0.5),
        quantile(values, 0.9),
        quantile(values, 1.0),
    )


def rate(
    values: tuple[float, ...],
    threshold: float,
    *,
    at_most: bool,
) -> float | None:
    """Return a threshold rate."""
    if not values:
        return None
    if at_most:
        return sum(value <= threshold for value in values) / len(values)
    return sum(value >= threshold for value in values) / len(values)


def summarize_records(
    spec: CylinderSpec,
    source: str,
    records: tuple[CylinderVisibilityRecord, ...],
) -> CylinderVisibilityStats:
    """Summarize one record cohort."""
    actual_start_bits = tuple(
        record.actual_start_bits for record in records if record.actual_start_bits is not None
    )
    matches = tuple(
        record.entry_matches_actual for record in records if record.entry_matches_actual is not None
    )
    return CylinderVisibilityStats(
        spec=spec,
        source=source,
        count=len(records),
        visible=sum(record.interval_count > 0 for record in records),
        interval_weight=sum(record.interval_count for record in records),
        entry_actual_match_rate=sum(matches) / len(matches) if matches else None,
        root_offset=triple(tuple(float(record.root_offset) for record in records))
        or (0.0, 0.0, 0.0),
        actual_start_bits=triple(actual_start_bits),
        lower_bound_bits=triple(tuple(record.lower_bound_bits for record in records))
        or (0.0, 0.0, 0.0),
        floor_entry_bits=triple(tuple(record.floor_entry_bits for record in records))
        or (0.0, 0.0, 0.0),
        interval_count_bits=triple(tuple(record.interval_count_bits for record in records))
        or (0.0, 0.0, 0.0),
        loss=triple(tuple(record.loss for record in records)) or (0.0, 0.0, 0.0),
        floor_ratio=triple(tuple(record.floor_ratio for record in records)) or (0.0, 0.0, 0.0),
        loss3_rate=rate(tuple(record.loss for record in records), 3.0, at_most=True),
        floor15_rate=rate(
            tuple(record.floor_ratio for record in records),
            0.15,
            at_most=False,
        ),
    )


def smallest_entry_fraction(
    records: tuple[CylinderVisibilityRecord, ...],
    fraction: float,
) -> tuple[CylinderVisibilityRecord, ...]:
    """Return the records with smallest one-sided floor-entry scale."""
    if not records:
        return ()
    ordered = sorted(records, key=lambda record: record.floor_entry_bits)
    return tuple(ordered[: max(1, round(len(ordered) * fraction))])


def grouped_by_source(
    records: tuple[CylinderVisibilityRecord, ...],
) -> dict[str, tuple[CylinderVisibilityRecord, ...]]:
    """Group records by source label."""
    grouped: dict[str, list[CylinderVisibilityRecord]] = defaultdict(list)
    for record in records:
        grouped[record.source].append(record)
    return {source: tuple(source_records) for source, source_records in grouped.items()}


def build_stats(
    spec: CylinderSpec,
    *,
    integer_records: tuple[CylinderVisibilityRecord, ...],
    symbolic_records: tuple[CylinderVisibilityRecord, ...],
    low_entry_fractions: tuple[float, ...],
) -> tuple[CylinderVisibilityStats, ...]:
    """Build report stats for one cylinder."""
    stats: list[CylinderVisibilityStats] = []
    if integer_records:
        stats.append(summarize_records(spec, "integer observed", integer_records))
    for source, records in grouped_by_source(symbolic_records).items():
        stats.append(summarize_records(spec, source, records))
        for fraction in low_entry_fractions:
            stats.append(
                summarize_records(
                    spec,
                    f"{source} low-entry {fraction:g}",
                    smallest_entry_fraction(records, fraction),
                )
            )
    return tuple(stats)


def fmt(value: float | None) -> str:
    """Format an optional float."""
    if value is None:
        return ""
    if value == float("-inf"):
        return "-inf"
    return f"{value:.4g}"


def fmt_triple(values: tuple[float, float, float] | None) -> str:
    """Format an optional q50/q90/top triple."""
    if values is None:
        return ""
    return "/".join(fmt(value) for value in values)


def print_report(
    *,
    row: tuple[int, int],
    scans: tuple[BitScan, ...],
    start_bits: tuple[int, int],
    visibility_floor_bits: int,
    seen: int,
    eligible: int,
    symbolic_attempts: int,
    stats: tuple[CylinderVisibilityStats, ...],
    completed_specs: int | None = None,
    total_specs: int | None = None,
) -> None:
    """Print a Markdown report."""
    print("# Cylinder Visibility Bias Probe")
    print()
    print(f"row: ({row[0]},{row[1]})")
    print(
        "scans: "
        + ", ".join(
            f"{scan.min_bits}:{scan.max_bits}"
            + (f":{scan.samples}" if scan.samples is not None else "")
            for scan in scans
        )
    )
    print(f"start bits: {start_bits[0]}:{start_bits[1]}")
    print(f"visibility floor bits: {visibility_floor_bits}")
    print(f"integer seen: {seen}")
    print(f"integer eligible: {eligible}")
    print(f"symbolic attempted per cylinder: {symbolic_attempts}")
    if completed_specs is not None and total_specs is not None:
        print(f"completed cylinder specs: {completed_specs}/{total_specs}")
    print()
    print(
        "| label | source | incoming | outgoing | n | visible | interval weight | "
        "entry=actual | root offset q50/q90/top | actual start bits q50/q90/top | "
        "lower bits q50/q90/top | entry bits q50/q90/top | "
        "count bits q50/q90/top | loss q50/q90/top | floor q50/q90/top | "
        "loss<=3 | floor>=0.15 |"
    )
    print("|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for stat in stats:
        spec = stat.spec
        print(
            f"| {spec.label} | {stat.source} | `{bits(spec.incoming)}` | "
            f"`{bits(spec.outgoing)}` | {stat.count} | {stat.visible} | "
            f"{stat.interval_weight} | {fmt(stat.entry_actual_match_rate)} | "
            f"{fmt_triple(stat.root_offset)} | {fmt_triple(stat.actual_start_bits)} | "
            f"{fmt_triple(stat.lower_bound_bits)} | "
            f"{fmt_triple(stat.floor_entry_bits)} | "
            f"{fmt_triple(stat.interval_count_bits)} | "
            f"{fmt_triple(stat.loss)} | {fmt_triple(stat.floor_ratio)} | "
            f"{fmt(stat.loss3_rate)} | {fmt(stat.floor15_rate)} |"
        )


def main() -> None:
    """Run the visibility-bias probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, required=True)
    parser.add_argument("--scan", action="append", type=parse_bit_scan)
    parser.add_argument("--max-steps", type=int, default=26_000)
    parser.add_argument("--stop-floor-bits", type=int)
    parser.add_argument("--start-bits", type=bits_range, default=(38, 96))
    parser.add_argument("--visibility-floor-bits", type=int, default=12)
    parser.add_argument("--symbolic-samples", type=int, default=20_000)
    parser.add_argument("--symbolic-progress-interval", type=int, default=5000)
    parser.add_argument("--low-entry-fraction", action="append", type=float, default=[0.01, 0.05])
    parser.add_argument("--seed", type=int, default=20260606)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.symbolic_samples <= 0:
        raise SystemExit("--symbolic-samples must be positive")
    if args.symbolic_progress_interval < 0:
        raise SystemExit("--symbolic-progress-interval must be non-negative")
    if args.visibility_floor_bits < 0:
        raise SystemExit("--visibility-floor-bits must be non-negative")
    if any(fraction <= 0 or fraction > 1 for fraction in args.low_entry_fraction):
        raise SystemExit("--low-entry-fraction values must be in (0,1]")

    rng = random.Random(args.seed)
    specs = tuple(spec for spec in named_h6_specs() if spec.row == args.row)
    if not specs:
        raise SystemExit("no named H6 specs for row")

    scans = tuple(args.scan or (BitScan(38, 96, samples=20_000),))
    start_min = 1 << args.start_bits[0]
    start_max = 1 << args.start_bits[1]
    visibility_floor_value = 1 << args.visibility_floor_bits
    seen, eligible, integer_by_spec = scan_integer_records_for_specs(
        specs,
        scans=scans,
        max_steps=args.max_steps,
        stop_floor_bits=args.stop_floor_bits,
        start_min=start_min,
        start_max=start_max,
        visibility_floor_value=visibility_floor_value,
        rng=rng,
    )

    stats: list[CylinderVisibilityStats] = []
    for index, spec in enumerate(specs, start=1):
        print(f"SYMBOLIC SPEC {index}/{len(specs)} {spec.label}", flush=True)
        integer_records = integer_by_spec[spec]
        symbolic_records = sample_symbolic_records(
            spec,
            attempts=args.symbolic_samples,
            integer_root_offsets=tuple(record.root_offset for record in integer_records),
            start_min=start_min,
            start_max=start_max,
            visibility_floor_value=visibility_floor_value,
            rng=rng,
            progress_interval=args.symbolic_progress_interval or None,
        )
        stats.extend(
            build_stats(
                spec,
                integer_records=integer_records,
                symbolic_records=symbolic_records,
                low_entry_fractions=tuple(args.low_entry_fraction),
            )
        )
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            with (
                args.output.open("w", encoding="utf-8") as handle,
                contextlib.redirect_stdout(handle),
            ):
                print_report(
                    row=args.row,
                    scans=scans,
                    start_bits=args.start_bits,
                    visibility_floor_bits=args.visibility_floor_bits,
                    seen=seen,
                    eligible=eligible,
                    symbolic_attempts=args.symbolic_samples,
                    stats=tuple(stats),
                    completed_specs=index,
                    total_specs=len(specs),
                )
            print(f"PARTIAL wrote report: {args.output} ({index}/{len(specs)})", flush=True)
    if args.output:
        with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(
                row=args.row,
                scans=scans,
                start_bits=args.start_bits,
                visibility_floor_bits=args.visibility_floor_bits,
                seen=seen,
                eligible=eligible,
                symbolic_attempts=args.symbolic_samples,
                stats=tuple(stats),
                completed_specs=len(specs),
                total_specs=len(specs),
            )
        print(f"wrote report: {args.output}")
    else:
        print_report(
            row=args.row,
            scans=scans,
            start_bits=args.start_bits,
            visibility_floor_bits=args.visibility_floor_bits,
            seen=seen,
            eligible=eligible,
            symbolic_attempts=args.symbolic_samples,
            stats=tuple(stats),
            completed_specs=len(specs),
            total_specs=len(specs),
        )


if __name__ == "__main__":
    main()
