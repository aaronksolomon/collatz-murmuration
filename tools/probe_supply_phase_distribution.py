"""Scan real integer sliding windows for cylinder-phase distributions."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import heapq
import random
import sys
import time
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.bridge_analysis import accelerated_integer_excursion
from collatz.cycles import cycle_denominator, uniform_ab_parity_vector
from tools.adversarial_trace_floor import TraceFloorCandidate, candidate_for_window
from tools.cylinder_phase_observables import (
    PhaseMetrics,
    best_entry_root,
    best_phase_root,
    best_return_root,
    format_float,
    phase_metrics_for_roots,
)
from tools.probe_supply_green_frontier import green_features
from tools.probe_supply_mass_delay_frontier import iter_scan_seeds, scan_seed_count
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.supply_cross_domain_survey import mass_displacement
from tools.survey_integer_near_cycles import BitScan, parse_bit_scan, parse_row
from tools.tailored_trace_reverse_probe import word_to_text


@dataclass(frozen=True)
class SupplyPhaseRecord:
    """One real supplied sliding window with phase observables."""

    candidate: TraceFloorCandidate
    green_floor_loss_bits: float
    mass_delay: float
    mass_l1: float
    mass_linf: float
    best_phase: PhaseMetrics
    best_entry: PhaseMetrics
    best_return: PhaseMetrics

    @property
    def row(self) -> tuple[int, int]:
        """Return fixed row."""
        return self.candidate.row

    @property
    def floor_ratio(self) -> float:
        """Return AB floor ratio."""
        return self.candidate.ab_floor_ratio


@dataclass(frozen=True)
class RowResult:
    """Distribution result for one row."""

    row: tuple[int, int]
    seen: int
    eligible: int
    matched: int
    floors: tuple[float, ...]
    phases: tuple[float, ...]
    entries: tuple[float, ...]
    entry_excesses: tuple[float, ...]
    returns: tuple[float, ...]
    greens: tuple[float, ...]
    delays: tuple[float, ...]
    records: tuple[SupplyPhaseRecord, ...]


TopHeap = list[tuple[tuple[float, ...], int, SupplyPhaseRecord]]


def retain_top(
    heap: TopHeap,
    *,
    key: tuple[float, ...],
    serial: int,
    record: SupplyPhaseRecord,
    limit: int,
) -> None:
    """Retain a bounded top heap."""
    entry = (key, serial, record)
    if len(heap) < limit:
        heapq.heappush(heap, entry)
    elif entry[0] > heap[0][0]:
        heapq.heapreplace(heap, entry)


def sorted_heap(heap: TopHeap) -> tuple[SupplyPhaseRecord, ...]:
    """Return retained records strongest first."""
    return tuple(record for _key, _serial, record in sorted(heap, reverse=True))


def score_candidate(
    candidate: TraceFloorCandidate,
    *,
    ab_prefixes: tuple[float, ...],
    ab_weight: float,
    ab_profile,
    floor_value: int,
    root_mode: str,
) -> SupplyPhaseRecord | None:
    """Attach phase and Green/mass observables to one supplied candidate."""
    recovery = profile_word(candidate.word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    preferred_root = recovery.minimum_root if root_mode == "minimum" else 0
    phase_root_mode = "all" if root_mode == "all" else "preferred"
    metrics = phase_metrics_for_roots(
        candidate.word,
        floor_value=floor_value,
        root_mode=phase_root_mode,
        preferred_root=preferred_root,
    )
    phase = best_phase_root(metrics)
    entry = best_entry_root(metrics)
    returns = best_return_root(metrics)
    if phase is None or entry is None or returns is None:
        return None
    displacement = mass_displacement(recovery, ab_prefixes=ab_prefixes, ab_weight=ab_weight)
    green_loss, _active_loss, _min_defect, _well_distance, _well_fraction = green_features(
        candidate.word,
        ab_profile=ab_profile,
    )
    return SupplyPhaseRecord(
        candidate=candidate,
        green_floor_loss_bits=green_loss,
        mass_delay=displacement.delay_area,
        mass_l1=displacement.l1_area,
        mass_linf=displacement.linf,
        best_phase=phase,
        best_entry=entry,
        best_return=returns,
    )


def scan_row(  # noqa: C901
    scans: tuple[BitScan, ...],
    *,
    row: tuple[int, int],
    max_steps: int,
    stop_floor_bits: int | None,
    visibility_floor_bits: int,
    min_return_bits: float | None,
    root_mode: str,
    top: int,
    progress_every: int,
    rng: random.Random,
) -> RowResult:
    """Scan real integer trajectories for row windows."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_profile = cyclic_cocycle_profile(ab_word)
    stop_below = None if stop_floor_bits is None else 1 << stop_floor_bits
    floor_value = 1 << visibility_floor_bits
    total_seeds = sum(scan_seed_count(scan, odd_only=True) for scan in scans)
    seen = 0
    eligible = 0
    matched = 0
    top_heap: TopHeap = []
    floors: list[float] = []
    phases: list[float] = []
    entries: list[float] = []
    entry_excesses: list[float] = []
    returns: list[float] = []
    greens: list[float] = []
    delays: list[float] = []
    started = time.monotonic()

    def emit_progress() -> None:
        elapsed = max(time.monotonic() - started, 1e-9)
        rate = seen / elapsed
        eta = (total_seeds - seen) / rate if rate else float("inf")
        top_floor = max((item.floor_ratio for _key, _serial, item in top_heap), default=0.0)
        top_phase = max(
            (item.best_phase.phase_bits for _key, _serial, item in top_heap),
            default=0.0,
        )
        print(
            f"[progress row=({row[0]},{row[1]})] seen={seen}/{total_seeds} "
            f"eligible={eligible} matched={matched} top_floor={top_floor:.6f} "
            f"top_phase={top_phase:.3f} rate={rate:.1f}/s eta={eta / 60:.1f}m",
            file=sys.stderr,
            flush=True,
        )

    for scan in scans:
        for seed in iter_scan_seeds(scan, odd_only=True, rng=rng):
            seen += 1
            values, _returned = accelerated_integer_excursion(
                seed,
                max_steps=max_steps,
                stop_below=stop_below,
            )
            if len(values) <= row[0]:
                if progress_every and seen % progress_every == 0:
                    emit_progress()
                continue
            eligible += 1
            bits = tuple(value & 1 for value in values[:-1])
            prefix_ones = [0]
            for bit in bits:
                prefix_ones.append(prefix_ones[-1] + bit)
            for left_index in range(len(values) - row[0]):
                right_index = left_index + row[0]
                if prefix_ones[right_index] - prefix_ones[left_index] != row[1]:
                    continue
                word = bits[left_index:right_index]
                if cycle_denominator(word) <= 0:
                    continue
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
                if min_return_bits is not None and candidate.return_bits < min_return_bits:
                    continue
                record = score_candidate(
                    candidate,
                    ab_prefixes=ab_prefixes,
                    ab_weight=ab_weight,
                    ab_profile=ab_profile,
                    floor_value=floor_value,
                    root_mode=root_mode,
                )
                if record is None:
                    continue
                matched += 1
                floors.append(record.floor_ratio)
                phases.append(record.best_phase.phase_bits)
                entries.append(record.best_phase.entry_bits)
                entry_excesses.append(record.best_phase.entry_excess_bits)
                returns.append(record.best_phase.return_bits)
                greens.append(record.green_floor_loss_bits)
                delays.append(record.mass_delay)
                retain_top(
                    top_heap,
                    key=(
                        record.floor_ratio,
                        record.best_phase.phase_bits,
                        -record.green_floor_loss_bits,
                        -record.mass_delay,
                    ),
                    serial=matched,
                    record=record,
                    limit=top,
                )
            if progress_every and seen % progress_every == 0:
                emit_progress()
    if progress_every:
        emit_progress()
    return RowResult(
        row=row,
        seen=seen,
        eligible=eligible,
        matched=matched,
        floors=tuple(floors),
        phases=tuple(phases),
        entries=tuple(entries),
        entry_excesses=tuple(entry_excesses),
        returns=tuple(returns),
        greens=tuple(greens),
        delays=tuple(delays),
        records=sorted_heap(top_heap),
    )


def finite_values(values: tuple[float, ...]) -> tuple[float, ...]:
    """Return finite values."""
    return tuple(value for value in values if isfinite(value))


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    values = finite_values(values)
    if not values:
        return float("nan")
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def profile(values: tuple[float, ...]) -> tuple[float, float, float, float]:
    """Return q50/q90/q99/top."""
    values = finite_values(values)
    if not values:
        return (float("nan"), float("nan"), float("nan"), float("nan"))
    return median(values), quantile(values, 0.9), quantile(values, 0.99), max(values)


def profile_text(values: tuple[float, float, float, float]) -> str:
    """Format q50/q90/q99/top."""
    return "/".join(format_float(value) for value in values)


def print_report(results: tuple[RowResult, ...]) -> None:
    """Print markdown report."""
    print("# Supply Phase Distribution")
    print()
    print(
        "| row | seen | eligible | matched | floor q50/q90/q99/top | "
        "phase q50/q90/q99/top | entry q50/q90/q99/top | Green q50/q90/q99/top | "
        "delay q50/q90/q99/top |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for result in results:
        print(
            f"| ({result.row[0]},{result.row[1]}) | {result.seen} | "
            f"{result.eligible} | {result.matched} | "
            f"{profile_text(profile(result.floors))} | "
            f"{profile_text(profile(result.phases))} | "
            f"{profile_text(profile(result.entries))} | "
            f"{profile_text(profile(result.greens))} | "
            f"{profile_text(profile(result.delays))} |"
        )
    print()
    print("## Retained Top Records")
    print()
    print("| row | rank | floor | phase | entry | Q | Green | delay | start | root | word |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|")
    for result in results:
        for rank, record in enumerate(result.records, start=1):
            word = word_to_text(record.candidate.word)
            if len(word) > 48:
                word = word[:48] + "..."
            print(
                f"| ({result.row[0]},{result.row[1]}) | {rank} | "
                f"{record.floor_ratio:.3f} | {format_float(record.best_phase.phase_bits)} | "
                f"{format_float(record.best_phase.entry_bits)} | "
                f"{format_float(record.best_phase.return_bits)} | "
                f"{format_float(record.green_floor_loss_bits)} | "
                f"{format_float(record.mass_delay)} | "
                f"{record.candidate.near_return.left_value} | "
                f"{record.best_phase.root} | `{word}` |"
            )


def write_csv(path: Path, results: tuple[RowResult, ...]) -> None:
    """Write retained top records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "rank",
        "seed",
        "start",
        "terminal",
        "floor",
        "phase_bits",
        "entry_bits",
        "entry_excess_bits",
        "return_bits",
        "green_floor_loss_bits",
        "mass_delay",
        "best_phase_root",
        "best_entry_root",
        "best_return_root",
        "word",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for result in results:
            for rank, record in enumerate(result.records, start=1):
                writer.writerow(
                    (
                        result.row[0],
                        result.row[1],
                        rank,
                        record.candidate.seed,
                        record.candidate.near_return.left_value,
                        record.candidate.near_return.right_value,
                        f"{record.floor_ratio:.17g}",
                        f"{record.best_phase.phase_bits:.17g}",
                        f"{record.best_phase.entry_bits:.17g}",
                        f"{record.best_phase.entry_excess_bits:.17g}",
                        f"{record.best_phase.return_bits:.17g}",
                        f"{record.green_floor_loss_bits:.17g}",
                        f"{record.mass_delay:.17g}",
                        record.best_phase.root,
                        record.best_entry.root,
                        record.best_return.root,
                        word_to_text(record.candidate.word),
                    )
                )


def write_summary_csv(path: Path, results: tuple[RowResult, ...]) -> None:
    """Write all-match distribution summaries."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "seen",
        "eligible",
        "matched",
        "floor_q50",
        "floor_q90",
        "floor_q99",
        "floor_top",
        "phase_q50",
        "phase_q90",
        "phase_q99",
        "phase_top",
        "entry_q50",
        "entry_q90",
        "entry_q99",
        "entry_top",
        "entry_excess_q50",
        "entry_excess_q90",
        "entry_excess_q99",
        "entry_excess_top",
        "return_q50",
        "return_q90",
        "return_q99",
        "return_top",
        "green_q50",
        "green_q90",
        "green_q99",
        "green_top",
        "delay_q50",
        "delay_q90",
        "delay_q99",
        "delay_top",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for result in results:
            writer.writerow(
                (
                    result.row[0],
                    result.row[1],
                    result.seen,
                    result.eligible,
                    result.matched,
                    *[f"{value:.17g}" for value in profile(result.floors)],
                    *[f"{value:.17g}" for value in profile(result.phases)],
                    *[f"{value:.17g}" for value in profile(result.entries)],
                    *[f"{value:.17g}" for value in profile(result.entry_excesses)],
                    *[f"{value:.17g}" for value in profile(result.returns)],
                    *[f"{value:.17g}" for value in profile(result.greens)],
                    *[f"{value:.17g}" for value in profile(result.delays)],
                )
            )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI options."""
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")
    if args.visibility_floor_bits < 0:
        raise SystemExit("--visibility-floor-bits must be nonnegative")
    if args.stop_floor_bits is not None and args.stop_floor_bits < 0:
        raise SystemExit("--stop-floor-bits must be nonnegative")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--scan", action="append", type=parse_bit_scan)
    parser.add_argument("--max-steps", type=int, default=3200)
    parser.add_argument("--stop-floor-bits", type=int)
    parser.add_argument("--visibility-floor-bits", type=int, default=0)
    parser.add_argument("--min-return-bits", type=float)
    parser.add_argument("--root-mode", choices=("raw", "minimum", "all"), default="raw")
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--top", type=int, default=40)
    parser.add_argument("--seed", type=int, default=20260615)
    parser.add_argument("--csv", type=Path)
    parser.add_argument("--summary-csv", type=Path)
    args = parser.parse_args()
    validate_args(args)

    scans = tuple(args.scan or (BitScan(38, 46, samples=100_000),))
    rng = random.Random(args.seed)
    results = tuple(
        scan_row(
            scans,
            row=row,
            max_steps=args.max_steps,
            stop_floor_bits=args.stop_floor_bits,
            visibility_floor_bits=args.visibility_floor_bits,
            min_return_bits=args.min_return_bits,
            root_mode=args.root_mode,
            top=args.top,
            progress_every=args.progress_every,
            rng=rng,
        )
        for row in args.row
    )
    print_report(results)
    if args.csv is not None:
        write_csv(args.csv, results)
        print(f"\nwrote CSV: {args.csv}")
    if args.summary_csv is not None:
        write_summary_csv(args.summary_csv, results)
        print(f"wrote summary CSV: {args.summary_csv}")


if __name__ == "__main__":
    main()
