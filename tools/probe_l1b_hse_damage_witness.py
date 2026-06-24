"""Audit anchored point-damage witnesses in the L1B HSE branch."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from math import isfinite
from pathlib import Path
from statistics import median

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.ab_green import cyclic_cocycle_profile
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_high_suffix_escape import parse_word, ratio_to_float
from tools.probe_l1b_hse_interval import _centered_negative_ab_defect


@dataclass(frozen=True)
class DamageWitnessRecord:
    """One HSE/floor record with its anchored point-damage witness."""

    length: int
    odd_steps: int
    start: int
    floor_ratio: float
    centered_scaled_n: float
    suffix_min_x_over_ab_floor: float
    point_eta_scaled_n: float
    point_eta_over_ab_floor: float
    point_witness: int
    witness_region: str
    witness_ab_height_over_ab_floor: float
    witness_x_over_ab_floor: float
    witness_word_height_over_ab_floor: float
    suffix_argmin_x: int
    suffix_argmin_x_over_ab_floor: float
    phase_count: int
    viable_barrier_count: int
    right_negative_barrier_count: int
    right_negative_left_fails_count: int
    no_side_count: int
    point_is_phase_count: int
    point_is_k_count: int
    point_is_ell_count: int
    point_is_s_count: int
    nearest_phase_distance: int | None
    max_delta_over_ab_floor: float | None
    min_omega_over_ab_floor: float | None
    word: str


def _region(index: int, *, suffix_start: int, suffix_stop: int) -> str:
    if index < suffix_start:
        return "prefix"
    if index < suffix_stop:
        return "suffix_J"
    return "deficit_tail"


def _cyclic_distance(a: int, b: int, n: int) -> int:
    raw = abs(a - b) % n
    return min(raw, n - raw)


def _optional_float(text: str) -> float | None:
    if text == "" or text.lower() == "none":
        return None
    return float(text)


def _optional_int(text: str) -> int | None:
    if text == "" or text.lower() == "none":
        return None
    return int(text)


def read_two_gap(path: Path | None) -> dict[tuple[int, int, int], list[dict[str, str]]]:
    """Read optional two-gap phase records keyed by row/start."""
    if path is None:
        return {}
    grouped: dict[tuple[int, int, int], list[dict[str, str]]] = defaultdict(list)
    with path.open() as handle:
        for row in csv.DictReader(handle):
            key = (int(row["length"]), int(row["odd_steps"]), int(row["start"]))
            grouped[key].append(row)
    return grouped


def score_row(
    row: dict[str, str],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
    two_gap_records: list[dict[str, str]],
) -> DamageWitnessRecord | None:
    """Return one anchored witness record if row is in HSE/floor."""
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    cap_bits = int(row["cap_bits"])
    suffix_start = cap_bits
    suffix_stop = length - deficit_cap
    if suffix_start >= suffix_stop:
        raise ValueError("suffix window is empty; reduce cap or deficit")

    start = int(row["start"])
    profile = cyclic_cocycle_profile(word)
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    floor_ratio = ratio_to_float(profile.floor_coordinate, ab_floor)
    suffix_indices = range(suffix_start, suffix_stop)
    suffix_argmin_x, suffix_min_x = min(
        ((index, profile.fixed_points[index]) for index in suffix_indices),
        key=lambda item: item[1],
    )
    if profile.floor_coordinate < floor_gate * ab_floor:
        return None
    if suffix_min_x <= upper_gate * ab_floor:
        return None

    centered_defect, _ = _centered_negative_ab_defect(profile, ab_profile)
    centered_scaled_n = ratio_to_float(centered_defect, ab_floor) * length
    ab_heights = tuple(value - ab_floor for value in ab_profile.fixed_points)
    point_terms = tuple(
        ab_height / ab_floor + floor_gate - value / ab_floor
        for ab_height, value in zip(ab_heights, profile.fixed_points, strict=True)
    )
    witness, point_eta = max(enumerate(point_terms), key=lambda item: item[1])
    point_eta = max(Fraction(0), point_eta)
    word_height = profile.fixed_points[witness] - profile.floor_coordinate

    counts = Counter(record["quadrant"] for record in two_gap_records)
    phases = [_optional_int(record["phase"]) for record in two_gap_records]
    ks = [_optional_int(record["witness_k"]) for record in two_gap_records]
    ells = [_optional_int(record["witness_ell"]) for record in two_gap_records]
    ss = [_optional_int(record["witness_s"]) for record in two_gap_records]
    deltas = [
        value
        for value in (_optional_float(record["delta_over_ab_floor"]) for record in two_gap_records)
        if value is not None
    ]
    omegas = [
        value
        for value in (_optional_float(record["omega_over_ab_floor"]) for record in two_gap_records)
        if value is not None
    ]
    nearest_phase_distance = (
        None if not phases else min(_cyclic_distance(witness, phase, length) for phase in phases if phase is not None)
    )
    return DamageWitnessRecord(
        length=length,
        odd_steps=odd_steps,
        start=start,
        floor_ratio=floor_ratio,
        centered_scaled_n=centered_scaled_n,
        suffix_min_x_over_ab_floor=ratio_to_float(suffix_min_x, ab_floor),
        point_eta_scaled_n=float(point_eta * length),
        point_eta_over_ab_floor=float(point_eta),
        point_witness=witness,
        witness_region=_region(witness, suffix_start=suffix_start, suffix_stop=suffix_stop),
        witness_ab_height_over_ab_floor=ratio_to_float(ab_heights[witness], ab_floor),
        witness_x_over_ab_floor=ratio_to_float(profile.fixed_points[witness], ab_floor),
        witness_word_height_over_ab_floor=ratio_to_float(word_height, ab_floor),
        suffix_argmin_x=suffix_argmin_x,
        suffix_argmin_x_over_ab_floor=ratio_to_float(suffix_min_x, ab_floor),
        phase_count=len(two_gap_records),
        viable_barrier_count=counts["right_viable_barrier"],
        right_negative_barrier_count=counts["right_negative_barrier"],
        right_negative_left_fails_count=counts["right_negative_left_fails"],
        no_side_count=counts["no_higher_coeff"] + counts["no_lower_coeff"],
        point_is_phase_count=sum(1 for value in phases if value == witness),
        point_is_k_count=sum(1 for value in ks if value == witness),
        point_is_ell_count=sum(1 for value in ells if value == witness),
        point_is_s_count=sum(1 for value in ss if value == witness),
        nearest_phase_distance=nearest_phase_distance,
        max_delta_over_ab_floor=max(deltas) if deltas else None,
        min_omega_over_ab_floor=min(omegas) if omegas else None,
        word=row["word"],
    )


def read_records(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    upper_gate: Fraction,
    two_gap_path: Path | None,
) -> tuple[DamageWitnessRecord, ...]:
    """Read low-entry CSVs and return damage witness records."""
    two_gap = read_two_gap(two_gap_path)
    records: list[DamageWitnessRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                key = (int(row["length"]), int(row["odd_steps"]), int(row["start"]))
                record = score_row(
                    row,
                    deficit_cap=deficit_cap,
                    floor_gate=floor_gate,
                    upper_gate=upper_gate,
                    two_gap_records=two_gap.get(key, []),
                )
                if record is not None:
                    records.append(record)
    return tuple(records)


def write_records(path: Path, records: tuple[DamageWitnessRecord, ...]) -> None:
    """Write witness records."""
    fields = list(DamageWitnessRecord.__dataclass_fields__)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow([getattr(record, field) for field in fields])


def fmt(value: float | int | None) -> str:
    """Format compact values."""
    if value is None:
        return "-"
    if isinstance(value, int):
        return str(value)
    if not isfinite(value):
        return "-"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.5f}"


def quantiles(values: list[float]) -> str:
    """Return q50/q90/top."""
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return "-/-/-"
    return "/".join(
        fmt(value)
        for value in (
            median(finite),
            finite[round(0.9 * (len(finite) - 1))],
            finite[-1],
        )
    )


def print_summary(records: tuple[DamageWitnessRecord, ...]) -> None:
    """Print markdown summary."""
    print("# L1B HSE Anchored Damage Witness Probe")
    print()
    print(f"HSE/floor records: `{len(records)}`")
    print()
    print(
        "| row | records | eta*n q50/q90/min | witness regions | phase hit | k hit | ell hit | s hit | "
        "nearest phase q50/q90/top |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row in sorted({(record.length, record.odd_steps) for record in records}):
        selected = [record for record in records if (record.length, record.odd_steps) == row]
        regions = Counter(record.witness_region for record in selected)
        eta_values = sorted(record.point_eta_scaled_n for record in selected)
        eta_profile = "/".join(
            fmt(value)
            for value in (
                median(eta_values),
                eta_values[round(0.9 * (len(eta_values) - 1))],
                eta_values[0],
            )
        )
        nearest_distances = [
            record.nearest_phase_distance for record in selected if record.nearest_phase_distance is not None
        ]
        nearest_profile = quantiles(nearest_distances)
        print(
            f"| ({row[0]},{row[1]}) | {len(selected)} | {eta_profile} | "
            f"{dict(regions)} | "
            f"{sum(record.point_is_phase_count for record in selected)} | "
            f"{sum(record.point_is_k_count for record in selected)} | "
            f"{sum(record.point_is_ell_count for record in selected)} | "
            f"{sum(record.point_is_s_count for record in selected)} | "
            f"{nearest_profile} |"
        )
    print()
    weakest = sorted(records, key=lambda record: record.point_eta_scaled_n)[:12]
    print("Weakest anchored witnesses:")
    for record in weakest:
        print(
            f"- row=({record.length},{record.odd_steps}) start={record.start} "
            f"j={record.point_witness} region={record.witness_region} "
            f"eta*n={fmt(record.point_eta_scaled_n)} nG={fmt(record.centered_scaled_n)} "
            f"hA={fmt(record.witness_ab_height_over_ab_floor)} "
            f"Xj={fmt(record.witness_x_over_ab_floor)} "
            f"near_phase={fmt(record.nearest_phase_distance)}"
        )


def main() -> None:
    """Run anchored witness probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--low-entry-csv", action="append", type=Path, required=True)
    parser.add_argument("--two-gap-csv", type=Path)
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=str, default="0.15")
    parser.add_argument("--upper-gate", type=str, default="0.25")
    parser.add_argument("--record-csv", type=Path)
    args = parser.parse_args()

    records = read_records(
        tuple(args.low_entry_csv),
        deficit_cap=args.deficit_cap,
        floor_gate=Fraction(args.floor_gate),
        upper_gate=Fraction(args.upper_gate),
        two_gap_path=args.two_gap_csv,
    )
    print_summary(records)
    if args.record_csv is not None:
        write_records(args.record_csv, records)


if __name__ == "__main__":
    main()
