"""Score candidate supply-starvation mechanisms on the same symbolic words."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
import sys
import time
from dataclasses import dataclass
from math import log2
from pathlib import Path
from statistics import median
from typing import Iterable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import parity_vector_to_int, uniform_ab_parity_vector
from tools.probe_supply_green_frontier import green_features
from tools.probe_symbolic_floor_structure import random_fixed_row_word
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word, random_swaps
from tools.probe_window_visibility_measure import visibility_lower_bound
from tools.probe_word_cylinder_frontier import choose_placement
from tools.profile_parity_cylinders import parity_cylinder_residue
from tools.supply_cross_domain_survey import mass_displacement
from tools.survey_integer_near_cycles import parse_row
from tools.tailored_trace_reverse_probe import word_to_text


@dataclass(frozen=True)
class StarvationRecord:
    """One word scored by proposed supply-starvation observables."""

    row: tuple[int, int]
    source: str
    word: tuple[int, ...]
    floor_ratio: float
    weighted_loss_bits: float
    mass_delay: float
    mass_l1: float
    mass_linf: float
    green_floor_loss_bits: float
    green_well_distance_fraction: float
    minimum_root: int
    root_entry_bits: float
    root_lower_bound_bits: float
    fixed_point_bits: float
    cylinder_start_bits: float
    return_bits: float
    incoming: tuple[int, ...]
    outgoing: tuple[int, ...]


@dataclass(frozen=True)
class Summary:
    """Compact cohort summary."""

    row: tuple[int, int]
    label: str
    count: int
    floor: tuple[float, float, float]
    green: tuple[float, float, float]
    delay: tuple[float, float, float]
    entry: tuple[float, float, float]
    fixed: tuple[float, float, float]
    height: tuple[float, float, float]
    q: tuple[float, float, float]


def log2_positive(value: int) -> float:
    """Return ``log2(value)`` for a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    return log2(value)


def first_residue_lift_at_or_above(*, residue: int, modulus: int, lower: int) -> int:
    """Return the first lift of a residue class at or above a lower bound."""
    return residue + (-((residue - lower) // modulus)) * modulus


def rotate(word: tuple[int, ...], root: int) -> tuple[int, ...]:
    """Return cyclic rotation rooted at ``root``."""
    return word[root:] + word[:root]


def entry_scale_bits(rooted_word: tuple[int, ...], *, floor_value: int) -> tuple[float, float]:
    """Return ``(entry_bits, lower_bound_bits)`` for a rooted full-word cylinder."""
    lower_bound = visibility_lower_bound(rooted_word, floor_value=floor_value)
    entry = first_residue_lift_at_or_above(
        residue=parity_cylinder_residue(rooted_word),
        modulus=1 << len(rooted_word),
        lower=lower_bound,
    )
    return log2_positive(entry), log2_positive(lower_bound)


def generated_words(
    row: tuple[int, int],
    *,
    swap_depths: tuple[int, ...],
    samples_per_depth: int,
    random_samples: int,
    rng: random.Random,
) -> Iterable[tuple[str, tuple[int, ...]]]:
    """Yield AB-local and random fixed-row words."""
    ab_word = uniform_ab_parity_vector(*row)
    yield "ab", ab_word
    for depth in swap_depths:
        for word in random_swaps(
            ab_word,
            depth=depth,
            samples=samples_per_depth,
            rng=rng,
        ):
            yield f"swap-{depth}", word
    for _ in range(random_samples):
        yield "random-row", random_fixed_row_word(row, rng)


def score_word(
    *,
    row: tuple[int, int],
    source: str,
    word: tuple[int, ...],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    ab_profile,
    floor_value: int,
    fixed_floor_value: int,
    cylinder_radius: int,
    incoming_depth: int,
    outgoing_depth: int,
) -> StarvationRecord:
    """Return proposed starvation observables for one word."""
    recovery = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    rooted = rotate(word, recovery.minimum_root)
    entry_bits, lower_bits = entry_scale_bits(rooted, floor_value=floor_value)
    displacement = mass_displacement(recovery, ab_prefixes=ab_prefixes, ab_weight=ab_weight)
    green_loss, _active_loss, _min_defect, _well_distance, well_fraction = green_features(
        word,
        ab_profile=ab_profile,
    )
    placement = choose_placement(
        word,
        floor_value=fixed_floor_value,
        radius=cylinder_radius,
    )
    if placement is None:
        fixed_bits = float("nan")
        cylinder_bits = float("nan")
        return_bits = float("nan")
    else:
        _lift, start, terminal, _lower, fixed_bits, _gap, return_bits, _rel, _height = placement
        cylinder_bits = log2_positive(max(start, terminal))
    return StarvationRecord(
        row=row,
        source=source,
        word=word,
        floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
        weighted_loss_bits=recovery.weighted_loss_bits,
        mass_delay=displacement.delay_area,
        mass_l1=displacement.l1_area,
        mass_linf=displacement.linf,
        green_floor_loss_bits=green_loss,
        green_well_distance_fraction=well_fraction,
        minimum_root=recovery.minimum_root,
        root_entry_bits=entry_bits,
        root_lower_bound_bits=lower_bits,
        fixed_point_bits=fixed_bits,
        cylinder_start_bits=cylinder_bits,
        return_bits=return_bits,
        incoming=rooted[-incoming_depth:],
        outgoing=rooted[:outgoing_depth],
    )


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        return float("nan")
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def triple(values: Iterable[float]) -> tuple[float, float, float]:
    """Return q50/q90/top."""
    collected = tuple(value for value in values if value == value)
    if not collected:
        return (float("nan"), float("nan"), float("nan"))
    return median(collected), quantile(collected, 0.9), max(collected)


def summarize(row: tuple[int, int], label: str, records: tuple[StarvationRecord, ...]) -> Summary:
    """Return one cohort summary."""
    return Summary(
        row=row,
        label=label,
        count=len(records),
        floor=triple(record.floor_ratio for record in records),
        green=triple(record.green_floor_loss_bits for record in records),
        delay=triple(record.mass_delay for record in records),
        entry=triple(record.root_entry_bits for record in records),
        fixed=triple(record.fixed_point_bits for record in records),
        height=triple(record.cylinder_start_bits for record in records),
        q=triple(record.return_bits for record in records),
    )


def build_summaries(
    row: tuple[int, int],
    records: tuple[StarvationRecord, ...],
    *,
    floor_thresholds: tuple[float, ...],
    green_thresholds: tuple[float, ...],
    delay_thresholds: tuple[float, ...],
    entry_caps: tuple[float, ...],
) -> tuple[Summary, ...]:
    """Build standard suppressor-cohort summaries."""
    summaries = [summarize(row, "all", records)]
    for threshold in floor_thresholds:
        summaries.append(
            summarize(
                row,
                f"floor>={threshold:g}",
                tuple(r for r in records if r.floor_ratio >= threshold),
            )
        )
    for threshold in green_thresholds:
        summaries.append(
            summarize(
                row,
                f"green<={threshold:g}",
                tuple(r for r in records if r.green_floor_loss_bits <= threshold),
            )
        )
    for threshold in delay_thresholds:
        summaries.append(
            summarize(
                row, f"delay<={threshold:g}", tuple(r for r in records if r.mass_delay <= threshold)
            )
        )
    for cap in entry_caps:
        summaries.append(
            summarize(row, f"entry<={cap:g}", tuple(r for r in records if r.root_entry_bits <= cap))
        )
    for floor in floor_thresholds:
        for green in green_thresholds:
            for delay in delay_thresholds:
                summaries.append(
                    summarize(
                        row,
                        f"danger f{floor:g} g{green:g} d{delay:g}",
                        tuple(
                            r
                            for r in records
                            if r.floor_ratio >= floor
                            and r.green_floor_loss_bits <= green
                            and r.mass_delay <= delay
                        ),
                    )
                )
    return tuple(summaries)


def scan_row(
    row: tuple[int, int],
    *,
    swap_depths: tuple[int, ...],
    samples_per_depth: int,
    random_samples: int,
    visibility_floor_bits: int,
    fixed_floor_bits: int,
    cylinder_radius: int,
    incoming_depth: int,
    outgoing_depth: int,
    progress_every: int,
    rng: random.Random,
) -> tuple[StarvationRecord, ...]:
    """Score generated words in one row."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_profile = cyclic_cocycle_profile(ab_word)
    floor_value = 1 << visibility_floor_bits
    fixed_floor_value = 1 << fixed_floor_bits
    expected = 1 + len(swap_depths) * samples_per_depth + random_samples
    started = time.monotonic()
    records: list[StarvationRecord] = []
    seen_words: set[int] = set()
    for seen, (source, word) in enumerate(
        generated_words(
            row,
            swap_depths=swap_depths,
            samples_per_depth=samples_per_depth,
            random_samples=random_samples,
            rng=rng,
        ),
        start=1,
    ):
        word_id = parity_vector_to_int(word)
        if word_id not in seen_words:
            seen_words.add(word_id)
            records.append(
                score_word(
                    row=row,
                    source=source,
                    word=word,
                    ab_weight=ab_weight,
                    ab_prefixes=ab_prefixes,
                    ab_profile=ab_profile,
                    floor_value=floor_value,
                    fixed_floor_value=fixed_floor_value,
                    cylinder_radius=cylinder_radius,
                    incoming_depth=incoming_depth,
                    outgoing_depth=outgoing_depth,
                )
            )
        if progress_every and seen % progress_every == 0:
            elapsed = max(time.monotonic() - started, 1e-9)
            rate = seen / elapsed
            eta = (expected - seen) / rate if rate else float("inf")
            print(
                f"[progress row=({row[0]},{row[1]})] seen={seen}/{expected} "
                f"unique={len(records)} rate={rate:.1f}/s eta={eta / 60:.1f}m",
                file=sys.stderr,
                flush=True,
            )
    return tuple(records)


def parse_depths(values: list[int] | None) -> tuple[int, ...]:
    """Return unique nonnegative swap depths."""
    depths = tuple(dict.fromkeys(values or (1, 2, 4, 8)))
    if any(depth < 0 for depth in depths):
        raise SystemExit("--swap-depth must be nonnegative")
    return depths


def parse_float_values(values: list[float] | None, default: tuple[float, ...]) -> tuple[float, ...]:
    """Return unique float thresholds."""
    return tuple(dict.fromkeys(values or default))


def format_triple(values: tuple[float, float, float]) -> str:
    """Return q50/q90/top text."""
    return "/".join(f"{value:.3f}" for value in values)


def print_report(summaries: tuple[Summary, ...]) -> None:
    """Print markdown summary report."""
    print("# Supply-Starvation Hypothesis Probe")
    print()
    print(
        "| row | cohort | count | floor q50/q90/top | Green q50/q90/top | "
        "delay q50/q90/top | entry bits q50/q90/top | fixed bits q50/q90/top | "
        "cylinder bits q50/q90/top | Q q50/q90/top |"
    )
    print("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        print(
            f"| ({summary.row[0]},{summary.row[1]}) | `{summary.label}` | {summary.count} | "
            f"{format_triple(summary.floor)} | {format_triple(summary.green)} | "
            f"{format_triple(summary.delay)} | {format_triple(summary.entry)} | "
            f"{format_triple(summary.fixed)} | {format_triple(summary.height)} | "
            f"{format_triple(summary.q)} |"
        )


def write_csv(path: Path, records: tuple[StarvationRecord, ...], *, include_word: bool) -> None:
    """Write scored records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "source",
        "word_int",
        "floor",
        "weighted_loss_bits",
        "green_floor_loss_bits",
        "green_well_distance_fraction",
        "mass_delay",
        "mass_l1",
        "mass_linf",
        "minimum_root",
        "root_entry_bits",
        "root_lower_bound_bits",
        "fixed_point_bits",
        "cylinder_start_bits",
        "return_bits",
        "incoming",
        "outgoing",
    ]
    if include_word:
        fields.append("word")
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            row = [
                record.row[0],
                record.row[1],
                record.source,
                parity_vector_to_int(record.word),
                f"{record.floor_ratio:.17g}",
                f"{record.weighted_loss_bits:.17g}",
                f"{record.green_floor_loss_bits:.17g}",
                f"{record.green_well_distance_fraction:.17g}",
                f"{record.mass_delay:.17g}",
                f"{record.mass_l1:.17g}",
                f"{record.mass_linf:.17g}",
                record.minimum_root,
                f"{record.root_entry_bits:.17g}",
                f"{record.root_lower_bound_bits:.17g}",
                f"{record.fixed_point_bits:.17g}",
                f"{record.cylinder_start_bits:.17g}",
                f"{record.return_bits:.17g}",
                word_to_text(record.incoming),
                word_to_text(record.outgoing),
            ]
            if include_word:
                row.append(word_to_text(record.word))
            writer.writerow(row)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--swap-depth", action="append", type=int)
    parser.add_argument("--samples-per-depth", type=int, default=1000)
    parser.add_argument("--random-samples", type=int, default=1000)
    parser.add_argument("--visibility-floor-bits", type=int, default=0)
    parser.add_argument("--fixed-floor-bits", type=int, default=60)
    parser.add_argument("--cylinder-radius", type=int, default=4)
    parser.add_argument("--incoming-depth", type=int, default=6)
    parser.add_argument("--outgoing-depth", type=int, default=10)
    parser.add_argument("--floor-threshold", action="append", type=float)
    parser.add_argument("--green-threshold", action="append", type=float)
    parser.add_argument("--delay-threshold", action="append", type=float)
    parser.add_argument("--entry-cap", action="append", type=float)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260615)
    parser.add_argument("--csv", type=Path)
    parser.add_argument("--include-word", action="store_true")
    args = parser.parse_args()
    if args.samples_per_depth < 0 or args.random_samples < 0:
        raise SystemExit("sample counts must be nonnegative")
    if args.visibility_floor_bits < 0 or args.fixed_floor_bits < 0:
        raise SystemExit("floor bits must be nonnegative")
    if args.cylinder_radius < 0:
        raise SystemExit("--cylinder-radius must be nonnegative")
    if args.incoming_depth <= 0 or args.outgoing_depth <= 0:
        raise SystemExit("cylinder depths must be positive")

    rng = random.Random(args.seed)
    all_records = []
    all_summaries = []
    for row in args.row:
        records = scan_row(
            row,
            swap_depths=parse_depths(args.swap_depth),
            samples_per_depth=args.samples_per_depth,
            random_samples=args.random_samples,
            visibility_floor_bits=args.visibility_floor_bits,
            fixed_floor_bits=args.fixed_floor_bits,
            cylinder_radius=args.cylinder_radius,
            incoming_depth=args.incoming_depth,
            outgoing_depth=args.outgoing_depth,
            progress_every=args.progress_every,
            rng=rng,
        )
        all_records.extend(records)
        all_summaries.extend(
            build_summaries(
                row,
                records,
                floor_thresholds=parse_float_values(args.floor_threshold, (0.8, 0.9, 0.95)),
                green_thresholds=parse_float_values(args.green_threshold, (0.1, 0.25, 0.5)),
                delay_thresholds=parse_float_values(args.delay_threshold, (0.02, 0.05, 0.1)),
                entry_caps=parse_float_values(args.entry_cap, (64.0, 96.0, 128.0)),
            )
        )
    print_report(tuple(all_summaries))
    if args.csv is not None:
        write_csv(args.csv, tuple(all_records), include_word=args.include_word)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
