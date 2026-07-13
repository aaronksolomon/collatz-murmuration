#!/usr/bin/env python3
"""Probe the proposed diagonal terminal-full N=2 family.

The candidate family is

    g^(4 ell) = (0,1,2,0,(2,0)^(ell-2) | 2,1,0,2,(0,2)^(ell-2)),

for ell >= 2.  It lies on the diagonal row (u,z)=(4 ell,4 ell).
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from datetime import date
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import (  # noqa: E402
    build_record,
    nearest_period_signature,
)

CSV_FIELDS = [
    "ell",
    "k",
    "u",
    "z",
    "accepted",
    "primitive",
    "nearest_period",
    "nearest_period_distance",
    "g",
    "first_half",
    "second_half",
    "half_difference",
    "q",
    "r",
    "tau",
    "m",
    "N",
    "H_num",
    "H_den",
    "theta",
    "G_theta",
    "zero_theta_weight",
    "D0",
    "sigma_G",
    "k_sigma_G",
    "k2_sigma_G",
    "exact_margin",
    "M0",
    "M1",
    "M2",
    "terminal_full_all_active",
    "is_binary_E",
    "E_max",
    "delta_path",
    "E_path",
    "zero_set",
    "active_set",
    "zero_returns",
    "support_coefficients",
    "support_polynomial",
    "branch_label",
]


def candidate_word(ell: int) -> tuple[int, ...]:
    if ell < 2:
        raise ValueError("ell must be at least 2")
    first = [0, 1, 2, 0]
    second = [2, 1, 0, 2]
    for _ in range(ell - 2):
        first.extend([2, 0])
        second.extend([0, 2])
    return tuple(first + second)


def _json(value: object) -> str:
    return json.dumps(value)


def _support_coefficients(active_set: tuple[int, ...], zero_set: tuple[int, ...], k: int) -> list[int]:
    coeffs = [0] * k
    for index in active_set:
        coeffs[index] += 1
    for index in zero_set:
        coeffs[index] -= 2
    return coeffs


def _support_polynomial(coeffs: list[int]) -> str:
    terms: list[str] = []
    for exponent, coeff in enumerate(coeffs):
        if coeff == 0:
            continue
        variable = "1" if exponent == 0 else ("X" if exponent == 1 else f"X^{exponent}")
        if coeff == 1:
            terms.append(variable)
        elif coeff == -1:
            terms.append(f"-{variable}")
        else:
            terms.append(f"{coeff}*{variable}")
    return "0" if not terms else " + ".join(terms).replace("+ -", "- ")


def _moments(active_set: tuple[int, ...], zero_set: tuple[int, ...]) -> tuple[int, int, int]:
    return tuple(
        sum(t**order for t in active_set) - 2 * sum(t**order for t in zero_set)
        for order in range(3)
    )


def _h_fraction(record) -> tuple[int, int]:
    length = (record.r - record.q) % record.u
    if length == 0:
        length = record.u
    gap_sum = sum(record.g[(record.q + offset) % record.u] for offset in range(length))
    numerator = gap_sum * record.u - length * record.z
    denominator = record.u
    gcd_value = math.gcd(abs(numerator), denominator)
    return numerator // gcd_value, denominator // gcd_value


def _branch_label(record) -> str:
    labels: list[str] = []
    if record.terminal_full_all_active:
        labels.append("terminal_full")
    if record.is_binary_e:
        labels.append("binary_E")
    if record.orbit_constant_spread == 0:
        labels.append("constant_orbit_constants")
    if record.nearest_period_distance == 0:
        labels.append("imprimitive")
    return "+".join(labels) if labels else "mixed_general"


def _row_for_ell(ell: int) -> dict[str, object]:
    g = candidate_word(ell)
    k = len(g)
    period, distance = nearest_period_signature(g)
    primitive = period is None or distance != 0
    first = g[: k // 2]
    second = g[k // 2 :]
    base = {
        "ell": ell,
        "k": k,
        "u": k,
        "z": sum(g),
        "accepted": False,
        "primitive": primitive,
        "nearest_period": "" if period is None else period,
        "nearest_period_distance": "" if distance is None else distance,
        "g": _json(g),
        "first_half": _json(first),
        "second_half": _json(second),
        "half_difference": _json([a - b for a, b in zip(first, second, strict=True)]),
    }
    record = build_record(source="diagonal_terminal_family", mode="template", ordinal=ell, attempts=ell, g=g)
    if record is None:
        return {
            **base,
            **{field: "" for field in CSV_FIELDS if field not in base},
        }

    zero_theta_weight = sum(record.theta**zero for zero in record.zero_set)
    sigma_g = record.geo_margin / (2.0 * zero_theta_weight) if zero_theta_weight else math.inf
    h_num, h_den = _h_fraction(record)
    moments = _moments(record.active_set, record.zero_set)
    coeffs = _support_coefficients(record.active_set, record.zero_set, k)
    return {
        **base,
        "accepted": True,
        "q": record.q,
        "r": record.r,
        "tau": record.tau,
        "m": record.tau_gcd,
        "N": record.u // record.tau_gcd,
        "H_num": h_num,
        "H_den": h_den,
        "theta": f"{record.theta:.17g}",
        "G_theta": f"{record.geo_margin:.17g}",
        "zero_theta_weight": f"{zero_theta_weight:.17g}",
        "D0": f"{2.0 * zero_theta_weight:.17g}",
        "sigma_G": f"{sigma_g:.17g}",
        "k_sigma_G": f"{k * sigma_g:.17g}",
        "k2_sigma_G": f"{k * k * sigma_g:.17g}",
        "exact_margin": f"{record.exact_margin:.17g}",
        "M0": moments[0],
        "M1": moments[1],
        "M2": moments[2],
        "terminal_full_all_active": record.terminal_full_all_active,
        "is_binary_E": record.is_binary_e,
        "E_max": record.e_max,
        "delta_path": _json(record.delta_path),
        "E_path": _json(record.e_cumulative),
        "zero_set": _json(record.zero_set),
        "active_set": _json(record.active_set),
        "zero_returns": _json(record.zero_returns),
        "support_coefficients": _json(coeffs),
        "support_polynomial": _support_polynomial(coeffs),
        "branch_label": _branch_label(record),
    }


def _write_summary(
    *,
    path: Path,
    csv_path: Path,
    args: argparse.Namespace,
    elapsed: float,
    rows: list[dict[str, object]],
) -> None:
    accepted = [row for row in rows if row["accepted"]]
    failures = [
        row
        for row in accepted
        if not (
            row["primitive"]
            and row["terminal_full_all_active"]
            and row["is_binary_E"]
            and row["N"] == 2
            and row["H_num"] == 1
            and row["H_den"] == 1
            and float(str(row["G_theta"])) > 0.0
        )
    ]
    lines = [
        "# Diagonal Terminal-Full Candidate Family Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- min_ell: `{args.min_ell}`",
        f"- max_ell: `{args.max_ell}`",
        f"- rows tested: `{len(rows)}`",
        f"- accepted rows: `{len(accepted)}`",
        f"- structural failures among accepted: `{len(failures)}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- CSV: `{csv_path}`",
        "",
        "## Family Rows",
        "",
        "| ell | k | accepted | primitive | branch | N | m | H | G(theta) | "
        "sigma_G | k*sigma | k^2*sigma | M0 | M1 | g |",
        "|---:|---:|---|---|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---|",
    ]
    for row in rows:
        h_value = "" if row.get("H_num", "") == "" else f"{row['H_num']}/{row['H_den']}"
        lines.append(
            f"| {row['ell']} | {row['k']} | {row['accepted']} | {row['primitive']} | "
            f"{row.get('branch_label', '')} | {row.get('N', '')} | {row.get('m', '')} | "
            f"{h_value} | {row.get('G_theta', '')} | {row.get('sigma_G', '')} | "
            f"{row.get('k_sigma_G', '')} | {row.get('k2_sigma_G', '')} | "
            f"{row.get('M0', '')} | {row.get('M1', '')} | `{row['g']}` |"
        )
    if failures:
        lines.extend(["", "## Structural Failures", ""])
        for row in failures:
            lines.append(f"- ell `{row['ell']}`, k `{row['k']}`, branch `{row.get('branch_label', '')}`")
    path.write_text("\n".join(lines) + "\n")


def run_probe(args: argparse.Namespace, output: TextIO | None = None) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    rows: list[dict[str, object]] = []
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        for ell in range(args.min_ell, args.max_ell + 1):
            row = _row_for_ell(ell)
            rows.append(row)
            writer.writerow(row)
            handle.flush()
            print(
                f"ROW ell={ell} k={row['k']} accepted={row['accepted']} "
                f"branch={row.get('branch_label', '')} sigma_G={row.get('sigma_G', '')}",
                file=output,
                flush=True,
            )
    elapsed = time.monotonic() - start
    _write_summary(path=args.output_md, csv_path=args.output_csv, args=args, elapsed=elapsed, rows=rows)
    print("=" * 72, file=output, flush=True)
    print(f"Rows tested:     {len(rows)}", file=output, flush=True)
    print(f"Elapsed seconds: {elapsed:.3f}", file=output, flush=True)
    print(f"Wrote CSV:       {args.output_csv}", file=output, flush=True)
    print(f"Wrote markdown:  {args.output_md}", file=output, flush=True)


def _parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-ell", type=int, default=2)
    parser.add_argument("--max-ell", type=int, default=40)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/diagonal_terminal_family_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/diagonal_terminal_family_{today}.md"),
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    print(
        f"Diagonal terminal family probe: min_ell={args.min_ell} max_ell={args.max_ell}",
        flush=True,
    )
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    run_probe(args)


if __name__ == "__main__":
    main()
