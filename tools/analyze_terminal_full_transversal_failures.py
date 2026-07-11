#!/usr/bin/env python3
"""Analyze plateau failure modes for terminal-full transversal census survivors."""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter, defaultdict
from datetime import date
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import build_record  # noqa: E402
from tools.probe_local_ladder_barrier_coords import audit_necklace  # noqa: E402
from tools.probe_local_ladder_chain_charging import (  # noqa: E402
    balanced_canonical,
    canonical,
    compute_profile,
)

CSV_FIELDS = [
    "source_stage",
    "m",
    "N",
    "d",
    "u",
    "tau",
    "zeta",
    "Z",
    "candidate_g",
    "candidate_z",
    "candidate_primitive",
    "stabilizer_size",
    "H",
    "h",
    "min_from_q",
    "max_from_q",
    "min_from_r",
    "max_from_r",
    "global_range",
    "global_range_minus_H",
    "global_range_minus_H_over_h",
    "lower_overshoot_q",
    "upper_overshoot_q",
    "lower_overshoot_r",
    "upper_overshoot_r",
    "total_overshoot",
    "total_overshoot_over_h",
    "fail_lower_q",
    "fail_upper_q",
    "fail_lower_r",
    "fail_upper_r",
    "fail_type",
    "first_lower_phase",
    "first_upper_phase",
    "first_violation_phase",
    "first_violation_class",
    "first_violation_prev_Z_distance",
    "first_violation_next_Z_distance",
    "first_violation_tau_distance_to_Z",
    "eta_word",
    "eta_alphabet",
    "eta_sign_changes",
    "zeta_change_count",
    "gap_min",
    "gap_max",
    "gap_range",
    "orbit_gap_ranges",
    "audit_rejection_reason",
    "optimized_q",
    "optimized_r",
    "optimized_tau",
    "optimized_N",
    "optimized_zero_returns",
    "optimized_delta_path",
    "optimized_terminal_full_all_active",
]


def _fraction_string(value: Fraction | int | str) -> str:
    if isinstance(value, str):
        return value
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _json_fraction_list(values: list[Fraction]) -> str:
    return json.dumps([_fraction_string(value) for value in values])


def _centered_walk(g: tuple[int, ...]) -> tuple[Fraction, ...]:
    u = len(g)
    z = sum(g)
    levels = [Fraction(0)]
    current = Fraction(0)
    for value in g[:-1]:
        current += Fraction(value) - Fraction(z, u)
        levels.append(current)
    return tuple(levels)


def _ordinary_distance_to_z(phase: int, z_set: set[int], u: int) -> tuple[int, int]:
    prev_distance = min((phase - z) % u for z in z_set)
    next_distance = min((z - phase) % u for z in z_set)
    return prev_distance, next_distance


def _tau_distance_to_z(phase: int, z_set: set[int], tau: int, u: int) -> int | str:
    value = phase
    for distance in range(u + 1):
        if value in z_set:
            return distance
        value = (value + tau) % u
    return ""


def _eta_word(zeta: list[int], n: int) -> list[int]:
    return [(zeta[(index + 1) % len(zeta)] - zeta[index]) % n for index in range(len(zeta))]


def _balanced(value: int, n: int) -> int:
    if value > n // 2:
        return value - n
    return value


def _sign(value: int) -> int:
    if value < 0:
        return -1
    if value > 0:
        return 1
    return 0


def _sign_changes(eta: list[int], n: int) -> int:
    signs = [_sign(_balanced(value, n)) for value in eta]
    return sum(1 for index, value in enumerate(signs) if value != signs[(index + 1) % len(signs)])


def _first_index(levels: tuple[Fraction, ...], predicate) -> int | str:
    return next((index for index, value in enumerate(levels) if predicate(value)), "")


def _classify_row(row: dict[str, str]) -> dict[str, object]:
    g = tuple(json.loads(row["candidate_g"]))
    z_set = set(json.loads(row["Z"]))
    zeta = list(json.loads(row["zeta"]))
    u = int(row["u"])
    tau = int(row["tau"])
    m = int(row["m"])
    n = int(row["N"])
    levels = _centered_walk(g)
    shifted = tuple(levels[(index + tau) % u] - levels[tau] for index in range(u))
    h_big = levels[tau]
    h_small = Fraction(2, n)
    min_from_q = min(levels)
    max_from_q = max(levels)
    min_from_r = min(shifted)
    max_from_r = max(shifted)
    lower_q = max(Fraction(0), -min_from_q)
    upper_q = max(Fraction(0), max_from_q - h_big)
    lower_r = max(Fraction(0), -h_big - min_from_r)
    upper_r = max(Fraction(0), max_from_r)
    fail_lower_q = lower_q > 0
    fail_upper_q = upper_q > 0
    fail_lower_r = lower_r > 0
    fail_upper_r = upper_r > 0
    fail_parts = [
        name
        for name, failed in (
            ("lower_q", fail_lower_q),
            ("upper_q", fail_upper_q),
            ("lower_r", fail_lower_r),
            ("upper_r", fail_upper_r),
        )
        if failed
    ]
    fail_type = "+".join(fail_parts) if fail_parts else "none"
    first_lower = _first_index(levels, lambda value: value < 0)
    first_upper = _first_index(levels, lambda value: value > h_big)
    first_violation = first_lower if first_lower != "" else first_upper
    if first_violation == "":
        violation_class = ""
        prev_z = ""
        next_z = ""
        tau_z = ""
    else:
        violation_class = "zero" if first_violation in z_set else "positive_defect"
        prev_z, next_z = _ordinary_distance_to_z(first_violation, z_set, u)
        tau_z = _tau_distance_to_z(first_violation, z_set, tau, u)
    eta = _eta_word(zeta, n)
    orbit_ranges = []
    for residue in range(m):
        values = [g[(residue + step * tau) % u] for step in range(n)]
        orbit_ranges.append(max(values) - min(values))
    global_range = max_from_q - min_from_q
    total_overshoot = lower_q + upper_q
    audit_info = _audit_rejection(g, tau, n)
    return {
        "source_stage": row["stage"],
        "m": m,
        "N": n,
        "d": row["d"],
        "u": u,
        "tau": tau,
        "zeta": row["zeta"],
        "Z": row["Z"],
        "candidate_g": row["candidate_g"],
        "candidate_z": row["candidate_z"],
        "candidate_primitive": row["candidate_primitive"],
        "stabilizer_size": row["stabilizer_size"],
        "H": _fraction_string(h_big),
        "h": _fraction_string(h_small),
        "min_from_q": _fraction_string(min_from_q),
        "max_from_q": _fraction_string(max_from_q),
        "min_from_r": _fraction_string(min_from_r),
        "max_from_r": _fraction_string(max_from_r),
        "global_range": _fraction_string(global_range),
        "global_range_minus_H": _fraction_string(global_range - h_big),
        "global_range_minus_H_over_h": _fraction_string((global_range - h_big) / h_small),
        "lower_overshoot_q": _fraction_string(lower_q),
        "upper_overshoot_q": _fraction_string(upper_q),
        "lower_overshoot_r": _fraction_string(lower_r),
        "upper_overshoot_r": _fraction_string(upper_r),
        "total_overshoot": _fraction_string(total_overshoot),
        "total_overshoot_over_h": _fraction_string(total_overshoot / h_small),
        "fail_lower_q": fail_lower_q,
        "fail_upper_q": fail_upper_q,
        "fail_lower_r": fail_lower_r,
        "fail_upper_r": fail_upper_r,
        "fail_type": fail_type,
        "first_lower_phase": first_lower,
        "first_upper_phase": first_upper,
        "first_violation_phase": first_violation,
        "first_violation_class": violation_class,
        "first_violation_prev_Z_distance": prev_z,
        "first_violation_next_Z_distance": next_z,
        "first_violation_tau_distance_to_Z": tau_z,
        "eta_word": json.dumps(eta),
        "eta_alphabet": json.dumps(sorted(set(eta))),
        "eta_sign_changes": _sign_changes(eta, n),
        "zeta_change_count": sum(1 for index, value in enumerate(zeta) if value != zeta[(index + 1) % len(zeta)]),
        "gap_min": min(g),
        "gap_max": max(g),
        "gap_range": max(g) - min(g),
        "orbit_gap_ranges": json.dumps(orbit_ranges),
        **audit_info,
    }


def _prefilter_reasons(canonical_g: tuple[int, ...]) -> tuple[list[str], object, tuple[int, ...]]:
    audit = audit_necklace(canonical_g)
    reasons: list[str] = []
    if not audit.is_aperiodic:
        reasons.append("not_aperiodic")
    if audit.g == balanced_canonical(len(canonical_g), sum(canonical_g)):
        reasons.append("balanced")
    if len(audit.zero_returns) <= 2:
        reasons.append("zero_returns_le_2")
    delta, *_ = compute_profile(canonical_g, audit.q, audit.r)
    if not any(value >= 2 for value in delta):
        reasons.append("no_delta_ge_2")
    return reasons, audit, tuple(delta)


def _audit_rejection(g: tuple[int, ...], tau: int, n: int) -> dict[str, object]:
    canonical_g = canonical(g)
    reasons, audit, delta = _prefilter_reasons(canonical_g)
    record = build_record(source="failure_analysis", mode="audit", ordinal=0, attempts=0, g=canonical_g)
    if record is None:
        if not reasons:
            reasons.append("build_record_none_unknown")
        return {
            "audit_rejection_reason": "+".join(reasons),
            "optimized_q": audit.q,
            "optimized_r": audit.r,
            "optimized_tau": (audit.r - audit.q) % len(canonical_g),
            "optimized_N": "",
            "optimized_zero_returns": json.dumps(audit.zero_returns),
            "optimized_delta_path": json.dumps([0, *delta]),
            "optimized_terminal_full_all_active": False,
        }
    optimized_n = record.u // record.tau_gcd
    if not record.terminal_full_all_active:
        reasons.append("optimized_not_terminal_full_all_active")
    if record.tau != tau:
        reasons.append("optimized_tau_changed")
    if optimized_n != n:
        reasons.append("optimized_N_changed")
    if not reasons:
        reasons.append("audit_matches")
    return {
        "audit_rejection_reason": "+".join(reasons),
        "optimized_q": record.q,
        "optimized_r": record.r,
        "optimized_tau": record.tau,
        "optimized_N": optimized_n,
        "optimized_zero_returns": json.dumps(record.zero_returns),
        "optimized_delta_path": json.dumps(record.delta_path),
        "optimized_terminal_full_all_active": record.terminal_full_all_active,
    }


def _parse_fraction(value: object) -> Fraction:
    return Fraction(str(value))


def _write_summary(output_md: Path, output_csv: Path, input_csv: Path, rows: list[dict[str, object]]) -> None:
    stage_counts = Counter(str(row["source_stage"]) for row in rows)
    fail_counts = Counter(str(row["fail_type"]) for row in rows)
    audit_counts = Counter(str(row["audit_rejection_reason"]) for row in rows)
    by_stage_fail: dict[str, Counter[str]] = defaultdict(Counter)
    min_overshoot: dict[str, Fraction] = {}
    for row in rows:
        stage = str(row["source_stage"])
        fail = str(row["fail_type"])
        by_stage_fail[stage][fail] += 1
        overshoot = _parse_fraction(row["total_overshoot"])
        key = f"{stage}:{fail}"
        min_overshoot[key] = min(min_overshoot.get(key, overshoot), overshoot)
    lines = [
        "# Terminal-Full Transversal Plateau Failure Analysis",
        "",
        f"Generated: {date.today()}",
        "",
        f"- input CSV: `{input_csv}`",
        f"- output CSV: `{output_csv}`",
        f"- rows analyzed: `{len(rows)}`",
        "",
        "## Source Stage Counts",
        "",
        "```text",
        *[f"{key}: {stage_counts[key]}" for key in sorted(stage_counts)],
        "```",
        "",
        "## Plateau Fail Types",
        "",
        "```text",
        *[f"{key}: {fail_counts[key]}" for key in sorted(fail_counts)],
        "```",
        "",
        "## Optimized Audit Rejection Reasons",
        "",
        "```text",
        *[f"{key}: {audit_counts[key]}" for key in sorted(audit_counts)],
        "```",
        "",
        "## Fail Types By Source Stage",
        "",
        "```text",
    ]
    for stage in sorted(by_stage_fail):
        parts = ", ".join(f"{key}={by_stage_fail[stage][key]}" for key in sorted(by_stage_fail[stage]))
        lines.append(f"{stage}: {parts}")
    lines.extend(["```", "", "## Minimum Total Overshoot By Stage/Fail Type", "", "```text"])
    for key in sorted(min_overshoot):
        lines.append(f"{key}: {_fraction_string(min_overshoot[key])}")
    lines.append("```")
    output_md.write_text("\n".join(lines) + "\n")


def run(args: argparse.Namespace) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    selected_stages = set(args.stage)
    analyzed: list[dict[str, object]] = []
    with args.input_csv.open(newline="") as input_handle, args.output_csv.open("w", newline="") as output_handle:
        reader = csv.DictReader(input_handle)
        writer = csv.DictWriter(output_handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        output_handle.flush()
        for index, row in enumerate(reader, start=1):
            if row["stage"] not in selected_stages:
                continue
            analyzed_row = _classify_row(row)
            analyzed.append(analyzed_row)
            writer.writerow(analyzed_row)
            output_handle.flush()
            if len(analyzed) % args.progress_interval == 0:
                print(f"PROGRESS analyzed={len(analyzed)} input_row={index}", flush=True)
    _write_summary(args.output_md, args.output_csv, args.input_csv, analyzed)
    print(f"analyzed={len(analyzed)}")
    print(f"wrote_csv={args.output_csv}")
    print(f"wrote_md={args.output_md}")


def parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--input-csv",
        type=Path,
        default=Path("working_data/terminal_full_transversal_census_m6_N8_d1_20260710.csv"),
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/terminal_full_transversal_plateau_failures_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/terminal_full_transversal_plateau_failures_{today}.md"),
    )
    parser.add_argument(
        "--stage",
        action="append",
        default=["aperiodic_constant_B_pre_plateau_survivor", "valid_imprimitive"],
    )
    parser.add_argument("--progress-interval", type=int, default=25)
    return parser.parse_args()


def main() -> None:
    run(parse_args())


if __name__ == "__main__":
    main()
