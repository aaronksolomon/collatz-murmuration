#!/usr/bin/env python3
"""Stream exact OAC first-crossing cores on a bounded coprime panel.

The probe asks a narrow exposed-branch question: among all legal parent ideals
on each scanned coprime positive row, which upper filters are inclusion-minimal
with normalized mass at least D?  It records their exact corner count and
overshoot.  It does not assert a decoder, a cycle, or a carry-completion rule.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_oac_variational_bottom_shapes import (
    enumerate_legal_bridges,
    legal_gap_word,
    lower_mechanical_increments,
    positive_mass,
    row_denominator,
)

CSV_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "profiles_checked",
    "parent_bridge",
    "child_bridge",
    "filter_normalized_mass",
    "overshoot",
    "corner_count",
    "principal",
]


@dataclass(frozen=True)
class CoreRecord:
    n: int
    u: int
    z: int
    denominator: int
    profiles_checked: int
    parent: tuple[int, ...]
    child: tuple[int, ...]
    normalized_mass: int
    corner_count: int

    @property
    def overshoot(self) -> int:
        return self.normalized_mass - self.denominator


def coprime_positive_rows(min_u: int, max_u: int) -> list[tuple[int, int, int]]:
    return [
        (u, z, denominator)
        for u in range(min_u, max_u + 1)
        for z in range(1, u)
        if (denominator := row_denominator(u, z)) > 1 and math.gcd(u, z) == 1
    ]


def componentwise_leq(left: tuple[int, ...], right: tuple[int, ...]) -> bool:
    return all(left_height <= right_height for left_height, right_height in zip(left, right, strict=True))


def strictly_componentwise_lt(left: tuple[int, ...], right: tuple[int, ...]) -> bool:
    return left != right and componentwise_leq(left, right)


def filter_corner_count(
    parent: tuple[int, ...], child: tuple[int, ...], increments: tuple[int, ...]
) -> int:
    """Return the exact SDP-R18d.4 generator count for child < parent."""
    if not strictly_componentwise_lt(child, parent):
        raise ValueError("filter endpoints must be strictly comparable")
    count = 0
    for phase in range(1, len(increments)):
        difference = parent[phase] - child[phase]
        lower_gap_before = increments[phase - 1] + child[phase - 1] - child[phase]
        if difference > 0 and (parent[phase - 1] == child[phase - 1] or lower_gap_before > 0):
            count += 1
    if count < 1:
        raise ArithmeticError("nonempty comparable filter has no generators")
    return count


def _row_cores(
    *, u: int, z: int, denominator: int, out: TextIO | None, heartbeat_seconds: float
) -> tuple[list[CoreRecord], int]:
    increments = lower_mechanical_increments(u, z)
    bridges = enumerate_legal_bridges(u, z)
    masses = {bridge: positive_mass(bridge, u=u, z=z) for bridge in bridges}
    if any(mass % 24 for mass in masses.values()):
        raise ArithmeticError("OAC normalized mass must be integral")
    threshold_raw = 24 * denominator
    cores: list[CoreRecord] = []
    last_heartbeat = time.monotonic()

    for parent_index, parent in enumerate(bridges):
        parent_mass = masses[parent]
        children = [child for child in bridges if strictly_componentwise_lt(child, parent)]
        for child in children:
            filter_mass = parent_mass - masses[child]
            if filter_mass < threshold_raw:
                continue
            # F is inclusion-minimal above D iff every proper subfilter lies
            # below D.  A subfilter corresponds to an intermediate child.
            if any(
                strictly_componentwise_lt(child, middle)
                and componentwise_leq(middle, parent)
                and parent_mass - masses[middle] >= threshold_raw
                for middle in children
            ):
                continue
            legal_gap_word(parent, increments)
            legal_gap_word(child, increments)
            cores.append(
                CoreRecord(
                    n=u + z,
                    u=u,
                    z=z,
                    denominator=denominator,
                    profiles_checked=len(bridges) - 1,
                    parent=parent,
                    child=child,
                    normalized_mass=filter_mass // 24,
                    corner_count=filter_corner_count(parent, child, increments),
                )
            )
        now = time.monotonic()
        if out is not None and now - last_heartbeat >= heartbeat_seconds:
            print(
                f"[heartbeat] row=({u},{z}) parents={parent_index + 1}/{len(bridges)} cores={len(cores)}",
                file=out,
                flush=True,
            )
            last_heartbeat = now
    return cores, len(bridges) - 1


def _write_summary(
    path: Path,
    *,
    min_u: int,
    max_u: int,
    rows_completed: int,
    profiles_checked: int,
    cores_written: int,
    exact_hits: int,
    overshoot_hits: int,
    maximum_corner_count: int,
    output_csv: Path,
    output_jsonl: Path,
    elapsed_seconds: float,
) -> None:
    path.write_text(
        "\n".join(
            [
                "# OAC First-Crossing Core Probe",
                "",
                f"- exact coprime positive rows with `u` in `[{min_u}, {max_u}]`",
                f"- completed rows: `{rows_completed}`",
                f"- nonzero legal profiles checked: `{profiles_checked}`",
                f"- inclusion-minimal filters of normalized mass at least `D`: `{cores_written}`",
                f"- exact `D` hits: `{exact_hits}`",
                f"- positive-overshoot cores: `{overshoot_hits}`",
                f"- maximum observed corner count: `{maximum_corner_count}`",
                f"- elapsed seconds: `{elapsed_seconds:.3f}`",
                f"- raw CSV: `{output_csv}`",
                f"- streaming event and witness JSONL: `{output_jsonl}`",
                "",
                "This finite probe tests only the first-crossing core population in",
                "the stated coprime panel. It does not assert decoded endpoints,",
                "integer repayment, a cycle witness, or a carry-completion theorem.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def build_arg_parser() -> argparse.ArgumentParser:
    today = date.today().isoformat().replace("-", "")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-u", type=int, default=3)
    parser.add_argument("--max-u", type=int, default=8)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument(
        "--output-csv", type=Path, default=Path(f"working_data/oac_first_crossing_cores_{today}.csv")
    )
    parser.add_argument(
        "--output-jsonl", type=Path, default=Path(f"working_data/oac_first_crossing_cores_{today}.jsonl")
    )
    parser.add_argument(
        "--output-md", type=Path, default=Path(f"working_data/oac_first_crossing_cores_{today}.md")
    )
    return parser


def run_probe(args: argparse.Namespace, out: TextIO | None) -> dict[str, int]:
    if args.min_u < 2 or args.min_u > args.max_u:
        raise ValueError("require 2 <= min_u <= max_u")
    rows = coprime_positive_rows(args.min_u, args.max_u)
    for path in (args.output_csv, args.output_jsonl, args.output_md):
        path.parent.mkdir(parents=True, exist_ok=True)

    started = time.monotonic()
    rows_completed = profiles_checked = cores_written = exact_hits = overshoot_hits = max_corners = 0
    with args.output_csv.open("w", newline="", encoding="utf-8") as csv_handle, args.output_jsonl.open(
        "w", encoding="utf-8"
    ) as jsonl_handle:
        writer = csv.DictWriter(csv_handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        jsonl_handle.write(json.dumps({"event": "start", "min_u": args.min_u, "max_u": args.max_u}) + "\n")
        csv_handle.flush()
        jsonl_handle.flush()
        for u, z, denominator in rows:
            row_cores, row_profiles = _row_cores(
                u=u, z=z, denominator=denominator, out=out, heartbeat_seconds=args.heartbeat_seconds
            )
            for core in row_cores:
                writer.writerow(
                    {
                        "n": core.n,
                        "u": core.u,
                        "z": core.z,
                        "denominator": core.denominator,
                        "profiles_checked": core.profiles_checked,
                        "parent_bridge": json.dumps(core.parent),
                        "child_bridge": json.dumps(core.child),
                        "filter_normalized_mass": core.normalized_mass,
                        "overshoot": core.overshoot,
                        "corner_count": core.corner_count,
                        "principal": int(core.corner_count == 1),
                    }
                )
                jsonl_handle.write(json.dumps({"event": "core", **core.__dict__}) + "\n")
            rows_completed += 1
            profiles_checked += row_profiles
            cores_written += len(row_cores)
            exact_hits += sum(core.overshoot == 0 for core in row_cores)
            overshoot_hits += sum(core.overshoot > 0 for core in row_cores)
            max_corners = max(max_corners, max((core.corner_count for core in row_cores), default=0))
            jsonl_handle.write(
                json.dumps(
                    {
                        "event": "row_complete",
                        "u": u,
                        "z": z,
                        "profiles_checked": row_profiles,
                        "cores": len(row_cores),
                    }
                )
                + "\n"
            )
            csv_handle.flush()
            jsonl_handle.flush()
            elapsed = time.monotonic() - started
            _write_summary(
                args.output_md,
                min_u=args.min_u,
                max_u=args.max_u,
                rows_completed=rows_completed,
                profiles_checked=profiles_checked,
                cores_written=cores_written,
                exact_hits=exact_hits,
                overshoot_hits=overshoot_hits,
                maximum_corner_count=max_corners,
                output_csv=args.output_csv,
                output_jsonl=args.output_jsonl,
                elapsed_seconds=elapsed,
            )
            if out is not None:
                print(
                    f"[row] (u,z)=({u},{z}) profiles={row_profiles} cores={len(row_cores)} total_cores={cores_written}",
                    file=out,
                    flush=True,
                )
    return {
        "rows_completed": rows_completed,
        "profiles_checked": profiles_checked,
        "cores_written": cores_written,
        "exact_hits": exact_hits,
        "overshoot_hits": overshoot_hits,
        "maximum_corner_count": max_corners,
    }


def main() -> None:
    args = build_arg_parser().parse_args()
    run_probe(args, out=sys.stdout)


if __name__ == "__main__":
    main()
