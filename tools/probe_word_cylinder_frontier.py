"""Adversarial word-first integer-cylinder frontier probe.

This probe starts from symbolic parity words, places the nearest visible
integer lift in the word's residue cylinder, and then scores the resulting
near-return with the Green/mass observables used by the integer-supply spike.
It is intended for high-row tests where blind forward seed sampling almost
never lands in the cycle-relevant endpoint regime.
"""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import heapq
import random
import sys
import time
from dataclasses import dataclass
from fractions import Fraction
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
from collatz.cycles import (
    affine_for_parity_vector,
    boundary_run_pairs,
    cycle_denominator,
    one_count,
    parity_vector_to_int,
    uniform_ab_parity_vector,
)
from tools.probe_supply_green_frontier import green_features
from tools.probe_symbolic_floor_structure import random_fixed_row_word
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word, random_swaps
from tools.probe_window_visibility_measure import ceil_div, visibility_lower_bound
from tools.profile_parity_cylinders import parity_cylinder_residue
from tools.supply_cross_domain_survey import mass_displacement
from tools.survey_integer_near_cycles import parse_row
from tools.tailored_trace_reverse_probe import word_to_text


@dataclass(frozen=True)
class WordSource:
    """One generated or imported word with provenance."""

    source: str
    row: tuple[int, int]
    word: tuple[int, ...]


@dataclass(frozen=True)
class CylinderRecord:
    """One word with its best visible integer-cylinder placement."""

    source: str
    row: tuple[int, int]
    word: tuple[int, ...]
    start: int
    terminal: int
    lift_index: int
    visibility_lower_bound: int
    fixed_point_bits: float
    fixed_gap_bits: float
    return_bits: float
    relative_gap_log2: float
    height_bits: float
    floor_ratio: float
    green_floor_loss_bits: float
    green_active_loss_log2: float
    green_min_defect_log2_abs: float
    green_well_distance: int
    green_well_distance_fraction: float
    mass_delay: float
    mass_l1: float
    mass_linf: float
    mass_boost: float
    local_minima: int
    cycle_pressure: float

    @property
    def word_int(self) -> int:
        """Return fixed-width integer encoding of the word."""
        return parity_vector_to_int(self.word)

    @property
    def frontier_key(self) -> tuple[float, float, float, float, float]:
        """Return high-floor/high-return/low-cost frontier ordering."""
        return (
            -self.floor_ratio,
            -self.return_bits,
            self.green_floor_loss_bits,
            self.mass_delay,
            self.green_well_distance_fraction,
        )


TopHeap = list[tuple[tuple[float, ...], int, CylinderRecord]]


@dataclass(frozen=True)
class RowResult:
    """Retained adversarial cylinder records for one row."""

    row: tuple[int, int]
    seen: int
    deduped: int
    scored: int
    skipped_denominator: int
    skipped_filter: int
    frontier: tuple[CylinderRecord, ...]
    top_return: tuple[CylinderRecord, ...]
    top_floor: tuple[CylinderRecord, ...]
    top_pressure: tuple[CylinderRecord, ...]
    counterexamples: tuple[CylinderRecord, ...]


def fraction_log2(value: Fraction) -> float:
    """Return base-2 logarithm of a positive fraction."""
    if value <= 0:
        raise ValueError("value must be positive")
    return log2(value.numerator) - log2(value.denominator)


def integer_log2(value: int) -> float:
    """Return base-2 logarithm of a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    return log2(value)


def nearest_visible_lifts(
    *,
    residue: int,
    modulus: int,
    target: Fraction,
    lower_bound: int,
    radius: int,
) -> tuple[tuple[int, int], ...]:
    """Return ``(lift_index, value)`` candidates near a target and visibility floor."""
    if radius < 0:
        raise ValueError("radius must be nonnegative")
    min_index = ceil_div(lower_bound - residue, modulus)
    center = (target - residue) / modulus
    center_floor = center.numerator // center.denominator

    candidate_indices = set(range(center_floor - radius, center_floor + radius + 2))
    if min_index > center_floor + radius + 1:
        candidate_indices.update(range(min_index, min_index + radius + 1))
    candidate_indices = {index for index in candidate_indices if index >= min_index}
    if not candidate_indices:
        candidate_indices.add(min_index)

    lifts = tuple(
        (index, residue + index * modulus)
        for index in sorted(candidate_indices)
        if residue + index * modulus > 0
    )
    return tuple(sorted(lifts, key=lambda item: (abs(Fraction(item[1]) - target), item[1])))


def return_bits_for_pair(start: int, terminal: int) -> tuple[float, float]:
    """Return ``(return_bits, relative_gap_log2)`` for an endpoint pair."""
    gap = abs(terminal - start)
    if gap == 0:
        return float("inf"), float("-inf")
    relative_gap_log2 = integer_log2(gap) - integer_log2(min(start, terminal))
    return -relative_gap_log2, relative_gap_log2


def pressure_score(
    *,
    floor: float,
    return_bits: float,
    green_loss: float,
    mass_delay: float,
    mass_l1: float,
    well_distance_fraction: float,
) -> float:
    """Return a simple cycle-danger score."""
    return_credit = max(0.0, 1000.0 if return_bits == float("inf") else return_bits)
    cost = 1.0 + green_loss + mass_delay + mass_l1 + well_distance_fraction
    return floor * (1.0 + return_credit) / cost


def choose_placement(
    word: tuple[int, ...],
    *,
    floor_value: int,
    radius: int,
) -> tuple[int, int, int, int, float, float, float, float, float] | None:
    """Return best visible cylinder placement and endpoint metrics for one word."""
    affine = affine_for_parity_vector(word)
    if affine.fixed_point_denominator <= 0:
        return None
    fixed_point = affine.fixed_point()
    if fixed_point <= 0:
        return None
    residue = parity_cylinder_residue(word)
    lower_bound = visibility_lower_bound(word, floor_value=floor_value)
    lifts = nearest_visible_lifts(
        residue=residue,
        modulus=affine.denominator,
        target=fixed_point,
        lower_bound=lower_bound,
        radius=radius,
    )
    if not lifts:
        return None

    def placement_key(item: tuple[int, int]) -> tuple[int, int]:
        _lift_index, start = item
        terminal = (affine.coefficient * start + affine.offset) // affine.denominator
        return abs(terminal - start), start

    lift_index, start = min(lifts, key=placement_key)
    terminal = (affine.coefficient * start + affine.offset) // affine.denominator
    return_bits, relative_gap_log2 = return_bits_for_pair(start, terminal)
    fixed_gap = abs(Fraction(start) - fixed_point)
    fixed_gap_bits = fraction_log2(fixed_gap) if fixed_gap > 0 else float("-inf")
    fixed_point_bits = fraction_log2(fixed_point)
    height_bits = integer_log2(max(start, terminal))
    return (
        lift_index,
        start,
        terminal,
        lower_bound,
        fixed_point_bits,
        fixed_gap_bits,
        return_bits,
        relative_gap_log2,
        height_bits,
    )


def score_word_placement(
    word_source: WordSource,
    *,
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    ab_profile,
    floor_value: int,
    radius: int,
) -> CylinderRecord | None:
    """Place and score one generated word."""
    placement = choose_placement(word_source.word, floor_value=floor_value, radius=radius)
    if placement is None:
        return None
    (
        lift_index,
        start,
        terminal,
        lower_bound,
        fixed_point_bits,
        fixed_gap_bits,
        return_bits,
        relative_gap_log2,
        height_bits,
    ) = placement
    recovery = profile_word(word_source.word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    displacement = mass_displacement(
        recovery,
        ab_prefixes=ab_prefixes,
        ab_weight=ab_weight,
    )
    (
        green_loss,
        active_loss,
        min_defect,
        green_well_distance,
        green_well_distance_fraction,
    ) = green_features(word_source.word, ab_profile=ab_profile)
    floor_ratio = minimum_reciprocal_prefix_weight(word_source.word) / ab_weight
    return CylinderRecord(
        source=word_source.source,
        row=word_source.row,
        word=word_source.word,
        start=start,
        terminal=terminal,
        lift_index=lift_index,
        visibility_lower_bound=lower_bound,
        fixed_point_bits=fixed_point_bits,
        fixed_gap_bits=fixed_gap_bits,
        return_bits=return_bits,
        relative_gap_log2=relative_gap_log2,
        height_bits=height_bits,
        floor_ratio=floor_ratio,
        green_floor_loss_bits=green_loss,
        green_active_loss_log2=active_loss,
        green_min_defect_log2_abs=min_defect,
        green_well_distance=green_well_distance,
        green_well_distance_fraction=green_well_distance_fraction,
        mass_delay=displacement.delay_area,
        mass_l1=displacement.l1_area,
        mass_linf=displacement.linf,
        mass_boost=displacement.boost_area,
        local_minima=len(boundary_run_pairs(word_source.word)),
        cycle_pressure=pressure_score(
            floor=floor_ratio,
            return_bits=return_bits,
            green_loss=green_loss,
            mass_delay=displacement.delay_area,
            mass_l1=displacement.l1_area,
            well_distance_fraction=green_well_distance_fraction,
        ),
    )


def parse_swap_depths(values: list[int] | None) -> tuple[int, ...]:
    """Return stable swap-depth list."""
    if not values:
        return (1, 2, 4, 8)
    if any(value < 0 for value in values):
        raise SystemExit("--swap-depth must be nonnegative")
    return tuple(dict.fromkeys(values))


def read_word_csv(path: Path) -> tuple[WordSource, ...]:
    """Read explicit word sources from a CSV with length/odd_steps/word columns."""
    sources: list[WordSource] = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            word_text = row.get("word", "")
            if not word_text:
                continue
            word = tuple(int(character) for character in word_text.strip())
            target = (int(row["length"]), int(row["odd_steps"]))
            if len(word) != target[0] or one_count(word) != target[1]:
                continue
            set_label = row.get("set", "word")
            sources.append(WordSource(f"csv:{path.stem}:{set_label}", target, word))
    return tuple(sources)


def generated_sources(
    row: tuple[int, int],
    *,
    swap_depths: tuple[int, ...],
    samples_per_depth: int,
    random_samples: int,
    rng: random.Random,
) -> Iterable[WordSource]:
    """Yield AB-local and random fixed-row symbolic word sources."""
    ab_word = uniform_ab_parity_vector(*row)
    yield WordSource("ab", row, ab_word)
    for depth in swap_depths:
        for word in random_swaps(
            ab_word,
            depth=depth,
            samples=samples_per_depth,
            rng=rng,
        ):
            yield WordSource(f"random-swaps:{depth}", row, word)
    for _ in range(random_samples):
        yield WordSource("random-fixed-row", row, random_fixed_row_word(row, rng))


def record_passes(
    record: CylinderRecord,
    *,
    min_floor: float | None,
    max_green_loss: float | None,
    max_delay: float | None,
    min_return_bits: float | None,
) -> bool:
    """Return whether a record passes optional adversarial filters."""
    return (
        (min_floor is None or record.floor_ratio >= min_floor)
        and (max_green_loss is None or record.green_floor_loss_bits <= max_green_loss)
        and (max_delay is None or record.mass_delay <= max_delay)
        and (min_return_bits is None or record.return_bits >= min_return_bits)
    )


def frontier(records: tuple[CylinderRecord, ...]) -> tuple[CylinderRecord, ...]:
    """Return records not dominated in the cycle-danger coordinates."""
    kept: list[CylinderRecord] = []
    for record in sorted(records, key=lambda item: item.frontier_key):
        dominated = any(
            other.floor_ratio >= record.floor_ratio
            and other.return_bits >= record.return_bits
            and other.green_floor_loss_bits <= record.green_floor_loss_bits
            and other.mass_delay <= record.mass_delay
            and other.green_well_distance_fraction <= record.green_well_distance_fraction
            and (
                other.floor_ratio > record.floor_ratio
                or other.return_bits > record.return_bits
                or other.green_floor_loss_bits < record.green_floor_loss_bits
                or other.mass_delay < record.mass_delay
                or other.green_well_distance_fraction < record.green_well_distance_fraction
            )
            for other in kept
        )
        if not dominated:
            kept.append(record)
    return tuple(kept)


def dominates(left: CylinderRecord, right: CylinderRecord) -> bool:
    """Return whether ``left`` dominates ``right`` in cycle-danger coordinates."""
    return (
        left.floor_ratio >= right.floor_ratio
        and left.return_bits >= right.return_bits
        and left.green_floor_loss_bits <= right.green_floor_loss_bits
        and left.mass_delay <= right.mass_delay
        and left.green_well_distance_fraction <= right.green_well_distance_fraction
        and (
            left.floor_ratio > right.floor_ratio
            or left.return_bits > right.return_bits
            or left.green_floor_loss_bits < right.green_floor_loss_bits
            or left.mass_delay < right.mass_delay
            or left.green_well_distance_fraction < right.green_well_distance_fraction
        )
    )


def update_frontier(records: list[CylinderRecord], record: CylinderRecord) -> None:
    """Update a streaming exact Pareto frontier."""
    if any(dominates(existing, record) for existing in records):
        return
    records[:] = [existing for existing in records if not dominates(record, existing)]
    records.append(record)


def retain_top(
    heap: TopHeap,
    *,
    key: tuple[float, ...],
    record: CylinderRecord,
    limit: int,
    serial: int,
) -> None:
    """Retain one record in a bounded top heap."""
    entry = (key, serial, record)
    if len(heap) < limit:
        heapq.heappush(heap, entry)
    elif entry[0] > heap[0][0]:
        heapq.heapreplace(heap, entry)


def sorted_heap_records(heap: TopHeap) -> tuple[CylinderRecord, ...]:
    """Return heap records sorted from strongest to weakest."""
    return tuple(record for _key, _serial, record in sorted(heap, reverse=True))


def scan_row(
    row: tuple[int, int],
    *,
    swap_depths: tuple[int, ...],
    samples_per_depth: int,
    random_samples: int,
    imported_words: tuple[WordSource, ...],
    floor_bits: int,
    radius: int,
    top: int,
    min_floor: float | None,
    max_green_loss: float | None,
    max_delay: float | None,
    min_return_bits: float | None,
    progress_every: int,
    rng: random.Random,
) -> RowResult:
    """Scan generated words for one row."""
    if cycle_denominator(uniform_ab_parity_vector(*row)) <= 0:
        raise ValueError(f"row {row} does not have positive cycle denominator")

    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_profile = cyclic_cocycle_profile(ab_word)
    floor_value = 1 << floor_bits
    row_imports = tuple(source for source in imported_words if source.row == row)
    total_expected = 1 + len(swap_depths) * samples_per_depth + random_samples + len(row_imports)
    seen = 0
    deduped = 0
    scored = 0
    skipped_denominator = 0
    skipped_filter = 0
    started = time.monotonic()
    frontier_records: list[CylinderRecord] = []
    top_return_heap: TopHeap = []
    top_floor_heap: TopHeap = []
    top_pressure_heap: TopHeap = []
    counterexample_heap: TopHeap = []
    seen_words: set[int] = set()
    best_return = float("-inf")
    best_floor = 0.0

    def emit_progress() -> None:
        elapsed = max(time.monotonic() - started, 1e-9)
        rate = seen / elapsed
        eta = (total_expected - seen) / rate if rate else float("inf")
        print(
            f"[progress row=({row[0]},{row[1]})] "
            f"seen={seen}/{total_expected} ({seen / total_expected:.1%}) "
            f"deduped={deduped} scored={scored} frontier={len(frontier_records)} "
            f"best_return={best_return:.3f} best_floor={best_floor:.6f} "
            f"rate={rate:.1f}/s eta={eta / 60:.1f}m",
            file=sys.stderr,
            flush=True,
        )

    sources = (
        *row_imports,
        *generated_sources(
            row,
            swap_depths=swap_depths,
            samples_per_depth=samples_per_depth,
            random_samples=random_samples,
            rng=rng,
        ),
    )
    for source in sources:
        seen += 1
        word_int = parity_vector_to_int(source.word)
        if word_int in seen_words:
            continue
        seen_words.add(word_int)
        deduped += 1
        if progress_every and seen % progress_every == 0:
            emit_progress()
        if cycle_denominator(source.word) <= 0:
            skipped_denominator += 1
            continue
        record = score_word_placement(
            source,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
            ab_profile=ab_profile,
            floor_value=floor_value,
            radius=radius,
        )
        if record is None:
            skipped_denominator += 1
            continue
        scored += 1
        best_return = max(best_return, record.return_bits)
        best_floor = max(best_floor, record.floor_ratio)
        update_frontier(frontier_records, record)
        retain_top(
            top_return_heap,
            key=(record.return_bits, record.floor_ratio, -record.green_floor_loss_bits),
            record=record,
            limit=top,
            serial=seen,
        )
        retain_top(
            top_floor_heap,
            key=(record.floor_ratio, record.return_bits, -record.green_floor_loss_bits),
            record=record,
            limit=top,
            serial=seen,
        )
        retain_top(
            top_pressure_heap,
            key=(record.cycle_pressure, record.floor_ratio, record.return_bits),
            record=record,
            limit=top,
            serial=seen,
        )
        passes = record_passes(
            record,
            min_floor=min_floor,
            max_green_loss=max_green_loss,
            max_delay=max_delay,
            min_return_bits=min_return_bits,
        )
        if not passes:
            skipped_filter += 1
        else:
            retain_top(
                counterexample_heap,
                key=(
                    record.floor_ratio,
                    record.return_bits,
                    -record.green_floor_loss_bits,
                    -record.mass_delay,
                ),
                record=record,
                limit=top,
                serial=seen,
            )
    if progress_every:
        emit_progress()

    return RowResult(
        row=row,
        seen=seen,
        deduped=deduped,
        scored=scored,
        skipped_denominator=skipped_denominator,
        skipped_filter=skipped_filter,
        frontier=tuple(sorted(frontier_records, key=lambda item: item.frontier_key))[:top],
        top_return=sorted_heap_records(top_return_heap),
        top_floor=sorted_heap_records(top_floor_heap),
        top_pressure=sorted_heap_records(top_pressure_heap),
        counterexamples=sorted_heap_records(counterexample_heap),
    )


def finite_text(value: float, *, digits: int = 6) -> str:
    """Format finite/inf values for reports."""
    if value == float("inf"):
        return "inf"
    if value == float("-inf"):
        return "-inf"
    if not isfinite(value):
        return "nan"
    return f"{value:.{digits}f}"


def print_record_table(title: str, records: tuple[CylinderRecord, ...]) -> None:
    """Print one compact markdown record table."""
    print()
    print(f"## {title}")
    print()
    print("| rank | src | floor | Q | green | delay | well | pressure | bits | start |")
    print("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for rank, record in enumerate(records, start=1):
        print(
            f"| {rank} | `{record.source}` | {record.floor_ratio:.6f} | "
            f"{finite_text(record.return_bits, digits=3)} | "
            f"{record.green_floor_loss_bits:.6f} | {record.mass_delay:.6f} | "
            f"{record.green_well_distance_fraction:.6f} | "
            f"{record.cycle_pressure:.6f} | {record.height_bits:.1f} | "
            f"{record.start} |"
        )


def print_report(results: tuple[RowResult, ...]) -> None:
    """Print compact markdown report."""
    print("# Word-First Cylinder Frontier")
    print()
    print(
        "| row | seen | unique | scored | denom skips | filter misses | "
        "top Q | top floor | top pressure |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for result in results:
        top_q = result.top_return[0].return_bits if result.top_return else float("-inf")
        top_floor = result.top_floor[0].floor_ratio if result.top_floor else 0.0
        top_pressure = result.top_pressure[0].cycle_pressure if result.top_pressure else 0.0
        print(
            f"| ({result.row[0]},{result.row[1]}) | {result.seen} | {result.deduped} | "
            f"{result.scored} | {result.skipped_denominator} | {result.skipped_filter} | "
            f"{finite_text(top_q, digits=3)} | {top_floor:.6f} | {top_pressure:.6f} |"
        )
    for result in results:
        label = f"Row ({result.row[0]},{result.row[1]})"
        print_record_table(f"{label} Top Pressure", result.top_pressure)
        print_record_table(f"{label} Top Return", result.top_return)
        if result.counterexamples:
            print_record_table(f"{label} Filter Hits", result.counterexamples)


def write_csv(path: Path, results: tuple[RowResult, ...]) -> None:
    """Write retained frontier/top records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = (
        "set",
        "rank",
        "source",
        "length",
        "odd_steps",
        "word_length",
        "word_int",
        "start",
        "terminal",
        "lift_index",
        "visibility_lower_bound",
        "floor",
        "green_floor_loss_bits",
        "green_active_loss_log2",
        "green_min_defect_log2_abs",
        "green_well_distance",
        "green_well_distance_fraction",
        "mass_delay",
        "mass_l1",
        "mass_linf",
        "mass_boost",
        "cycle_pressure",
        "return_bits",
        "relative_gap_log2",
        "fixed_point_bits",
        "fixed_gap_bits",
        "height_bits",
        "local_minima",
        "word",
    )
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for result in results:
            for label, records in (
                ("frontier", result.frontier),
                ("top_return", result.top_return),
                ("top_floor", result.top_floor),
                ("top_pressure", result.top_pressure),
                ("counterexample", result.counterexamples),
            ):
                for rank, record in enumerate(records, start=1):
                    writer.writerow(
                        (
                            label,
                            rank,
                            record.source,
                            record.row[0],
                            record.row[1],
                            len(record.word),
                            record.word_int,
                            record.start,
                            record.terminal,
                            record.lift_index,
                            record.visibility_lower_bound,
                            f"{record.floor_ratio:.17g}",
                            f"{record.green_floor_loss_bits:.17g}",
                            f"{record.green_active_loss_log2:.17g}",
                            f"{record.green_min_defect_log2_abs:.17g}",
                            record.green_well_distance,
                            f"{record.green_well_distance_fraction:.17g}",
                            f"{record.mass_delay:.17g}",
                            f"{record.mass_l1:.17g}",
                            f"{record.mass_linf:.17g}",
                            f"{record.mass_boost:.17g}",
                            f"{record.cycle_pressure:.17g}",
                            f"{record.return_bits:.17g}",
                            f"{record.relative_gap_log2:.17g}",
                            f"{record.fixed_point_bits:.17g}",
                            f"{record.fixed_gap_bits:.17g}",
                            f"{record.height_bits:.17g}",
                            record.local_minima,
                            word_to_text(record.word),
                        )
                    )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI options."""
    if args.samples_per_depth < 0:
        raise SystemExit("--samples-per-depth must be nonnegative")
    if args.random_samples < 0:
        raise SystemExit("--random-samples must be nonnegative")
    if args.floor_bits < 0:
        raise SystemExit("--floor-bits must be nonnegative")
    if args.radius < 0:
        raise SystemExit("--radius must be nonnegative")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--word-csv", action="append", type=Path)
    parser.add_argument("--swap-depth", action="append", type=int)
    parser.add_argument("--samples-per-depth", type=int, default=2_000)
    parser.add_argument("--random-samples", type=int, default=0)
    parser.add_argument("--floor-bits", type=int, default=60)
    parser.add_argument("--radius", type=int, default=3)
    parser.add_argument("--min-floor", type=float)
    parser.add_argument("--max-green-loss", type=float)
    parser.add_argument("--max-delay", type=float)
    parser.add_argument("--min-return-bits", type=float)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--top", type=int, default=30)
    parser.add_argument("--seed", type=int, default=20260615)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    validate_args(args)

    imported_words = tuple(source for path in args.word_csv or () for source in read_word_csv(path))
    rng = random.Random(args.seed)
    results = tuple(
        scan_row(
            row,
            swap_depths=parse_swap_depths(args.swap_depth),
            samples_per_depth=args.samples_per_depth,
            random_samples=args.random_samples,
            imported_words=imported_words,
            floor_bits=args.floor_bits,
            radius=args.radius,
            top=args.top,
            min_floor=args.min_floor,
            max_green_loss=args.max_green_loss,
            max_delay=args.max_delay,
            min_return_bits=args.min_return_bits,
            progress_every=args.progress_every,
            rng=rng,
        )
        for row in args.row
    )
    print_report(results)
    if args.csv is not None:
        write_csv(args.csv, results)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
