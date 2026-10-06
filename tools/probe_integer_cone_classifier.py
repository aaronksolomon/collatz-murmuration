"""Probe integer-supply cone classifiers against symbolic controls."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import random
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite, log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import one_count, parity_vector_to_int, uniform_ab_parity_vector
from tools.probe_hercher_affine_pressure import record_for_word
from tools.probe_scale_cap_ab_witness_audit import ab_distance
from tools.probe_weighted_recovery_profiles import (
    ab_profile_context,
    profile_word,
    random_swaps,
)
from tools.supply_cross_domain_survey import mass_displacement

SEPARATOR_FEATURES = (
    "floor_ratio",
    "weighted_loss_bits",
    "mass_delay",
    "mass_l1",
    "mass_linf",
    "mass_boost",
    "ab_weighted_cost",
    "ab_hamming_fraction",
    "local_minima_fraction",
    "hercher_load",
    "hercher_effective_ratio",
    "green_floor_loss_bits",
    "green_global_loss_log2",
    "green_active_loss_log2",
    "green_min_defect_log2_abs",
    "green_negative_share",
    "green_well_distance_fraction",
)


@dataclass(frozen=True)
class InputWord:
    """One input word with optional integer-supply metadata."""

    source: str
    row: tuple[int, int]
    word: tuple[int, ...]
    floor: float | None
    return_bits: float | None
    height_bits: float | None
    local_minima: int | None
    start: int | None
    terminal: int | None


@dataclass(frozen=True)
class ConeRecord:
    """One supplied/control record in classifier coordinates."""

    source: str
    label: int
    row_n: int
    row_u: int
    word_int: int
    floor_ratio: float
    supplied_floor: float | None
    return_bits: float | None
    height_bits: float | None
    local_minima: int
    local_minima_fraction: float
    hercher_load: float
    hercher_effective_ratio: float
    weighted_loss_bits: float
    mass_delay: float
    mass_l1: float
    mass_linf: float
    mass_boost: float
    ab_hamming: int
    ab_hamming_fraction: float
    ab_weighted_cost: float
    ab_hamming_at_weighted: int
    green_floor_loss_bits: float
    green_global_loss_log2: float
    green_active_loss_log2: float
    green_min_defect_log2_abs: float
    green_min_defect_index: int
    green_negative_share: float
    green_well_distance: int
    green_well_distance_fraction: float


def parse_word(text: str) -> tuple[int, ...]:
    """Parse a bit-string word."""
    stripped = text.strip()
    if not stripped or any(character not in {"0", "1"} for character in stripped):
        raise ValueError("word must be a nonempty 0/1 string")
    return tuple(int(character) for character in stripped)


def optional_float(row: dict[str, str], key: str) -> float | None:
    """Return optional float from CSV row."""
    value = row.get(key)
    if value in {None, ""}:
        return None
    return float(value)


def optional_int(row: dict[str, str], key: str) -> int | None:
    """Return optional int from CSV row."""
    value = row.get(key)
    if value in {None, ""}:
        return None
    return int(value)


def source_name(path: Path, row: dict[str, str]) -> str:
    """Return a compact source label."""
    set_name = row.get("set")
    if set_name:
        return f"supplied:{path.stem}:{set_name}"
    return f"supplied:{path.stem}"


def read_supplied_csv(path: Path) -> tuple[InputWord, ...]:
    """Read word-preserved supplied records from several known CSV schemas."""
    records = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if "word" not in row or not row["word"]:
                continue
            target = (int(row["length"]), int(row["odd_steps"]))
            word = parse_word(row["word"])
            if len(word) != target[0] or one_count(word) != target[1]:
                continue
            records.append(
                InputWord(
                    source=source_name(path, row),
                    row=target,
                    word=word,
                    floor=optional_float(row, "floor"),
                    return_bits=optional_float(row, "return_bits"),
                    height_bits=optional_float(row, "height_bits"),
                    local_minima=optional_int(row, "local_minima"),
                    start=optional_int(row, "start"),
                    terminal=optional_int(row, "terminal"),
                )
            )
    return tuple(records)


def dedupe_supplied(records: tuple[InputWord, ...]) -> tuple[InputWord, ...]:
    """Keep one supplied record per row/word, preferring higher floor."""
    best: dict[tuple[tuple[int, int], int], InputWord] = {}
    for record in records:
        key = (record.row, parity_vector_to_int(record.word))
        if key not in best:
            best[key] = record
            continue
        current = best[key]
        if (record.floor or 0.0) > (current.floor or 0.0):
            best[key] = record
    return tuple(best.values())


def fraction_log2_or_zero(value: Fraction) -> float:
    """Return log2(value), mapping zero to zero."""
    if value == 0:
        return 0.0
    return log2(value.numerator) - log2(value.denominator)


def cyclic_distance(first: int, second: int, length: int) -> int:
    """Return undirected cyclic distance."""
    gap = (second - first) % length
    return min(gap, length - gap)


def well_distance(
    wells: tuple[int, ...],
    reference_wells: tuple[int, ...],
    *,
    length: int,
) -> int:
    """Return minimum cyclic distance between two well sets."""
    return min(
        cyclic_distance(well, reference, length)
        for well in wells
        for reference in reference_wells
    )


def score_word(
    *,
    source: str,
    label: int,
    row: tuple[int, int],
    word: tuple[int, ...],
    floor: float | None = None,
    return_bits: float | None = None,
    height_bits: float | None = None,
) -> ConeRecord:
    """Score one word in integer-cone classifier coordinates."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight, ab_prefixes = ab_profile_context(ab_word)
    recovery = profile_word(word, ab_weight=ab_weight, ab_prefixes=ab_prefixes)
    displacement = mass_displacement(
        recovery,
        ab_prefixes=ab_prefixes,
        ab_weight=ab_weight,
    )
    distance = ab_distance(word, ab_word)
    hercher = record_for_word(word)
    ab_green = cyclic_cocycle_profile(ab_word)
    green = cyclic_cocycle_profile(word)
    defect = tuple(
        value - reference
        for value, reference in zip(
            green.fixed_points,
            ab_green.fixed_points,
            strict=True,
        )
    )
    min_defect_index = min(range(len(defect)), key=lambda index: defect[index])
    global_loss = max(Fraction(0), ab_green.floor_coordinate - green.floor_coordinate)
    active_loss = max(
        Fraction(0),
        *(
            ab_green.fixed_points[index] - green.fixed_points[index]
            for index in ab_green.active_wells
        ),
    )
    negative_count = sum(value < 0 for value in defect)
    floor_loss_bits = max(
        0.0,
        fraction_log2_or_zero(ab_green.floor_coordinate)
        - fraction_log2_or_zero(green.floor_coordinate),
    )
    green_well_distance = well_distance(
        green.active_wells,
        ab_green.active_wells,
        length=row[0],
    )
    return ConeRecord(
        source=source,
        label=label,
        row_n=row[0],
        row_u=row[1],
        word_int=parity_vector_to_int(word),
        floor_ratio=minimum_reciprocal_prefix_weight(word) / ab_weight,
        supplied_floor=floor,
        return_bits=return_bits,
        height_bits=height_bits,
        local_minima=hercher.local_minima,
        local_minima_fraction=hercher.local_minima / row[0],
        hercher_load=hercher.local_minimum_load,
        hercher_effective_ratio=hercher.forcing_effective_ratio,
        weighted_loss_bits=recovery.weighted_loss_bits,
        mass_delay=displacement.delay_area,
        mass_l1=displacement.l1_area,
        mass_linf=displacement.linf,
        mass_boost=displacement.boost_area,
        ab_hamming=distance.hamming,
        ab_hamming_fraction=distance.hamming / row[0],
        ab_weighted_cost=distance.weighted_cost,
        ab_hamming_at_weighted=distance.hamming_at_weighted,
        green_floor_loss_bits=floor_loss_bits,
        green_global_loss_log2=fraction_log2_or_zero(global_loss),
        green_active_loss_log2=fraction_log2_or_zero(active_loss),
        green_min_defect_log2_abs=fraction_log2_or_zero(abs(defect[min_defect_index])),
        green_min_defect_index=min_defect_index,
        green_negative_share=negative_count / row[0],
        green_well_distance=green_well_distance,
        green_well_distance_fraction=green_well_distance / row[0],
    )


def control_words(
    *,
    row: tuple[int, int],
    samples: int,
    swap_depth: int,
    retain: int,
    rng: random.Random,
) -> tuple[tuple[str, tuple[int, ...]], ...]:
    """Generate symbolic controls and retain hard high-floor examples."""
    ab_word = uniform_ab_parity_vector(*row)
    ab_weight = minimum_reciprocal_prefix_weight(ab_word)
    scored = []
    for word in random_swaps(ab_word, depth=swap_depth, samples=samples, rng=rng):
        floor_ratio = minimum_reciprocal_prefix_weight(word) / ab_weight
        scored.append((floor_ratio, word))
    top_floor = sorted(scored, key=lambda item: item[0], reverse=True)[:retain]
    random_kept = scored[:retain]
    kept = []
    seen = set()
    for label, group in (
        (f"control_random_d{swap_depth}", random_kept),
        (f"control_top_floor_d{swap_depth}", top_floor),
    ):
        for _floor_ratio, word in group:
            word_int = parity_vector_to_int(word)
            key = (label, word_int)
            if key in seen:
                continue
            seen.add(key)
            kept.append((label, word))
    return tuple(kept)


def hamming_matched_controls(
    *,
    supplied: tuple[InputWord, ...],
    controls_per_word: int,
    rng: random.Random,
) -> tuple[tuple[tuple[int, int], tuple[int, ...]], ...]:
    """Return symbolic controls with exact AB Hamming distance matched to supplied words."""
    controls = []
    for record in supplied:
        ab_word = uniform_ab_parity_vector(*record.row)
        distance = ab_distance(record.word, ab_word)
        swap_count = distance.hamming // 2
        ones = [index for index, bit in enumerate(ab_word) if bit == 1]
        zeros = [index for index, bit in enumerate(ab_word) if bit == 0]
        if swap_count <= 0 or swap_count > min(len(ones), len(zeros)):
            continue
        for _ in range(controls_per_word):
            bits = list(ab_word)
            for index in rng.sample(ones, swap_count):
                bits[index] = 0
            for index in rng.sample(zeros, swap_count):
                bits[index] = 1
            controls.append((record.row, tuple(bits)))
    return tuple(controls)


def uniform_fixed_row_word(
    *,
    row: tuple[int, int],
    rng: random.Random,
) -> tuple[int, ...]:
    """Return a uniformly sampled fixed-row word."""
    length, odd_steps = row
    ones = set(rng.sample(range(length), odd_steps))
    return tuple(1 if index in ones else 0 for index in range(length))


def cyclic_hamming_matched_controls(
    *,
    supplied: tuple[InputWord, ...],
    controls_per_word: int,
    tolerance: int,
    max_attempts: int,
    rng: random.Random,
) -> tuple[tuple[tuple[int, int], tuple[int, ...]], ...]:
    """Return controls matched to supplied cyclic AB Hamming distance."""
    controls = []
    for record in supplied:
        ab_word = uniform_ab_parity_vector(*record.row)
        target = ab_distance(record.word, ab_word).hamming
        accepted = 0
        attempts = 0
        while accepted < controls_per_word and attempts < max_attempts:
            attempts += 1
            word = uniform_fixed_row_word(row=record.row, rng=rng)
            distance = ab_distance(word, ab_word).hamming
            if abs(distance - target) <= tolerance:
                controls.append((record.row, word))
                accepted += 1
    return tuple(controls)


def auc_for_feature(records: tuple[ConeRecord, ...], feature: str) -> tuple[float, str]:
    """Return univariate AUC and direction for supplied-vs-control separation."""
    supplied = [getattr(record, feature) for record in records if record.label == 1]
    control = [getattr(record, feature) for record in records if record.label == 0]
    supplied = [value for value in supplied if value is not None and isfinite(value)]
    control = [value for value in control if value is not None and isfinite(value)]
    if not supplied or not control:
        return 0.5, "higher"
    wins = 0.0
    total = len(supplied) * len(control)
    for left in supplied:
        for right in control:
            if left > right:
                wins += 1.0
            elif left == right:
                wins += 0.5
    auc = wins / total
    if auc >= 0.5:
        return auc, "higher"
    return 1.0 - auc, "lower"


def quantile(values: list[float], fraction: float) -> float:
    """Return nearest-rank quantile."""
    if not values:
        return float("nan")
    ordered = sorted(values)
    index = min(len(ordered) - 1, round(fraction * (len(ordered) - 1)))
    return ordered[index]


def print_separator_table(
    records: tuple[ConeRecord, ...],
    *,
    top: int,
    title: str,
) -> None:
    """Print univariate separator table."""
    print(f"## {title}")
    print()
    print("| rank | feature | direction for supplied | AUC |")
    print("|---:|---|---|---:|")
    ranked = sorted(
        (
            (feature, *auc_for_feature(records, feature))
            for feature in SEPARATOR_FEATURES
        ),
        key=lambda item: item[1],
        reverse=True,
    )
    for rank, (feature, auc, direction) in enumerate(ranked[:top], start=1):
        print(f"| {rank} | `{feature}` | {direction} | {auc:.3f} |")


def print_report(records: tuple[ConeRecord, ...], *, top: int) -> None:
    """Print classifier audit report."""
    print("# Integer Cone Classifier Probe")
    print()
    print(
        "| source | count | floor q50/top | mass delay q50/min | "
        "green loss q50/top | well dist q50/top |"
    )
    print("|---|---:|---:|---:|---:|---:|")
    for source in sorted({record.source for record in records}):
        selected = [record for record in records if record.source == source]
        print(
            f"| {source} | {len(selected)} | "
            f"{quantile([item.floor_ratio for item in selected], 0.5):.3f}/"
            f"{max(item.floor_ratio for item in selected):.3f} | "
            f"{quantile([item.mass_delay for item in selected], 0.5):.3f}/"
            f"{min(item.mass_delay for item in selected):.3f} | "
            f"{quantile([item.green_floor_loss_bits for item in selected], 0.5):.3f}/"
            f"{max(item.green_floor_loss_bits for item in selected):.3f} | "
            f"{quantile([item.green_well_distance_fraction for item in selected], 0.5):.3f}/"
            f"{max(item.green_well_distance_fraction for item in selected):.3f} |"
        )
    print()
    print_separator_table(records, top=top, title="Univariate Separators: All Controls")

    matched = tuple(
        record
        for record in records
        if record.label == 1 or record.source == "control_hamming_matched"
    )
    if any(record.source == "control_hamming_matched" for record in matched):
        print()
        print_separator_table(
            matched,
            top=top,
            title="Univariate Separators: Hamming-Matched Controls",
        )

    cyclic_matched = tuple(
        record
        for record in records
        if record.label == 1 or record.source == "control_cyclic_hamming_matched"
    )
    if any(record.source == "control_cyclic_hamming_matched" for record in cyclic_matched):
        print()
        print_separator_table(
            cyclic_matched,
            top=top,
            title="Univariate Separators: Cyclic-Hamming-Matched Controls",
        )


def write_csv(path: Path, records: tuple[ConeRecord, ...]) -> None:
    """Write classifier records."""
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = tuple(ConeRecord.__dataclass_fields__)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow(tuple(getattr(record, field) for field in fields))


def build_records(args: argparse.Namespace) -> tuple[ConeRecord, ...]:
    """Build supplied and control classifier records."""
    control_depths = tuple(args.control_depth or (32, 64))
    supplied = dedupe_supplied(
        tuple(
            record
            for path in args.supplied_csv
            for record in read_supplied_csv(path)
        )
    )
    rows = sorted({record.row for record in supplied})
    rng = random.Random(args.seed)
    records = [
        score_word(
            source=record.source,
            label=1,
            row=record.row,
            word=record.word,
            floor=record.floor,
            return_bits=record.return_bits,
            height_bits=record.height_bits,
        )
        for record in supplied
    ]
    for row in rows:
        records.append(
            score_word(
                source="control:AB",
                label=0,
                row=row,
                word=uniform_ab_parity_vector(*row),
            )
        )
        for depth in control_depths:
            for source, word in control_words(
                row=row,
                samples=args.control_samples,
                swap_depth=depth,
                retain=args.control_retain,
                rng=rng,
            ):
                records.append(
                    score_word(
                        source=source,
                        label=0,
                        row=row,
                        word=word,
                    )
                )
    for row, word in hamming_matched_controls(
        supplied=supplied,
        controls_per_word=args.matched_controls_per_supplied,
        rng=rng,
    ):
        records.append(
            score_word(
                source="control_hamming_matched",
                label=0,
                row=row,
                word=word,
            )
        )
    for row, word in cyclic_hamming_matched_controls(
        supplied=supplied,
        controls_per_word=args.cyclic_matched_controls_per_supplied,
        tolerance=args.cyclic_match_tolerance,
        max_attempts=args.cyclic_match_attempts,
        rng=rng,
    ):
        records.append(
            score_word(
                source="control_cyclic_hamming_matched",
                label=0,
                row=row,
                word=word,
            )
        )
    return tuple(records)


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--supplied-csv", action="append", type=Path, required=True)
    parser.add_argument("--control-samples", type=int, default=1000)
    parser.add_argument("--control-retain", type=int, default=120)
    parser.add_argument("--control-depth", action="append", type=int)
    parser.add_argument("--matched-controls-per-supplied", type=int, default=2)
    parser.add_argument("--cyclic-matched-controls-per-supplied", type=int, default=1)
    parser.add_argument("--cyclic-match-tolerance", type=int, default=4)
    parser.add_argument("--cyclic-match-attempts", type=int, default=2000)
    parser.add_argument("--top", type=int, default=15)
    parser.add_argument("--seed", type=int, default=20260615)
    parser.add_argument("--csv", type=Path)
    args = parser.parse_args()
    if args.control_samples <= 0:
        raise SystemExit("--control-samples must be positive")
    if args.control_retain <= 0:
        raise SystemExit("--control-retain must be positive")
    if args.matched_controls_per_supplied < 0:
        raise SystemExit("--matched-controls-per-supplied must be nonnegative")
    if args.cyclic_matched_controls_per_supplied < 0:
        raise SystemExit("--cyclic-matched-controls-per-supplied must be nonnegative")
    if args.cyclic_match_tolerance < 0:
        raise SystemExit("--cyclic-match-tolerance must be nonnegative")
    if args.cyclic_match_attempts <= 0:
        raise SystemExit("--cyclic-match-attempts must be positive")
    if args.top <= 0:
        raise SystemExit("--top must be positive")
    control_depths = tuple(args.control_depth or (32, 64))
    if any(depth <= 0 for depth in control_depths):
        raise SystemExit("--control-depth must be positive")
    return args


def main() -> None:
    args = parse_args()
    result = build_records(args)
    print_report(result, top=args.top)
    if args.csv is not None:
        write_csv(args.csv, result)
        print(f"\nwrote CSV: {args.csv}")


if __name__ == "__main__":
    main()
