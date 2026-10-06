"""Compare integer-supplied rooted prefix cylinders with symbolic fixed-row baselines."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import random
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.bridge_analysis import accelerated_integer_excursion, minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector
from tools.adversarial_trace_floor import candidate_for_window
from tools.probe_symbolic_floor_structure import random_fixed_row_word
from tools.probe_weighted_recovery_profiles import ab_profile_context, profile_word, rotate
from tools.profile_parity_cylinders import parity_cylinder_residue
from tools.survey_integer_near_cycles import BitScan, parse_bit_scan, parse_row, seeds_for_scan


@dataclass(frozen=True)
class PrefixRecord:
    """One word with floor/loss metrics and rooted prefix cylinders."""

    floor_ratio: float
    weighted_loss_bits: float
    prefixes: dict[int, tuple[int, ...]]


@dataclass(frozen=True)
class CylinderLift:
    """One prefix cylinder enrichment comparison."""

    depth: int
    cohort: str
    prefix: tuple[int, ...]
    residue: int
    integer_count: int
    symbolic_count: int
    integer_share: float
    symbolic_share: float
    lift: float


@dataclass(frozen=True)
class RowCylinderReport:
    """Prefix-cylinder comparison report for one row."""

    row: tuple[int, int]
    integer_seen: int
    integer_eligible: int
    integer_records: int
    symbolic_records: int
    lifts: tuple[CylinderLift, ...]


def rooted_prefixes(
    word: tuple[int, ...],
    depths: tuple[int, ...],
    *,
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
) -> tuple[float, dict[int, tuple[int, ...]]]:
    """Return weighted loss and rooted prefixes at requested depths."""
    profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    rooted = rotate(word, profile.minimum_root)
    return profile.weighted_loss_bits, {
        depth: rooted[: min(depth, len(rooted))] for depth in depths
    }


def scan_integer_records(
    *,
    row: tuple[int, int],
    scans: tuple[BitScan, ...],
    depths: tuple[int, ...],
    max_steps: int,
    floor_bits: int | None,
    rng: random.Random,
) -> tuple[int, int, tuple[PrefixRecord, ...]]:
    """Collect integer-supplied exact-row prefix records."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    stop_below = (1 << floor_bits) if floor_bits is not None else None
    length, _odd_steps = row
    seen = 0
    eligible = 0
    records: list[PrefixRecord] = []
    for scan in scans:
        for seed in seeds_for_scan(scan, odd_only=True, rng=rng):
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
                loss, prefixes = rooted_prefixes(
                    candidate.word,
                    depths,
                    ab_weight=ab_weight,
                    ab_prefixes=ab_prefixes,
                )
                records.append(
                    PrefixRecord(
                        floor_ratio=candidate.ab_floor_ratio,
                        weighted_loss_bits=loss,
                        prefixes=prefixes,
                    )
                )
    return seen, eligible, tuple(records)


def sample_symbolic_records(
    *,
    row: tuple[int, int],
    samples: int,
    depths: tuple[int, ...],
    rng: random.Random,
) -> tuple[PrefixRecord, ...]:
    """Sample symbolic fixed-row prefix records."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    records = []
    for _ in range(samples):
        word = random_fixed_row_word(row, rng)
        loss, prefixes = rooted_prefixes(
            word,
            depths,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
        )
        records.append(
            PrefixRecord(
                floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
                weighted_loss_bits=loss,
                prefixes=prefixes,
            )
        )
    return tuple(records)


def cohort_selectors(
    *,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
) -> tuple[tuple[str, Callable[[PrefixRecord], bool]], ...]:
    """Return cohort labels and selectors."""
    selectors: list[tuple[str, Callable[[PrefixRecord], bool]]] = [
        ("all", lambda _record: True)
    ]
    selectors.extend(
        (
            f"floor>={threshold:g}",
            lambda record, threshold=threshold: record.floor_ratio >= threshold,
        )
        for threshold in floor_thresholds
    )
    selectors.extend(
        (
            f"loss<={threshold:g}",
            lambda record, threshold=threshold: record.weighted_loss_bits <= threshold,
        )
        for threshold in max_losses
    )
    return tuple(selectors)


def prefix_counts(
    records: tuple[PrefixRecord, ...],
    *,
    depth: int,
    selector: Callable[[PrefixRecord], bool],
) -> Counter[tuple[int, ...]]:
    """Return rooted prefix counts for a cohort."""
    return Counter(record.prefixes[depth] for record in records if selector(record))


def compare_cylinders(
    *,
    integer_records: tuple[PrefixRecord, ...],
    symbolic_records: tuple[PrefixRecord, ...],
    depths: tuple[int, ...],
    selectors: tuple[tuple[str, Callable[[PrefixRecord], bool]], ...],
    min_integer_count: int,
    top: int,
) -> tuple[CylinderLift, ...]:
    """Return strongest integer-over-symbolic rooted prefix lifts."""
    lifts: list[CylinderLift] = []
    for depth in depths:
        for cohort, selector in selectors:
            integer_counts = prefix_counts(integer_records, depth=depth, selector=selector)
            symbolic_counts = prefix_counts(symbolic_records, depth=depth, selector=selector)
            integer_total = sum(integer_counts.values())
            symbolic_total = sum(symbolic_counts.values())
            if integer_total == 0 or symbolic_total == 0:
                continue
            for prefix, integer_count in integer_counts.items():
                if integer_count < min_integer_count:
                    continue
                symbolic_count = symbolic_counts[prefix]
                integer_share = integer_count / integer_total
                symbolic_share = symbolic_count / symbolic_total
                lift = float("inf") if symbolic_share == 0 else integer_share / symbolic_share
                lifts.append(
                    CylinderLift(
                        depth=depth,
                        cohort=cohort,
                        prefix=prefix,
                        residue=parity_cylinder_residue(prefix),
                        integer_count=integer_count,
                        symbolic_count=symbolic_count,
                        integer_share=integer_share,
                        symbolic_share=symbolic_share,
                        lift=lift,
                    )
                )
    return tuple(sorted(lifts, key=lambda item: item.lift, reverse=True)[:top])


def run_row(
    *,
    row: tuple[int, int],
    scans: tuple[BitScan, ...],
    depths: tuple[int, ...],
    integer_max_steps: int,
    floor_bits: int | None,
    symbolic_samples: int,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    min_integer_count: int,
    top: int,
    rng: random.Random,
) -> RowCylinderReport:
    """Run one row prefix-cylinder comparison."""
    seen, eligible, integer_records = scan_integer_records(
        row=row,
        scans=scans,
        depths=depths,
        max_steps=integer_max_steps,
        floor_bits=floor_bits,
        rng=rng,
    )
    symbolic_records = sample_symbolic_records(
        row=row,
        samples=symbolic_samples,
        depths=depths,
        rng=rng,
    )
    lifts = compare_cylinders(
        integer_records=integer_records,
        symbolic_records=symbolic_records,
        depths=depths,
        selectors=cohort_selectors(
            floor_thresholds=floor_thresholds,
            max_losses=max_losses,
        ),
        min_integer_count=min_integer_count,
        top=top,
    )
    return RowCylinderReport(
        row=row,
        integer_seen=seen,
        integer_eligible=eligible,
        integer_records=len(integer_records),
        symbolic_records=len(symbolic_records),
        lifts=lifts,
    )


def word_text(word: tuple[int, ...]) -> str:
    """Return compact binary prefix text."""
    return "".join(str(bit) for bit in word)


def print_report(reports: tuple[RowCylinderReport, ...]) -> None:
    """Print markdown report."""
    print("# Prefix Cylinder Non-Concentration Probe")
    print()
    for report in reports:
        print(f"## Row ({report.row[0]},{report.row[1]})")
        print()
        print(f"integer seen: {report.integer_seen}")
        print(f"integer eligible: {report.integer_eligible}")
        print(f"integer windows: {report.integer_records}")
        print(f"symbolic samples: {report.symbolic_records}")
        print()
        print(
            "| depth | cohort | prefix | ones | residue mod 2^k | int count | "
            "sym count | int share | sym share | lift |"
        )
        print("|---:|---|---|---:|---:|---:|---:|---:|---:|---:|")
        for lift in report.lifts:
            lift_text = "inf" if lift.lift == float("inf") else f"{lift.lift:.3f}"
            print(
                f"| {lift.depth} | {lift.cohort} | `{word_text(lift.prefix)}` | "
                f"{sum(lift.prefix)} | {lift.residue} | {lift.integer_count} | "
                f"{lift.symbolic_count} | {lift.integer_share:.5f} | "
                f"{lift.symbolic_share:.5f} | {lift_text} |"
            )
        print()


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI inputs."""
    if args.symbolic_samples <= 0:
        raise SystemExit("--symbolic-samples must be positive")
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    if args.min_integer_count <= 0:
        raise SystemExit("--min-integer-count must be positive")
    if any(depth <= 0 for depth in args.depth):
        raise SystemExit("--depth values must be positive")
    if args.floor_bits is not None and args.floor_bits < 0:
        raise SystemExit("--floor-bits must be non-negative")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", action="append", type=parse_row, required=True)
    parser.add_argument("--scan", action="append", type=parse_bit_scan)
    parser.add_argument("--depth", action="append", type=int, default=None)
    parser.add_argument("--symbolic-samples", type=int, default=30_000)
    parser.add_argument("--max-steps", type=int, default=20_000)
    parser.add_argument("--floor-bits", type=int)
    parser.add_argument("--floor-threshold", action="append", type=float, default=None)
    parser.add_argument("--max-loss", action="append", type=float, default=None)
    parser.add_argument("--min-integer-count", type=int, default=5)
    parser.add_argument("--top", type=int, default=30)
    parser.add_argument("--seed", type=int, default=20260605)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    validate_args(args)

    rng = random.Random(args.seed)
    reports = tuple(
        run_row(
            row=row,
            scans=tuple(args.scan or (BitScan(38, 96, samples=20_000),)),
            depths=tuple(args.depth or (8, 12, 16)),
            integer_max_steps=args.max_steps,
            floor_bits=args.floor_bits,
            symbolic_samples=args.symbolic_samples,
            floor_thresholds=tuple(args.floor_threshold or (0.10, 0.15)),
            max_losses=tuple(args.max_loss or (2.5, 3.0, 3.5)),
            min_integer_count=args.min_integer_count,
            top=args.top,
            rng=rng,
        )
        for row in args.row
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(reports)
        print(f"wrote report: {args.output}")
    else:
        print_report(reports)


if __name__ == "__main__":
    main()
