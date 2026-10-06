#!/usr/bin/env python3
"""Classify near-extremal diagonal binary-E rho local-ladder records.

The probe restricts to diagonal rows ``(u,z)=(k,k)``.  These rows have
``lambda=4/3`` and ``theta=(4/3)^(1/k)``, making the support polynomial

    P_g(X) = sum_{Delta_t>=2} X^t - 2 sum_{Delta_t=0, 0<t<u} X^t

a cleaner object to compare across scale.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import time
from collections import Counter
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import build_record  # noqa: E402
from tools.probe_local_ladder_chain_charging import all_necklaces, balanced_canonical  # noqa: E402

CSV_FIELDS = [
    "case_id",
    "k",
    "u",
    "z",
    "n",
    "ordinal",
    "rank_in_k",
    "canonical_class",
    "g",
    "g_reversal_canonical",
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
    "sigma_G",
    "k_sigma_G",
    "k2_sigma_G",
    "exact_margin",
    "M0",
    "M1",
    "M2",
    "cancellation_order_cap",
    "branch_label",
    "is_binary_E",
    "terminal_full_all_active",
    "E_max",
    "delta_path",
    "E_path",
    "zero_set",
    "active_set",
    "neutral_set",
    "zero_returns",
    "support_coefficients",
    "support_polynomial",
    "mod_3Xk_minus_4_representative",
    "ordinary_active_centroid",
    "ordinary_zero_centroid",
    "ordinary_active_minus_zero_centroid",
    "theta_active_centroid",
    "theta_zero_centroid",
    "theta_active_minus_zero_centroid",
    "active_count",
    "zero_count",
    "min_active_after_zero_displacement",
    "mean_active_after_zero_displacement",
    "max_active_after_zero_displacement",
    "normalized_mean_displacement",
    "nearest_period",
    "nearest_period_distance",
    "orbit_base_constants",
    "orbit_constant_spread",
]


@dataclass(frozen=True)
class DiagonalRecord:
    row: dict[str, object]
    sigma_g: float
    exact_margin: float


def _json(value: object) -> str:
    return json.dumps(value)


def _rotations(g: tuple[int, ...]) -> list[tuple[int, ...]]:
    return [tuple(g[index:] + g[:index]) for index in range(len(g))]


def _canonical_reversal(g: tuple[int, ...]) -> tuple[int, ...]:
    reversed_g = tuple(reversed(g))
    return min(_rotations(g) + _rotations(reversed_g))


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
    if not terms:
        return "0"
    text = " + ".join(terms)
    return text.replace("+ -", "- ")


def _moments(active_set: tuple[int, ...], zero_set: tuple[int, ...], cap: int) -> list[int]:
    return [
        sum(t**order for t in active_set) - 2 * sum(t**order for t in zero_set)
        for order in range(cap + 1)
    ]


def _cancellation_order(moments: list[int]) -> str:
    for order, value in enumerate(moments):
        if value != 0:
            return str(order)
    return f">{len(moments) - 1}"


def _centroid(indices: tuple[int, ...], base: float = 1.0) -> float | None:
    if not indices:
        return None
    weights = [base**index for index in indices]
    total = sum(weights)
    if total == 0.0:
        return None
    return sum(index * weight for index, weight in zip(indices, weights, strict=True)) / total


def _format_float(value: float | None) -> str:
    return "" if value is None else f"{value:.17g}"


def _forward_displacement(start: int, targets: tuple[int, ...], k: int) -> int | None:
    if not targets:
        return None
    return min((target - start) % k or k for target in targets)


def _h_fraction(record) -> tuple[int, int]:
    if record.tau == 0:
        return 0, 1
    length = (record.r - record.q) % record.u
    if length == 0:
        length = record.u
    gap_sum = sum(record.g[(record.q + offset) % record.u] for offset in range(length))
    numerator = gap_sum * record.u - length * record.z
    denominator = record.u
    gcd_value = math.gcd(abs(numerator), denominator)
    return numerator // gcd_value, denominator // gcd_value


def _make_row(case_id: int, k: int, ordinal: int, rank: int, record) -> DiagonalRecord:
    coeffs = _support_coefficients(record.active_set, record.zero_set, k)
    moments = _moments(record.active_set, record.zero_set, 6)
    zero_theta_weight = sum(record.theta**zero for zero in record.zero_set)
    sigma_g = record.geo_margin / (2.0 * zero_theta_weight) if zero_theta_weight else math.inf
    ordinary_active_centroid = _centroid(record.active_set)
    ordinary_zero_centroid = _centroid(record.zero_set)
    theta_active_centroid = _centroid(record.active_set, record.theta)
    theta_zero_centroid = _centroid(record.zero_set, record.theta)
    displacements = [
        value
        for zero in record.zero_set
        if (value := _forward_displacement(zero, record.active_set, k)) is not None
    ]
    h_num, h_den = _h_fraction(record)
    row = {
        "case_id": case_id,
        "k": k,
        "u": record.u,
        "z": record.z,
        "n": record.u + record.z,
        "ordinal": ordinal,
        "rank_in_k": rank,
        "canonical_class": _json(_canonical_reversal(record.g)),
        "g": _json(record.g),
        "g_reversal_canonical": _json(_canonical_reversal(record.g)),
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
        "sigma_G": f"{sigma_g:.17g}",
        "k_sigma_G": f"{k * sigma_g:.17g}",
        "k2_sigma_G": f"{k * k * sigma_g:.17g}",
        "exact_margin": f"{record.exact_margin:.17g}",
        "M0": moments[0],
        "M1": moments[1],
        "M2": moments[2],
        "cancellation_order_cap": _cancellation_order(moments),
        "branch_label": _branch_label(record),
        "is_binary_E": record.is_binary_e,
        "terminal_full_all_active": record.terminal_full_all_active,
        "E_max": record.e_max,
        "delta_path": _json(record.delta_path),
        "E_path": _json(record.e_cumulative),
        "zero_set": _json(record.zero_set),
        "active_set": _json(record.active_set),
        "neutral_set": _json(record.neutral_set),
        "zero_returns": _json(record.zero_returns),
        "support_coefficients": _json(coeffs),
        "support_polynomial": _support_polynomial(coeffs),
        "mod_3Xk_minus_4_representative": _support_polynomial(coeffs),
        "ordinary_active_centroid": _format_float(ordinary_active_centroid),
        "ordinary_zero_centroid": _format_float(ordinary_zero_centroid),
        "ordinary_active_minus_zero_centroid": _format_float(
            None
            if ordinary_active_centroid is None or ordinary_zero_centroid is None
            else ordinary_active_centroid - ordinary_zero_centroid
        ),
        "theta_active_centroid": _format_float(theta_active_centroid),
        "theta_zero_centroid": _format_float(theta_zero_centroid),
        "theta_active_minus_zero_centroid": _format_float(
            None
            if theta_active_centroid is None or theta_zero_centroid is None
            else theta_active_centroid - theta_zero_centroid
        ),
        "active_count": len(record.active_set),
        "zero_count": len(record.zero_set),
        "min_active_after_zero_displacement": min(displacements) if displacements else "",
        "mean_active_after_zero_displacement": _format_float(
            None if not displacements else sum(displacements) / len(displacements)
        ),
        "max_active_after_zero_displacement": max(displacements) if displacements else "",
        "normalized_mean_displacement": _format_float(
            None if not displacements else sum(displacements) / (len(displacements) * k)
        ),
        "nearest_period": "" if record.nearest_period is None else record.nearest_period,
        "nearest_period_distance": (
            "" if record.nearest_period_distance is None else record.nearest_period_distance
        ),
        "orbit_base_constants": _json(record.orbit_base_constants),
        "orbit_constant_spread": record.orbit_constant_spread,
    }
    return DiagonalRecord(row=row, sigma_g=sigma_g, exact_margin=record.exact_margin)


def _scan_k(
    k: int,
    top_per_k: int,
    output: TextIO | None,
    heartbeat_seconds: float,
) -> tuple[int, list[DiagonalRecord]]:
    balanced = balanced_canonical(k, k)
    scanned = 0
    kept_by_class: dict[str, DiagonalRecord] = {}
    start = time.monotonic()
    last = start
    for ordinal, g in enumerate(all_necklaces(k, k), start=1):
        if g == balanced:
            continue
        scanned += 1
        record = build_record(source="diagonal", mode="exact", ordinal=ordinal, attempts=ordinal, g=g)
        if record is None or not record.is_binary_e:
            now = time.monotonic()
            if now - last >= heartbeat_seconds:
                best = min((item.sigma_g for item in kept_by_class.values()), default=math.inf)
                print(
                    f"PROGRESS k={k} scanned={scanned} kept={len(kept_by_class)} "
                    f"elapsed={now - start:.2f}s best_sigma_G={best:.6g}",
                    file=output,
                    flush=True,
                )
                last = now
            continue
        item = _make_row(0, k, ordinal, 0, record)
        key = str(item.row["canonical_class"])
        previous = kept_by_class.get(key)
        if previous is None or (item.sigma_g, item.exact_margin) < (previous.sigma_g, previous.exact_margin):
            kept_by_class[key] = item
        if len(kept_by_class) > top_per_k * 4:
            best_items = sorted(kept_by_class.values(), key=lambda row: (row.sigma_g, row.exact_margin))[:top_per_k]
            kept_by_class = {str(item.row["canonical_class"]): item for item in best_items}
        now = time.monotonic()
        if now - last >= heartbeat_seconds:
            best = min((entry.sigma_g for entry in kept_by_class.values()), default=math.inf)
            print(
                f"PROGRESS k={k} scanned={scanned} kept={len(kept_by_class)} "
                f"elapsed={now - start:.2f}s best_sigma_G={best:.6g}",
                file=output,
                flush=True,
            )
            last = now
    best_items = sorted(kept_by_class.values(), key=lambda row: (row.sigma_g, row.exact_margin))[:top_per_k]
    return scanned, best_items


def _write_summary(
    *,
    path: Path,
    csv_path: Path,
    args: argparse.Namespace,
    elapsed: float,
    scanned_total: int,
    records: list[DiagonalRecord],
    scanned_by_k: dict[int, int],
) -> None:
    rows = sorted(records, key=lambda item: (int(item.row["k"]), int(item.row["rank_in_k"])))
    best_rows = sorted(records, key=lambda item: (item.sigma_g, item.exact_margin))
    branch_counts = Counter(str(item.row["branch_label"]) for item in records)
    lines = [
        "# Diagonal Binary-E Near-Extremizer Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- min_k: `{args.min_k}`",
        f"- max_k: `{args.max_k}`",
        f"- top_per_k: `{args.top_per_k}`",
        f"- scanned necklaces: `{scanned_total}`",
        f"- retained records: `{len(records)}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- CSV: `{csv_path}`",
        "",
        "## Summary",
        "",
        f"- branch counts: `{dict(sorted(branch_counts.items()))}`",
        "",
        "## Best By `k`",
        "",
        "| k | scanned | sigma_G | k*sigma | k^2*sigma | branch | N | m | M0 | M1 | support | g |",
        "|---:|---:|---:|---:|---:|---|---:|---:|---:|---:|---|---|",
    ]
    for k in range(args.min_k, args.max_k + 1):
        candidates = [item for item in rows if int(item.row["k"]) == k]
        if not candidates:
            lines.append(f"| {k} | {scanned_by_k.get(k, 0)} | - | - | - | - | - | - | - | - | - | - |")
            continue
        row = candidates[0].row
        lines.append(
            f"| {k} | {scanned_by_k.get(k, 0)} | {row['sigma_G']} | {row['k_sigma_G']} | "
            f"{row['k2_sigma_G']} | {row['branch_label']} | {row['N']} | {row['m']} | "
            f"{row['M0']} | {row['M1']} | `{row['support_polynomial']}` | `{row['g']}` |"
        )
    lines.extend(
        [
            "",
            "## Global Best Retained Records",
            "",
            "| rank | k | sigma_G | G(theta) | branch | N | m | displacement/k | polynomial | g |",
            "|---:|---:|---:|---:|---|---:|---:|---:|---|---|",
        ]
    )
    for rank, item in enumerate(best_rows[: args.report_top], start=1):
        row = item.row
        lines.append(
            f"| {rank} | {row['k']} | {row['sigma_G']} | {row['G_theta']} | "
            f"{row['branch_label']} | {row['N']} | {row['m']} | "
            f"{row['normalized_mean_displacement']} | `{row['support_polynomial']}` | `{row['g']}` |"
        )
    path.write_text("\n".join(lines) + "\n")


def run_probe(args: argparse.Namespace, output: TextIO | None = None) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    records: list[DiagonalRecord] = []
    scanned_total = 0
    scanned_by_k: dict[int, int] = {}
    case_id = 0
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        for k in range(args.min_k, args.max_k + 1):
            scanned, best_items = _scan_k(k, args.top_per_k, output, args.heartbeat_seconds)
            scanned_by_k[k] = scanned
            scanned_total += scanned
            for rank, item in enumerate(best_items, start=1):
                case_id += 1
                row = dict(item.row)
                row["case_id"] = case_id
                row["rank_in_k"] = rank
                records.append(DiagonalRecord(row=row, sigma_g=item.sigma_g, exact_margin=item.exact_margin))
                writer.writerow(row)
                handle.flush()
            best = min((item.sigma_g for item in best_items), default=math.inf)
            print(
                f"DONE k={k} scanned={scanned} retained={len(best_items)} best_sigma_G={best:.6g}",
                file=output,
                flush=True,
            )
    elapsed = time.monotonic() - start
    _write_summary(
        path=args.output_md,
        csv_path=args.output_csv,
        args=args,
        elapsed=elapsed,
        scanned_total=scanned_total,
        records=records,
        scanned_by_k=scanned_by_k,
    )
    print("=" * 72, file=output, flush=True)
    print(f"Scanned necklaces: {scanned_total}", file=output, flush=True)
    print(f"Retained records:  {len(records)}", file=output, flush=True)
    print(f"Elapsed seconds:   {elapsed:.3f}", file=output, flush=True)
    print(f"Wrote CSV:         {args.output_csv}", file=output, flush=True)
    print(f"Wrote markdown:    {args.output_md}", file=output, flush=True)


def _parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-k", type=int, default=4)
    parser.add_argument("--max-k", type=int, default=12)
    parser.add_argument("--top-per-k", type=int, default=20)
    parser.add_argument("--report-top", type=int, default=50)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/diagonal_binary_e_extremizers_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/diagonal_binary_e_extremizers_{today}.md"),
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    print(
        f"Diagonal binary-E extremizer probe: min_k={args.min_k} max_k={args.max_k} "
        f"top_per_k={args.top_per_k}",
        flush=True,
    )
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    run_probe(args)


if __name__ == "__main__":
    main()
