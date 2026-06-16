"""Probe whether Green/mass danger survives integer return-window supply filters."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
import sys
import time
from dataclasses import dataclass
from math import isfinite, log2
from pathlib import Path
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
from tools.tailored_trace_reverse_probe import read_forward_csv, word_to_text


@dataclass(frozen=True)
class WordSource:
    """One symbolic or forward-supplied word source."""

    source: str
    row: tuple[int, int]
    word: tuple[int, ...]
    actual_start_bits: float | None = None
    actual_return_bits: float | None = None


@dataclass(frozen=True)
class RootPlacement:
    """One cyclic root scored by entry scale and return-window placement."""

    root: int
    entry_bits: float
    lower_bound_bits: float
    fixed_point_bits: float
    cylinder_bits: float
    return_bits: float


@dataclass(frozen=True)
class AttritionRecord:
    """One word scored through danger and return-window supply coordinates."""

    row: tuple[int, int]
    source: str
    group: str
    word: tuple[int, ...]
    floor_ratio: float
    weighted_loss_bits: float
    green_floor_loss_bits: float
    green_well_distance_fraction: float
    mass_delay: float
    mass_l1: float
    mass_linf: float
    minimum_root: int
    haar_entry_bits: float
    best_entry_root: int
    best_entry_bits: float
    best_entry_q: float
    best_return_root: int
    best_return_bits: float
    best_return_entry_bits: float
    actual_start_bits: float | None
    actual_return_bits: float | None
    incoming: tuple[int, ...]
    outgoing: tuple[int, ...]
    root_frontier: tuple[RootPlacement, ...]

    @property
    def word_int(self) -> int:
        """Return fixed-width integer encoding of the parity word."""
        return parity_vector_to_int(self.word)


@dataclass(frozen=True)
class AttritionSummary:
    """One funnel row for a row/source group/scenario."""

    row: tuple[int, int]
    group: str
    floor_threshold: float
    green_threshold: float
    delay_threshold: float
    entry_cap: float
    min_return_bits: float
    total: int
    floor_count: int
    danger_count: int
    danger_entry_count: int
    danger_q_count: int
    danger_entry_q_count: int
    floor_top: float
    danger_floor_top: float
    danger_entry_min: float
    danger_q_top: float


def log2_positive(value: int) -> float:
    """Return stable log2 for a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    return log2(value)


def rotate(word: tuple[int, ...], root: int) -> tuple[int, ...]:
    """Return cyclic rotation rooted at ``root``."""
    return word[root:] + word[:root]


def first_residue_lift_at_or_above(*, residue: int, modulus: int, lower: int) -> int:
    """Return the first lift of a residue class at or above ``lower``."""
    return residue + (-((residue - lower) // modulus)) * modulus


def entry_bits_for_rooted_word(
    rooted_word: tuple[int, ...],
    *,
    floor_value: int,
) -> tuple[float, float]:
    """Return first-entry bits and visibility lower-bound bits for a rooted word."""
    lower_bound = visibility_lower_bound(rooted_word, floor_value=floor_value)
    entry = first_residue_lift_at_or_above(
        residue=parity_cylinder_residue(rooted_word),
        modulus=1 << len(rooted_word),
        lower=lower_bound,
    )
    return log2_positive(entry), log2_positive(lower_bound)


def root_placement(
    word: tuple[int, ...],
    *,
    root: int,
    entry_floor_value: int,
    fixed_floor_value: int,
    cylinder_radius: int,
) -> RootPlacement | None:
    """Score one cyclic root by first entry and fixed-point placement."""
    rooted = rotate(word, root)
    entry_bits, lower_bits = entry_bits_for_rooted_word(rooted, floor_value=entry_floor_value)
    placement = choose_placement(rooted, floor_value=fixed_floor_value, radius=cylinder_radius)
    if placement is None:
        return None
    _lift, start, terminal, _lower, fixed_bits, _gap, return_bits, _rel, _height = placement
    return RootPlacement(
        root=root,
        entry_bits=entry_bits,
        lower_bound_bits=lower_bits,
        fixed_point_bits=fixed_bits,
        cylinder_bits=log2_positive(max(start, terminal)),
        return_bits=return_bits,
    )


def pareto_root_frontier(placements: tuple[RootPlacement, ...]) -> tuple[RootPlacement, ...]:
    """Keep roots not dominated by lower entry and higher return."""
    kept: list[RootPlacement] = []
    best_return = float("-inf")
    for placement in sorted(placements, key=lambda item: (item.entry_bits, -item.return_bits)):
        if placement.return_bits > best_return:
            kept.append(placement)
            best_return = placement.return_bits
    return tuple(kept)


def root_placements(
    word: tuple[int, ...],
    *,
    root_mode: str,
    minimum_root: int,
    entry_floor_value: int,
    fixed_floor_value: int,
    cylinder_radius: int,
) -> tuple[RootPlacement, ...]:
    """Return a compact entry/return frontier over cyclic roots."""
    roots = (minimum_root,) if root_mode == "minimum" else range(len(word))
    placements = tuple(
        placement
        for root in roots
        if (
            placement := root_placement(
                word,
                root=root,
                entry_floor_value=entry_floor_value,
                fixed_floor_value=fixed_floor_value,
                cylinder_radius=cylinder_radius,
            )
        )
        is not None
    )
    return pareto_root_frontier(placements)


def source_group(source: str) -> str:
    """Return a compact source group for summary tables."""
    if source.startswith("supplied:"):
        return "supplied"
    if source == "ab":
        return "ab"
    if source.startswith("swap-"):
        return "ab-local"
    if source == "random-row":
        return "random"
    return "other"


def score_source(
    source: WordSource,
    *,
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    ab_profile,
    entry_floor_value: int,
    fixed_floor_value: int,
    cylinder_radius: int,
    root_mode: str,
    incoming_depth: int,
    outgoing_depth: int,
) -> AttritionRecord:
    """Score one source through the combined attrition coordinates."""
    recovery = profile_word(source.word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    displacement = mass_displacement(recovery, ab_prefixes=ab_prefixes, ab_weight=ab_weight)
    green_loss, _active_loss, _min_defect, _well_distance, well_fraction = green_features(
        source.word,
        ab_profile=ab_profile,
    )
    rooted = rotate(source.word, recovery.minimum_root)
    haar_entry_bits, _haar_lower = entry_bits_for_rooted_word(
        rooted,
        floor_value=entry_floor_value,
    )
    placements = root_placements(
        source.word,
        root_mode=root_mode,
        minimum_root=recovery.minimum_root,
        entry_floor_value=entry_floor_value,
        fixed_floor_value=fixed_floor_value,
        cylinder_radius=cylinder_radius,
    )
    if not placements:
        best_entry = RootPlacement(
            root=-1,
            entry_bits=float("nan"),
            lower_bound_bits=float("nan"),
            fixed_point_bits=float("nan"),
            cylinder_bits=float("nan"),
            return_bits=float("nan"),
        )
        best_return = best_entry
    else:
        best_entry = min(placements, key=lambda item: (item.entry_bits, -item.return_bits))
        best_return = max(placements, key=lambda item: (item.return_bits, -item.entry_bits))
    return AttritionRecord(
        row=source.row,
        source=source.source,
        group=source_group(source.source),
        word=source.word,
        floor_ratio=minimum_reciprocal_prefix_weight(source.word) / ab_weight,
        weighted_loss_bits=recovery.weighted_loss_bits,
        green_floor_loss_bits=green_loss,
        green_well_distance_fraction=well_fraction,
        mass_delay=displacement.delay_area,
        mass_l1=displacement.l1_area,
        mass_linf=displacement.linf,
        minimum_root=recovery.minimum_root,
        haar_entry_bits=haar_entry_bits,
        best_entry_root=best_entry.root,
        best_entry_bits=best_entry.entry_bits,
        best_entry_q=best_entry.return_bits,
        best_return_root=best_return.root,
        best_return_bits=best_return.return_bits,
        best_return_entry_bits=best_return.entry_bits,
        actual_start_bits=source.actual_start_bits,
        actual_return_bits=source.actual_return_bits,
        incoming=rooted[-incoming_depth:],
        outgoing=rooted[:outgoing_depth],
        root_frontier=placements,
    )


def generated_sources(
    row: tuple[int, int],
    *,
    swap_depths: tuple[int, ...],
    samples_per_depth: int,
    random_samples: int,
    rng: random.Random,
) -> Iterable[WordSource]:
    """Yield AB-local and random fixed-row controls."""
    ab_word = uniform_ab_parity_vector(*row)
    yield WordSource("ab", row, ab_word)
    for depth in swap_depths:
        for word in random_swaps(
            ab_word,
            depth=depth,
            samples=samples_per_depth,
            rng=rng,
        ):
            yield WordSource(f"swap-{depth}", row, word)
    for _ in range(random_samples):
        yield WordSource("random-row", row, random_fixed_row_word(row, rng))


def supplied_sources(path: Path) -> tuple[WordSource, ...]:
    """Read forward-supplied word sources from a tailored forward CSV."""
    sources = []
    for candidate in read_forward_csv(path):
        sources.append(
            WordSource(
                source=f"supplied:{path.stem}",
                row=candidate.row,
                word=candidate.word,
                actual_start_bits=log2_positive(candidate.near_return.left_value),
                actual_return_bits=candidate.return_bits,
            )
        )
    return tuple(sources)


def load_supplied_sources(paths: tuple[Path, ...]) -> tuple[WordSource, ...]:
    """Read all supplied source files."""
    loaded: list[WordSource] = []
    for path in paths:
        loaded.extend(supplied_sources(path))
    return tuple(loaded)


def scan_row(
    row: tuple[int, int],
    *,
    supplied: tuple[WordSource, ...],
    swap_depths: tuple[int, ...],
    samples_per_depth: int,
    random_samples: int,
    entry_floor_bits: int,
    fixed_floor_bits: int,
    cylinder_radius: int,
    root_mode: str,
    incoming_depth: int,
    outgoing_depth: int,
    progress_every: int,
    rng: random.Random,
) -> tuple[AttritionRecord, ...]:
    """Score all requested sources in one row."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_profile = cyclic_cocycle_profile(ab_word)
    row_supplied = tuple(source for source in supplied if source.row == row)
    sources = (
        *row_supplied,
        *generated_sources(
            row,
            swap_depths=swap_depths,
            samples_per_depth=samples_per_depth,
            random_samples=random_samples,
            rng=rng,
        ),
    )
    expected = len(row_supplied) + 1 + len(swap_depths) * samples_per_depth + random_samples
    records: list[AttritionRecord] = []
    seen_words: set[tuple[str, int]] = set()
    started = time.monotonic()
    for seen, source in enumerate(sources, start=1):
        word_id = (source.source, parity_vector_to_int(source.word))
        if word_id in seen_words:
            continue
        seen_words.add(word_id)
        records.append(
            score_source(
                source,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                ab_profile=ab_profile,
                entry_floor_value=1 << entry_floor_bits,
                fixed_floor_value=1 << fixed_floor_bits,
                cylinder_radius=cylinder_radius,
                root_mode=root_mode,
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
                f"records={len(records)} rate={rate:.1f}/s eta={eta / 60:.1f}m",
                file=sys.stderr,
                flush=True,
            )
    return tuple(records)


def passes_danger(
    record: AttritionRecord,
    *,
    floor_threshold: float,
    green_threshold: float,
    delay_threshold: float,
) -> bool:
    """Return whether a record is in the Green/mass danger cohort."""
    return (
        record.floor_ratio >= floor_threshold
        and record.green_floor_loss_bits <= green_threshold
        and record.mass_delay <= delay_threshold
    )


def has_entry_q_root(
    record: AttritionRecord,
    *,
    entry_cap: float,
    min_return_bits: float,
) -> bool:
    """Return whether one cyclic root passes both entry and return thresholds."""
    return any(
        placement.entry_bits <= entry_cap and placement.return_bits >= min_return_bits
        for placement in record.root_frontier
    )


def finite_values(values: Iterable[float]) -> tuple[float, ...]:
    """Return finite values only."""
    return tuple(value for value in values if isfinite(value))


def max_or_nan(values: Iterable[float]) -> float:
    """Return max finite value or NaN."""
    collected = finite_values(values)
    return max(collected) if collected else float("nan")


def min_or_nan(values: Iterable[float]) -> float:
    """Return min finite value or NaN."""
    collected = finite_values(values)
    return min(collected) if collected else float("nan")


def build_summary(
    row: tuple[int, int],
    group: str,
    records: tuple[AttritionRecord, ...],
    *,
    floor_threshold: float,
    green_threshold: float,
    delay_threshold: float,
    entry_cap: float,
    min_return_bits: float,
) -> AttritionSummary:
    """Build one attrition summary."""
    selected = tuple(record for record in records if record.row == row and record.group == group)
    floor_records = tuple(record for record in selected if record.floor_ratio >= floor_threshold)
    danger_records = tuple(
        record
        for record in selected
        if passes_danger(
            record,
            floor_threshold=floor_threshold,
            green_threshold=green_threshold,
            delay_threshold=delay_threshold,
        )
    )
    danger_entry = tuple(record for record in danger_records if record.best_entry_bits <= entry_cap)
    danger_q = tuple(
        record for record in danger_records if record.best_return_bits >= min_return_bits
    )
    danger_entry_q = tuple(
        record
        for record in danger_records
        if has_entry_q_root(record, entry_cap=entry_cap, min_return_bits=min_return_bits)
    )
    return AttritionSummary(
        row=row,
        group=group,
        floor_threshold=floor_threshold,
        green_threshold=green_threshold,
        delay_threshold=delay_threshold,
        entry_cap=entry_cap,
        min_return_bits=min_return_bits,
        total=len(selected),
        floor_count=len(floor_records),
        danger_count=len(danger_records),
        danger_entry_count=len(danger_entry),
        danger_q_count=len(danger_q),
        danger_entry_q_count=len(danger_entry_q),
        floor_top=max_or_nan(record.floor_ratio for record in selected),
        danger_floor_top=max_or_nan(record.floor_ratio for record in danger_records),
        danger_entry_min=min_or_nan(record.best_entry_bits for record in danger_records),
        danger_q_top=max_or_nan(record.best_return_bits for record in danger_records),
    )


def build_summaries(
    records: tuple[AttritionRecord, ...],
    *,
    floor_threshold: float,
    green_threshold: float,
    delay_threshold: float,
    entry_caps: tuple[float, ...],
    min_return_bits_values: tuple[float, ...],
) -> tuple[AttritionSummary, ...]:
    """Build summaries for all rows, source groups, caps, and return thresholds."""
    rows = tuple(sorted({record.row for record in records}))
    groups = ("supplied", "ab", "ab-local", "random")
    summaries = []
    for row in rows:
        for group in groups:
            if not any(record.row == row and record.group == group for record in records):
                continue
            for entry_cap in entry_caps:
                for min_return_bits in min_return_bits_values:
                    summaries.append(
                        build_summary(
                            row,
                            group,
                            records,
                            floor_threshold=floor_threshold,
                            green_threshold=green_threshold,
                            delay_threshold=delay_threshold,
                            entry_cap=entry_cap,
                            min_return_bits=min_return_bits,
                        )
                    )
    return tuple(summaries)


def parse_depths(values: list[int] | None) -> tuple[int, ...]:
    """Return unique swap depths."""
    depths = tuple(dict.fromkeys(values or (1, 2, 4)))
    if any(depth < 0 for depth in depths):
        raise SystemExit("--swap-depth must be nonnegative")
    return depths


def parse_float_tuple(values: list[float] | None, default: tuple[float, ...]) -> tuple[float, ...]:
    """Return unique float tuple."""
    return tuple(dict.fromkeys(values or default))


def format_float(value: float, *, digits: int = 3) -> str:
    """Format finite values compactly."""
    if not isfinite(value):
        return "-"
    return f"{value:.{digits}f}"


def print_summary_table(summaries: tuple[AttritionSummary, ...]) -> None:
    """Print the main attrition table."""
    print("# Return-Window Supply Attrition")
    print()
    print(
        "| row | group | f/g/d | entry cap | Q min | total | floor | danger | "
        "danger+entry | danger+Q | danger+entry+Q | top floor | danger min entry | "
        "danger top Q |"
    )
    print("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        fgd = (
            f"{summary.floor_threshold:g}/"
            f"{summary.green_threshold:g}/"
            f"{summary.delay_threshold:g}"
        )
        print(
            f"| ({summary.row[0]},{summary.row[1]}) | `{summary.group}` | {fgd} | "
            f"{summary.entry_cap:g} | {summary.min_return_bits:g} | "
            f"{summary.total} | {summary.floor_count} | {summary.danger_count} | "
            f"{summary.danger_entry_count} | {summary.danger_q_count} | "
            f"{summary.danger_entry_q_count} | {format_float(summary.floor_top)} | "
            f"{format_float(summary.danger_entry_min)} | "
            f"{format_float(summary.danger_q_top)} |"
        )


def print_survivor_table(records: tuple[AttritionRecord, ...], *, top: int) -> None:
    """Print strongest records by supplied/counterexample relevance."""
    ranked = sorted(
        records,
        key=lambda record: (
            record.floor_ratio,
            -record.green_floor_loss_bits,
            -record.mass_delay,
            -record.best_entry_bits,
            record.best_return_bits,
        ),
        reverse=True,
    )[:top]
    print()
    print("## Top Scored Records")
    print()
    print("| rank | row | group | source | floor | Green | delay | entry | Q | actual Q | root |")
    print("|---:|---:|---|---|---:|---:|---:|---:|---:|---:|---:|")
    for rank, record in enumerate(ranked, start=1):
        actual_q = (
            "-"
            if record.actual_return_bits is None
            else format_float(record.actual_return_bits)
        )
        print(
            f"| {rank} | ({record.row[0]},{record.row[1]}) | `{record.group}` | "
            f"`{record.source}` | {record.floor_ratio:.3f} | "
            f"{record.green_floor_loss_bits:.3f} | {record.mass_delay:.3f} | "
            f"{format_float(record.best_entry_bits)} | "
            f"{format_float(record.best_return_bits)} | {actual_q} | "
            f"{record.best_entry_root} |"
        )


def write_record_csv(
    path: Path,
    records: tuple[AttritionRecord, ...],
    *,
    include_word: bool,
) -> None:
    """Write scored records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "source",
        "group",
        "word_int",
        "floor",
        "weighted_loss_bits",
        "green_floor_loss_bits",
        "green_well_distance_fraction",
        "mass_delay",
        "mass_l1",
        "mass_linf",
        "minimum_root",
        "haar_entry_bits",
        "best_entry_root",
        "best_entry_bits",
        "best_entry_q",
        "best_return_root",
        "best_return_bits",
        "best_return_entry_bits",
        "actual_start_bits",
        "actual_return_bits",
        "incoming",
        "outgoing",
        "root_frontier",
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
                record.group,
                record.word_int,
                f"{record.floor_ratio:.17g}",
                f"{record.weighted_loss_bits:.17g}",
                f"{record.green_floor_loss_bits:.17g}",
                f"{record.green_well_distance_fraction:.17g}",
                f"{record.mass_delay:.17g}",
                f"{record.mass_l1:.17g}",
                f"{record.mass_linf:.17g}",
                record.minimum_root,
                f"{record.haar_entry_bits:.17g}",
                record.best_entry_root,
                f"{record.best_entry_bits:.17g}",
                f"{record.best_entry_q:.17g}",
                record.best_return_root,
                f"{record.best_return_bits:.17g}",
                f"{record.best_return_entry_bits:.17g}",
                "" if record.actual_start_bits is None else f"{record.actual_start_bits:.17g}",
                "" if record.actual_return_bits is None else f"{record.actual_return_bits:.17g}",
                word_to_text(record.incoming),
                word_to_text(record.outgoing),
                ";".join(
                    f"{item.root}:{item.entry_bits:.6g}:{item.return_bits:.6g}"
                    for item in record.root_frontier
                ),
            ]
            if include_word:
                row.append(word_to_text(record.word))
            writer.writerow(row)


def write_summary_csv(path: Path, summaries: tuple[AttritionSummary, ...]) -> None:
    """Write attrition summaries."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "group",
        "floor_threshold",
        "green_threshold",
        "delay_threshold",
        "entry_cap",
        "min_return_bits",
        "total",
        "floor_count",
        "danger_count",
        "danger_entry_count",
        "danger_q_count",
        "danger_entry_q_count",
        "floor_top",
        "danger_floor_top",
        "danger_entry_min",
        "danger_q_top",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for summary in summaries:
            writer.writerow(
                (
                    summary.row[0],
                    summary.row[1],
                    summary.group,
                    f"{summary.floor_threshold:.17g}",
                    f"{summary.green_threshold:.17g}",
                    f"{summary.delay_threshold:.17g}",
                    f"{summary.entry_cap:.17g}",
                    f"{summary.min_return_bits:.17g}",
                    summary.total,
                    summary.floor_count,
                    summary.danger_count,
                    summary.danger_entry_count,
                    summary.danger_q_count,
                    summary.danger_entry_q_count,
                    f"{summary.floor_top:.17g}",
                    f"{summary.danger_floor_top:.17g}",
                    f"{summary.danger_entry_min:.17g}",
                    f"{summary.danger_q_top:.17g}",
                )
            )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid options."""
    if args.samples_per_depth < 0 or args.random_samples < 0:
        raise SystemExit("sample counts must be nonnegative")
    if args.entry_floor_bits < 0 or args.fixed_floor_bits < 0:
        raise SystemExit("floor bits must be nonnegative")
    if args.cylinder_radius < 0:
        raise SystemExit("--cylinder-radius must be nonnegative")
    if args.incoming_depth <= 0 or args.outgoing_depth <= 0:
        raise SystemExit("cylinder depths must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--forward-csv", action="append", type=Path)
    parser.add_argument("--swap-depth", action="append", type=int)
    parser.add_argument("--samples-per-depth", type=int, default=100)
    parser.add_argument("--random-samples", type=int, default=100)
    parser.add_argument("--entry-floor-bits", type=int, default=0)
    parser.add_argument("--fixed-floor-bits", type=int, default=60)
    parser.add_argument("--cylinder-radius", type=int, default=4)
    parser.add_argument("--root-mode", choices=("minimum", "all"), default="all")
    parser.add_argument("--incoming-depth", type=int, default=6)
    parser.add_argument("--outgoing-depth", type=int, default=10)
    parser.add_argument("--floor-threshold", type=float, default=0.95)
    parser.add_argument("--green-threshold", type=float, default=0.1)
    parser.add_argument("--delay-threshold", type=float, default=0.02)
    parser.add_argument("--entry-cap", action="append", type=float)
    parser.add_argument("--min-return-bits", action="append", type=float)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260615)
    parser.add_argument("--record-csv", type=Path)
    parser.add_argument("--summary-csv", type=Path)
    parser.add_argument("--include-word", action="store_true")
    parser.add_argument("--top", type=int, default=12)
    args = parser.parse_args()
    validate_args(args)

    supplied = load_supplied_sources(tuple(args.forward_csv or ()))
    rng = random.Random(args.seed)
    all_records = []
    for row in args.row:
        all_records.extend(
            scan_row(
                row,
                supplied=supplied,
                swap_depths=parse_depths(args.swap_depth),
                samples_per_depth=args.samples_per_depth,
                random_samples=args.random_samples,
                entry_floor_bits=args.entry_floor_bits,
                fixed_floor_bits=args.fixed_floor_bits,
                cylinder_radius=args.cylinder_radius,
                root_mode=args.root_mode,
                incoming_depth=args.incoming_depth,
                outgoing_depth=args.outgoing_depth,
                progress_every=args.progress_every,
                rng=rng,
            )
        )
    records = tuple(all_records)
    summaries = build_summaries(
        records,
        floor_threshold=args.floor_threshold,
        green_threshold=args.green_threshold,
        delay_threshold=args.delay_threshold,
        entry_caps=parse_float_tuple(args.entry_cap, (64.0, 96.0, 128.0)),
        min_return_bits_values=parse_float_tuple(args.min_return_bits, (0.0, 4.0, 8.0)),
    )
    print_summary_table(summaries)
    print_survivor_table(records, top=args.top)
    if args.record_csv is not None:
        write_record_csv(args.record_csv, records, include_word=args.include_word)
        print(f"\nwrote record CSV: {args.record_csv}")
    if args.summary_csv is not None:
        write_summary_csv(args.summary_csv, summaries)
        print(f"wrote summary CSV: {args.summary_csv}")


if __name__ == "__main__":
    main()
