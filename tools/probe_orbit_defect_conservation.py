#!/usr/bin/env python3
"""Probe orbitwise defect conservation in terminal-full all-active cases."""

from __future__ import annotations

import argparse
import csv
import json
import time
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import (  # noqa: E402
    build_record,
    iter_exhaustive,
    iter_sampled,
)
from tools.probe_local_ladder_chain_charging import centered_walk  # noqa: E402

CSV_FIELDS = [
    "case_id",
    "source",
    "mode",
    "ordinal",
    "u",
    "z",
    "q",
    "r",
    "tau",
    "tau_is_u_half",
    "m",
    "N",
    "N_is_two",
    "z_mod_N",
    "H",
    "H_denominator",
    "H_is_one",
    "sum_g_q_to_r",
    "tau_z_over_u",
    "tau_z_over_u_is_integer",
    "N_even",
    "residue",
    "orbit",
    "orbit_g_sum",
    "orbit_g_sum_mod_N",
    "weighted_c_sum",
    "weighted_c_sum_mod_N",
    "orbit_C_pattern",
    "half_shift",
    "half_shift_applicable",
    "half_shift_C_pattern",
    "C_half_complement",
    "c_half_antisymmetric",
    "g_antipodal_pair_sums",
    "g_pair_sum_constant",
    "orbit_mean",
    "orbit_mean_integral",
    "orbit_zero_to_positive_transitions",
    "orbit_positive_to_zero_transitions",
    "global_weighted_c_sum_mod_N",
    "all_orbit_g_sums_zero_mod_N",
    "orbit_defect_sum",
    "predicted_defect_sum",
    "positive_count",
    "predicted_positive_count",
    "zero_count",
    "predicted_zero_count",
    "sum_matches",
    "positive_matches",
    "zero_matches",
    "contains_zero",
    "contains_positive",
    "delta_identity_ok",
]


def _fraction_to_string(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _iter_records(args: argparse.Namespace):
    if args.mode == "exhaustive":
        yield from (
            ("exhaustive", mode, g, ordinal, ordinal)
            for mode, g, ordinal in iter_exhaustive(args.max_uz)
        )
    else:
        yield from iter_sampled(
            samples=args.samples,
            seed=args.seed,
            min_u=args.min_u,
            max_u=args.max_u,
            max_z_ratio=args.max_z_ratio,
            max_attempts_factor=args.max_attempts_factor,
        )


def _rooted_centered_walk(g: tuple[int, ...], q: int) -> tuple[Fraction, ...]:
    rooted = tuple(g[(q + index) % len(g)] for index in range(len(g)))
    values = centered_walk(rooted)
    return tuple(values) + (Fraction(0),)


def conservation_rows(
    *,
    case_id: int,
    source: str,
    mode: str,
    ordinal: int,
    record,
) -> list[dict[str, object]]:
    u = record.u
    tau = record.tau
    m = record.tau_gcd
    orbit_length = u // m
    s_values = _rooted_centered_walk(record.g, record.q)
    height = s_values[tau]
    rooted = tuple(record.g[(record.q + index) % u] for index in range(u))
    sum_g_q_to_r = sum(rooted[:tau])
    tau_z_over_u = Fraction(tau * record.z, u)
    delta_values = record.delta_path
    delta_identity_ok = all(
        Fraction(delta_values[a]) == height + s_values[a] - s_values[(a + tau) % u] for a in range(u)
    )
    predicted_sum = orbit_length * height
    predicted_positive = predicted_sum / 2
    predicted_zero = Fraction(orbit_length) - predicted_positive
    orbit_g_sums = [
        sum(rooted[(residue + step * tau) % u] for step in range(orbit_length)) for residue in range(m)
    ]
    weighted_c_sums = [
        sum((step + 1) * record.c_skeleton[(residue + step * tau) % u] for step in range(orbit_length - 1))
        for residue in range(m)
    ]
    global_weighted_c_sum = sum(weighted_c_sums)
    all_orbit_g_sums_zero_mod_n = all(value % orbit_length == 0 for value in orbit_g_sums)
    rows: list[dict[str, object]] = []
    for residue in range(m):
        orbit = tuple((residue + step * tau) % u for step in range(orbit_length))
        defect_sum = sum(delta_values[index] for index in orbit)
        positive_count = sum(1 for index in orbit if delta_values[index] == 2)
        zero_count = sum(1 for index in orbit if delta_values[index] == 0)
        c_pattern = tuple(1 if delta_values[index] > 0 else 0 for index in orbit)
        half_shift = orbit_length // 2
        half_shift_applicable = orbit_length % 2 == 0
        if half_shift_applicable:
            half_shift_c_pattern = tuple(c_pattern[(step + half_shift) % orbit_length] for step in range(orbit_length))
            c_half_complement = all(
                c_pattern[(step + half_shift) % orbit_length] == 1 - c_pattern[step]
                for step in range(orbit_length)
            )
            c_forcing_pattern = tuple(record.c_skeleton[index] for index in orbit)
            c_half_antisymmetric = all(
                c_forcing_pattern[(step + half_shift) % orbit_length] == -c_forcing_pattern[step]
                for step in range(orbit_length)
            )
            g_pair_sums = tuple(
                rooted[orbit[step]] + rooted[orbit[(step + half_shift) % orbit_length]] for step in range(half_shift)
            )
            g_pair_sum_constant = len(set(g_pair_sums)) <= 1
        else:
            half_shift_c_pattern = ()
            c_half_complement = False
            c_half_antisymmetric = False
            g_pair_sums = ()
            g_pair_sum_constant = False
        orbit_mean = Fraction(orbit_g_sums[residue], orbit_length)
        zero_to_positive = sum(
            1
            for step, value in enumerate(c_pattern)
            if value == 0 and c_pattern[(step + 1) % orbit_length] == 1
        )
        positive_to_zero = sum(
            1
            for step, value in enumerate(c_pattern)
            if value == 1 and c_pattern[(step + 1) % orbit_length] == 0
        )
        rows.append(
            {
                "case_id": case_id,
                "source": source,
                "mode": mode,
                "ordinal": ordinal,
                "u": u,
                "z": record.z,
                "q": record.q,
                "r": record.r,
                "tau": tau,
                "tau_is_u_half": 2 * tau == u,
                "m": m,
                "N": orbit_length,
                "N_is_two": orbit_length == 2,
                "z_mod_N": record.z % orbit_length,
                "H": _fraction_to_string(height),
                "H_denominator": height.denominator,
                "H_is_one": height == 1,
                "sum_g_q_to_r": sum_g_q_to_r,
                "tau_z_over_u": _fraction_to_string(tau_z_over_u),
                "tau_z_over_u_is_integer": tau_z_over_u.denominator == 1,
                "N_even": orbit_length % 2 == 0,
                "residue": residue,
                "orbit": json.dumps(orbit),
                "orbit_g_sum": orbit_g_sums[residue],
                "orbit_g_sum_mod_N": orbit_g_sums[residue] % orbit_length,
                "weighted_c_sum": weighted_c_sums[residue],
                "weighted_c_sum_mod_N": weighted_c_sums[residue] % orbit_length,
                "orbit_C_pattern": json.dumps(c_pattern),
                "half_shift": half_shift,
                "half_shift_applicable": half_shift_applicable,
                "half_shift_C_pattern": json.dumps(half_shift_c_pattern),
                "C_half_complement": c_half_complement,
                "c_half_antisymmetric": c_half_antisymmetric,
                "g_antipodal_pair_sums": json.dumps(g_pair_sums),
                "g_pair_sum_constant": g_pair_sum_constant,
                "orbit_mean": _fraction_to_string(orbit_mean),
                "orbit_mean_integral": orbit_mean.denominator == 1,
                "orbit_zero_to_positive_transitions": zero_to_positive,
                "orbit_positive_to_zero_transitions": positive_to_zero,
                "global_weighted_c_sum_mod_N": global_weighted_c_sum % orbit_length,
                "all_orbit_g_sums_zero_mod_N": all_orbit_g_sums_zero_mod_n,
                "orbit_defect_sum": defect_sum,
                "predicted_defect_sum": _fraction_to_string(predicted_sum),
                "positive_count": positive_count,
                "predicted_positive_count": _fraction_to_string(predicted_positive),
                "zero_count": zero_count,
                "predicted_zero_count": _fraction_to_string(predicted_zero),
                "sum_matches": Fraction(defect_sum) == predicted_sum,
                "positive_matches": Fraction(positive_count) == predicted_positive,
                "zero_matches": Fraction(zero_count) == predicted_zero,
                "contains_zero": zero_count > 0,
                "contains_positive": positive_count > 0,
                "delta_identity_ok": delta_identity_ok,
            }
        )
    return rows


def write_summary(
    *,
    rows: list[dict[str, object]],
    path: Path,
    args: argparse.Namespace,
    elapsed: float,
    scanned: int,
    cases: int,
) -> None:
    failures = [
        row
        for row in rows
        if not (
            row["sum_matches"]
            and row["positive_matches"]
            and row["zero_matches"]
            and row["contains_zero"]
            and row["contains_positive"]
            and row["delta_identity_ok"]
        )
    ]
    h_values = sorted({str(row["H"]) for row in rows})
    h_denominators = sorted({int(row["H_denominator"]) for row in rows})
    z_mod_values = sorted({int(row["z_mod_N"]) for row in rows})
    global_weighted_c_mod_values = sorted({int(row["global_weighted_c_sum_mod_N"]) for row in rows})
    orbit_g_sum_mod_values = sorted({int(row["orbit_g_sum_mod_N"]) for row in rows})
    applicable_rows = [row for row in rows if row["half_shift_applicable"]]
    lines = [
        "# Orbit Defect Conservation Probe",
        "",
        f"Generated: {date.today()}",
        "",
        f"- mode: `{args.mode}`",
        f"- max_uz: `{args.max_uz}`",
        f"- samples: `{args.samples}`",
        f"- seed: `{args.seed}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- CSV: `{args.output_csv}`",
        "",
        "## Summary",
        "",
        f"- accepted mixed records scanned: `{scanned}`",
        f"- terminal-full all-active cases: `{cases}`",
        f"- orbit rows: `{len(rows)}`",
        f"- failures: `{len(failures)}`",
        f"- H values: `{h_values}`",
        f"- H denominators: `{h_denominators}`",
        f"- z mod N values: `{z_mod_values}`",
        f"- all H == 1: `{all(row['H_is_one'] for row in rows) if rows else True}`",
        "- all tau*z/u integer: "
        f"`{all(row['tau_z_over_u_is_integer'] for row in rows) if rows else True}`",
        f"- all N even: `{all(row['N_even'] for row in rows) if rows else True}`",
        "- all orbit g-sums 0 mod N: "
        f"`{all(row['all_orbit_g_sums_zero_mod_N'] for row in rows) if rows else True}`",
        "- all orbit means integral: "
        f"`{all(row['orbit_mean_integral'] for row in rows) if rows else True}`",
        "- all applicable C half-complement: "
        f"`{all(row['C_half_complement'] for row in applicable_rows) if applicable_rows else True}`",
        "- all applicable c half-antisymmetric: "
        f"`{all(row['c_half_antisymmetric'] for row in applicable_rows) if applicable_rows else True}`",
        "- all applicable g pair sums constant: "
        f"`{all(row['g_pair_sum_constant'] for row in applicable_rows) if applicable_rows else True}`",
        f"- all N == 2: `{all(row['N_is_two'] for row in rows) if rows else True}`",
        f"- all tau == u/2: `{all(row['tau_is_u_half'] for row in rows) if rows else True}`",
        f"- orbit g-sum mod N values: `{orbit_g_sum_mod_values}`",
        f"- global weighted c-sum mod N values: `{global_weighted_c_mod_values}`",
        "",
        "## Cases",
        "",
        "| case | row | tau | u/2? | m | N | H | tau*z/u | residues checked | failures |",
        "|---:|---|---:|---|---:|---:|---:|---:|---:|---:|",
    ]
    by_case: dict[int, list[dict[str, object]]] = {}
    for row in rows:
        by_case.setdefault(int(row["case_id"]), []).append(row)
    for case_id, case_rows in sorted(by_case.items()):
        case_failures = [row for row in case_rows if row in failures]
        first = case_rows[0]
        lines.append(
            f"| {case_id} | ({first['u']},{first['z']}) | {first['tau']} | "
            f"{first['tau_is_u_half']} | {first['m']} | {first['N']} | "
            f"{first['H']} | {first['tau_z_over_u']} | {len(case_rows)} | {len(case_failures)} |"
        )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")


def run_probe(args: argparse.Namespace, output: TextIO | None) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    scanned = 0
    case_id = 0
    rows: list[dict[str, object]] = []
    last = start
    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        for source, mode, g, ordinal, attempt in _iter_records(args):
            now = time.monotonic()
            if now - last >= args.heartbeat_seconds:
                print(
                    f"HEARTBEAT mode={args.mode} scanned={scanned} cases={case_id} "
                    f"orbit_rows={len(rows)} elapsed={now - start:.2f}s",
                    file=output,
                    flush=True,
                )
                last = now
            record = build_record(source=source, mode=mode, ordinal=ordinal, attempts=attempt, g=g)
            if record is None:
                continue
            scanned += 1
            if not record.terminal_full_all_active:
                continue
            case_id += 1
            case_rows = conservation_rows(
                case_id=case_id,
                source=source,
                mode=mode,
                ordinal=ordinal,
                record=record,
            )
            rows.extend(case_rows)
            writer.writerows(case_rows)
            handle.flush()
            now = time.monotonic()
            if case_id % args.progress_interval == 0:
                print(
                    f"PROGRESS mode={args.mode} scanned={scanned} cases={case_id} "
                    f"orbit_rows={len(rows)} elapsed={now - start:.2f}s",
                    file=output,
                    flush=True,
                )
                last = now
    elapsed = time.monotonic() - start
    write_summary(rows=rows, path=args.output_md, args=args, elapsed=elapsed, scanned=scanned, cases=case_id)
    failures = [
        row
        for row in rows
        if not (
            row["sum_matches"]
            and row["positive_matches"]
            and row["zero_matches"]
            and row["contains_zero"]
            and row["contains_positive"]
            and row["delta_identity_ok"]
        )
    ]
    print("=" * 72, file=output, flush=True)
    print(f"Accepted records scanned: {scanned}", file=output, flush=True)
    print(f"Terminal-full cases:      {case_id}", file=output, flush=True)
    print(f"Orbit rows:               {len(rows)}", file=output, flush=True)
    print(f"Failures:                 {len(failures)}", file=output, flush=True)
    print(f"Elapsed seconds:          {elapsed:.3f}", file=output, flush=True)
    print(f"Wrote CSV:                {args.output_csv}", file=output, flush=True)
    print(f"Wrote markdown:           {args.output_md}", file=output, flush=True)


def main() -> None:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description="Probe terminal-full orbitwise defect conservation")
    parser.add_argument("--mode", choices=["exhaustive", "sample"], default="exhaustive")
    parser.add_argument("--max-uz", type=int, default=18)
    parser.add_argument("--samples", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=20260710)
    parser.add_argument("--min-u", type=int, default=4)
    parser.add_argument("--max-u", type=int, default=160)
    parser.add_argument("--max-z-ratio", type=float, default=2.0)
    parser.add_argument("--max-attempts-factor", type=int, default=300)
    parser.add_argument("--progress-interval", type=int, default=1)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/orbit_defect_conservation_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/orbit_defect_conservation_{today}.md"),
    )
    args = parser.parse_args()
    run_probe(args, output=None)


if __name__ == "__main__":
    main()
