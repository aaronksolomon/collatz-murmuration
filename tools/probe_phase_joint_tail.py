"""Estimate joint-tail defects between word quality and cylinder phase."""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import isfinite, log2
from pathlib import Path


@dataclass(frozen=True)
class Record:
    """One phase-scored record."""

    row: tuple[int, int]
    group: str
    floor: float
    green: float
    delay: float
    phase_bits: float
    entry_bits: float


@dataclass(frozen=True)
class TailResult:
    """One joint-tail estimate."""

    row: tuple[int, int]
    group: str
    floor_threshold: float
    green_threshold: float
    delay_threshold: float
    phase_threshold: float
    entry_cap: float
    total: int
    quality_count: int
    phase_count: int
    joint_count: int
    quality_rate: float
    phase_rate: float
    joint_rate: float
    independent_joint: float
    defect_bits: float


def parse_float(text: str) -> float:
    """Parse a possibly inf/nan float."""
    if text == "":
        return float("nan")
    return float(text)


def read_records(paths: tuple[Path, ...]) -> tuple[Record, ...]:
    """Read phase scan or supply phase CSV records."""
    records = []
    for path in paths:
        with path.open(newline="") as handle:
            for row in csv.DictReader(handle):
                group = row.get("group", "supplied")
                phase = row.get("best_phase_bits", row.get("phase_bits", "nan"))
                entry = row.get("best_phase_entry_bits", row.get("entry_bits", "nan"))
                records.append(
                    Record(
                        row=(int(row["length"]), int(row["odd_steps"])),
                        group=group,
                        floor=float(row["floor"]),
                        green=parse_float(row.get("green_floor_loss_bits", "nan")),
                        delay=parse_float(row.get("mass_delay", "nan")),
                        phase_bits=parse_float(phase),
                        entry_bits=parse_float(entry),
                    )
                )
    return tuple(records)


def rate(count: int, total: int, *, alpha: float) -> float:
    """Return smoothed Bernoulli rate."""
    return (count + alpha) / (total + 2 * alpha)


def tail_result(
    records: tuple[Record, ...],
    *,
    row: tuple[int, int],
    group: str,
    floor_threshold: float,
    green_threshold: float,
    delay_threshold: float,
    phase_threshold: float,
    entry_cap: float,
    alpha: float,
) -> TailResult:
    """Estimate one quality/phase joint-tail defect."""
    selected = tuple(record for record in records if record.row == row and record.group == group)
    quality = tuple(
        record
        for record in selected
        if record.floor >= floor_threshold
        and record.green <= green_threshold
        and record.delay <= delay_threshold
    )
    phase = tuple(
        record
        for record in selected
        if record.phase_bits >= phase_threshold and record.entry_bits <= entry_cap
    )
    joint = tuple(
        record
        for record in quality
        if record.phase_bits >= phase_threshold and record.entry_bits <= entry_cap
    )
    quality_rate = rate(len(quality), len(selected), alpha=alpha)
    phase_rate = rate(len(phase), len(selected), alpha=alpha)
    joint_rate = rate(len(joint), len(selected), alpha=alpha)
    independent_joint = quality_rate * phase_rate
    defect_bits = log2(independent_joint / joint_rate) if joint_rate > 0 else float("inf")
    return TailResult(
        row=row,
        group=group,
        floor_threshold=floor_threshold,
        green_threshold=green_threshold,
        delay_threshold=delay_threshold,
        phase_threshold=phase_threshold,
        entry_cap=entry_cap,
        total=len(selected),
        quality_count=len(quality),
        phase_count=len(phase),
        joint_count=len(joint),
        quality_rate=quality_rate,
        phase_rate=phase_rate,
        joint_rate=joint_rate,
        independent_joint=independent_joint,
        defect_bits=defect_bits,
    )


def build_results(
    records: tuple[Record, ...],
    *,
    floor_thresholds: tuple[float, ...],
    green_threshold: float,
    delay_threshold: float,
    phase_thresholds: tuple[float, ...],
    entry_caps: tuple[float, ...],
    alpha: float,
) -> tuple[TailResult, ...]:
    """Build all requested joint-tail estimates."""
    rows = tuple(sorted({record.row for record in records}))
    groups = tuple(sorted({record.group for record in records}))
    results = []
    for row in rows:
        for group in groups:
            if not any(record.row == row and record.group == group for record in records):
                continue
            for floor_threshold in floor_thresholds:
                for phase_threshold in phase_thresholds:
                    for entry_cap in entry_caps:
                        results.append(
                            tail_result(
                                records,
                                row=row,
                                group=group,
                                floor_threshold=floor_threshold,
                                green_threshold=green_threshold,
                                delay_threshold=delay_threshold,
                                phase_threshold=phase_threshold,
                                entry_cap=entry_cap,
                                alpha=alpha,
                            )
                        )
    return tuple(results)


def format_float(value: float, *, digits: int = 3) -> str:
    """Format finite values."""
    if not isfinite(value):
        return "-"
    return f"{value:.{digits}f}"


def print_table(results: tuple[TailResult, ...]) -> None:
    """Print markdown result table."""
    print("# Phase Joint-Tail Defect")
    print()
    print(
        "| row | group | f/G/d | phase | entry | total | quality | phase hits | "
        "joint | p_q | p_p | p_joint | indep | defect bits |"
    )
    print("|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for result in results:
        fgd = (
            f"{result.floor_threshold:g}/"
            f"{result.green_threshold:g}/"
            f"{result.delay_threshold:g}"
        )
        print(
            f"| ({result.row[0]},{result.row[1]}) | `{result.group}` | {fgd} | "
            f"{result.phase_threshold:g} | {result.entry_cap:g} | "
            f"{result.total} | {result.quality_count} | {result.phase_count} | "
            f"{result.joint_count} | {format_float(result.quality_rate)} | "
            f"{format_float(result.phase_rate)} | {format_float(result.joint_rate)} | "
            f"{format_float(result.independent_joint)} | "
            f"{format_float(result.defect_bits)} |"
        )


def write_csv(path: Path, results: tuple[TailResult, ...]) -> None:
    """Write result CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = [
        "length",
        "odd_steps",
        "group",
        "floor_threshold",
        "green_threshold",
        "delay_threshold",
        "phase_threshold",
        "entry_cap",
        "total",
        "quality_count",
        "phase_count",
        "joint_count",
        "quality_rate",
        "phase_rate",
        "joint_rate",
        "independent_joint",
        "defect_bits",
    ]
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for result in results:
            writer.writerow(
                (
                    result.row[0],
                    result.row[1],
                    result.group,
                    f"{result.floor_threshold:.17g}",
                    f"{result.green_threshold:.17g}",
                    f"{result.delay_threshold:.17g}",
                    f"{result.phase_threshold:.17g}",
                    f"{result.entry_cap:.17g}",
                    result.total,
                    result.quality_count,
                    result.phase_count,
                    result.joint_count,
                    f"{result.quality_rate:.17g}",
                    f"{result.phase_rate:.17g}",
                    f"{result.joint_rate:.17g}",
                    f"{result.independent_joint:.17g}",
                    f"{result.defect_bits:.17g}",
                )
            )


def parse_float_tuple(values: list[float] | None, default: tuple[float, ...]) -> tuple[float, ...]:
    """Return unique float tuple."""
    return tuple(dict.fromkeys(values or default))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--record-csv", action="append", type=Path, required=True)
    parser.add_argument("--floor-threshold", action="append", type=float)
    parser.add_argument("--green-threshold", type=float, default=3.5)
    parser.add_argument("--delay-threshold", type=float, default=0.45)
    parser.add_argument("--phase-threshold", action="append", type=float)
    parser.add_argument("--entry-cap", action="append", type=float)
    parser.add_argument("--alpha", type=float, default=0.5)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if args.alpha < 0:
        raise SystemExit("--alpha must be nonnegative")
    records = read_records(tuple(args.record_csv))
    results = build_results(
        records,
        floor_thresholds=parse_float_tuple(args.floor_threshold, (0.2, 0.5, 0.9)),
        green_threshold=args.green_threshold,
        delay_threshold=args.delay_threshold,
        phase_thresholds=parse_float_tuple(args.phase_threshold, (6.0, 32.0, 128.0)),
        entry_caps=parse_float_tuple(args.entry_cap, (64.0, 128.0, 256.0)),
        alpha=args.alpha,
    )
    print_table(results)
    if args.csv is not None:
        write_csv(args.csv, results)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
