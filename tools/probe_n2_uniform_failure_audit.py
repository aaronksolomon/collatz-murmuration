#!/usr/bin/env python3
"""Audit uniform-mass N=2 phases that fail the census plateau filter.

This is a focused follow-up to ``probe_n2_phase_mass_census.py``.  It audits
the uniform pair-mass word ``p_t=1`` independently of ``build_record``'s
aperiodic filter, so imprimitive cases are distinguished from genuine plateau
or terminal-full failures.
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
    corridor_block_features,
    corridor_defect_paths,
    interval_features,
    nearest_period_signature,
)
from tools.probe_local_ladder_barrier_coords import audit_necklace  # noqa: E402
from tools.probe_local_ladder_chain_charging import balanced_canonical, compute_profile  # noqa: E402
from tools.probe_n2_phase_mass_census import (  # noqa: E402
    first_half_weight,
    iter_root_normalized_phases,
    phase_defects,
    phase_polynomial_from_half,
    phase_polynomial_value,
    phase_threshold,
    reconstruct_gap_word,
)

FIELDS = [
    "case_id",
    "m",
    "u",
    "phase",
    "phase_defect_count",
    "domain_lengths",
    "A_4_3",
    "threshold_4_3",
    "P_4_3",
    "formula_error",
    "g",
    "nearest_period",
    "nearest_period_distance",
    "is_primitive",
    "is_balanced",
    "q",
    "r",
    "tau",
    "tau_gcd",
    "N",
    "H_num",
    "H_den",
    "zero_returns",
    "zero_return_count",
    "active_count",
    "is_binary_E",
    "terminal_full_all_active",
    "failure_reason",
    "geo_margin",
    "exact_margin",
]


def _json(value: object) -> str:
    return json.dumps(value)


def _domain_lengths(defects: tuple[int, ...], u: int) -> tuple[int, ...]:
    if not defects:
        return (u,)
    return tuple((defects[(index + 1) % len(defects)] - defects[index]) % u or u for index in range(len(defects)))


def _h_fraction(g: tuple[int, ...], q: int, r: int) -> tuple[int, int]:
    u = len(g)
    z = sum(g)
    length = (r - q) % u
    if length == 0:
        length = u
    gap_sum = sum(g[(q + offset) % u] for offset in range(length))
    numerator = gap_sum * u - length * z
    denominator = u
    gcd_value = math.gcd(abs(numerator), denominator)
    return numerator // gcd_value, denominator // gcd_value


def _failure_reason(
    *,
    primitive: bool,
    balanced: bool,
    zero_return_count: int,
    active_count: int,
    is_binary_e: bool,
    terminal_full_all_active: bool,
    n_orbit: int,
    h_num: int,
    h_den: int,
) -> str:
    if not primitive:
        return "imprimitive"
    if balanced:
        return "balanced"
    if zero_return_count <= 2:
        return "not_mixed_zero_return"
    if active_count == 0:
        return "no_active_sites"
    if not is_binary_e:
        return "not_binary_E"
    if not terminal_full_all_active:
        return "not_terminal_full_all_active"
    if n_orbit != 2:
        return "not_N2"
    if h_num != 1 or h_den != 1:
        return "not_H1"
    return "passes_uniform_plateau"


def audit_phase(case_id: int, m: int, phase: tuple[int, ...]) -> dict[str, object]:
    g = reconstruct_gap_word(phase, (1,) * m)
    audit = audit_necklace(g)
    delta, _weights, _pq, _pr = compute_profile(g, audit.q, audit.r)
    zero_returns = audit.zero_returns
    theta = (2 ** (len(g) + sum(g)) / (3 ** len(g))) ** (1.0 / len(g))
    _d_path, _c_skeleton, _e_defect, e_cumulative, _e_positive_set = corridor_defect_paths(delta, zero_returns)
    e_max, is_binary_e, *_interval_rest = interval_features(
        e_cumulative=e_cumulative,
        zero_returns=zero_returns,
        theta=theta,
    )
    corridor_data = corridor_block_features(
        e_cumulative=e_cumulative,
        zero_returns=zero_returns,
        theta=theta,
    )
    terminal_full_all_active = corridor_data[8] == corridor_data[6] and corridor_data[9] and is_binary_e
    period, distance = nearest_period_signature(g)
    primitive = period is None or distance != 0
    balanced = g == balanced_canonical(len(g), sum(g))
    h_num, h_den = _h_fraction(g, audit.q, audit.r)
    tau = (audit.r - audit.q) % len(g)
    tau_gcd = math.gcd(tau, len(g))
    n_orbit = len(g) // tau_gcd if tau_gcd else ""
    defects = phase_defects(phase)
    reason = _failure_reason(
        primitive=primitive,
        balanced=balanced,
        zero_return_count=len(zero_returns),
        active_count=sum(1 for value in delta if value >= 2),
        is_binary_e=is_binary_e,
        terminal_full_all_active=terminal_full_all_active,
        n_orbit=n_orbit if isinstance(n_orbit, int) else -1,
        h_num=h_num,
        h_den=h_den,
    )
    direct_p = phase_polynomial_value(phase)
    formula_p = phase_polynomial_from_half(phase)
    return {
        "case_id": case_id,
        "m": m,
        "u": 2 * m,
        "phase": _json(phase),
        "phase_defect_count": len(defects),
        "domain_lengths": _json(_domain_lengths(defects, 2 * m)),
        "A_4_3": f"{first_half_weight(phase):.17g}",
        "threshold_4_3": f"{phase_threshold(m):.17g}",
        "P_4_3": f"{direct_p:.17g}",
        "formula_error": f"{abs(direct_p - formula_p):.3g}",
        "g": _json(g),
        "nearest_period": "" if period is None else period,
        "nearest_period_distance": "" if distance is None else distance,
        "is_primitive": primitive,
        "is_balanced": balanced,
        "q": audit.q,
        "r": audit.r,
        "tau": tau,
        "tau_gcd": tau_gcd,
        "N": n_orbit,
        "H_num": h_num,
        "H_den": h_den,
        "zero_returns": _json(zero_returns),
        "zero_return_count": len(zero_returns),
        "active_count": sum(1 for value in delta if value >= 2),
        "is_binary_E": is_binary_e,
        "terminal_full_all_active": terminal_full_all_active,
        "failure_reason": reason,
        "geo_margin": f"{audit.geo_margin:.17g}",
        "exact_margin": f"{audit.margin:.17g}",
    }


def _write_summary(
    *,
    path: Path,
    csv_path: Path,
    args: argparse.Namespace,
    elapsed: float,
    rows: list[dict[str, object]],
) -> None:
    reason_counts: dict[str, int] = {}
    for row in rows:
        reason_counts[str(row["failure_reason"])] = reason_counts.get(str(row["failure_reason"]), 0) + 1
    lines = [
        "# N=2 Uniform-Mass Failure Audit",
        "",
        f"Generated: {date.today()}",
        "",
        f"- min_m: `{args.min_m}`",
        f"- max_m: `{args.max_m}`",
        f"- audited rows: `{len(rows)}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- CSV: `{csv_path}`",
        "",
        "## Failure Reasons",
        "",
    ]
    for reason, count in sorted(reason_counts.items()):
        lines.append(f"- {reason}: `{count}`")
    lines.extend(
        [
            "",
            "## Rows",
            "",
            "| m | reason | primitive | period | defects | N | H | terminal full | phase | g |",
            "|---:|---|---|---:|---:|---:|---|---|---|---|",
        ]
    )
    for row in rows:
        h_value = f"{row['H_num']}/{row['H_den']}"
        lines.append(
            f"| {row['m']} | {row['failure_reason']} | {row['is_primitive']} | "
            f"{row['nearest_period']} | {row['phase_defect_count']} | {row['N']} | "
            f"{h_value} | {row['terminal_full_all_active']} | `{row['phase']}` | `{row['g']}` |"
        )
    path.write_text("\n".join(lines) + "\n")


def run_probe(args: argparse.Namespace, output: TextIO | None = None) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    rows: list[dict[str, object]] = []
    case_id = 0
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        handle.flush()
        for m in range(args.min_m, args.max_m + 1):
            for phase in iter_root_normalized_phases(m):
                uniform_g = reconstruct_gap_word(phase, (1,) * m)
                period, distance = nearest_period_signature(uniform_g)
                if period is None or distance != 0:
                    continue
                case_id += 1
                row = audit_phase(case_id, m, phase)
                rows.append(row)
                writer.writerow(row)
                handle.flush()
                print(
                    f"ROW case={case_id} m={m} reason={row['failure_reason']} "
                    f"period={row['nearest_period']} terminal_full={row['terminal_full_all_active']}",
                    file=output,
                    flush=True,
                )
            print(f"DONE m={m} imprimitive_uniform={case_id}", file=output, flush=True)
    elapsed = time.monotonic() - start
    _write_summary(path=args.output_md, csv_path=args.output_csv, args=args, elapsed=elapsed, rows=rows)
    print("=" * 72, file=output, flush=True)
    print(f"Audited rows:    {len(rows)}", file=output, flush=True)
    print(f"Elapsed seconds: {elapsed:.3f}", file=output, flush=True)
    print(f"Wrote CSV:       {args.output_csv}", file=output, flush=True)
    print(f"Wrote markdown:  {args.output_md}", file=output, flush=True)


def _parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-m", type=int, default=2)
    parser.add_argument("--max-m", type=int, default=11)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/n2_uniform_failure_audit_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/n2_uniform_failure_audit_{today}.md"),
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    print(f"N=2 uniform failure audit: min_m={args.min_m} max_m={args.max_m}", flush=True)
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    run_probe(args)


if __name__ == "__main__":
    main()
