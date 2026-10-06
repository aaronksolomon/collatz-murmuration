"""Analyze shadow phase-set separation in forced integer-itinerary records.

Input CSVs come from ``probe_integer_itinerary_shadow_phase.py``.  The goal is
to test the proof-facing gates:

    low discrepancy + dangerous floor/Green
        -> shadow minima separated from AB wells
        -> active wells localized near shadow minima.
"""

from __future__ import annotations

import argparse
import csv
from dataclasses import dataclass
from math import isfinite
from pathlib import Path
from statistics import median


@dataclass(frozen=True)
class ShadowRow:
    """One shadow-phase CSV row."""

    source: Path
    length: int
    odd_steps: int
    cap_bits: int
    start: int
    floor: float
    green_loss: float
    centered_green: float
    centered_green_scaled_n: float
    x_b_log2: float
    centered_green_witness_to_ab: float
    centered_green_witness_to_shadow: float
    centered_green_witness_to_basin: float
    centered_green_witness_shadow_basin_lambda: float
    centered_green_witness_ab_height: float
    centered_green_witness_word_height: float
    well_distance: float
    arc_sigma: float
    shadow_to_ab: float
    active_to_basin: float
    basin_to_ab: float
    offset_spread_over_x_log2: float
    offset_spread_over_ab_floor_log2: float
    active_to_shadow: float
    active_to_combined: float
    quotient_spread_bits: float
    shadow_spread_bits: float
    shadow_first_fraction: float
    shadow_last_fraction: float
    ab_first_fraction: float
    active_well_in_suffix: bool
    suffix_min_word_height: float
    ridge_lambda_ge_1_9: float
    ridge_word_height_ge_1_9: float


def parse_float(text: str) -> float:
    """Parse optional float text."""
    return float("nan") if text == "" else float(text)


def read_rows(paths: tuple[Path, ...]) -> tuple[ShadowRow, ...]:
    """Read rows from shadow-phase CSVs."""
    rows: list[ShadowRow] = []
    for path in paths:
        with path.open(newline="") as handle:
            reader = csv.DictReader(handle)
            for item in reader:
                rows.append(
                    ShadowRow(
                        source=path,
                        length=int(item["length"]),
                        odd_steps=int(item["odd_steps"]),
                        cap_bits=int(item["cap_bits"]),
                        start=int(item["start"]),
                        floor=parse_float(item["floor"]),
                        green_loss=parse_float(item["green_loss"]),
                        centered_green=parse_float(item.get("centered_green_defect", "")),
                        centered_green_scaled_n=parse_float(item.get("centered_green_scaled_n", "")),
                        x_b_log2=parse_float(item.get("x_b_log2", "")),
                        centered_green_witness_to_ab=parse_float(item.get("centered_green_witness_to_ab_distance", "")),
                        centered_green_witness_to_shadow=parse_float(
                            item.get("centered_green_witness_to_shadow_distance", "")
                        ),
                        centered_green_witness_to_basin=parse_float(
                            item.get("centered_green_witness_to_basin_distance", "")
                        ),
                        centered_green_witness_shadow_basin_lambda=parse_float(
                            item.get("centered_green_witness_shadow_basin_lambda", "")
                        ),
                        centered_green_witness_ab_height=parse_float(item.get("centered_green_witness_ab_height", "")),
                        centered_green_witness_word_height=parse_float(
                            item.get("centered_green_witness_word_height", "")
                        ),
                        well_distance=parse_float(item["green_well_distance_fraction"]),
                        arc_sigma=parse_float(item["arc_sigma"]),
                        shadow_to_ab=parse_float(item["shadow_to_ab_distance"]),
                        active_to_basin=parse_float(item.get("active_to_shadow_basin_distance", "")),
                        basin_to_ab=parse_float(item.get("shadow_basin_to_ab_distance", "")),
                        offset_spread_over_x_log2=parse_float(item.get("offset_spread_over_x_log2", "")),
                        offset_spread_over_ab_floor_log2=parse_float(
                            item.get("offset_spread_over_ab_floor_log2", "")
                        ),
                        active_to_shadow=parse_float(item["active_to_shadow_distance"]),
                        active_to_combined=parse_float(item["active_to_combined_distance"]),
                        quotient_spread_bits=parse_float(item["quotient_spread_bits"]),
                        shadow_spread_bits=parse_float(item["shadow_spread_bits"]),
                        shadow_first_fraction=parse_float(item.get("shadow_first_fraction", "")),
                        shadow_last_fraction=parse_float(item.get("shadow_last_fraction", "")),
                        ab_first_fraction=parse_float(item.get("ab_first_fraction", "")),
                        active_well_in_suffix=item.get("active_well_in_suffix", "0") == "1",
                        suffix_min_word_height=parse_float(item.get("suffix_min_word_height", "")),
                        ridge_lambda_ge_1_9=parse_float(item.get("ridge_lambda_ge_1_9", "")),
                        ridge_word_height_ge_1_9=parse_float(item.get("ridge_word_height_ge_1_9", "")),
                    )
                )
    return tuple(rows)


def finite_rows(rows: tuple[ShadowRow, ...]) -> tuple[ShadowRow, ...]:
    """Return rows with finite proof-facing diagnostics."""
    return tuple(
        row
        for row in rows
        if all(
            isfinite(value)
            for value in (
                row.floor,
                row.green_loss,
                row.centered_green if isfinite(row.centered_green) else 0.0,
                row.centered_green_scaled_n if isfinite(row.centered_green_scaled_n) else 0.0,
                row.x_b_log2 if isfinite(row.x_b_log2) else 0.0,
                row.centered_green_witness_to_ab if isfinite(row.centered_green_witness_to_ab) else 0.0,
                row.centered_green_witness_to_shadow if isfinite(row.centered_green_witness_to_shadow) else 0.0,
                row.centered_green_witness_to_basin if isfinite(row.centered_green_witness_to_basin) else 0.0,
                row.centered_green_witness_shadow_basin_lambda
                if isfinite(row.centered_green_witness_shadow_basin_lambda)
                else 0.0,
                row.centered_green_witness_ab_height if isfinite(row.centered_green_witness_ab_height) else 0.0,
                row.centered_green_witness_word_height if isfinite(row.centered_green_witness_word_height) else 0.0,
                row.well_distance,
                row.arc_sigma,
                row.shadow_to_ab,
                row.active_to_basin if isfinite(row.active_to_basin) else row.active_to_shadow,
                row.basin_to_ab if isfinite(row.basin_to_ab) else row.shadow_to_ab,
                row.active_to_shadow,
                row.offset_spread_over_ab_floor_log2 if isfinite(row.offset_spread_over_ab_floor_log2) else 0.0,
                row.active_to_combined,
                row.quotient_spread_bits,
                row.shadow_spread_bits,
                row.suffix_min_word_height if isfinite(row.suffix_min_word_height) else 0.0,
                row.ridge_lambda_ge_1_9 if isfinite(row.ridge_lambda_ge_1_9) else 0.0,
                row.ridge_word_height_ge_1_9 if isfinite(row.ridge_word_height_ge_1_9) else 0.0,
            )
        )
    )


def quantile(values: tuple[float, ...], fraction: float) -> float:
    """Return nearest-rank quantile over finite values."""
    finite = tuple(sorted(value for value in values if isfinite(value)))
    if not finite:
        return float("nan")
    return finite[round(fraction * (len(finite) - 1))]


def profile(values: tuple[float, ...]) -> tuple[float, float, float, float, float]:
    """Return min/q50/q90/q99/top over finite values."""
    finite = tuple(value for value in values if isfinite(value))
    if not finite:
        return (float("nan"), float("nan"), float("nan"), float("nan"), float("nan"))
    return min(finite), median(finite), quantile(finite, 0.9), quantile(finite, 0.99), max(finite)


def fmt(value: float) -> str:
    """Format compact float."""
    return "-" if not isfinite(value) else f"{value:.3f}"


def fmt_profile(values: tuple[float, float, float, float, float]) -> str:
    """Format min/q50/q90/q99/top profile."""
    return "/".join(fmt(value) for value in values)


def best_counterexample(rows: tuple[ShadowRow, ...], *, min_shadow_separation: float) -> ShadowRow | None:
    """Return highest-floor row below the requested shadow separation."""
    counterexamples = tuple(row for row in rows if row.shadow_to_ab < min_shadow_separation)
    if not counterexamples:
        return None
    return max(counterexamples, key=lambda row: (row.floor, -row.green_loss, -row.active_to_shadow))


def print_group(
    *,
    label: str,
    rows: tuple[ShadowRow, ...],
    min_shadow_separation: float,
    max_active_shadow: float,
) -> None:
    """Print one gate group."""
    if not rows:
        print(f"| {label} | 0 | {' | '.join('-' for _ in range(20))} |")
        return
    bad_shadow = tuple(row for row in rows if row.shadow_to_ab < min_shadow_separation)
    bad_local = tuple(row for row in rows if row.active_to_shadow > max_active_shadow)
    best_bad = best_counterexample(rows, min_shadow_separation=min_shadow_separation)
    best_text = (
        "-"
        if best_bad is None
        else (
            f"`({best_bad.length},{best_bad.odd_steps})` B={best_bad.cap_bits} "
            f"start={best_bad.start} floor={fmt(best_bad.floor)}"
        )
    )
    active_to_basin_values = tuple(row.active_to_basin for row in rows if isfinite(row.active_to_basin))
    basin_to_ab_values = tuple(row.basin_to_ab for row in rows if isfinite(row.basin_to_ab))
    offset_scale_values = tuple(
        row.offset_spread_over_x_log2 for row in rows if isfinite(row.offset_spread_over_x_log2)
    )
    offset_ab_floor_values = tuple(
        row.offset_spread_over_ab_floor_log2 for row in rows if isfinite(row.offset_spread_over_ab_floor_log2)
    )
    centered_green_scaled_values = tuple(
        row.centered_green_scaled_n for row in rows if isfinite(row.centered_green_scaled_n)
    )
    x_b_values = tuple(row.x_b_log2 for row in rows if isfinite(row.x_b_log2))
    witness_to_ab_values = tuple(
        row.centered_green_witness_to_ab for row in rows if isfinite(row.centered_green_witness_to_ab)
    )
    witness_to_shadow_values = tuple(
        row.centered_green_witness_to_shadow for row in rows if isfinite(row.centered_green_witness_to_shadow)
    )
    witness_to_basin_values = tuple(
        row.centered_green_witness_to_basin for row in rows if isfinite(row.centered_green_witness_to_basin)
    )
    witness_basin_lambda_values = tuple(
        row.centered_green_witness_shadow_basin_lambda
        for row in rows
        if isfinite(row.centered_green_witness_shadow_basin_lambda)
    )
    witness_word_height_values = tuple(
        row.centered_green_witness_word_height for row in rows if isfinite(row.centered_green_witness_word_height)
    )
    witness_ab_height_values = tuple(
        row.centered_green_witness_ab_height for row in rows if isfinite(row.centered_green_witness_ab_height)
    )
    ridge_lambda_values = tuple(row.ridge_lambda_ge_1_9 for row in rows if isfinite(row.ridge_lambda_ge_1_9))
    ridge_word_height_values = tuple(
        row.ridge_word_height_ge_1_9 for row in rows if isfinite(row.ridge_word_height_ge_1_9)
    )
    suffix_min_values = tuple(row.suffix_min_word_height for row in rows if isfinite(row.suffix_min_word_height))
    ridge_excess_values = tuple(
        row.ridge_word_height_ge_1_9 - row.suffix_min_word_height
        for row in rows
        if isfinite(row.ridge_word_height_ge_1_9) and isfinite(row.suffix_min_word_height)
    )
    active_suffix_count = sum(row.active_well_in_suffix for row in rows)
    print(
        f"| {label} | {len(rows)} | {fmt_profile(profile(tuple(row.shadow_to_ab for row in rows)))} | "
        f"{fmt_profile(profile(tuple(row.active_to_shadow for row in rows)))} | "
        f"{fmt_profile(profile(active_to_basin_values))} | "
        f"{fmt_profile(profile(basin_to_ab_values))} | "
        f"{fmt_profile(profile(offset_scale_values))} | "
        f"{fmt_profile(profile(offset_ab_floor_values))} | "
        f"{fmt_profile(profile(centered_green_scaled_values))} | "
        f"{fmt_profile(profile(x_b_values))} | "
        f"{fmt_profile(profile(witness_to_ab_values))} | "
        f"{fmt_profile(profile(witness_to_shadow_values))} | "
        f"{fmt_profile(profile(witness_to_basin_values))} | "
        f"{fmt_profile(profile(witness_basin_lambda_values))} | "
        f"{fmt_profile(profile(witness_ab_height_values))} | "
        f"{fmt_profile(profile(witness_word_height_values))} | "
        f"{fmt_profile(profile(suffix_min_values))} | "
        f"{fmt_profile(profile(ridge_lambda_values))} | "
        f"{fmt_profile(profile(ridge_word_height_values))} | "
        f"{fmt_profile(profile(ridge_excess_values))} | "
        f"{fmt_profile(profile(tuple(row.well_distance for row in rows)))} | "
        f"{fmt_profile(profile(tuple(row.floor for row in rows)))} | "
        f"{fmt_profile(profile(tuple(row.green_loss for row in rows)))} | "
        f"{active_suffix_count} | {len(bad_shadow)} | {len(bad_local)} | {best_text} |"
    )


def main() -> None:
    """Run shadow phase-set separation analysis."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="+", type=Path)
    parser.add_argument("--parity-sigma-gate", type=float, default=1.2)
    parser.add_argument("--floor-gates", type=float, nargs="+", default=(0.1, 0.15, 0.2))
    parser.add_argument("--green-gates", type=float, nargs="+", default=(1.0, 1.5, 2.5, 3.0))
    parser.add_argument("--centered-green-c-gates", type=float, nargs="+", default=(0.5, 1.0, 2.0, 4.0))
    parser.add_argument("--min-shadow-separation", type=float, default=0.25)
    parser.add_argument("--max-active-shadow", type=float, default=0.25)
    args = parser.parse_args()

    rows = finite_rows(read_rows(tuple(args.csv)))
    low_sigma = tuple(row for row in rows if row.arc_sigma <= args.parity_sigma_gate)

    print("# Shadow Phase-Set Separation Analysis")
    print()
    print(f"Rows analyzed: `{len(rows)}`")
    print(f"Low-sigma rows: `{len(low_sigma)}`")
    print()
    print("Gates:")
    print()
    print(f"- arc sigma <= `{args.parity_sigma_gate}`")
    print(f"- shadow separation >= `{args.min_shadow_separation}`")
    print(f"- active-shadow distance <= `{args.max_active_shadow}`")
    print()
    print(
        "| group | count | shadow->AB min/q50/q90/q99/top | active->shadow min/q50/q90/q99/top | "
        "active->basin min/q50/q90/q99/top | basin->AB min/q50/q90/q99/top | "
        "log2 RH/XB min/q50/q90/q99/top | log2 RH/m_A min/q50/q90/q99/top | "
        "n*G_A^- min/q50/q90/q99/top | "
        "log2 X_B min/q50/q90/q99/top | G^- witness->AB min/q50/q90/q99/top | "
        "G^- witness->shadow min/q50/q90/q99/top | G^- witness->basin min/q50/q90/q99/top | "
        "G^- witness basin lambda min/q50/q90/q99/top | G^- witness AB height min/q50/q90/q99/top | "
        "G^- witness word height min/q50/q90/q99/top | "
        "suffix min height min/q50/q90/q99/top | "
        "ridge lambda h_A>=1.9m_A min/q50/q90/q99/top | "
        "ridge word height h_A>=1.9m_A min/q50/q90/q99/top | "
        "ridge excess tau_R min/q50/q90/q99/top | "
        "well dist min/q50/q90/q99/top | "
        "floor min/q50/q90/q99/top | Green min/q50/q90/q99/top | "
        "active well in suffix | shadow sep fails | localization fails | best shadow-sep counterexample |"
    )
    print(
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"
    )
    print_group(
        label="all",
        rows=rows,
        min_shadow_separation=args.min_shadow_separation,
        max_active_shadow=args.max_active_shadow,
    )
    print_group(
        label="low sigma",
        rows=low_sigma,
        min_shadow_separation=args.min_shadow_separation,
        max_active_shadow=args.max_active_shadow,
    )
    for floor_gate in args.floor_gates:
        selected = tuple(row for row in low_sigma if row.floor >= floor_gate)
        print_group(
            label=f"low sigma + floor>={floor_gate:g}",
            rows=selected,
            min_shadow_separation=args.min_shadow_separation,
            max_active_shadow=args.max_active_shadow,
        )
    for floor_gate in args.floor_gates:
        for green_gate in args.green_gates:
            selected = tuple(row for row in low_sigma if row.floor >= floor_gate and row.green_loss <= green_gate)
            print_group(
                label=f"low sigma + floor>={floor_gate:g} + Green<={green_gate:g}",
                rows=selected,
                min_shadow_separation=args.min_shadow_separation,
                max_active_shadow=args.max_active_shadow,
            )
    for floor_gate in args.floor_gates:
        for c_gate in args.centered_green_c_gates:
            selected = tuple(
                row
                for row in low_sigma
                if row.floor >= floor_gate
                and isfinite(row.centered_green_scaled_n)
                and row.centered_green_scaled_n <= c_gate
            )
            print_group(
                label=f"low sigma + floor>={floor_gate:g} + nG^-<={c_gate:g}",
                rows=selected,
                min_shadow_separation=args.min_shadow_separation,
                max_active_shadow=args.max_active_shadow,
            )


if __name__ == "__main__":
    main()
