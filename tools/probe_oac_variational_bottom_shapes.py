#!/usr/bin/env python3
"""Exact small-row OAC variational probe by bottom-gap count.

This probe is an IA-only falsification harness for the coprime extremal-rigidity
branch.  On each coprime positive row in a finite ``u`` range, it exhaustively
enumerates every legal rooted bridge, computes the exact raw OAC positive mass
``W_+(I)``, and groups profiles by the number of bottom gaps in the associated
gap ideal.

The output does not assert a packed-shape theorem.  It records the exact
variational object

    E_b(n,u) = min { W_+(I) : I legal, b_min(I) = b }

on the scanned domain together with every minimizing bridge, so that a later
packed-shape or stability conjecture can be falsified against exact data
without rebuilding the exhaustive core.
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

CSV_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "profiles_checked",
    "bottom_count",
    "minimum_raw_mass",
    "second_minimum_raw_mass",
    "minimum_raw_gap",
    "minimizer_count",
    "canonical_bridge",
    "canonical_bottom_phases",
    "canonical_first_phase",
    "canonical_terminal_distance",
    "canonical_area",
    "canonical_max_height",
]


@dataclass(frozen=True)
class SummaryRow:
    n: int
    u: int
    z: int
    denominator: int
    profiles_checked: int
    bottom_count: int
    minimum_mass: int
    second_minimum_mass: int | None
    minimizer_count: int
    canonical_bridge: tuple[int, ...]
    canonical_bottom_phases: tuple[int, ...]
    canonical_first_phase: int
    canonical_terminal_distance: int
    canonical_area: int
    canonical_max_height: int


def row_denominator(u: int, z: int) -> int:
    if u < 2 or not 0 < z < u:
        raise ValueError("row coordinates require u >= 2 and 0 < z < u")
    return (1 << (u + z)) - 3**u


def coprime_positive_rows(min_u: int, max_u: int) -> list[tuple[int, int, int]]:
    rows: list[tuple[int, int, int]] = []
    for u in range(min_u, max_u + 1):
        for z in range(1, u):
            denominator = row_denominator(u, z)
            if denominator > 1 and math.gcd(u, z) == 1:
                rows.append((u, z, denominator))
    return rows


def lower_mechanical_increments(u: int, z: int) -> tuple[int, ...]:
    return tuple(((phase + 1) * z) // u - (phase * z) // u for phase in range(u))


def legal_gap_word(bridge: tuple[int, ...], increments: tuple[int, ...]) -> tuple[int, ...]:
    if len(bridge) != len(increments) + 1 or bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError("bridge must have zero endpoints and length u + 1")
    gaps = tuple(increment + bridge[phase] - bridge[phase + 1] for phase, increment in enumerate(increments))
    if any(gap < 0 for gap in gaps):
        raise ValueError("bridge is not legal on this row")
    return gaps


def enumerate_legal_bridges(u: int, z: int) -> list[tuple[int, ...]]:
    increments = lower_mechanical_increments(u, z)
    bridges: list[tuple[int, ...]] = []
    current = [0] * (u + 1)

    def visit(phase: int) -> None:
        if phase == u:
            if current[phase] == 0:
                bridges.append(tuple(current))
            return
        upper = current[phase] + increments[phase]
        for next_height in range(upper + 1):
            current[phase + 1] = next_height
            visit(phase + 1)
        current[phase + 1] = 0

    visit(0)
    return bridges


def positive_cell_weight(*, u: int, z: int, phase: int, cell_height: int) -> int:
    prefix = (phase * z) // u
    a = prefix - cell_height + 1
    b = u - phase
    if not (1 <= a < z and 1 <= b < u and a * u + b * z < u * z):
        raise ArithmeticError("cell lies outside the positive Frobenius triangle")
    return (1 << (u + a - b)) * 3**b


def positive_mass(bridge: tuple[int, ...], *, u: int, z: int) -> int:
    mass = 0
    for phase in range(1, u):
        for cell_height in range(1, bridge[phase] + 1):
            mass += positive_cell_weight(u=u, z=z, phase=phase, cell_height=cell_height)
    return mass


def bottom_phases(bridge: tuple[int, ...], increments: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(
        phase
        for phase in range(1, len(bridge) - 1)
        if bridge[phase] > 0 and (bridge[phase - 1] == 0 or increments[phase - 1] > 0)
    )


def _bridge_stats(bridge: tuple[int, ...], *, u: int) -> tuple[int, int, int]:
    occupied = tuple(phase for phase in range(1, u) if bridge[phase] > 0)
    first_phase = occupied[0]
    terminal_distance = u - occupied[-1]
    area = sum(bridge[1:-1])
    return first_phase, terminal_distance, area


def summarize_row(u: int, z: int) -> tuple[list[SummaryRow], int]:
    increments = lower_mechanical_increments(u, z)
    denominator = row_denominator(u, z)
    grouped: dict[int, list[tuple[int, tuple[int, ...]]]] = {}
    profiles_checked = 0

    for bridge in enumerate_legal_bridges(u, z):
        if max(bridge) == 0:
            continue
        legal_gap_word(bridge, increments)
        profiles_checked += 1
        count = len(bottom_phases(bridge, increments))
        grouped.setdefault(count, []).append((positive_mass(bridge, u=u, z=z), bridge))

    rows: list[SummaryRow] = []
    for count in sorted(grouped):
        ranked = sorted(grouped[count], key=lambda item: (item[0], item[1]))
        minimum_mass = ranked[0][0]
        minimizers = [bridge for mass, bridge in ranked if mass == minimum_mass]
        second_minimum = next((mass for mass, _bridge in ranked if mass > minimum_mass), None)
        canonical = minimizers[0]
        first_phase, terminal_distance, area = _bridge_stats(canonical, u=u)
        rows.append(
            SummaryRow(
                n=u + z,
                u=u,
                z=z,
                denominator=denominator,
                profiles_checked=profiles_checked,
                bottom_count=count,
                minimum_mass=minimum_mass,
                second_minimum_mass=second_minimum,
                minimizer_count=len(minimizers),
                canonical_bridge=canonical,
                canonical_bottom_phases=bottom_phases(canonical, increments),
                canonical_first_phase=first_phase,
                canonical_terminal_distance=terminal_distance,
                canonical_area=area,
                canonical_max_height=max(canonical),
            )
        )
    return rows, profiles_checked


def _write_csv_row(writer: csv.DictWriter[str], row: SummaryRow) -> None:
    second_minimum = row.second_minimum_mass
    writer.writerow(
        {
            "n": row.n,
            "u": row.u,
            "z": row.z,
            "denominator": row.denominator,
            "profiles_checked": row.profiles_checked,
            "bottom_count": row.bottom_count,
        "minimum_raw_mass": row.minimum_mass,
        "second_minimum_raw_mass": "" if second_minimum is None else second_minimum,
        "minimum_raw_gap": "" if second_minimum is None else second_minimum - row.minimum_mass,
            "minimizer_count": row.minimizer_count,
            "canonical_bridge": json.dumps(row.canonical_bridge),
            "canonical_bottom_phases": json.dumps(row.canonical_bottom_phases),
            "canonical_first_phase": row.canonical_first_phase,
            "canonical_terminal_distance": row.canonical_terminal_distance,
            "canonical_area": row.canonical_area,
            "canonical_max_height": row.canonical_max_height,
        }
    )


def _write_summary(
    output_md: Path,
    *,
    min_u: int,
    max_u: int,
    rows_scanned: int,
    profiles_checked: int,
    bottom_histogram: Counter[int],
    best_gap: int | None,
    started: float,
    output_csv: Path,
    output_jsonl: Path,
) -> None:
    elapsed = time.time() - started
    histogram = ", ".join(f"`b={count}`: {freq}" for count, freq in sorted(bottom_histogram.items()))
    lines = [
        "# OAC Variational Bottom-Shape Probe",
        "",
        f"- scanned coprime positive rows with `u` in `[{min_u}, {max_u}]`",
        f"- completed rows: `{rows_scanned}`",
        f"- nonzero legal profiles checked: `{profiles_checked}`",
        f"- reported bottom-count strata: `{sum(bottom_histogram.values())}`",
        f"- sharpest observed second-minimum gap: `{best_gap}`" if best_gap is not None else "- no second-minimum gap was available",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- CSV summary: `{output_csv}`",
        f"- minimizer witnesses: `{output_jsonl}`",
        "",
        "This is an exact finite-domain census of the variational object",
        "`E_b(n,u)` by bottom-gap count. It does not assert a packed-shape",
        "theorem outside the scanned rows.",
        "",
        "## Bottom Histogram",
        "",
        histogram if histogram else "(none)",
    ]
    output_md.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_arg_parser() -> argparse.ArgumentParser:
    today = date.today().isoformat().replace("-", "")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-u", type=int, default=3)
    parser.add_argument("--max-u", type=int, default=10)
    parser.add_argument(
        "--heartbeat-seconds",
        type=float,
        default=5.0,
        help="Emit a progress line after this many seconds without a row completion.",
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/oac_variational_bottom_shapes_{today}.csv"),
    )
    parser.add_argument(
        "--output-jsonl",
        type=Path,
        default=Path(f"working_data/oac_variational_bottom_shapes_{today}.jsonl"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/oac_variational_bottom_shapes_{today}.md"),
    )
    return parser


def run_probe(args: argparse.Namespace, out: TextIO | None) -> dict[str, object]:
    if args.min_u > args.max_u:
        raise ValueError("min_u must not exceed max_u")
    rows = coprime_positive_rows(args.min_u, args.max_u)
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_jsonl.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)

    started = time.time()
    last_heartbeat = started
    rows_scanned = 0
    profiles_checked = 0
    bottom_histogram: Counter[int] = Counter()
    best_gap: int | None = None

    with args.output_csv.open("w", newline="", encoding="utf-8") as csv_handle, args.output_jsonl.open(
        "w", encoding="utf-8"
    ) as jsonl_handle:
        writer = csv.DictWriter(csv_handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        csv_handle.flush()
        for u, z, denominator in rows:
            summaries, row_profiles = summarize_row(u, z)
            rows_scanned += 1
            profiles_checked += row_profiles
            for summary in summaries:
                _write_csv_row(writer, summary)
                bottom_histogram[summary.bottom_count] += 1
                if summary.second_minimum_mass is not None:
                    gap = summary.second_minimum_mass - summary.minimum_mass
                    best_gap = gap if best_gap is None else min(best_gap, gap)
                jsonl_handle.write(
                    json.dumps(
                        {
                            "n": summary.n,
                            "u": summary.u,
                            "z": summary.z,
                            "denominator": summary.denominator,
                            "bottom_count": summary.bottom_count,
                            "minimum_raw_mass": summary.minimum_mass,
                            "canonical_bridge": summary.canonical_bridge,
                            "canonical_bottom_phases": summary.canonical_bottom_phases,
                        }
                    )
                    + "\n"
                )
            csv_handle.flush()
            jsonl_handle.flush()
            if out is not None:
                print(
                    f"[row] (u,z)=({u},{z}) D={denominator} profiles={row_profiles} strata={len(summaries)}",
                    file=out,
                    flush=True,
                )
            now = time.time()
            if out is not None and now - last_heartbeat >= args.heartbeat_seconds:
                print(
                    f"[heartbeat] rows={rows_scanned}/{len(rows)} profiles={profiles_checked} elapsed={now - started:.2f}s",
                    file=out,
                    flush=True,
                )
                last_heartbeat = now

    _write_summary(
        args.output_md,
        min_u=args.min_u,
        max_u=args.max_u,
        rows_scanned=rows_scanned,
        profiles_checked=profiles_checked,
        bottom_histogram=bottom_histogram,
        best_gap=best_gap,
        started=started,
        output_csv=args.output_csv,
        output_jsonl=args.output_jsonl,
    )
    return {
        "rows_scanned": rows_scanned,
        "profiles_checked": profiles_checked,
        "summary_rows": sum(bottom_histogram.values()),
        "best_gap": best_gap,
    }


def main() -> None:
    parser = build_arg_parser()
    args = parser.parse_args()
    run_probe(args, out=None)


if __name__ == "__main__":
    main()
