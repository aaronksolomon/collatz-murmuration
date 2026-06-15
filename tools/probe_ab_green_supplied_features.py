"""Summarize exact AB/Green features for supplied frontier words."""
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

from collatz.ab_green import active_well_loss, cocycle_defect, cyclic_cocycle_profile
from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import parity_vector_to_int, uniform_ab_parity_vector
from tools.survey_integer_near_cycles import parse_row


@dataclass(frozen=True)
class SuppliedRecord:
    """One supplied word from a retained frontier CSV."""

    source: str
    set_name: str
    rank: int
    word: tuple[int, ...]
    floor: float
    mass_delay: float
    return_bits: float


@dataclass(frozen=True)
class FeatureRecord:
    """Exact AB/Green features for one supplied word."""

    supplied: SuppliedRecord
    floor_loss_bits: float
    active_loss: Fraction
    global_loss: Fraction
    min_defect: Fraction
    min_defect_index: int
    active_wells: tuple[int, ...]


def fraction_text(value: Fraction) -> str:
    """Return stable exact fraction text."""
    return f"{value.numerator}/{value.denominator}"


def fraction_log2_or_zero(value: Fraction) -> float:
    """Return approximate log2 for a positive fraction, mapping zero to zero."""
    if value == 0:
        return 0.0
    return log2(value.numerator) - log2(value.denominator)


def read_supplied(path: Path, *, row: tuple[int, int]) -> tuple[SuppliedRecord, ...]:
    """Read retained supplied words from one frontier CSV."""
    records = []
    with path.open(newline="") as handle:
        reader = csv.DictReader(handle)
        for line in reader:
            if (int(line["length"]), int(line["odd_steps"])) != row:
                continue
            records.append(
                SuppliedRecord(
                    source=path.stem,
                    set_name=line["set"],
                    rank=int(line["rank"]),
                    word=tuple(int(char) for char in line["word"].strip()),
                    floor=float(line["floor"]),
                    mass_delay=float(line["mass_delay"]),
                    return_bits=float(line["return_bits"]),
                )
            )
    return tuple(records)


def unique_records(records: tuple[SuppliedRecord, ...]) -> tuple[SuppliedRecord, ...]:
    """Keep one record per word, preferring frontier then high-floor records."""
    set_order = {"frontier": 0, "top_floor": 1, "top_score": 2}
    ranked = sorted(
        records,
        key=lambda item: (parity_vector_to_int(item.word), set_order[item.set_name]),
    )
    kept = []
    seen = set()
    for record in ranked:
        word_int = parity_vector_to_int(record.word)
        if word_int in seen:
            continue
        seen.add(word_int)
        kept.append(record)
    return tuple(kept)


def feature_record(record: SuppliedRecord, *, ab_word: tuple[int, ...]) -> FeatureRecord:
    """Compute exact features for one supplied word."""
    ab_profile = cyclic_cocycle_profile(ab_word)
    profile = cyclic_cocycle_profile(record.word)
    defect = cocycle_defect(record.word, ab_word)
    min_index = min(range(len(defect)), key=lambda index: defect[index])
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    word_weight = minimum_reciprocal_prefix_weight(record.word)
    return FeatureRecord(
        supplied=record,
        floor_loss_bits=log2(ab_weight / word_weight),
        active_loss=active_well_loss(record.word, ab_word),
        global_loss=max(Fraction(0), ab_profile.floor_coordinate - profile.floor_coordinate),
        min_defect=defect[min_index],
        min_defect_index=min_index,
        active_wells=profile.active_wells,
    )


def write_csv(path: Path, features: tuple[FeatureRecord, ...]) -> None:
    """Write one-row-per-word supplied feature table."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(
            (
                "source",
                "set",
                "rank",
                "word_int",
                "floor",
                "mass_delay",
                "return_bits",
                "floor_loss_bits",
                "active_loss_log2",
                "global_loss_log2",
                "min_defect_log2_abs",
                "min_defect_index",
                "active_wells",
                "active_loss",
                "global_loss",
                "min_defect",
            )
        )
        for feature in features:
            supplied = feature.supplied
            writer.writerow(
                (
                    supplied.source,
                    supplied.set_name,
                    supplied.rank,
                    parity_vector_to_int(supplied.word),
                    f"{supplied.floor:.17g}",
                    f"{supplied.mass_delay:.17g}",
                    f"{supplied.return_bits:.17g}",
                    f"{feature.floor_loss_bits:.17g}",
                    f"{fraction_log2_or_zero(feature.active_loss):.17g}",
                    f"{fraction_log2_or_zero(feature.global_loss):.17g}",
                    f"{fraction_log2_or_zero(abs(feature.min_defect)):.17g}",
                    feature.min_defect_index,
                    " ".join(str(index) for index in feature.active_wells),
                    fraction_text(feature.active_loss),
                    fraction_text(feature.global_loss),
                    fraction_text(feature.min_defect),
                )
            )


def print_report(features: tuple[FeatureRecord, ...], *, top: int) -> None:
    """Print compact feature report."""
    print("# AB/Green Supplied Feature Summary")
    print()
    print(f"unique supplied records: {len(features)}")
    print()
    print(
        "| rank | source set | floor | delay | floor bits | active log2 | "
        "global log2 | min index | wells |"
    )
    print("|---:|---|---:|---:|---:|---:|---:|---:|---|")
    for rank, feature in enumerate(
        sorted(features, key=lambda item: item.supplied.floor, reverse=True)[:top],
        start=1,
    ):
        supplied = feature.supplied
        print(
            f"| {rank} | {supplied.set_name} | {supplied.floor:.6f} | "
            f"{supplied.mass_delay:.6f} | {feature.floor_loss_bits:.6f} | "
            f"{fraction_log2_or_zero(feature.active_loss):.6f} | "
            f"{fraction_log2_or_zero(feature.global_loss):.6f} | "
            f"{feature.min_defect_index} | "
            f"{','.join(str(index) for index in feature.active_wells)} |"
        )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", type=parse_row, default=(317, 200))
    parser.add_argument("--frontier-csv", action="append", type=Path, required=True)
    parser.add_argument("--top", type=int, default=12)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if args.top <= 0:
        raise SystemExit("--top must be positive")

    ab_word = uniform_ab_parity_vector(*args.row)
    supplied = unique_records(
        tuple(
            record
            for path in args.frontier_csv
            for record in read_supplied(path, row=args.row)
        )
    )
    features = tuple(feature_record(record, ab_word=ab_word) for record in supplied)
    print_report(features, top=args.top)
    if args.csv is not None:
        write_csv(args.csv, features)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
