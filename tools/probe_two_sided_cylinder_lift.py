"""Compare one-sided and two-sided Haar-rooted cylinder lifts."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import contextlib
import random
from collections import Counter
from dataclasses import dataclass
from math import isinf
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
from tools.run_adversarial_trace_grid import chunked
from tools.survey_integer_near_cycles import BitScan, parse_bit_scan, parse_row, seeds_for_scan


@dataclass(frozen=True)
class RootedCylinderRecord:
    """One rooted word record for prefix-cylinder comparison."""

    prefix: tuple[int, ...]
    incoming: tuple[int, ...]
    floor_ratio: float
    weighted_loss_bits: float

    @property
    def joint(self) -> tuple[tuple[int, ...], tuple[int, ...]]:
        """Return incoming/outgoing two-sided cylinder key."""
        return self.incoming, self.prefix


@dataclass(frozen=True)
class LiftRecord:
    """One lifted cylinder statistic."""

    cohort: str
    side: str
    key: tuple[int, ...] | tuple[tuple[int, ...], tuple[int, ...]]
    integer_count: int
    symbolic_count: int
    integer_share: float
    symbolic_share: float
    lift: float


@dataclass(frozen=True)
class RowLiftReport:
    """Two-sided cylinder report for one row."""

    row: tuple[int, int]
    incoming_depth: int
    prefix_depth: int
    integer_seen: int
    integer_eligible: int
    integer_records: int
    symbolic_records: int
    lifts: tuple[LiftRecord, ...]


def rooted_record(
    word: tuple[int, ...],
    *,
    incoming_depth: int,
    prefix_depth: int,
    ab_weight: float,
    ab_prefixes: tuple[float, ...],
) -> RootedCylinderRecord:
    """Return rooted incoming/outgoing cylinders and placement metrics."""
    profile = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    rooted = rotate(word, profile.minimum_root)
    return RootedCylinderRecord(
        prefix=rooted[:prefix_depth],
        incoming=rooted[-incoming_depth:],
        floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
        weighted_loss_bits=profile.weighted_loss_bits,
    )


def scan_integer_records(
    *,
    row: tuple[int, int],
    scans: tuple[BitScan, ...],
    incoming_depth: int,
    prefix_depth: int,
    max_steps: int,
    floor_bits: int | None,
    rng: random.Random,
) -> tuple[int, int, tuple[RootedCylinderRecord, ...]]:
    """Collect integer-supplied rooted cylinder records."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    stop_below = (1 << floor_bits) if floor_bits is not None else None
    length, _odd_steps = row
    seen = 0
    eligible = 0
    records: list[RootedCylinderRecord] = []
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
                    records.append(
                        rooted_record(
                            candidate.word,
                            incoming_depth=incoming_depth,
                            prefix_depth=prefix_depth,
                            ab_weight=ab_weight,
                            ab_prefixes=ab_prefixes,
                        )
                    )
            print(f"PROGRESS {seen}/{sum(scan.samples or 0 for scan in scans)}", flush=True)
    return seen, eligible, tuple(records)


def sample_symbolic_records(
    *,
    row: tuple[int, int],
    samples: int,
    incoming_depth: int,
    prefix_depth: int,
    rng: random.Random,
) -> tuple[RootedCylinderRecord, ...]:
    """Sample symbolic fixed-row rooted cylinder records."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    return tuple(
        rooted_record(
            random_fixed_row_word(row, rng),
            incoming_depth=incoming_depth,
            prefix_depth=prefix_depth,
            ab_weight=ab_weight,
            ab_prefixes=ab_prefixes,
        )
        for _ in range(samples)
    )


def cohort_selectors(
    *,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
) -> tuple[tuple[str, Callable[[RootedCylinderRecord], bool]], ...]:
    """Return cohort label/selectors."""
    selectors: list[tuple[str, Callable[[RootedCylinderRecord], bool]]] = [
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


def lift_records(
    *,
    integer_records: tuple[RootedCylinderRecord, ...],
    symbolic_records: tuple[RootedCylinderRecord, ...],
    selectors: tuple[tuple[str, Callable[[RootedCylinderRecord], bool]], ...],
    min_integer_count: int,
    top: int,
) -> tuple[LiftRecord, ...]:
    """Return largest one-sided and two-sided lifts."""
    lifts: list[LiftRecord] = []
    for cohort, selector in selectors:
        integer_cohort = tuple(record for record in integer_records if selector(record))
        symbolic_cohort = tuple(record for record in symbolic_records if selector(record))
        if not integer_cohort or not symbolic_cohort:
            continue
        for side, key_fn in (
            ("prefix", lambda record: record.prefix),
            ("incoming", lambda record: record.incoming),
            ("joint", lambda record: record.joint),
        ):
            integer_counts = Counter(key_fn(record) for record in integer_cohort)
            symbolic_counts = Counter(key_fn(record) for record in symbolic_cohort)
            for key, integer_count in integer_counts.items():
                if integer_count < min_integer_count:
                    continue
                integer_share = integer_count / len(integer_cohort)
                symbolic_share = symbolic_counts[key] / len(symbolic_cohort)
                lift = float("inf") if symbolic_share == 0 else integer_share / symbolic_share
                lifts.append(
                    LiftRecord(
                        cohort=cohort,
                        side=side,
                        key=key,
                        integer_count=integer_count,
                        symbolic_count=symbolic_counts[key],
                        integer_share=integer_share,
                        symbolic_share=symbolic_share,
                        lift=lift,
                    )
                )
    return tuple(sorted(lifts, key=lambda record: record.lift, reverse=True)[:top])


def run_probe(
    *,
    row: tuple[int, int],
    scans: tuple[BitScan, ...],
    incoming_depth: int,
    prefix_depth: int,
    max_steps: int,
    floor_bits: int | None,
    symbolic_samples: int,
    floor_thresholds: tuple[float, ...],
    max_losses: tuple[float, ...],
    min_integer_count: int,
    top: int,
    rng: random.Random,
) -> RowLiftReport:
    """Run two-sided cylinder lift probe for one row."""
    seen, eligible, integer_records = scan_integer_records(
        row=row,
        scans=scans,
        incoming_depth=incoming_depth,
        prefix_depth=prefix_depth,
        max_steps=max_steps,
        floor_bits=floor_bits,
        rng=rng,
    )
    symbolic_records = sample_symbolic_records(
        row=row,
        samples=symbolic_samples,
        incoming_depth=incoming_depth,
        prefix_depth=prefix_depth,
        rng=rng,
    )
    lifts = lift_records(
        integer_records=integer_records,
        symbolic_records=symbolic_records,
        selectors=cohort_selectors(
            floor_thresholds=floor_thresholds,
            max_losses=max_losses,
        ),
        min_integer_count=min_integer_count,
        top=top,
    )
    return RowLiftReport(
        row=row,
        incoming_depth=incoming_depth,
        prefix_depth=prefix_depth,
        integer_seen=seen,
        integer_eligible=eligible,
        integer_records=len(integer_records),
        symbolic_records=len(symbolic_records),
        lifts=lifts,
    )


def bits(word: tuple[int, ...]) -> str:
    """Return compact bit text."""
    return "".join(str(bit) for bit in word)


def key_text(key: tuple[int, ...] | tuple[tuple[int, ...], tuple[int, ...]]) -> str:
    """Return display text for one-sided or joint keys."""
    if key and isinstance(key[0], tuple):
        incoming, prefix = key  # type: ignore[misc]
        return f"in={bits(incoming)} -> out={bits(prefix)}"
    return bits(key)  # type: ignore[arg-type]


def print_report(report: RowLiftReport) -> None:
    """Print markdown report."""
    print("# Two-Sided Cylinder Lift Probe")
    print()
    print(f"row: ({report.row[0]},{report.row[1]})")
    print(f"incoming depth: {report.incoming_depth}")
    print(f"prefix depth: {report.prefix_depth}")
    print(f"integer seen: {report.integer_seen}")
    print(f"integer eligible: {report.integer_eligible}")
    print(f"integer records: {report.integer_records}")
    print(f"symbolic records: {report.symbolic_records}")
    print()
    print(
        "| cohort | side | key | int count | sym count | int share | sym share | lift |"
    )
    print("|---|---|---|---:|---:|---:|---:|---:|")
    for lift in report.lifts:
        lift_text = "inf" if isinf(lift.lift) else f"{lift.lift:.3f}"
        print(
            f"| {lift.cohort} | {lift.side} | `{key_text(lift.key)}` | "
            f"{lift.integer_count} | {lift.symbolic_count} | "
            f"{lift.integer_share:.5f} | {lift.symbolic_share:.5f} | {lift_text} |"
        )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI inputs."""
    if args.symbolic_samples <= 0:
        raise SystemExit("--symbolic-samples must be positive")
    if args.max_steps <= 0:
        raise SystemExit("--max-steps must be positive")
    if args.incoming_depth <= 0 or args.prefix_depth <= 0:
        raise SystemExit("--incoming-depth and --prefix-depth must be positive")
    if args.min_integer_count <= 0:
        raise SystemExit("--min-integer-count must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, required=True)
    parser.add_argument("--scan", action="append", type=parse_bit_scan)
    parser.add_argument("--incoming-depth", type=int, default=6)
    parser.add_argument("--prefix-depth", type=int, default=10)
    parser.add_argument("--max-steps", type=int, default=26_000)
    parser.add_argument("--floor-bits", type=int)
    parser.add_argument("--symbolic-samples", type=int, default=80_000)
    parser.add_argument("--floor-threshold", action="append", type=float, default=None)
    parser.add_argument("--max-loss", action="append", type=float, default=None)
    parser.add_argument("--min-integer-count", type=int, default=8)
    parser.add_argument("--top", type=int, default=40)
    parser.add_argument("--seed", type=int, default=20260605)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    validate_args(args)

    report = run_probe(
        row=args.row,
        scans=tuple(args.scan or (BitScan(38, 96, samples=20_000),)),
        incoming_depth=args.incoming_depth,
        prefix_depth=args.prefix_depth,
        max_steps=args.max_steps,
        floor_bits=args.floor_bits,
        symbolic_samples=args.symbolic_samples,
        floor_thresholds=tuple(args.floor_threshold or (0.10, 0.15)),
        max_losses=tuple(args.max_loss or (3.0, 3.5)),
        min_integer_count=args.min_integer_count,
        top=args.top,
        rng=random.Random(args.seed),
    )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as handle, contextlib.redirect_stdout(handle):
            print_report(report)
        print(f"wrote report: {args.output}")
    else:
        print_report(report)


if __name__ == "__main__":
    main()
