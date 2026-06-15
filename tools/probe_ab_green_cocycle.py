"""Verify exact AB-centered affine cocycle coordinates."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction
from math import log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import (
    active_well_loss,
    cocycle_defect,
    cyclic_cocycle_profile,
)
from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import int_to_parity_vector, parity_vector_to_int, uniform_ab_parity_vector
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class WordRecord:
    """One word selected for exact cocycle reporting."""

    source: str
    rank: int
    word: tuple[int, ...]
    floor_ratio: float | None = None
    mass_delay: float | None = None


def fraction_text(value: Fraction) -> str:
    """Return stable text for an exact fraction."""
    return f"{value.numerator}/{value.denominator}"


def fraction_log2(value: Fraction) -> float:
    """Return approximate log2 for a positive fraction."""
    if value <= 0:
        raise ValueError("fraction_log2 requires a positive value")
    return log2(value.numerator) - log2(value.denominator)


def read_frontier_words(path: Path, *, row: tuple[int, int], limit: int) -> tuple[WordRecord, ...]:
    """Read retained frontier/top records from a word-preserving CSV."""
    records = []
    seen_keys = set()
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        for line in reader:
            if (int(line["length"]), int(line["odd_steps"])) != row:
                continue
            word = tuple(int(char) for char in line["word"].strip())
            key = (line["set"], parity_vector_to_int(word))
            if key in seen_keys:
                continue
            seen_keys.add(key)
            records.append(
                WordRecord(
                    source=f"{path.stem}:{line['set']}",
                    rank=int(line["rank"]),
                    word=word,
                    floor_ratio=float(line["floor"]),
                    mass_delay=float(line["mass_delay"]),
                )
            )
            if len(records) >= limit:
                break
    return tuple(records)


def selected_records(
    *,
    row: tuple[int, int],
    frontier_csvs: tuple[Path, ...],
    per_csv_limit: int,
) -> tuple[WordRecord, ...]:
    """Return AB plus retained supplied frontier words."""
    ab_word = uniform_ab_parity_vector(*row)
    records = [WordRecord(source="AB", rank=0, word=ab_word, floor_ratio=1.0, mass_delay=0.0)]
    for path in frontier_csvs:
        records.extend(read_frontier_words(path, row=row, limit=per_csv_limit))
    return tuple(records)


def write_csv(path: Path, records: tuple[WordRecord, ...], *, row: tuple[int, int]) -> None:
    """Write exact per-root cocycle comparison rows."""
    path.parent.mkdir(parents=True, exist_ok=True)
    ab_word = uniform_ab_parity_vector(*row)
    ab_profile = cyclic_cocycle_profile(ab_word)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            (
                "source",
                "rank",
                "word_int",
                "j",
                "translation",
                "fixed_y",
                "rho_over_d",
                "exact_match",
                "defect_vs_ab",
                "is_ab_active_well",
                "floor_loss_bits",
                "active_well_loss",
                "floor_ratio",
                "mass_delay",
            )
        )
        for record in records:
            profile = cyclic_cocycle_profile(record.word)
            defect = cocycle_defect(record.word, ab_word)
            loss = active_well_loss(record.word, ab_word)
            word_weight = minimum_reciprocal_prefix_weight(record.word)
            floor_loss_bits = log2(ab_weight / word_weight)
            for index, (translation, fixed_y, rho_y, delta) in enumerate(
                zip(
                    profile.translations,
                    profile.fixed_points,
                    profile.rho_coordinates,
                    defect,
                    strict=True,
                )
            ):
                writer.writerow(
                    (
                        record.source,
                        record.rank,
                        parity_vector_to_int(record.word),
                        index,
                        fraction_text(translation),
                        fraction_text(fixed_y),
                        fraction_text(rho_y),
                        fixed_y == rho_y,
                        fraction_text(delta),
                        index in ab_profile.active_wells,
                        f"{floor_loss_bits:.17g}",
                        fraction_text(loss),
                        "" if record.floor_ratio is None else f"{record.floor_ratio:.17g}",
                        "" if record.mass_delay is None else f"{record.mass_delay:.17g}",
                    )
                )


def print_report(records: tuple[WordRecord, ...], *, row: tuple[int, int]) -> None:
    """Print a compact markdown report."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_profile = cyclic_cocycle_profile(ab_word)
    print("# AB/Green Exact Cocycle Probe")
    print()
    print(f"row: ({row[0]},{row[1]})")
    print(f"AB active wells: {', '.join(str(index) for index in ab_profile.active_wells)}")
    print()
    print("| source | rank | exact | active loss | floor bits | floor | delay |")
    print("|---|---:|---|---:|---:|---:|---:|")
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    for record in records:
        profile = cyclic_cocycle_profile(record.word)
        loss = active_well_loss(record.word, ab_word)
        word_weight = minimum_reciprocal_prefix_weight(record.word)
        floor_bits = log2(ab_weight / word_weight)
        floor_text = "" if record.floor_ratio is None else f"{record.floor_ratio:.6f}"
        delay_text = "" if record.mass_delay is None else f"{record.mass_delay:.6f}"
        print(
            f"| {record.source} | {record.rank} | {profile.exact_match} | "
            f"{fraction_log2(loss):.6f} | {floor_bits:.6f} | "
            f"{floor_text} | {delay_text} |"
            if loss > 0
            else f"| {record.source} | {record.rank} | {profile.exact_match} | "
            f"0.000000 | {floor_bits:.6f} | {floor_text} | {delay_text} |"
        )


def validate_args(args: argparse.Namespace) -> None:
    """Reject invalid CLI options."""
    if args.per_csv_limit <= 0:
        raise SystemExit("--per-csv-limit must be positive")
    if args.word_int is not None and args.word_int < 0:
        raise SystemExit("--word-int must be nonnegative")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--frontier-csv", action="append", type=Path, default=[])
    parser.add_argument("--per-csv-limit", type=int, default=6)
    parser.add_argument("--word-int", type=int)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    validate_args(args)

    records = list(
        selected_records(
            row=args.row,
            frontier_csvs=tuple(args.frontier_csv),
            per_csv_limit=args.per_csv_limit,
        )
    )
    if args.word_int is not None:
        records.append(
            WordRecord(
                source="manual",
                rank=0,
                word=int_to_parity_vector(args.word_int, args.row[0]),
            )
        )
    selected = tuple(records)
    print_report(selected, row=args.row)
    if args.csv is not None:
        write_csv(args.csv, selected, row=args.row)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
