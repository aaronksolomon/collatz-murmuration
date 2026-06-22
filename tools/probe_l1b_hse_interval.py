"""Probe L1B high-suffix escape as a one-variable interval certificate."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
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
from tools.probe_high_suffix_escape import (
    integer_shadow_values,
    parse_word,
    prefix_multipliers,
    ratio_to_float,
)


@dataclass(frozen=True)
class IntervalRecord:
    """One exact high-suffix interval certificate scan."""

    source_csv: str
    row: tuple[int, int]
    cap_bits: int
    suffix_start: int
    suffix_stop: int
    start: int
    floor_ratio: float
    centered_scaled_n: float
    suffix_min_x_over_ab_floor: float
    lambda_m_over_ab_floor: float
    feasible_min_margin_over_ab_floor: float | None
    feasible_count: int
    feasible_unbounded_count: int
    admissible_min_phase_count: int
    best_phase: int | None
    actual_correction_margin_over_ab_floor: float
    word: str


@dataclass(frozen=True)
class PhaseFeasibility:
    """Feasibility result for one candidate minimum phase."""

    feasible: bool
    unbounded: bool
    margin: Fraction | None


def _centered_negative_ab_defect(
    profile,
    ab_profile,
) -> tuple[Fraction, tuple[Fraction, ...]]:
    floor = profile.floor_coordinate
    ab_floor = ab_profile.floor_coordinate
    defects = tuple(
        (ab_value - ab_floor) - (value - floor)
        for value, ab_value in zip(profile.fixed_points, ab_profile.fixed_points, strict=True)
    )
    return max(Fraction(0), *defects), defects


def _max_fraction(values: list[Fraction]) -> Fraction:
    if not values:
        raise ValueError("empty maximum")
    return max(values)


def _min_fraction(values: list[Fraction]) -> Fraction | None:
    if not values:
        return None
    return min(values)


def phase_feasibility(
    *,
    phase: int,
    shadow: tuple[Fraction, ...],
    coeffs: tuple[Fraction, ...],
    clipped: tuple[Fraction, ...],
    floor_lower: Fraction,
    lambda_m: Fraction,
) -> PhaseFeasibility:
    """Return whether one minimum phase admits a high-suffix amplitude."""
    lower_bounds = [lambda_m, floor_lower]
    upper_bounds: list[Fraction] = []

    for index in range(len(shadow)):
        delta_c = coeffs[index] - coeffs[phase]
        rhs = clipped[index] - (shadow[index] - shadow[phase])
        if delta_c == 0:
            if rhs > 0:
                return PhaseFeasibility(feasible=False, unbounded=False, margin=None)
        elif delta_c > 0:
            lower_bounds.append(rhs / delta_c)
        else:
            upper_bounds.append(rhs / delta_c)

    lower = max(lower_bounds)
    upper = _min_fraction(upper_bounds)
    if upper is None:
        return PhaseFeasibility(feasible=True, unbounded=True, margin=None)
    return PhaseFeasibility(
        feasible=upper > lower,
        unbounded=False,
        margin=upper - lower,
    )


def score_row(
    row: dict[str, str],
    *,
    source_csv: Path,
    deficit_cap: int,
    floor_gate: Fraction,
    centered_scaled_gate: Fraction,
    upper_gate: Fraction,
) -> IntervalRecord:
    """Score one low-entry row for HSE interval feasibility."""
    word = parse_word(row["word"])
    length = int(row["length"])
    odd_steps = int(row["odd_steps"])
    cap_bits = int(row["cap_bits"])
    if (length, odd_steps) != (len(word), sum(word)):
        raise ValueError("word row does not match length/odd_steps fields")
    suffix_start = cap_bits
    suffix_stop = length - deficit_cap
    if suffix_start >= suffix_stop:
        raise ValueError("suffix window is empty; reduce cap or deficit")

    start = int(row["start"])
    terminal = int(row["terminal"])
    profile = cyclic_cocycle_profile(word)
    ab_profile = cyclic_cocycle_profile(uniform_ab_parity_vector(length, odd_steps))
    ab_floor = ab_profile.floor_coordinate
    word_floor = profile.floor_coordinate
    centered_defect, _ = _centered_negative_ab_defect(profile, ab_profile)
    floor_ratio = ratio_to_float(word_floor, ab_floor)
    centered_scaled_n = ratio_to_float(centered_defect, ab_floor) * length

    shadow = tuple(Fraction(value, 1) for value in integer_shadow_values(start, word)[:-1])
    coeffs = prefix_multipliers(word)[:-1]
    suffix_indices = range(suffix_start, suffix_stop)
    suffix_x = tuple(profile.fixed_points[index] for index in suffix_indices)
    suffix_min_x = min(suffix_x)

    endpoint_delta = terminal - start
    delta_gap = 1 - profile.linear_part
    actual_correction = Fraction(endpoint_delta, 1) / delta_gap

    e = centered_scaled_gate / length
    alpha = tuple((value - ab_floor) / ab_floor for value in ab_profile.fixed_points)
    clipped = tuple(ab_floor * max(Fraction(0), value - e) for value in alpha)
    admissible_min_phases = tuple(index for index, value in enumerate(alpha) if value <= e)

    lambda_m = _max_fraction(
        [
            (upper_gate * ab_floor - shadow[index]) / coeffs[index]
            for index in suffix_indices
        ]
    )

    feasible_margins: list[tuple[Fraction, int]] = []
    feasible_unbounded_count = 0
    for phase in admissible_min_phases:
        result = phase_feasibility(
            phase=phase,
            shadow=shadow,
            coeffs=coeffs,
            clipped=clipped,
            floor_lower=(floor_gate * ab_floor - shadow[phase]) / coeffs[phase],
            lambda_m=lambda_m,
        )
        if not result.feasible:
            continue
        if result.unbounded:
            feasible_unbounded_count += 1
        elif result.margin is not None:
            feasible_margins.append((result.margin, phase))

    if feasible_margins:
        best_margin, best_phase = max(feasible_margins, key=lambda item: item[0])
        best_margin_float = ratio_to_float(best_margin, ab_floor)
    else:
        best_phase = None
        best_margin_float = None

    return IntervalRecord(
        source_csv=str(source_csv),
        row=(length, odd_steps),
        cap_bits=cap_bits,
        suffix_start=suffix_start,
        suffix_stop=suffix_stop,
        start=start,
        floor_ratio=floor_ratio,
        centered_scaled_n=centered_scaled_n,
        suffix_min_x_over_ab_floor=ratio_to_float(suffix_min_x, ab_floor),
        lambda_m_over_ab_floor=ratio_to_float(lambda_m, ab_floor),
        feasible_min_margin_over_ab_floor=best_margin_float,
        feasible_count=len(feasible_margins) + feasible_unbounded_count,
        feasible_unbounded_count=feasible_unbounded_count,
        admissible_min_phase_count=len(admissible_min_phases),
        best_phase=best_phase,
        actual_correction_margin_over_ab_floor=ratio_to_float(
            actual_correction - lambda_m,
            ab_floor,
        ),
        word=row["word"],
    )


def _fmt(value: float | None) -> str:
    if value is None or not isfinite(value):
        return "-"
    if abs(value) >= 100:
        return f"{value:.2f}"
    if abs(value) >= 10:
        return f"{value:.3f}"
    return f"{value:.4f}"


def _profile(values: list[float]) -> tuple[float, float, float]:
    finite = sorted(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"))
    q90 = finite[round(0.9 * (len(finite) - 1))]
    return median(finite), q90, finite[-1]


def _fmt_profile(values: list[float]) -> str:
    return "/".join(_fmt(value) for value in _profile(values))


def read_records(
    paths: tuple[Path, ...],
    *,
    deficit_cap: int,
    floor_gate: Fraction,
    centered_scaled_gate: Fraction,
    upper_gate: Fraction,
) -> tuple[IntervalRecord, ...]:
    """Read low-entry CSVs and score interval feasibility."""
    records: list[IntervalRecord] = []
    for path in paths:
        with path.open() as handle:
            for row in csv.DictReader(handle):
                records.append(
                    score_row(
                        row,
                        source_csv=path,
                        deficit_cap=deficit_cap,
                        floor_gate=floor_gate,
                        centered_scaled_gate=centered_scaled_gate,
                        upper_gate=upper_gate,
                    )
                )
    return tuple(records)


def write_records(path: Path, records: tuple[IntervalRecord, ...]) -> None:
    """Write exact interval scan records."""
    fields = [
        "source_csv",
        "length",
        "odd_steps",
        "cap_bits",
        "suffix_start",
        "suffix_stop",
        "start",
        "floor_ratio",
        "centered_scaled_n",
        "suffix_min_x_over_ab_floor",
        "lambda_m_over_ab_floor",
        "feasible_min_margin_over_ab_floor",
        "feasible_count",
        "feasible_unbounded_count",
        "admissible_min_phase_count",
        "best_phase",
        "actual_correction_margin_over_ab_floor",
        "word",
    ]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(fields)
        for record in records:
            writer.writerow(
                (
                    record.source_csv,
                    record.row[0],
                    record.row[1],
                    record.cap_bits,
                    record.suffix_start,
                    record.suffix_stop,
                    record.start,
                    f"{record.floor_ratio:.17g}",
                    f"{record.centered_scaled_n:.17g}",
                    f"{record.suffix_min_x_over_ab_floor:.17g}",
                    f"{record.lambda_m_over_ab_floor:.17g}",
                    ""
                    if record.feasible_min_margin_over_ab_floor is None
                    else f"{record.feasible_min_margin_over_ab_floor:.17g}",
                    record.feasible_count,
                    record.feasible_unbounded_count,
                    record.admissible_min_phase_count,
                    "" if record.best_phase is None else record.best_phase,
                    f"{record.actual_correction_margin_over_ab_floor:.17g}",
                    record.word,
                )
            )


def print_summary(
    records: tuple[IntervalRecord, ...],
    *,
    floor_gate: float,
    centered_scaled_gate: float,
    upper_gate: float,
) -> None:
    """Print a compact markdown summary."""
    print("# L1B High-Suffix Interval Probe")
    print()
    print(
        f"Parameters: floor gate `{floor_gate:g}`, centered gate `nG <= {centered_scaled_gate:g}`, "
        f"upper gate `M={upper_gate:g}`."
    )
    print()
    print(
        "| row | records | high suffix | floor+centered | HSE candidates | feasible HSE intervals | "
        "suffix min q50/q90/top | nG q50/q90/top | feasible margin q50/q90/top |"
    )
    print("|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for row in sorted({record.row for record in records}):
        selected = [record for record in records if record.row == row]
        high = [record for record in selected if record.suffix_min_x_over_ab_floor > upper_gate]
        centered = [
            record
            for record in selected
            if record.floor_ratio >= floor_gate and record.centered_scaled_n <= centered_scaled_gate
        ]
        hse = [record for record in centered if record.suffix_min_x_over_ab_floor > upper_gate]
        feasible = [record for record in hse if record.feasible_count > 0]
        margins = [
            record.feasible_min_margin_over_ab_floor
            for record in feasible
            if record.feasible_min_margin_over_ab_floor is not None
        ]
        print(
            f"| ({row[0]},{row[1]}) | {len(selected)} | {len(high)} | {len(centered)} | "
            f"{len(hse)} | {len(feasible)} | "
            f"{_fmt_profile([record.suffix_min_x_over_ab_floor for record in selected])} | "
            f"{_fmt_profile([record.centered_scaled_n for record in selected])} | "
            f"{_fmt_profile(margins)} |"
        )

    print()
    print("Top feasible HSE interval candidates:")
    hse_feasible_gate = [
        record
        for record in records
        if record.floor_ratio >= floor_gate
        and record.centered_scaled_n <= centered_scaled_gate
        and record.suffix_min_x_over_ab_floor > upper_gate
        and record.feasible_count > 0
    ]
    feasible = sorted(
        hse_feasible_gate,
        key=lambda record: (
            -record.floor_ratio,
            record.centered_scaled_n,
            -(record.feasible_min_margin_over_ab_floor or float("-inf")),
        ),
    )
    for record in feasible[:10]:
        print(
            f"- row=({record.row[0]},{record.row[1]}) start={record.start} "
            f"floor={_fmt(record.floor_ratio)} nG={_fmt(record.centered_scaled_n)} "
            f"suffix_min={_fmt(record.suffix_min_x_over_ab_floor)} "
            f"feasible_count={record.feasible_count} "
            f"best_margin={_fmt(record.feasible_min_margin_over_ab_floor)}"
        )


def main() -> None:
    """Run the interval probe."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--low-entry-csv", action="append", type=Path, required=True)
    parser.add_argument("--deficit-cap", type=int, default=24)
    parser.add_argument("--floor-gate", type=float, default=0.15)
    parser.add_argument("--centered-scaled-gate", type=float, default=10.0)
    parser.add_argument("--upper-gate", type=float, default=0.25)
    parser.add_argument("--record-csv", type=Path)
    args = parser.parse_args()

    records = read_records(
        tuple(args.low_entry_csv),
        deficit_cap=args.deficit_cap,
        floor_gate=Fraction(str(args.floor_gate)),
        centered_scaled_gate=Fraction(str(args.centered_scaled_gate)),
        upper_gate=Fraction(str(args.upper_gate)),
    )
    print_summary(
        records,
        floor_gate=args.floor_gate,
        centered_scaled_gate=args.centered_scaled_gate,
        upper_gate=args.upper_gate,
    )
    if args.record_csv is not None:
        write_records(args.record_csv, records)


if __name__ == "__main__":
    main()
