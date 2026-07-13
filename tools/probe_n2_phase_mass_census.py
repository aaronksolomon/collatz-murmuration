#!/usr/bin/env python3
"""Census terminal-full N=2 phase/mass coordinates on diagonal rows.

The N=2 normal form writes ``u=2m`` and encodes a terminal-full profile by an
antiperiodic binary phase ``z`` and an antipodal pair-mass profile ``p``:

    z[t + m] = 1 - z[t]
    g[t]     = p[t] + z[t] - z[t + 1]
    g[t + m] = p[t] - z[t] + z[t + 1]

This probe enumerates root-normalized phases with ``z[0]=1`` and optionally
enumerates admissible integer pair-mass profiles.  All outputs stream to disk.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import time
from collections import Counter
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Iterable, TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import (  # noqa: E402
    build_record,
    nearest_period_signature,
)
from tools.probe_return_equality_matrix import build_equality_record  # noqa: E402

THETA = 4.0 / 3.0

PHASE_FIELDS = [
    "phase_id",
    "m",
    "u",
    "z_phase",
    "first_half",
    "canonical_phase",
    "phase_defect_count",
    "phase_defects",
    "defect_weight",
    "signed_defect_weight",
    "domain_lengths",
    "A_4_3",
    "phase_threshold_4_3",
    "phase_formula_error",
    "P_4_3",
    "uniform_nonnegative",
    "uniform_primitive",
    "uniform_plateau",
    "uniform_G_4_3",
    "uniform_sigma_G",
    "uniform_branch",
    "mass_profile_count",
    "mass_primitive_count",
    "mass_plateau_count",
    "mass_nonuniform_count",
    "mass_nonuniform_plateau_count",
    "best_mass_G_4_3",
    "best_mass_p",
    "best_mass_a",
    "best_mass_branch",
]

MASS_FIELDS = [
    "mass_id",
    "phase_id",
    "m",
    "u",
    "z_phase",
    "p",
    "a",
    "mass_defect_support",
    "mass_defect_l1",
    "a_min",
    "a_max",
    "g",
    "primitive",
    "plateau",
    "branch",
    "q",
    "r",
    "tau",
    "N",
    "H_num",
    "H_den",
    "G_4_3",
    "sigma_G",
    "exact_margin",
    "contact_rank",
    "contact_augmented_rank",
    "stabilizer",
    "zero_returns",
]


@dataclass(frozen=True)
class MassAudit:
    p: tuple[int, ...]
    a: tuple[int, ...]
    g: tuple[int, ...]
    primitive: bool
    plateau: bool
    branch: str
    q: int | str
    r: int | str
    tau: int | str
    n_orbit: int | str
    h_num: int | str
    h_den: int | str
    g_margin: float | None
    sigma_g: float | None
    exact_margin: float | None
    contact_rank: int | str
    contact_augmented_rank: int | str
    stabilizer: tuple[int, ...]
    zero_returns: tuple[int, ...]


def _json(value: object) -> str:
    return json.dumps(value)


def antiperiodic_phase(first_half: tuple[int, ...]) -> tuple[int, ...]:
    return first_half + tuple(1 - value for value in first_half)


def iter_root_normalized_phases(m: int) -> Iterable[tuple[int, ...]]:
    if m < 1:
        return
    for tail in itertools.product((0, 1), repeat=m - 1):
        yield antiperiodic_phase((1, *tail))


def _rotations(values: tuple[int, ...]) -> list[tuple[int, ...]]:
    return [values[index:] + values[:index] for index in range(len(values))]


def canonical_binary_word(values: tuple[int, ...]) -> tuple[int, ...]:
    reversed_values = tuple(reversed(values))
    return min(_rotations(values) + _rotations(reversed_values))


def phase_defects(phase: tuple[int, ...]) -> tuple[int, ...]:
    u = len(phase)
    return tuple(index for index in range(u) if phase[index] == phase[(index + 1) % u])


def domain_lengths(defects: tuple[int, ...], u: int) -> tuple[int, ...]:
    if not defects:
        return (u,)
    return tuple((defects[(index + 1) % len(defects)] - defects[index]) % u or u for index in range(len(defects)))


def phase_polynomial_value(phase: tuple[int, ...], theta: float = THETA) -> float:
    return sum(
        (theta**t if phase[t] == 0 else -2.0 * theta**t)
        for t in range(1, len(phase))
    )


def first_half_weight(phase: tuple[int, ...], theta: float = THETA) -> float:
    m = len(phase) // 2
    return sum(value * (theta**t) for t, value in enumerate(phase[:m]))


def phase_formula_constant(m: int, theta: float = THETA) -> float:
    total = sum(theta**t for t in range(1, 2 * m))
    half_sum = sum(theta**t for t in range(m))
    return total + 3.0 - 3.0 * (theta**m) * half_sum


def phase_threshold(m: int, theta: float = THETA) -> float:
    return -phase_formula_constant(m, theta) / (3.0 * (theta**m - 1.0))


def phase_polynomial_from_half(phase: tuple[int, ...], theta: float = THETA) -> float:
    m = len(phase) // 2
    return phase_formula_constant(m, theta) + 3.0 * (theta**m - 1.0) * first_half_weight(phase, theta)


def phase_defect_weights(phase: tuple[int, ...], defects: tuple[int, ...], theta: float = THETA) -> tuple[float, float]:
    unsigned = sum(theta**t for t in defects)
    signed = sum((1.0 if phase[t] == 0 else -1.0) * theta**t for t in defects)
    return unsigned, signed


def lower_bounds_for_phase(phase: tuple[int, ...], m: int) -> tuple[int, ...]:
    return tuple(1 if phase[t] != phase[(t + 1) % (2 * m)] else 0 for t in range(m))


def reconstruct_gap_word(phase: tuple[int, ...], p: tuple[int, ...]) -> tuple[int, ...]:
    m = len(p)
    first: list[int] = []
    second: list[int] = []
    for t in range(m):
        diff = phase[t] - phase[(t + 1) % (2 * m)]
        first.append(p[t] + diff)
        second.append(p[t] - diff)
    return tuple(first + second)


def compositions(total: int, parts: int) -> Iterable[tuple[int, ...]]:
    if parts == 0:
        if total == 0:
            yield ()
        return
    if parts == 1:
        yield (total,)
        return
    for first in range(total + 1):
        for rest in compositions(total - first, parts - 1):
            yield (first, *rest)


def iter_pair_masses(
    phase: tuple[int, ...],
    m: int,
    *,
    max_profiles: int | None,
) -> Iterable[tuple[int, ...]]:
    lower = lower_bounds_for_phase(phase, m)
    residual = m - sum(lower)
    if residual < 0:
        return
    produced = 0
    for extra in compositions(residual, m):
        yield tuple(base + addition for base, addition in zip(lower, extra, strict=True))
        produced += 1
        if max_profiles is not None and produced >= max_profiles:
            return


def _period_stabilizer(values: tuple[int, ...]) -> tuple[int, ...]:
    u = len(values)
    return tuple(
        shift
        for shift in range(1, u)
        if all(values[index] == values[(index + shift) % u] for index in range(u))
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


def audit_mass(
    *,
    p: tuple[int, ...],
    phase: tuple[int, ...],
    mass_index: int,
    max_simplex_size: int,
) -> MassAudit:
    g = reconstruct_gap_word(phase, p)
    period, distance = nearest_period_signature(g)
    primitive = period is None or distance != 0
    a = tuple(value - 1 for value in p)
    record = build_record(source="n2_phase_mass", mode="phase_mass", ordinal=mass_index, attempts=mass_index, g=g)
    if record is None:
        return MassAudit(
            p=p,
            a=a,
            g=g,
            primitive=primitive,
            plateau=False,
            branch="not_plateau",
            q="",
            r="",
            tau="",
            n_orbit="",
            h_num="",
            h_den="",
            g_margin=None,
            sigma_g=None,
            exact_margin=None,
            contact_rank="",
            contact_augmented_rank="",
            stabilizer=_period_stabilizer(g),
            zero_returns=(),
        )
    n_orbit = record.u // record.tau_gcd
    h_num, h_den = _h_fraction(record)
    plateau = (
        record.terminal_full_all_active
        and record.is_binary_e
        and n_orbit == 2
        and h_num == 1
        and h_den == 1
    )
    zero_theta_weight = sum(record.theta**zero for zero in record.zero_set)
    sigma_g = record.geo_margin / (2.0 * zero_theta_weight) if zero_theta_weight else math.inf
    contact_rank: int | str = ""
    contact_augmented_rank: int | str = ""
    if plateau:
        equality = build_equality_record(
            case_id=mass_index,
            source="n2_phase_mass",
            mode="phase_mass",
            ordinal=mass_index,
            record=record,
            max_simplex_size=max_simplex_size,
        )
        contact_rank = equality.rank
        contact_augmented_rank = equality.augmented_rank
    return MassAudit(
        p=p,
        a=a,
        g=g,
        primitive=primitive,
        plateau=plateau,
        branch=_branch_label(record),
        q=record.q,
        r=record.r,
        tau=record.tau,
        n_orbit=n_orbit,
        h_num=h_num,
        h_den=h_den,
        g_margin=record.geo_margin,
        sigma_g=sigma_g,
        exact_margin=record.exact_margin,
        contact_rank=contact_rank,
        contact_augmented_rank=contact_augmented_rank,
        stabilizer=_period_stabilizer(g),
        zero_returns=record.zero_returns,
    )


def _format_float(value: float | None) -> str:
    return "" if value is None else f"{value:.17g}"


def _mass_row(mass_id: int, phase_id: int, m: int, phase: tuple[int, ...], audit: MassAudit) -> dict[str, object]:
    support = tuple(index for index, value in enumerate(audit.a) if value != 0)
    return {
        "mass_id": mass_id,
        "phase_id": phase_id,
        "m": m,
        "u": 2 * m,
        "z_phase": _json(phase),
        "p": _json(audit.p),
        "a": _json(audit.a),
        "mass_defect_support": _json(support),
        "mass_defect_l1": sum(abs(value) for value in audit.a),
        "a_min": min(audit.a),
        "a_max": max(audit.a),
        "g": _json(audit.g),
        "primitive": audit.primitive,
        "plateau": audit.plateau,
        "branch": audit.branch,
        "q": audit.q,
        "r": audit.r,
        "tau": audit.tau,
        "N": audit.n_orbit,
        "H_num": audit.h_num,
        "H_den": audit.h_den,
        "G_4_3": _format_float(audit.g_margin),
        "sigma_G": _format_float(audit.sigma_g),
        "exact_margin": _format_float(audit.exact_margin),
        "contact_rank": audit.contact_rank,
        "contact_augmented_rank": audit.contact_augmented_rank,
        "stabilizer": _json(audit.stabilizer),
        "zero_returns": _json(audit.zero_returns),
    }


def _write_summary(
    *,
    path: Path,
    phase_csv: Path,
    mass_csv: Path,
    args: argparse.Namespace,
    elapsed: float,
    phase_rows: list[dict[str, object]],
    mass_rows_written: int,
    counters: Counter[str],
    minima: dict[tuple[int, int], dict[str, object]],
    first_nonuniform_plateau: dict[str, object] | None,
) -> None:
    lines = [
        "# N=2 Phase/Mass Census",
        "",
        f"Generated: {date.today()}",
        "",
        f"- min_m: `{args.min_m}`",
        f"- max_m: `{args.max_m}`",
        f"- max_mass_m: `{args.max_mass_m}`",
        f"- max_profiles_per_phase: `{args.max_profiles_per_phase}`",
        f"- phases scanned: `{len(phase_rows)}`",
        f"- mass rows written: `{mass_rows_written}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- phase CSV: `{phase_csv}`",
        f"- mass CSV: `{mass_csv}`",
        "",
        "## Counters",
        "",
    ]
    for key, value in sorted(counters.items()):
        lines.append(f"- {key}: `{value}`")
    lines.extend(
        [
            "",
            "## Phase Defect Minima",
            "",
            "| m | defects | P_z(4/3) | domain lengths | phase |",
            "|---:|---:|---:|---|---|",
        ]
    )
    for (m, defect_count), row in sorted(minima.items()):
        lines.append(
            f"| {m} | {defect_count} | {row['P_4_3']} | `{row['domain_lengths']}` | `{row['z_phase']}` |"
        )
    lines.extend(
        [
            "",
            "## Uniform-Mass Plateau Rows",
            "",
            "| m | defects | G(4/3) | sigma_G | branch | phase |",
            "|---:|---:|---:|---:|---|---|",
        ]
    )
    for row in phase_rows:
        if row["uniform_plateau"]:
            lines.append(
                f"| {row['m']} | {row['phase_defect_count']} | {row['uniform_G_4_3']} | "
                f"{row['uniform_sigma_G']} | {row['uniform_branch']} | `{row['z_phase']}` |"
            )
    lines.extend(["", "## First Nonuniform Plateau Survivor", ""])
    if first_nonuniform_plateau is None:
        lines.append("No nonuniform plateau survivor was written in this panel.")
    else:
        lines.append(f"- m: `{first_nonuniform_plateau['m']}`")
        lines.append(f"- p: `{first_nonuniform_plateau['p']}`")
        lines.append(f"- a: `{first_nonuniform_plateau['a']}`")
        lines.append(f"- g: `{first_nonuniform_plateau['g']}`")
        lines.append(f"- G(4/3): `{first_nonuniform_plateau['G_4_3']}`")
        lines.append(f"- branch: `{first_nonuniform_plateau['branch']}`")
    path.write_text("\n".join(lines) + "\n")


def run_probe(args: argparse.Namespace, output: TextIO | None = None) -> None:  # noqa: C901
    args.output_phase_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_mass_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    phase_rows: list[dict[str, object]] = []
    minima: dict[tuple[int, int], dict[str, object]] = {}
    counters: Counter[str] = Counter()
    first_nonuniform_plateau: dict[str, object] | None = None
    phase_id = 0
    mass_id = 0
    last_heartbeat = start
    with (
        args.output_phase_csv.open("w", newline="") as phase_handle,
        args.output_mass_csv.open("w", newline="") as mass_handle,
    ):
        phase_writer = csv.DictWriter(phase_handle, fieldnames=PHASE_FIELDS)
        mass_writer = csv.DictWriter(mass_handle, fieldnames=MASS_FIELDS)
        phase_writer.writeheader()
        mass_writer.writeheader()
        phase_handle.flush()
        mass_handle.flush()
        for m in range(args.min_m, args.max_m + 1):
            for phase in iter_root_normalized_phases(m):
                phase_id += 1
                defects = phase_defects(phase)
                defect_weight, signed_defect_weight = phase_defect_weights(phase, defects)
                lower = lower_bounds_for_phase(phase, m)
                residual = m - sum(lower)
                uniform_audit = audit_mass(
                    p=(1,) * m,
                    phase=phase,
                    mass_index=phase_id,
                    max_simplex_size=args.max_simplex_size,
                )
                phase_row: dict[str, object] = {
                    "phase_id": phase_id,
                    "m": m,
                    "u": 2 * m,
                    "z_phase": _json(phase),
                    "first_half": _json(phase[:m]),
                    "canonical_phase": _json(canonical_binary_word(phase)),
                    "phase_defect_count": len(defects),
                    "phase_defects": _json(defects),
                    "defect_weight": f"{defect_weight:.17g}",
                    "signed_defect_weight": f"{signed_defect_weight:.17g}",
                    "domain_lengths": _json(domain_lengths(defects, 2 * m)),
                    "A_4_3": f"{first_half_weight(phase):.17g}",
                    "phase_threshold_4_3": f"{phase_threshold(m):.17g}",
                    "phase_formula_error": (
                        f"{abs(phase_polynomial_value(phase) - phase_polynomial_from_half(phase)):.3g}"
                    ),
                    "P_4_3": f"{phase_polynomial_value(phase):.17g}",
                    "uniform_nonnegative": all(value >= 0 for value in uniform_audit.g),
                    "uniform_primitive": uniform_audit.primitive,
                    "uniform_plateau": uniform_audit.plateau,
                    "uniform_G_4_3": _format_float(uniform_audit.g_margin),
                    "uniform_sigma_G": _format_float(uniform_audit.sigma_g),
                    "uniform_branch": uniform_audit.branch,
                    "mass_profile_count": 0,
                    "mass_primitive_count": 0,
                    "mass_plateau_count": 0,
                    "mass_nonuniform_count": 0,
                    "mass_nonuniform_plateau_count": 0,
                    "best_mass_G_4_3": "",
                    "best_mass_p": "",
                    "best_mass_a": "",
                    "best_mass_branch": "",
                }
                key = (m, len(defects))
                if key not in minima or float(str(phase_row["P_4_3"])) < float(str(minima[key]["P_4_3"])):
                    minima[key] = phase_row
                best_mass: MassAudit | None = None
                if m <= args.max_mass_m and residual >= 0:
                    for p in iter_pair_masses(phase, m, max_profiles=args.max_profiles_per_phase):
                        counters["mass_profiles_scanned"] += 1
                        audit = audit_mass(
                            p=p,
                            phase=phase,
                            mass_index=counters["mass_profiles_scanned"],
                            max_simplex_size=args.max_simplex_size,
                        )
                        phase_row["mass_profile_count"] = int(phase_row["mass_profile_count"]) + 1
                        if audit.primitive:
                            phase_row["mass_primitive_count"] = int(phase_row["mass_primitive_count"]) + 1
                        if audit.plateau:
                            phase_row["mass_plateau_count"] = int(phase_row["mass_plateau_count"]) + 1
                        if audit.p != (1,) * m:
                            phase_row["mass_nonuniform_count"] = int(phase_row["mass_nonuniform_count"]) + 1
                            if audit.plateau:
                                phase_row["mass_nonuniform_plateau_count"] = (
                                    int(phase_row["mass_nonuniform_plateau_count"]) + 1
                                )
                        better_than_best = best_mass is None or (
                            (audit.g_margin or math.inf) < (best_mass.g_margin or math.inf)
                        )
                        if audit.plateau and better_than_best:
                            best_mass = audit
                        should_write_mass = (
                            audit.plateau
                            or (audit.p == (1,) * m and args.write_uniform_mass_rows)
                            or (audit.p != (1,) * m and audit.primitive and args.write_primitive_nonuniform_rows)
                        )
                        if should_write_mass:
                            mass_id += 1
                            row = _mass_row(mass_id, phase_id, m, phase, audit)
                            mass_writer.writerow(row)
                            mass_handle.flush()
                            if audit.plateau and audit.p != (1,) * m and first_nonuniform_plateau is None:
                                first_nonuniform_plateau = row
                if best_mass is not None:
                    phase_row["best_mass_G_4_3"] = _format_float(best_mass.g_margin)
                    phase_row["best_mass_p"] = _json(best_mass.p)
                    phase_row["best_mass_a"] = _json(best_mass.a)
                    phase_row["best_mass_branch"] = best_mass.branch
                phase_writer.writerow(phase_row)
                phase_handle.flush()
                phase_rows.append(phase_row)
                counters["phases_scanned"] += 1
                if phase_row["uniform_plateau"]:
                    counters["uniform_plateau"] += 1
                if int(phase_row["mass_plateau_count"]):
                    counters["phases_with_mass_plateau"] += 1
                if int(phase_row["mass_nonuniform_plateau_count"]):
                    counters["phases_with_nonuniform_plateau"] += 1
                now = time.monotonic()
                if now - last_heartbeat >= args.heartbeat_seconds:
                    print(
                        f"PROGRESS m={m} phases={phase_id} mass_profiles={counters['mass_profiles_scanned']} "
                        f"uniform_plateau={counters['uniform_plateau']} "
                        f"nonuniform_plateau_phases={counters['phases_with_nonuniform_plateau']}",
                        file=output,
                        flush=True,
                    )
                    last_heartbeat = now
            print(
                f"DONE m={m} phases={phase_id} mass_profiles={counters['mass_profiles_scanned']} "
                f"uniform_plateau={counters['uniform_plateau']}",
                file=output,
                flush=True,
            )
    elapsed = time.monotonic() - start
    _write_summary(
        path=args.output_md,
        phase_csv=args.output_phase_csv,
        mass_csv=args.output_mass_csv,
        args=args,
        elapsed=elapsed,
        phase_rows=phase_rows,
        mass_rows_written=mass_id,
        counters=counters,
        minima=minima,
        first_nonuniform_plateau=first_nonuniform_plateau,
    )
    print("=" * 72, file=output, flush=True)
    print(f"Phases scanned:      {len(phase_rows)}", file=output, flush=True)
    print(f"Mass profiles seen:  {counters['mass_profiles_scanned']}", file=output, flush=True)
    print(f"Mass rows written:   {mass_id}", file=output, flush=True)
    print(f"Elapsed seconds:     {elapsed:.3f}", file=output, flush=True)
    print(f"Wrote phase CSV:     {args.output_phase_csv}", file=output, flush=True)
    print(f"Wrote mass CSV:      {args.output_mass_csv}", file=output, flush=True)
    print(f"Wrote markdown:      {args.output_md}", file=output, flush=True)


def _parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-m", type=int, default=2)
    parser.add_argument("--max-m", type=int, default=12)
    parser.add_argument("--max-mass-m", type=int, default=8)
    parser.add_argument("--max-profiles-per-phase", type=int, default=None)
    parser.add_argument("--max-simplex-size", type=int, default=0)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--write-uniform-mass-rows", action="store_true")
    parser.add_argument("--write-primitive-nonuniform-rows", action="store_true")
    parser.add_argument(
        "--output-phase-csv",
        type=Path,
        default=Path(f"working_data/n2_phase_mass_census_phase_{today}.csv"),
    )
    parser.add_argument(
        "--output-mass-csv",
        type=Path,
        default=Path(f"working_data/n2_phase_mass_census_mass_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/n2_phase_mass_census_{today}.md"),
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    print(
        f"N=2 phase/mass census: min_m={args.min_m} max_m={args.max_m} "
        f"max_mass_m={args.max_mass_m}",
        flush=True,
    )
    print(
        f"Outputs: {args.output_phase_csv}, {args.output_mass_csv}, {args.output_md}",
        flush=True,
    )
    run_probe(args)


if __name__ == "__main__":
    main()
