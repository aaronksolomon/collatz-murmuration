#!/usr/bin/env python3
"""Collect canonical weighted-gluing signatures for rho local-ladder records."""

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

from tools.probe_aperiodic_geo_near_failures import build_record, iter_exhaustive  # noqa: E402
from tools.probe_local_ladder_barrier_coords import audit_necklace  # noqa: E402
from tools.probe_return_equality_matrix import build_equality_record  # noqa: E402

CSV_FIELDS = [
    "case_id",
    "source",
    "mode",
    "ordinal",
    "u",
    "z",
    "n",
    "g",
    "q",
    "r",
    "tau",
    "m",
    "N",
    "H_num",
    "H_den",
    "theta",
    "G_theta",
    "G_at_1",
    "G_derivative_at_1",
    "moment_cap",
    "M0",
    "M1",
    "M2",
    "M3",
    "M4",
    "M5",
    "M6",
    "cancellation_order_cap",
    "first_nonzero_moment_order",
    "first_nonzero_moment",
    "zero_theta_weight",
    "active_theta_weight",
    "ordinary_active_centroid",
    "ordinary_zero_centroid",
    "ordinary_active_minus_zero_centroid",
    "theta_active_centroid",
    "theta_zero_centroid",
    "theta_active_minus_zero_centroid",
    "sigma_G",
    "exact_margin",
    "sigma_A",
    "transport_beta_min",
    "transport_beta_sum",
    "transport_beta_l1",
    "transport_beta_count",
    "transport_beta_min_over_TZ",
    "transport_beta_sum_over_TZ",
    "transport_beta_profile",
    "transport_failures",
    "terminal_full_all_active",
    "is_binary_E",
    "E_max",
    "delta_path",
    "zero_returns",
    "zero_set",
    "active_set",
    "neutral_set",
    "active_corridors",
    "active_intervals",
    "corridor_lengths",
    "corridor_occupancies",
    "contact_rank",
    "contact_augmented_rank",
    "contact_predicted_rank",
    "contact_defect",
    "contact_rank_matches_prediction",
    "stabilizer_size",
    "least_stabilizer",
    "one_zero_per_orbit",
    "zero_transversal_zeta",
    "signed_event_displacements",
    "column_carries",
    "winding",
    "baseline_orbit_constants",
    "baseline_range",
    "orbit_constant_spread",
    "nearest_period",
    "nearest_period_distance",
    "branch_label",
]


@dataclass(frozen=True)
class Signature:
    row: dict[str, object]
    sigma_g: float
    exact_margin: float


def _json(value: object) -> str:
    return json.dumps(value)


def _least_stabilizer(indices: set[int], u: int) -> tuple[int, int | str]:
    stabilizers = [
        shift
        for shift in range(u)
        if all(((index + shift) % u) in indices for index in indices)
    ]
    return len(stabilizers), next((shift for shift in stabilizers if shift), "")


def _positive_representative(value: int, modulus: int) -> int:
    reduced = value % modulus
    return modulus if reduced == 0 else reduced


def _support_moments(active_set: tuple[int, ...], zero_set: tuple[int, ...], cap: int) -> list[int]:
    return [
        sum(t**order for t in active_set) - 2 * sum(t**order for t in zero_set)
        for order in range(cap + 1)
    ]


def _cancellation_order(moments: list[int]) -> tuple[str, str, str]:
    for order, value in enumerate(moments):
        if value != 0:
            return str(order), str(order), str(value)
    return f">{len(moments) - 1}", "", ""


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


def _transversal_data(record) -> dict[str, object]:
    u = record.u
    m = record.tau_gcd
    n = u // m
    tau = record.tau
    if m <= 0 or n <= 0:
        return {
            "one_zero_per_orbit": False,
            "zero_transversal_zeta": "[]",
            "signed_event_displacements": "[]",
            "column_carries": "[]",
            "winding": "",
        }

    zero_lookup = set(record.zero_returns[:-1])
    zeta: list[int] = []
    for residue in range(m):
        hits = [
            step
            for step in range(n)
            if (residue + step * tau) % u in zero_lookup
        ]
        if len(hits) != 1:
            return {
                "one_zero_per_orbit": False,
                "zero_transversal_zeta": "[]",
                "signed_event_displacements": "[]",
                "column_carries": "[]",
                "winding": "",
            }
        zeta.append(hits[0])

    d = tau // m
    try:
        d_inv = pow(d, -1, n)
    except ValueError:
        return {
            "one_zero_per_orbit": False,
            "zero_transversal_zeta": _json(zeta),
            "signed_event_displacements": "[]",
            "column_carries": "[]",
            "winding": "",
        }
    carries = [0] * m
    carries[-1] = 1
    signed = [((zeta[(s + 1) % m] - zeta[s] - carries[s] * d_inv) % n) for s in range(m)]
    zero_points = [(s + zeta[s] * tau) % u for s in range(m)]
    spacings = [
        _positive_representative(zero_points[(s + 1) % m] - zero_points[s], u)
        for s in range(m)
    ]
    winding = sum(spacings) // u if sum(spacings) % u == 0 else ""
    return {
        "one_zero_per_orbit": True,
        "zero_transversal_zeta": _json(zeta),
        "signed_event_displacements": _json(signed),
        "column_carries": _json(carries),
        "winding": winding,
    }


def _branch_label(record) -> str:
    labels: list[str] = []
    if record.terminal_full_all_active:
        labels.append("terminal_full")
    if record.is_binary_e:
        labels.append("binary_E")
    if record.orbit_constant_spread == 0:
        labels.append("constant_orbit_constants")
    if record.tau_gcd and record.u // record.tau_gcd == 4 and record.terminal_full_all_active:
        labels.append("N4_terminal")
    if record.nearest_period_distance == 0:
        labels.append("imprimitive")
    return "+".join(labels) if labels else "mixed_general"


def _signature(case_id: int, source: str, mode: str, ordinal: int, record) -> Signature:
    audit = audit_necklace(record.g)
    equality = build_equality_record(
        case_id=case_id,
        source=source,
        mode=mode,
        ordinal=ordinal,
        record=record,
        max_simplex_size=0,
    )
    n = record.u + record.z
    orbit_length = record.u // record.tau_gcd
    zero_theta_weight = sum(record.theta**zero for zero in record.zero_set)
    active_theta_weight = sum(record.theta**active for active in record.active_set)
    sigma_g = record.geo_margin / (2.0 * zero_theta_weight) if zero_theta_weight else math.inf
    sigma_a = record.exact_margin / audit.positive_surplus if audit.positive_surplus else math.inf
    beta_values = list(audit.sigma_values)
    beta_sum = sum(beta_values)
    beta_min = min(beta_values) if beta_values else None
    total_z = audit.total_z
    moment_cap = 6
    moments = _support_moments(record.active_set, record.zero_set, moment_cap)
    cancellation_order, first_nonzero_order, first_nonzero_moment = _cancellation_order(moments)
    ordinary_active_centroid = _centroid(record.active_set)
    ordinary_zero_centroid = _centroid(record.zero_set)
    theta_active_centroid = _centroid(record.active_set, record.theta)
    theta_zero_centroid = _centroid(record.zero_set, record.theta)
    ordinary_centroid_delta = (
        None
        if ordinary_active_centroid is None or ordinary_zero_centroid is None
        else ordinary_active_centroid - ordinary_zero_centroid
    )
    theta_centroid_delta = (
        None
        if theta_active_centroid is None or theta_zero_centroid is None
        else theta_active_centroid - theta_zero_centroid
    )
    contact_predicted_rank = len({a % record.tau_gcd for a in record.zero_returns[:-1]} - {0})
    contact_defect = max(0, record.tau_gcd - 1 - equality.rank)
    stabilizer_size, least_stabilizer = _least_stabilizer(set(record.zero_returns[:-1]), record.u)
    transversal = _transversal_data(record)
    h_num = 0
    h_den = 1
    if record.tau != 0:
        # H = S_r - S_q = sum_{i=q}^{r-1} g_i - tau*z/u in ordinary orientation.
        length = (record.r - record.q) % record.u
        if length == 0:
            length = record.u
        gap_sum = sum(record.g[(record.q + offset) % record.u] for offset in range(length))
        numerator = gap_sum * record.u - length * record.z
        denominator = record.u
        gcd_value = math.gcd(abs(numerator), denominator)
        h_num = numerator // gcd_value
        h_den = denominator // gcd_value
    row = {
        "case_id": case_id,
        "source": source,
        "mode": mode,
        "ordinal": ordinal,
        "u": record.u,
        "z": record.z,
        "n": n,
        "g": _json(record.g),
        "q": record.q,
        "r": record.r,
        "tau": record.tau,
        "m": record.tau_gcd,
        "N": orbit_length,
        "H_num": h_num,
        "H_den": h_den,
        "theta": f"{record.theta:.17g}",
        "G_theta": f"{record.geo_margin:.17g}",
        "G_at_1": record.g_at_1,
        "G_derivative_at_1": record.g_derivative_at_1,
        "moment_cap": moment_cap,
        "M0": moments[0],
        "M1": moments[1],
        "M2": moments[2],
        "M3": moments[3],
        "M4": moments[4],
        "M5": moments[5],
        "M6": moments[6],
        "cancellation_order_cap": cancellation_order,
        "first_nonzero_moment_order": first_nonzero_order,
        "first_nonzero_moment": first_nonzero_moment,
        "zero_theta_weight": f"{zero_theta_weight:.17g}",
        "active_theta_weight": f"{active_theta_weight:.17g}",
        "ordinary_active_centroid": _format_float(ordinary_active_centroid),
        "ordinary_zero_centroid": _format_float(ordinary_zero_centroid),
        "ordinary_active_minus_zero_centroid": _format_float(ordinary_centroid_delta),
        "theta_active_centroid": _format_float(theta_active_centroid),
        "theta_zero_centroid": _format_float(theta_zero_centroid),
        "theta_active_minus_zero_centroid": _format_float(theta_centroid_delta),
        "sigma_G": f"{sigma_g:.17g}",
        "exact_margin": f"{record.exact_margin:.17g}",
        "sigma_A": f"{sigma_a:.17g}",
        "transport_beta_min": _format_float(beta_min),
        "transport_beta_sum": f"{beta_sum:.17g}",
        "transport_beta_l1": f"{sum(abs(value) for value in beta_values):.17g}",
        "transport_beta_count": len(beta_values),
        "transport_beta_min_over_TZ": "" if beta_min is None or total_z == 0 else f"{beta_min / total_z:.17g}",
        "transport_beta_sum_over_TZ": "" if total_z == 0 else f"{beta_sum / total_z:.17g}",
        "transport_beta_profile": _json(beta_values),
        "transport_failures": audit.sigma_failures,
        "terminal_full_all_active": record.terminal_full_all_active,
        "is_binary_E": record.is_binary_e,
        "E_max": record.e_max,
        "delta_path": _json(record.delta_path),
        "zero_returns": _json(record.zero_returns),
        "zero_set": _json(record.zero_set),
        "active_set": _json(record.active_set),
        "neutral_set": _json(record.neutral_set),
        "active_corridors": record.n_active_corridors,
        "active_intervals": _json(record.active_intervals),
        "corridor_lengths": _json(record.corridor_lengths),
        "corridor_occupancies": _json(record.corridor_occupancies),
        "contact_rank": equality.rank,
        "contact_augmented_rank": equality.augmented_rank,
        "contact_predicted_rank": contact_predicted_rank,
        "contact_defect": contact_defect,
        "contact_rank_matches_prediction": equality.rank == contact_predicted_rank,
        "stabilizer_size": stabilizer_size,
        "least_stabilizer": least_stabilizer,
        "baseline_orbit_constants": _json(record.orbit_base_constants),
        "baseline_range": record.orbit_constant_spread,
        "orbit_constant_spread": record.orbit_constant_spread,
        "nearest_period": "" if record.nearest_period is None else record.nearest_period,
        "nearest_period_distance": (
            "" if record.nearest_period_distance is None else record.nearest_period_distance
        ),
        "branch_label": _branch_label(record),
        **transversal,
    }
    return Signature(row=row, sigma_g=sigma_g, exact_margin=record.exact_margin)


def _iter_source(args: argparse.Namespace):
    if args.mode != "exhaustive":
        raise NotImplementedError("first weighted-gluing probe supports exhaustive mode only")
    yield from (
        ("exhaustive", mode, g, ordinal, ordinal)
        for mode, g, ordinal in iter_exhaustive(args.max_uz)
    )


def _write_summary(
    *,
    path: Path,
    csv_path: Path,
    args: argparse.Namespace,
    elapsed: float,
    scanned: int,
    accepted: int,
    signatures: list[Signature],
) -> None:
    sorted_rows = sorted(signatures, key=lambda item: (item.sigma_g, item.exact_margin))
    branch_counts = Counter(str(item.row["branch_label"]) for item in signatures)
    nonpositive = [item for item in signatures if float(item.row["G_theta"]) <= 0.0]
    scale_best: dict[int, Signature] = {}
    scale_max_order: dict[int, str] = {}
    for item in signatures:
        scale = int(item.row["n"])
        if scale not in scale_best or (item.sigma_g, item.exact_margin) < (
            scale_best[scale].sigma_g,
            scale_best[scale].exact_margin,
        ):
            scale_best[scale] = item
        order_value = str(item.row["cancellation_order_cap"])
        previous = scale_max_order.get(scale)
        if previous is None:
            scale_max_order[scale] = order_value
        else:
            previous_rank = int(previous[1:]) + 1 if previous.startswith(">") else int(previous)
            order_rank = int(order_value[1:]) + 1 if order_value.startswith(">") else int(order_value)
            if order_rank > previous_rank:
                scale_max_order[scale] = order_value
    lines = [
        "# Weighted Gluing Signature Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- mode: `{args.mode}`",
        f"- max_uz: `{args.max_uz}`",
        f"- scanned candidates: `{scanned}`",
        f"- accepted mixed records: `{accepted}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- CSV: `{csv_path}`",
        "",
        "## Summary",
        "",
        f"- nonpositive `G(theta)` cases: `{len(nonpositive)}`",
        f"- branch counts: `{dict(sorted(branch_counts.items()))}`",
        "",
        "## Smallest Normalized `sigma_G`",
        "",
        "| rank | row | N | m | branch | sigma_G | G(theta) | exact | "
        "beta_sum | beta_min | stab | contact defect | g |",
        "|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ]
    for rank, item in enumerate(sorted_rows[: args.report_top], start=1):
        row = item.row
        lines.append(
            f"| {rank} | ({row['u']},{row['z']}) | {row['N']} | {row['m']} | "
            f"{row['branch_label']} | {row['sigma_G']} | {row['G_theta']} | "
            f"{row['exact_margin']} | {row['transport_beta_sum']} | "
            f"{row['transport_beta_min']} | {row['stabilizer_size']} | "
            f"{row['contact_defect']} | `{row['g']}` |"
        )
    if sorted_rows:
        best = sorted_rows[0].row
        lines.extend(
            [
                "",
                "## Best Record Detail",
                "",
                f"- row: `({best['u']},{best['z']})`",
                f"- g: `{best['g']}`",
                f"- q,r,tau: `{best['q']}, {best['r']}, {best['tau']}`",
                f"- m,N,H: `{best['m']}, {best['N']}, {best['H_num']}/{best['H_den']}`",
                f"- branch: `{best['branch_label']}`",
                f"- sigma_G: `{best['sigma_G']}`",
                f"- G(theta): `{best['G_theta']}`",
                f"- exact margin: `{best['exact_margin']}`",
                f"- transport beta profile: `{best['transport_beta_profile']}`",
                f"- zero returns: `{best['zero_returns']}`",
                f"- delta path: `{best['delta_path']}`",
                f"- zeta: `{best['zero_transversal_zeta']}`",
                f"- signed event displacements: `{best['signed_event_displacements']}`",
                f"- winding: `{best['winding']}`",
                f"- contact rank/defect: `{best['contact_rank']}/{best['contact_defect']}`",
            ]
        )
    if scale_best:
        lines.extend(
            [
                "",
                "## Scale-Stratified Minimum `sigma_G`",
                "",
                "| n | row | N | m | branch | sigma_G | G(theta) | M0 | M1 | "
                "ord | max ord at n | beta_sum/TZ | theta centroid gap | g |",
                "|---:|---|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|",
            ]
        )
        for scale in sorted(scale_best):
            row = scale_best[scale].row
            lines.append(
                f"| {scale} | ({row['u']},{row['z']}) | {row['N']} | {row['m']} | "
                f"{row['branch_label']} | {row['sigma_G']} | {row['G_theta']} | "
                f"{row['M0']} | {row['M1']} | {row['cancellation_order_cap']} | "
                f"{scale_max_order[scale]} | {row['transport_beta_sum_over_TZ']} | "
                f"{row['theta_active_minus_zero_centroid']} | `{row['g']}` |"
            )
    path.write_text("\n".join(lines) + "\n")


def run_probe(args: argparse.Namespace, output: TextIO | None = None) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    scanned = 0
    accepted = 0
    signatures: list[Signature] = []
    last = start
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        for source, mode, g, ordinal, attempt in _iter_source(args):
            scanned += 1
            record = build_record(source=source, mode=mode, ordinal=ordinal, attempts=attempt, g=g)
            if record is None:
                continue
            accepted += 1
            signature = _signature(accepted, source, mode, ordinal, record)
            signatures.append(signature)
            writer.writerow(signature.row)
            handle.flush()
            now = time.monotonic()
            if accepted % args.progress_interval == 0 or now - last >= args.heartbeat_seconds:
                best = min((item.sigma_g for item in signatures), default=math.inf)
                print(
                    f"PROGRESS accepted={accepted} scanned={scanned} "
                    f"elapsed={now - start:.2f}s best_sigma_G={best:.6g}",
                    file=output,
                    flush=True,
                )
                last = now
    elapsed = time.monotonic() - start
    _write_summary(
        path=args.output_md,
        csv_path=args.output_csv,
        args=args,
        elapsed=elapsed,
        scanned=scanned,
        accepted=accepted,
        signatures=signatures,
    )
    print("=" * 72, file=output, flush=True)
    print(f"Scanned candidates: {scanned}", file=output, flush=True)
    print(f"Accepted records:   {accepted}", file=output, flush=True)
    print(f"Elapsed seconds:    {elapsed:.3f}", file=output, flush=True)
    print(f"Wrote CSV:          {args.output_csv}", file=output, flush=True)
    print(f"Wrote markdown:     {args.output_md}", file=output, flush=True)


def _parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=["exhaustive"], default="exhaustive")
    parser.add_argument("--max-uz", type=int, default=18)
    parser.add_argument("--report-top", type=int, default=50)
    parser.add_argument("--progress-interval", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/weighted_gluing_signatures_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/weighted_gluing_signatures_{today}.md"),
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    print(
        f"Weighted gluing signature probe: mode={args.mode} max_uz={args.max_uz}",
        flush=True,
    )
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    run_probe(args)


if __name__ == "__main__":
    main()
