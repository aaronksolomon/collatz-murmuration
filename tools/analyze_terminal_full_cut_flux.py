#!/usr/bin/env python3
"""Compute transverse cut-flux profiles for terminal-full ladder columns."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from datetime import date
from pathlib import Path

CSV_FIELDS = [
    "source_stage",
    "u",
    "z",
    "m",
    "N",
    "tau",
    "canonical_g",
    "zeta",
    "column_words",
    "carry_mode",
    "D",
    "cut_fluxes",
    "flux_min",
    "flux_max",
    "flux_range",
    "flux_total_variation",
    "flux_support_size",
    "flux_l1",
    "flux_sign_changes_total",
    "max_profile_sign_changes",
    "flux_l1_per_support",
    "nonzero_cut_count",
    "cut_profiles_periodic",
    "best_cut",
    "best_cut_profile",
    "best_cut_l1",
]


def _least_period(values: tuple[int, ...]) -> int:
    n = len(values)
    for period in range(1, n):
        if n % period == 0 and all(values[index] == values[index % period] for index in range(n)):
            return period
    return n


def _aligned_columns(g: list[int], tau: int, m: int, n: int, zeta: list[int]) -> list[list[int]]:
    columns: list[list[int]] = []
    for residue in range(m):
        columns.append([g[(residue + ((k + zeta[residue]) % n) * tau) % (m * n)] for k in range(n)])
    return columns


def _carry_values(zeta: list[int], n: int, mode: str) -> list[int]:
    if mode == "none":
        return [0] * len(zeta)
    if mode == "phase_delta":
        return [(zeta[(index + 1) % len(zeta)] - zeta[index]) % n for index in range(len(zeta))]
    if mode == "negative_phase_delta":
        return [(zeta[index] - zeta[(index + 1) % len(zeta)]) % n for index in range(len(zeta))]
    raise ValueError(f"unknown carry mode: {mode}")


def _difference_rows(columns: list[list[int]], carries: list[int]) -> list[list[int]]:
    m = len(columns)
    n = len(columns[0])
    return [
        [columns[(s + 1) % m][(k + carries[s]) % n] - columns[s][k] for k in range(n)]
        for s in range(m)
    ]


def _cut_fluxes(d_rows: list[list[int]]) -> list[list[int]]:
    m = len(d_rows)
    n = len(d_rows[0])
    fluxes: list[list[int]] = []
    running = [0] * n
    for r in range(1, m + 1):
        previous = d_rows[r - 1]
        running = [running[k] + previous[k] for k in range(n)]
        fluxes.append(list(running))
    return fluxes


def _features(fluxes: list[list[int]]) -> dict[str, object]:
    flat = [value for profile in fluxes for value in profile]
    flux_l1 = sum(abs(value) for value in flat)
    sign_changes_by_profile = [_sign_changes(profile) for profile in fluxes]
    nonzero_profiles = [(index, profile) for index, profile in enumerate(fluxes, start=1) if any(profile)]
    best_cut, best_profile = max(
        nonzero_profiles or [(0, [0] * len(fluxes[0]))],
        key=lambda item: (sum(abs(value) for value in item[1]), -item[0]),
    )
    profiles_periodic = (
        all(_least_period(tuple(profile)) < len(profile) for _index, profile in nonzero_profiles)
        if nonzero_profiles
        else True
    )
    return {
        "flux_min": min(flat),
        "flux_max": max(flat),
        "flux_range": max(flat) - min(flat),
        "flux_total_variation": flux_l1,
        "flux_support_size": sum(value != 0 for value in flat),
        "flux_l1": flux_l1,
        "flux_sign_changes_total": sum(sign_changes_by_profile),
        "max_profile_sign_changes": max(sign_changes_by_profile, default=0),
        "flux_l1_per_support": _ratio_string(flux_l1, sum(value != 0 for value in flat)),
        "nonzero_cut_count": len(nonzero_profiles),
        "cut_profiles_periodic": profiles_periodic,
        "best_cut": best_cut,
        "best_cut_profile": json.dumps(best_profile),
        "best_cut_l1": sum(abs(value) for value in best_profile),
    }


def _sign(value: int) -> int:
    if value < 0:
        return -1
    if value > 0:
        return 1
    return 0


def _sign_changes(values: list[int]) -> int:
    signs = [_sign(value) for value in values if value != 0]
    if len(signs) <= 1:
        return 0
    return sum(1 for index, value in enumerate(signs) if value != signs[(index + 1) % len(signs)])


def _ratio_string(numerator: int, denominator: int) -> str:
    if denominator == 0:
        return ""
    if numerator % denominator == 0:
        return str(numerator // denominator)
    return f"{numerator}/{denominator}"


def _rows_for_source(row: dict[str, str]) -> list[dict[str, object]]:
    g = json.loads(row["canonical_g"])
    zeta = json.loads(row["zeta"])
    if any(value == "" for value in zeta):
        return []
    m = int(row["m"])
    n = int(row["N"])
    tau = int(row["tau"])
    columns = _aligned_columns(g, tau, m, n, [int(value) for value in zeta])
    output_rows: list[dict[str, object]] = []
    for mode in ("none", "phase_delta", "negative_phase_delta"):
        carries = _carry_values([int(value) for value in zeta], n, mode)
        d_rows = _difference_rows(columns, carries)
        fluxes = _cut_fluxes(d_rows)
        output_rows.append(
            {
                "source_stage": row["source_stage"],
                "u": row["u"],
                "z": row["z"],
                "m": m,
                "N": n,
                "tau": tau,
                "canonical_g": row["canonical_g"],
                "zeta": row["zeta"],
                "column_words": json.dumps(columns),
                "carry_mode": mode,
                "D": json.dumps(d_rows),
                "cut_fluxes": json.dumps(fluxes),
                **_features(fluxes),
            }
        )
    return output_rows


def _write_summary(output_md: Path, output_csv: Path, input_csv: Path, rows: list[dict[str, object]]) -> None:
    mode_counts = Counter((str(row["source_stage"]), str(row["carry_mode"])) for row in rows)
    range_counts = Counter((str(row["source_stage"]), str(row["carry_mode"]), str(row["flux_range"])) for row in rows)
    lines = [
        "# Terminal-Full Transverse Cut-Flux Diagnostics",
        "",
        f"Generated: {date.today()}",
        "",
        f"- input CSV: `{input_csv}`",
        f"- output CSV: `{output_csv}`",
        f"- rows written: `{len(rows)}`",
        "",
        "## Mode Counts",
        "",
        "```text",
        *[f"{key}: {mode_counts[key]}" for key in sorted(mode_counts)],
        "```",
        "",
        "## Flux Range Counts",
        "",
        "```text",
        *[f"{key}: {range_counts[key]}" for key in sorted(range_counts)],
        "```",
    ]
    output_md.write_text("\n".join(lines) + "\n")


def run(args: argparse.Namespace) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    rows: list[dict[str, object]] = []
    with args.input_csv.open(newline="") as input_handle, args.output_csv.open("w", newline="") as output_handle:
        reader = csv.DictReader(input_handle)
        writer = csv.DictWriter(output_handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        output_handle.flush()
        for source_index, source_row in enumerate(reader, start=1):
            for output_row in _rows_for_source(source_row):
                rows.append(output_row)
                writer.writerow(output_row)
            output_handle.flush()
            if source_index % args.progress_interval == 0:
                print(f"PROGRESS input_rows={source_index} output_rows={len(rows)}", flush=True)
    _write_summary(args.output_md, args.output_csv, args.input_csv, rows)
    print(f"rows={len(rows)}")
    print(f"wrote_csv={args.output_csv}")
    print(f"wrote_md={args.output_md}")


def parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-csv",
        type=Path,
        default=Path("working_data/terminal_full_phase_slips_sample_m8_N12_20260711.csv"),
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/terminal_full_cut_flux_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/terminal_full_cut_flux_{today}.md"),
    )
    parser.add_argument("--progress-interval", type=int, default=10)
    return parser.parse_args()


def main() -> None:
    run(parse_args())


if __name__ == "__main__":
    main()
