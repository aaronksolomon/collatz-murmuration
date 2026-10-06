"""Search supplied integer windows for high-floor / low-mass-delay frontiers."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
import sys
import time
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import accelerated_integer_excursion
from collatz.cycles import (
    cycle_denominator,
    one_count,
    parity_vector_to_int,
    uniform_ab_parity_vector,
)
from tools.adversarial_trace_floor import TraceFloorCandidate, candidate_for_window, candidate_key
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.supply_cross_domain_survey import mass_displacement
from tools.survey_integer_near_cycles import BitScan, parse_bit_scan, parse_row
from tools.tailored_trace_reverse_probe import word_to_text


@dataclass(frozen=True)
class MassDelayCandidate:
    """One supplied window with floor and mass-displacement diagnostics."""

    candidate: TraceFloorCandidate
    mass_delay: float
    mass_l1: float
    mass_linf: float
    mass_boost: float

    @property
    def frontier_key(self) -> tuple[float, float]:
        """Return high-floor / low-delay sort key."""
        return (-self.candidate.ab_floor_ratio, self.mass_delay)


@dataclass(frozen=True)
class RowFrontierResult:
    """Supplied mass-delay frontier scan for one row."""

    row: tuple[int, int]
    seen: int
    eligible: int
    matched: int
    frontier: tuple[MassDelayCandidate, ...]
    top_floor: tuple[MassDelayCandidate, ...]
    top_score: tuple[MassDelayCandidate, ...]
    counterexamples: tuple[MassDelayCandidate, ...]


def scan_seed_count(scan: BitScan, *, odd_only: bool) -> int:
    """Return the number of seeds that will be visited for one scan."""
    lower = 1 << (scan.min_bits - 1)
    upper = 1 << scan.max_bits
    if scan.samples is None:
        start = lower | 1 if odd_only else lower
        step = 2 if odd_only else 1
        return len(range(start, upper, step))
    if scan.max_bits < 60:
        start = lower | 1 if odd_only else lower
        step = 2 if odd_only else 1
        return min(scan.samples, len(range(start, upper, step)))
    return scan.samples


def iter_scan_seeds(
    scan: BitScan,
    *,
    odd_only: bool,
    rng: random.Random,
):
    """Yield scan seeds without materializing long sampled ranges."""
    lower = 1 << (scan.min_bits - 1)
    upper = 1 << scan.max_bits
    if scan.samples is None:
        start = lower | 1 if odd_only else lower
        step = 2 if odd_only else 1
        yield from range(start, upper, step)
        return

    if scan.max_bits < 60:
        start = lower | 1 if odd_only else lower
        step = 2 if odd_only else 1
        candidate_count = len(range(start, upper, step))
        sample_count = min(scan.samples, candidate_count)
        for _ in range(sample_count):
            yield start + step * rng.randrange(candidate_count)
        return

    for _ in range(scan.samples):
        bit_length = rng.randint(scan.min_bits, scan.max_bits)
        value = (1 << (bit_length - 1)) | rng.getrandbits(bit_length - 1)
        if odd_only:
            value |= 1
        yield value


def scan_row(
    scans: tuple[BitScan, ...],
    *,
    row: tuple[int, int],
    max_steps: int,
    floor_bits: int | None,
    top: int,
    min_floor: float | None,
    max_delay: float | None,
    progress_every: int,
    rng: random.Random,
) -> RowFrontierResult:
    """Scan supplied windows and retain high-floor / low-delay records."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    stop_below = (1 << floor_bits) if floor_bits is not None else None
    seen = 0
    eligible = 0
    records: list[MassDelayCandidate] = []
    total_seeds = sum(scan_seed_count(scan, odd_only=True) for scan in scans)
    started = time.monotonic()

    def emit_progress() -> None:
        elapsed = max(time.monotonic() - started, 1e-9)
        rate = seen / elapsed
        remaining = (total_seeds - seen) / rate if rate > 0 else float("inf")
        top_floor = max((record.candidate.ab_floor_ratio for record in records), default=0.0)
        min_delay = min((record.mass_delay for record in records), default=0.0)
        print(
            f"[progress row=({row[0]},{row[1]})] "
            f"seen={seen}/{total_seeds} ({seen / total_seeds:.1%}) "
            f"eligible={eligible} matched={len(records)} "
            f"top_floor={top_floor:.6f} min_delay={min_delay:.6f} "
            f"rate={rate:.1f}/s eta={remaining / 60:.1f}m",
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
            if progress_every > 0 and seen % progress_every == 0:
                emit_progress()
            length, odd_steps = row
            if len(values) <= length:
                continue
            eligible += 1
            for left_index in range(len(values) - length):
                word = tuple(value & 1 for value in values[left_index : left_index + length])
                if one_count(word) != odd_steps or cycle_denominator(word) <= 0:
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
                profile = profile_word(
                    candidate.word,
                    ab_weight=ab_weight,
                    ab_prefixes=ab_prefixes,
                )
                displacement = mass_displacement(
                    profile,
                    ab_prefixes=ab_prefixes,
                    ab_weight=ab_weight,
                )
                records.append(
                    MassDelayCandidate(
                        candidate=candidate,
                        mass_delay=displacement.delay_area,
                        mass_l1=displacement.l1_area,
                        mass_linf=displacement.linf,
                        mass_boost=displacement.boost_area,
                    )
                )
    if progress_every > 0:
        emit_progress()

    counterexamples = tuple(
        sorted(
            (
                record
                for record in records
                if (min_floor is None or record.candidate.ab_floor_ratio >= min_floor)
                and (max_delay is None or record.mass_delay <= max_delay)
            ),
            key=lambda item: (
                item.candidate.ab_floor_ratio,
                -item.mass_delay,
                item.candidate.return_bits,
            ),
            reverse=True,
        )
    )
    return RowFrontierResult(
        row=row,
        seen=seen,
        eligible=eligible,
        matched=len(records),
        frontier=floor_delay_frontier(tuple(records))[:top],
        top_floor=tuple(
            sorted(
                records,
                key=lambda item: candidate_key(item.candidate),
                reverse=True,
            )
        )[:top],
        top_score=tuple(
            sorted(
                records,
                key=lambda item: (
                    item.candidate.ab_floor_ratio / max(item.mass_delay, 1e-12),
                    item.candidate.ab_floor_ratio,
                ),
                reverse=True,
            )
        )[:top],
        counterexamples=counterexamples[:top],
    )


def floor_delay_frontier(records: tuple[MassDelayCandidate, ...]) -> tuple[MassDelayCandidate, ...]:
    """Return records not dominated by higher floor and lower mass delay."""
    frontier = []
    best_delay = float("inf")
    for record in sorted(records, key=lambda item: item.frontier_key):
        if record.mass_delay < best_delay:
            frontier.append(record)
            best_delay = record.mass_delay
    return tuple(frontier)


def write_csv(path: Path, results: tuple[RowFrontierResult, ...]) -> None:
    """Write retained frontier and top records to a word-preserving CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            (
                "set",
                "rank",
                "length",
                "odd_steps",
                "word_length",
                "word_int",
                "start",
                "terminal",
                "floor",
                "mass_delay",
                "mass_l1",
                "mass_linf",
                "mass_boost",
                "return_bits",
                "height_bits",
                "local_minima",
                "word",
            )
        )
        for result in results:
            groups = (
                ("frontier", result.frontier),
                ("top_floor", result.top_floor),
                ("top_score", result.top_score),
            )
            for label, records in groups:
                for rank, record in enumerate(records, start=1):
                    candidate = record.candidate
                    writer.writerow(
                        (
                            label,
                            rank,
                            candidate.row[0],
                            candidate.row[1],
                            len(candidate.word),
                            parity_vector_to_int(candidate.word),
                            candidate.near_return.left_value,
                            candidate.near_return.right_value,
                            f"{candidate.ab_floor_ratio:.17g}",
                            f"{record.mass_delay:.17g}",
                            f"{record.mass_l1:.17g}",
                            f"{record.mass_linf:.17g}",
                            f"{record.mass_boost:.17g}",
                            f"{candidate.return_bits:.17g}",
                            f"{candidate.height_bits:.17g}",
                            candidate.local_minima,
                            word_to_text(candidate.word),
                        )
                    )


def print_record(record: MassDelayCandidate, *, rank: int) -> None:
    """Print one compact frontier record."""
    candidate = record.candidate
    print(
        f"| {rank} | {candidate.ab_floor_ratio:.6f} | {record.mass_delay:.6f} | "
        f"{record.mass_l1:.6f} | {record.mass_linf:.6f} | {record.mass_boost:.6f} | "
        f"{candidate.return_bits:.3f} | {candidate.local_minima} | "
        f"{candidate.height_bits:.1f} | {candidate.near_return.left_value} | "
        f"{candidate.near_return.right_value} |"
    )


def print_report(
    results: tuple[RowFrontierResult, ...],
    *,
    scans: tuple[BitScan, ...],
    min_floor: float | None,
    max_delay: float | None,
) -> None:
    """Print a markdown report."""
    print("# Supplied Mass-Delay Frontier Probe")
    print()
    scan_specs = ", ".join(
        f"{scan.min_bits}:{scan.max_bits}:{scan.samples or 'all'}" for scan in scans
    )
    print(f"scan specs: {scan_specs}")
    filters = []
    if min_floor is not None:
        filters.append(f"floor >= {min_floor:g}")
    if max_delay is not None:
        filters.append(f"delay <= {max_delay:g}")
    if filters:
        print(f"counterexample filter: {', '.join(filters)}")
    print()
    print("| row | seen | eligible | matched | frontier | hits | top floor | min delay |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|")
    for result in results:
        top_floor = result.top_floor[0].candidate.ab_floor_ratio if result.top_floor else 0.0
        min_delay = min((record.mass_delay for record in result.frontier), default=0.0)
        print(
            f"| ({result.row[0]},{result.row[1]}) | {result.seen} | {result.eligible} | "
            f"{result.matched} | {len(result.frontier)} | {len(result.counterexamples)} | "
            f"{top_floor:.6f} | {min_delay:.6f} |"
        )
    for result in results:
        print()
        print(f"## Row ({result.row[0]},{result.row[1]}) Frontier")
        print()
        header = (
            "| rank | floor | delay | mass L1 | mass Linf | boost | Q | m | "
            "height | start | terminal |"
        )
        print(header)
        print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for rank, record in enumerate(result.frontier, start=1):
            print_record(record, rank=rank)
        print()
        print(f"## Row ({result.row[0]},{result.row[1]}) Best Floor/Delay Score")
        print()
        print(header)
        print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for rank, record in enumerate(result.top_score, start=1):
            print_record(record, rank=rank)
        if min_floor is not None or max_delay is not None:
            print()
            print(f"## Row ({result.row[0]},{result.row[1]}) Candidate Counterexamples")
            print()
            print(header)
            print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
            for rank, record in enumerate(result.counterexamples, start=1):
                print_record(record, rank=rank)


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI options."""
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--scan", action="append", type=parse_bit_scan)
    parser.add_argument("--max-steps", type=int, default=2_000)
    parser.add_argument("--floor-bits", type=int)
    parser.add_argument("--min-floor", type=float)
    parser.add_argument("--max-delay", type=float)
    parser.add_argument(
        "--progress-every",
        type=int,
        default=0,
        help="Print progress every N seeds for long-running jobs.",
    )
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--seed", type=int, default=20260613)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    validate_args(args)

    scans = tuple(args.scan or (BitScan(36, 40, samples=100_000),))
    rng = random.Random(args.seed)
    results = tuple(
        scan_row(
            scans,
            row=row,
            max_steps=args.max_steps,
            floor_bits=args.floor_bits,
            top=args.top,
            min_floor=args.min_floor,
            max_delay=args.max_delay,
            progress_every=args.progress_every,
            rng=rng,
        )
        for row in args.row
    )
    print_report(
        results,
        scans=scans,
        min_floor=args.min_floor,
        max_delay=args.max_delay,
    )
    if args.csv is not None:
        write_csv(args.csv, results)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
