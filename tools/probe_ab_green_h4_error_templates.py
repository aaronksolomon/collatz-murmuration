"""Classify H4 superposition errors by separation and local AB templates."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from math import isfinite
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import uniform_ab_parity_vector
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class H4Input:
    """One H4 superposition record."""

    removed_a: int
    inserted_a: int
    removed_b: int
    inserted_b: int
    exact_loss_bits: float
    predicted_loss_bits: float
    error_bits: float
    exact_well: int
    predicted_well: int


@dataclass(frozen=True)
class H4TemplateRecord:
    """Classified H4 interaction record."""

    record: H4Input
    status: str
    move_a_gap: int
    move_b_gap: int
    removed_sep: int
    inserted_sep: int
    cross_sep: int
    template: str


def read_h4(path: Path) -> tuple[H4Input, ...]:
    """Read H4 superposition CSV."""
    records = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            records.append(
                H4Input(
                    removed_a=int(row["removed_a"]),
                    inserted_a=int(row["inserted_a"]),
                    removed_b=int(row["removed_b"]),
                    inserted_b=int(row["inserted_b"]),
                    exact_loss_bits=float(row["exact_loss_bits"]),
                    predicted_loss_bits=float(row["predicted_loss_bits"]),
                    error_bits=float(row["error_bits"]),
                    exact_well=int(row["exact_well"]),
                    predicted_well=int(row["predicted_well"]),
                )
            )
    return tuple(records)


def cyclic_gap(start: int, end: int, length: int) -> int:
    """Return forward cyclic gap from start to end."""
    return (end - start) % length


def cyclic_distance(first: int, second: int, length: int) -> int:
    """Return undirected cyclic distance."""
    gap = cyclic_gap(first, second, length)
    return min(gap, length - gap)


def context(word: tuple[int, ...], index: int, radius: int) -> str:
    """Return local cyclic binary context around index."""
    length = len(word)
    return "".join(str(word[(index + offset) % length]) for offset in range(-radius, radius + 1))


def status_for(record: H4Input, *, high_error: float) -> str:
    """Classify one record by prediction status."""
    if not isfinite(record.predicted_loss_bits):
        return "invalid"
    if abs(record.error_bits) >= high_error:
        return "high_error"
    if record.exact_well != record.predicted_well:
        return "well_miss"
    return "ordinary"


def classify(
    records: tuple[H4Input, ...],
    *,
    row: tuple[int, int],
    radius: int,
    high_error: float,
) -> tuple[H4TemplateRecord, ...]:
    """Attach template/separation features to H4 records."""
    ab_word = uniform_ab_parity_vector(*row)
    length = row[0]
    classified = []
    for record in records:
        move_a_gap = cyclic_gap(record.removed_a, record.inserted_a, length)
        move_b_gap = cyclic_gap(record.removed_b, record.inserted_b, length)
        removed_sep = cyclic_distance(record.removed_a, record.removed_b, length)
        inserted_sep = cyclic_distance(record.inserted_a, record.inserted_b, length)
        cross_sep = min(
            cyclic_distance(record.removed_a, record.inserted_b, length),
            cyclic_distance(record.removed_b, record.inserted_a, length),
        )
        contexts = (
            context(ab_word, record.removed_a, radius),
            context(ab_word, record.inserted_a, radius),
            context(ab_word, record.removed_b, radius),
            context(ab_word, record.inserted_b, radius),
        )
        classified.append(
            H4TemplateRecord(
                record=record,
                status=status_for(record, high_error=high_error),
                move_a_gap=move_a_gap,
                move_b_gap=move_b_gap,
                removed_sep=removed_sep,
                inserted_sep=inserted_sep,
                cross_sep=cross_sep,
                template="|".join(contexts),
            )
        )
    return tuple(classified)


def write_csv(path: Path, records: tuple[H4TemplateRecord, ...]) -> None:
    """Write classified records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            (
                "status",
                "removed_a",
                "inserted_a",
                "removed_b",
                "inserted_b",
                "move_a_gap",
                "move_b_gap",
                "removed_sep",
                "inserted_sep",
                "cross_sep",
                "exact_loss_bits",
                "predicted_loss_bits",
                "error_bits",
                "exact_well",
                "predicted_well",
                "template",
            )
        )
        for item in records:
            record = item.record
            writer.writerow(
                (
                    item.status,
                    record.removed_a,
                    record.inserted_a,
                    record.removed_b,
                    record.inserted_b,
                    item.move_a_gap,
                    item.move_b_gap,
                    item.removed_sep,
                    item.inserted_sep,
                    item.cross_sep,
                    f"{record.exact_loss_bits:.17g}",
                    f"{record.predicted_loss_bits:.17g}",
                    f"{record.error_bits:.17g}",
                    record.exact_well,
                    record.predicted_well,
                    item.template,
                )
            )


def bucket(value: int, width: int) -> str:
    """Return integer bucket label."""
    start = width * (value // width)
    return f"{start}-{start + width - 1}"


def print_report(records: tuple[H4TemplateRecord, ...], *, top: int) -> None:
    """Print compact classification report."""
    status_counts = Counter(item.status for item in records)
    print("# H4 Error Template Probe")
    print()
    print("| status | count |")
    print("|---|---:|")
    for status, count in status_counts.most_common():
        print(f"| {status} | {count} |")

    print()
    print("## Separation Buckets For Invalid/High Error")
    print()
    print("| status | bucket | count |")
    print("|---|---|---:|")
    buckets = Counter(
        (item.status, bucket(item.cross_sep, 8))
        for item in records
        if item.status in {"invalid", "high_error"}
    )
    for (status, label), count in buckets.most_common(12):
        print(f"| {status} | {label} | {count} |")

    print()
    print("## Top Local Templates")
    print()
    print("| status | template | count | mean error |")
    print("|---|---|---:|---:|")
    grouped: dict[tuple[str, str], list[float]] = defaultdict(list)
    for item in records:
        if item.status in {"invalid", "high_error"}:
            grouped[(item.status, item.template)].append(abs(item.record.error_bits))
    ranked = sorted(grouped.items(), key=lambda pair: len(pair[1]), reverse=True)[:top]
    for (status, template), errors in ranked:
        finite_errors = [error for error in errors if isfinite(error)]
        mean = sum(finite_errors) / len(finite_errors) if finite_errors else float("inf")
        print(f"| {status} | `{template}` | {len(errors)} | {mean:.6f} |")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--h4-csv", type=Path, required=True)
    parser.add_argument("--radius", type=int, default=3)
    parser.add_argument("--high-error", type=float, default=1.0)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if args.radius < 1:
        raise SystemExit("--radius must be positive")
    if args.high_error <= 0:
        raise SystemExit("--high-error must be positive")

    classified = classify(
        read_h4(args.h4_csv),
        row=args.row,
        radius=args.radius,
        high_error=args.high_error,
    )
    print_report(classified, top=args.top)
    if args.csv is not None:
        write_csv(args.csv, classified)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
