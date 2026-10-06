"""Comb H4 errors across local context window sizes."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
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
class WindowHit:
    """One enriched context bucket."""

    radius: int
    signature_kind: str
    signature: str
    count: int
    invalid_count: int
    high_error_count: int
    bad_count: int
    bad_rate: float
    mean_abs_error: float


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


def context(word: tuple[int, ...], index: int, radius: int) -> str:
    """Return local cyclic binary context around index."""
    length = len(word)
    return "".join(str(word[(index + offset) % length]) for offset in range(-radius, radius + 1))


def is_bad(record: H4Input, *, high_error: float) -> bool:
    """Return whether a record is invalid or high-error."""
    return not isfinite(record.predicted_loss_bits) or abs(record.error_bits) >= high_error


def is_invalid(record: H4Input) -> bool:
    """Return whether the predicted envelope became nonpositive."""
    return not isfinite(record.predicted_loss_bits)


def is_high_error(record: H4Input, *, high_error: float) -> bool:
    """Return whether a finite prediction has high error."""
    return isfinite(record.predicted_loss_bits) and abs(record.error_bits) >= high_error


def abs_error(record: H4Input) -> float:
    """Return finite absolute error, using nan for invalid rows."""
    return abs(record.error_bits) if isfinite(record.error_bits) else float("nan")


def signatures(
    record: H4Input,
    word: tuple[int, ...],
    *,
    radius: int,
) -> dict[str, str]:
    """Return context signatures at one radius."""
    removed = sorted(
        (
            context(word, record.removed_a, radius),
            context(word, record.removed_b, radius),
        )
    )
    inserted = sorted(
        (
            context(word, record.inserted_a, radius),
            context(word, record.inserted_b, radius),
        )
    )
    role_ordered = (
        context(word, record.removed_a, radius),
        context(word, record.inserted_a, radius),
        context(word, record.removed_b, radius),
        context(word, record.inserted_b, radius),
    )
    return {
        "removed_pair": "|".join(removed),
        "inserted_pair": "|".join(inserted),
        "event_multiset": "|".join(sorted((*removed, *inserted))),
        "role_ordered": "|".join(role_ordered),
        "exact_well": context(word, record.exact_well, radius),
        "predicted_well": context(word, record.predicted_well, radius),
    }


def scan_windows(
    records: tuple[H4Input, ...],
    *,
    row: tuple[int, int],
    high_error: float,
    max_radius: int,
    min_count: int,
) -> tuple[WindowHit, ...]:
    """Scan context buckets across radii."""
    word = uniform_ab_parity_vector(*row)
    hits = []
    for radius in range(1, max_radius + 1):
        grouped: dict[tuple[str, str], list[H4Input]] = defaultdict(list)
        for record in records:
            for kind, signature in signatures(record, word, radius=radius).items():
                grouped[(kind, signature)].append(record)
        for (kind, signature), group in grouped.items():
            if len(group) < min_count:
                continue
            invalid_count = sum(is_invalid(record) for record in group)
            high_error_count = sum(
                is_high_error(record, high_error=high_error) for record in group
            )
            bad_count = sum(is_bad(record, high_error=high_error) for record in group)
            finite_errors = [abs_error(record) for record in group if isfinite(abs_error(record))]
            hits.append(
                WindowHit(
                    radius=radius,
                    signature_kind=kind,
                    signature=signature,
                    count=len(group),
                    invalid_count=invalid_count,
                    high_error_count=high_error_count,
                    bad_count=bad_count,
                    bad_rate=bad_count / len(group),
                    mean_abs_error=sum(finite_errors) / len(finite_errors)
                    if finite_errors
                    else float("nan"),
                )
            )
    return tuple(hits)


def write_csv(path: Path, hits: tuple[WindowHit, ...]) -> None:
    """Write context-window hits."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            (
                "radius",
                "signature_kind",
                "signature",
                "count",
                "invalid_count",
                "high_error_count",
                "bad_count",
                "bad_rate",
                "mean_abs_error",
            )
        )
        for hit in hits:
            writer.writerow(
                (
                    hit.radius,
                    hit.signature_kind,
                    hit.signature,
                    hit.count,
                    hit.invalid_count,
                    hit.high_error_count,
                    hit.bad_count,
                    f"{hit.bad_rate:.17g}",
                    f"{hit.mean_abs_error:.17g}",
                )
            )


def print_report(hits: tuple[WindowHit, ...], *, top: int) -> None:
    """Print top enriched context windows."""
    print("# H4 Context Window Comb")
    print()
    print(
        "| radius | kind | count | invalid | high error | "
        "bad rate | mean abs error | signature |"
    )
    print("|---:|---|---:|---:|---:|---:|---:|---|")
    ranked = sorted(
        hits,
        key=lambda hit: (hit.bad_rate, hit.mean_abs_error, hit.count),
        reverse=True,
    )
    for hit in ranked[:top]:
        print(
            f"| {hit.radius} | {hit.signature_kind} | {hit.count} | "
            f"{hit.invalid_count} | {hit.high_error_count} | "
            f"{hit.bad_rate:.3f} | {hit.mean_abs_error:.6f} | `{hit.signature}` |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--h4-csv", type=Path, required=True)
    parser.add_argument("--max-radius", type=int, default=8)
    parser.add_argument("--min-count", type=int, default=8)
    parser.add_argument("--high-error", type=float, default=1.0)
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if args.max_radius < 1:
        raise SystemExit("--max-radius must be positive")
    if args.min_count < 1:
        raise SystemExit("--min-count must be positive")
    if args.high_error <= 0:
        raise SystemExit("--high-error must be positive")

    hits = scan_windows(
        read_h4(args.h4_csv),
        row=args.row,
        high_error=args.high_error,
        max_radius=args.max_radius,
        min_count=args.min_count,
    )
    print_report(hits, top=args.top)
    if args.csv is not None:
        write_csv(args.csv, hits)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
