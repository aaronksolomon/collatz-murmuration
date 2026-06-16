"""Sample low-entry starts and score their fixed-row floor frontier."""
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
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import boundary_run_pairs, parity_vector_to_int, uniform_ab_parity_vector
from tools.probe_supply_green_frontier import green_features
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word
from tools.supply_cross_domain_survey import mass_displacement
from tools.survey_integer_near_cycles import parse_row
from tools.tailored_trace_reverse_probe import word_to_text


@dataclass(frozen=True)
class LowEntryRecord:
    """One sampled low-entry start whose first window has the target row."""

    row: tuple[int, int]
    start: int
    terminal: int
    word: tuple[int, ...]
    floor_ratio: float
    weighted_loss_bits: float
    green_floor_loss_bits: float
    green_well_distance_fraction: float
    mass_delay: float
    mass_l1: float
    mass_linf: float
    return_bits: float
    local_minima: int

    @property
    def start_bits(self) -> float:
        """Return start bit scale."""
        return log2_positive(self.start)

    @property
    def word_int(self) -> int:
        """Return fixed-width word encoding."""
        return parity_vector_to_int(self.word)


@dataclass(frozen=True)
class LowEntrySummary:
    """Aggregate result for one row/start range."""

    row: tuple[int, int]
    start_bits: tuple[int, int]
    samples: int
    matched: int
    floor: tuple[float, float, float]
    green: tuple[float, float, float]
    delay: tuple[float, float, float]
    q: tuple[float, float, float]
    top_floor: LowEntryRecord | None


def log2_positive(value: int) -> float:
    """Return log2(value) for a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    return log2(value)


def return_bits_for_pair(start: int, terminal: int) -> float:
    """Return relative endpoint quality bits."""
    gap = abs(terminal - start)
    if gap == 0:
        return float("inf")
    return log2_positive(min(start, terminal)) - log2_positive(gap)


def first_window(start: int, length: int) -> tuple[tuple[int, ...], int]:
    """Return first ``length`` accelerated parity bits and terminal."""
    value = start
    bits = []
    for _ in range(length):
        bit = value & 1
        bits.append(bit)
        value = (3 * value + 1) // 2 if bit else value // 2
    return tuple(bits), value


def score_word(
    *,
    row: tuple[int, int],
    start: int,
    terminal: int,
    word: tuple[int, ...],
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
    ab_profile,
) -> LowEntryRecord:
    """Score one low-entry row word."""
    recovery = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    displacement = mass_displacement(recovery, ab_prefixes=ab_prefixes, ab_weight=ab_weight)
    green_loss, _active_loss, _min_defect, _well_distance, well_fraction = green_features(
        word,
        ab_profile=ab_profile,
    )
    return LowEntryRecord(
        row=row,
        start=start,
        terminal=terminal,
        word=word,
        floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
        weighted_loss_bits=recovery.weighted_loss_bits,
        green_floor_loss_bits=green_loss,
        green_well_distance_fraction=well_fraction,
        mass_delay=displacement.delay_area,
        mass_l1=displacement.l1_area,
        mass_linf=displacement.linf,
        return_bits=return_bits_for_pair(start, terminal),
        local_minima=len(boundary_run_pairs(word)),
    )


def random_start(*, min_bits: int, max_bits: int, rng: random.Random) -> int:
    """Return a random integer in ``[2^min_bits, 2^max_bits)``."""
    if min_bits < 0 or max_bits <= min_bits:
        raise ValueError("start bits must satisfy 0 <= min < max")
    low = 1 << min_bits
    high = 1 << max_bits
    return rng.randrange(low, high)


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        return float("nan")
    ordered = sorted(values)
    return ordered[round(fraction * (len(ordered) - 1))]


def triple(values: tuple[float, ...]) -> tuple[float, float, float]:
    """Return q50/q90/top for finite values."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"))
    return median(finite), quantile(finite, 0.9), max(finite)


def scan_row(
    row: tuple[int, int],
    *,
    min_start_bits: int,
    max_start_bits: int,
    samples: int,
    keep_top: int,
    progress_every: int,
    rng: random.Random,
) -> tuple[LowEntrySummary, tuple[LowEntryRecord, ...]]:
    """Sample one row from low-entry starts."""
    length, odd_steps = row
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    ab_profile = cyclic_cocycle_profile(ab_word)
    records: list[LowEntryRecord] = []
    top_records: list[LowEntryRecord] = []
    started = time.monotonic()
    for seen in range(1, samples + 1):
        start = random_start(min_bits=min_start_bits, max_bits=max_start_bits, rng=rng)
        word, terminal = first_window(start, length)
        if sum(word) == odd_steps:
            record = score_word(
                row=row,
                start=start,
                terminal=terminal,
                word=word,
                ab_weight=ab_weight,
                ab_prefixes=ab_prefixes,
                ab_profile=ab_profile,
            )
            records.append(record)
            top_records.append(record)
            top_records.sort(
                key=lambda item: (
                    item.floor_ratio,
                    item.return_bits,
                    -item.green_floor_loss_bits,
                    -item.mass_delay,
                ),
                reverse=True,
            )
            del top_records[keep_top:]
        if progress_every and seen % progress_every == 0:
            elapsed = max(time.monotonic() - started, 1e-9)
            rate = seen / elapsed
            eta = (samples - seen) / rate if rate else float("inf")
            top_floor = max((record.floor_ratio for record in records), default=0.0)
            print(
                f"[progress row=({length},{odd_steps}) bits={min_start_bits}:{max_start_bits}] "
                f"seen={seen}/{samples} matched={len(records)} top_floor={top_floor:.6f} "
                f"rate={rate:.1f}/s eta={eta / 60:.1f}m",
                file=sys.stderr,
                flush=True,
            )
    summary = LowEntrySummary(
        row=row,
        start_bits=(min_start_bits, max_start_bits),
        samples=samples,
        matched=len(records),
        floor=triple(tuple(record.floor_ratio for record in records)),
        green=triple(tuple(record.green_floor_loss_bits for record in records)),
        delay=triple(tuple(record.mass_delay for record in records)),
        q=triple(tuple(record.return_bits for record in records)),
        top_floor=top_records[0] if top_records else None,
    )
    return summary, tuple(top_records)


def format_triple(values: tuple[float, float, float]) -> str:
    """Format q50/q90/top."""
    return "/".join("-" if not isfinite(value) else f"{value:.3f}" for value in values)


def print_report(
    summaries: tuple[LowEntrySummary, ...],
    records: tuple[LowEntryRecord, ...],
) -> None:
    """Print markdown report."""
    print("# Low-Entry Floor Frontier")
    print()
    print(
        "| row | start bits | samples | matched | floor q50/q90/top | "
        "Green q50/q90/top | delay q50/q90/top | Q q50/q90/top | top m |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for summary in summaries:
        top_m = "-" if summary.top_floor is None else str(summary.top_floor.local_minima)
        print(
            f"| ({summary.row[0]},{summary.row[1]}) | "
            f"{summary.start_bits[0]}:{summary.start_bits[1]} | "
            f"{summary.samples} | {summary.matched} | "
            f"{format_triple(summary.floor)} | {format_triple(summary.green)} | "
            f"{format_triple(summary.delay)} | {format_triple(summary.q)} | {top_m} |"
        )
    print()
    print("## Top Low-Entry Records")
    print()
    print("| rank | row | bits | start | floor | Green | delay | Q | m |")
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for rank, record in enumerate(records, start=1):
        print(
            f"| {rank} | ({record.row[0]},{record.row[1]}) | {record.start_bits:.1f} | "
            f"{record.start} | {record.floor_ratio:.6f} | "
            f"{record.green_floor_loss_bits:.6f} | {record.mass_delay:.6f} | "
            f"{record.return_bits:.3f} | {record.local_minima} |"
        )


def write_csv(path: Path, records: tuple[LowEntryRecord, ...]) -> None:
    """Write retained low-entry records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "start",
        "terminal",
        "start_bits",
        "word_int",
        "floor",
        "weighted_loss_bits",
        "green_floor_loss_bits",
        "green_well_distance_fraction",
        "mass_delay",
        "mass_l1",
        "mass_linf",
        "return_bits",
        "local_minima",
        "word",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow(
                (
                    record.row[0],
                    record.row[1],
                    record.start,
                    record.terminal,
                    f"{record.start_bits:.17g}",
                    record.word_int,
                    f"{record.floor_ratio:.17g}",
                    f"{record.weighted_loss_bits:.17g}",
                    f"{record.green_floor_loss_bits:.17g}",
                    f"{record.green_well_distance_fraction:.17g}",
                    f"{record.mass_delay:.17g}",
                    f"{record.mass_l1:.17g}",
                    f"{record.mass_linf:.17g}",
                    f"{record.return_bits:.17g}",
                    record.local_minima,
                    word_to_text(record.word),
                )
            )


def parse_start_bits(text: str) -> tuple[int, int]:
    """Parse start-bit interval MIN:MAX."""
    try:
        left, right = text.split(":", 1)
        min_bits = int(left)
        max_bits = int(right)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("start bits must look like MIN:MAX") from exc
    if min_bits < 0 or max_bits <= min_bits:
        raise argparse.ArgumentTypeError("start bits must satisfy 0 <= MIN < MAX")
    return min_bits, max_bits


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--start-bits", action="append", type=parse_start_bits, required=True)
    parser.add_argument("--samples", type=int, default=100_000)
    parser.add_argument("--keep-top", type=int, default=20)
    parser.add_argument("--progress-every", type=int, default=0)
    parser.add_argument("--seed", type=int, default=20260615)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if args.samples < 0:
        raise SystemExit("--samples must be nonnegative")
    if args.keep_top <= 0:
        raise SystemExit("--keep-top must be positive")
    if args.progress_every < 0:
        raise SystemExit("--progress-every must be nonnegative")

    rng = random.Random(args.seed)
    summaries = []
    records = []
    for row in args.row:
        for min_bits, max_bits in args.start_bits:
            summary, top = scan_row(
                row,
                min_start_bits=min_bits,
                max_start_bits=max_bits,
                samples=args.samples,
                keep_top=args.keep_top,
                progress_every=args.progress_every,
                rng=rng,
            )
            summaries.append(summary)
            records.extend(top)
    records = sorted(
        records,
        key=lambda item: (
            item.floor_ratio,
            item.return_bits,
            -item.green_floor_loss_bits,
            -item.mass_delay,
        ),
        reverse=True,
    )
    print_report(tuple(summaries), tuple(records[: args.keep_top]))
    if args.csv is not None:
        write_csv(args.csv, tuple(records))
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
