#!/usr/bin/env python3
"""Stream exact geometry of APS nearest-shadow valuation failures.

For every legal bridge in a bounded coprime positive panel, this probe forms
the APS-R1 nearest shadow and compares its coordinatewise 2-adic valuation
with the APS-R3 target ``H-L_t``.  It records failure support, cyclic gaps,
distance from the legal top band, the longest fully coherent proper window,
and the covering radius of the failure set.

These are support-geometry diagnostics.  A coherent window is not called a
holonomy witness, and the probe makes no claim about top-debt compatibility,
neutral filters, cycles, or behavior outside the exact finite panel.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from collections import Counter
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import Iterator, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_pseudocycles import nearest_integer, transfer_character, two_adic_valuation
from tools.probe_oac_variational_bottom_shapes import (
    legal_gap_word,
    lower_mechanical_increments,
    row_denominator,
)

PROFILE_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "profile_index",
    "bridge",
    "height",
    "area",
    "top_phases",
    "shadow",
    "residual",
    "residual_support",
    "target_valuations",
    "actual_valuations",
    "valuation_gaps",
    "failure_phases",
    "failure_count",
    "failure_fraction",
    "failure_cyclic_spacings",
    "longest_coherent_window",
    "failure_covering_radius",
    "minimum_failure_arc",
    "top_failure_count",
    "minimum_failure_top_distance",
    "maximum_failure_top_distance",
    "residual_failure_overlap",
    "failure_sign_changes",
    "max_abs_valuation_gap",
    "integral_shadow",
    "valuation_coherent",
]

ROW_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "profiles",
    "positive_shadows",
    "integral_shadows",
    "valuation_coherent_nonintegral",
    "failure_profiles",
    "minimum_failure_count",
    "maximum_failure_count",
    "maximum_longest_coherent_window",
    "maximum_failure_covering_radius",
    "maximum_minimum_failure_arc",
    "maximum_failure_top_distance",
    "adversarial_bridge",
    "failure_count_histogram",
]


@dataclass(frozen=True)
class FailureGeometry:
    phases: tuple[int, ...]
    spacings: tuple[int, ...]
    longest_coherent_window: int
    covering_radius: int
    minimum_arc: int
    sign_changes: int


def coprime_positive_rows(min_u: int, max_u: int) -> list[tuple[int, int, int]]:
    return [
        (u, z, denominator)
        for u in range(min_u, max_u + 1)
        for z in range(1, u)
        if (denominator := row_denominator(u, z)) > 1 and math.gcd(u, z) == 1
    ]


def iter_legal_bridges(u: int, z: int) -> Iterator[tuple[int, ...]]:
    """Yield legal rooted bridges without materializing the row."""
    increments = lower_mechanical_increments(u, z)
    current = [0] * (u + 1)

    def visit(phase: int) -> Iterator[tuple[int, ...]]:
        if phase == u:
            if current[phase] == 0:
                yield tuple(current)
            return
        upper = current[phase] + increments[phase]
        for next_height in range(upper + 1):
            current[phase + 1] = next_height
            yield from visit(phase + 1)
        current[phase + 1] = 0

    yield from visit(0)


def cyclic_distance(left: int, right: int, size: int) -> int:
    forward = (right - left) % size
    backward = (left - right) % size
    return min(forward, backward)


def failure_geometry(valuation_gaps: Sequence[int]) -> FailureGeometry:
    """Return exact cyclic support geometry for nonzero valuation gaps."""
    size = len(valuation_gaps)
    phases = tuple(index for index, gap in enumerate(valuation_gaps) if gap)
    if not phases:
        return FailureGeometry((), (), size, size, 0, 0)
    spacings = (
        (size,)
        if len(phases) == 1
        else tuple((phases[(index + 1) % len(phases)] - phase) % size for index, phase in enumerate(phases))
    )
    longest_coherent = max(spacings) - 1
    covering_radius = max(min(cyclic_distance(phase, failure, size) for failure in phases) for phase in range(size))
    minimum_arc = 1 if len(phases) == 1 else size - max(spacings) + 1
    signs = tuple(1 if valuation_gaps[phase] > 0 else -1 for phase in phases)
    sign_changes = sum(signs[index] != signs[(index + 1) % len(signs)] for index in range(len(signs)))
    return FailureGeometry(phases, spacings, longest_coherent, covering_radius, minimum_arc, sign_changes)


def bridge_profile(
    bridge: tuple[int, ...], *, u: int, z: int, denominator: int, profile_index: int
) -> dict[str, object]:
    increments = lower_mechanical_increments(u, z)
    legal_gap_word(bridge, increments)
    height = max(bridge)
    source = tuple(1 << (height - bridge[phase]) for phase in range(u))
    eta = tuple(Fraction(transfer_character(source, increments, phase), denominator) for phase in range(u))
    shadow = tuple(nearest_integer(value) for value in eta)
    residual = tuple(
        (1 << (increments[phase] + 1)) * shadow[(phase + 1) % u] - 3 * shadow[phase] - source[phase]
        for phase in range(u)
    )
    target = tuple(height - bridge[phase] for phase in range(u))
    actual = tuple(two_adic_valuation(value) if value else None for value in shadow)
    valuation_gaps = tuple(0 if actual[phase] is None else actual[phase] - target[phase] for phase in range(u))
    # A zero shadow cannot satisfy the positive APS-R3 hypothesis and is
    # recorded as a failure even if the numeric placeholder gap is zero.
    failure_mask = tuple(valuation_gaps[phase] if shadow[phase] else -(target[phase] + 1) for phase in range(u))
    geometry = failure_geometry(failure_mask)
    top_phases = tuple(phase for phase in range(u) if bridge[phase] == height)
    top_distances = tuple(min(cyclic_distance(phase, top, u) for top in top_phases) for phase in geometry.phases)
    residual_support = tuple(phase for phase, value in enumerate(residual) if value)
    integral_shadow = not any(residual)
    coherent = all(value > 0 for value in shadow) and not geometry.phases
    return {
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "profile_index": profile_index,
        "bridge": json.dumps(bridge),
        "height": height,
        "area": sum(bridge),
        "top_phases": json.dumps(top_phases),
        "shadow": json.dumps(shadow),
        "residual": json.dumps(residual),
        "residual_support": json.dumps(residual_support),
        "target_valuations": json.dumps(target),
        "actual_valuations": json.dumps(actual),
        "valuation_gaps": json.dumps(failure_mask),
        "failure_phases": json.dumps(geometry.phases),
        "failure_count": len(geometry.phases),
        "failure_fraction": str(Fraction(len(geometry.phases), u)),
        "failure_cyclic_spacings": json.dumps(geometry.spacings),
        "longest_coherent_window": geometry.longest_coherent_window,
        "failure_covering_radius": geometry.covering_radius,
        "minimum_failure_arc": geometry.minimum_arc,
        "top_failure_count": sum(phase in top_phases for phase in geometry.phases),
        "minimum_failure_top_distance": min(top_distances, default=""),
        "maximum_failure_top_distance": max(top_distances, default=""),
        "residual_failure_overlap": len(set(residual_support) & set(geometry.phases)),
        "failure_sign_changes": geometry.sign_changes,
        "max_abs_valuation_gap": max((abs(failure_mask[phase]) for phase in geometry.phases), default=0),
        "integral_shadow": int(integral_shadow),
        "valuation_coherent": int(coherent),
    }


def adversarial_key(record: dict[str, object]) -> tuple[int, int, int, int, str]:
    """Rank sparse, widely separated valuation-failure profiles first."""
    return (
        int(record["longest_coherent_window"]),
        int(record["failure_covering_radius"]),
        -int(record["failure_count"]),
        -int(record["max_abs_valuation_gap"]),
        str(record["bridge"]),
    )


def scan_row(
    *,
    u: int,
    z: int,
    denominator: int,
    profile_writer: csv.DictWriter,
    profile_handle: TextIO,
    event_handle: TextIO,
    checkpoint_path: Path,
    heartbeat_seconds: float,
    checkpoint_interval: int,
    out: TextIO | None,
) -> dict[str, object]:
    profiles = positive = integral = coherent_nonintegral = failures = 0
    failure_counts: Counter[int] = Counter()
    best: dict[str, object] | None = None
    minima: list[int] = []
    maxima: list[int] = []
    maximum_failure_arc = 0
    maximum_top_distance = 0
    last_heartbeat = time.monotonic()
    for profile_index, bridge in enumerate(iter_legal_bridges(u, z), start=1):
        record = bridge_profile(bridge, u=u, z=z, denominator=denominator, profile_index=profile_index)
        profile_writer.writerow(record)
        profiles += 1
        positive += int(all(value > 0 for value in json.loads(str(record["shadow"]))))
        integral += int(record["integral_shadow"])
        coherent_nonintegral += int(record["valuation_coherent"]) and not int(record["integral_shadow"])
        if int(record["failure_count"]):
            failures += 1
            failure_counts[int(record["failure_count"])] += 1
            minima.append(int(record["failure_count"]))
            maxima.append(int(record["failure_count"]))
            maximum_failure_arc = max(maximum_failure_arc, int(record["minimum_failure_arc"]))
            maximum_top_distance = max(maximum_top_distance, int(record["maximum_failure_top_distance"]))
            if best is None or adversarial_key(record) > adversarial_key(best):
                best = record
                event_handle.write(json.dumps({"event": "row_best", **record}) + "\n")
                event_handle.flush()
        if profiles % checkpoint_interval == 0:
            profile_handle.flush()
            checkpoint_path.write_text(
                json.dumps(
                    {
                        "status": "running",
                        "row": [u, z],
                        "profiles": profiles,
                        "current_best": best,
                    },
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
        now = time.monotonic()
        if out is not None and now - last_heartbeat >= heartbeat_seconds:
            print(
                f"[heartbeat] row=({u},{z}) profiles={profiles} failures={failures} "
                f"best_window={0 if best is None else best['longest_coherent_window']}",
                file=out,
                flush=True,
            )
            last_heartbeat = now
    if best is None:
        best = {
            "longest_coherent_window": 0,
            "failure_covering_radius": 0,
            "minimum_failure_arc": 0,
            "maximum_failure_top_distance": 0,
            "bridge": "",
        }
    return {
        "n": u + z,
        "u": u,
        "z": z,
        "denominator": denominator,
        "profiles": profiles,
        "positive_shadows": positive,
        "integral_shadows": integral,
        "valuation_coherent_nonintegral": coherent_nonintegral,
        "failure_profiles": failures,
        "minimum_failure_count": min(minima, default=0),
        "maximum_failure_count": max(maxima, default=0),
        "maximum_longest_coherent_window": best["longest_coherent_window"],
        "maximum_failure_covering_radius": best["failure_covering_radius"],
        "maximum_minimum_failure_arc": maximum_failure_arc,
        "maximum_failure_top_distance": maximum_top_distance,
        "adversarial_bridge": best["bridge"],
        "failure_count_histogram": json.dumps(dict(sorted(failure_counts.items()))),
    }


def _write_summary(path: Path, *, args: argparse.Namespace, totals: dict[str, int], status: str) -> None:
    path.write_text(
        "\n".join(
            [
                "# APS Valuation-Failure Geometry Probe",
                "",
                f"Status: {status}",
                "",
                f"- exact coprime positive rows with `u` in `[{args.min_u}, {args.max_u}]`",
                f"- rows completed: `{totals['rows']}`",
                f"- legal bridges checked: `{totals['profiles']}`",
                f"- positive nearest shadows: `{totals['positive']}`",
                f"- integral nearest shadows: `{totals['integral']}`",
                f"- valuation-coherent nonintegral shadows: `{totals['coherent_nonintegral']}`",
                f"- profiles with valuation failure: `{totals['failures']}`",
                f"- profile rows: `{args.output_prefix}_profiles.csv`",
                f"- row summaries: `{args.output_prefix}_rows.csv`",
                f"- streaming events: `{args.output_prefix}_events.jsonl`",
                "",
                "The recorded windows and radii describe exact support geometry of the",
                "APS-R3 valuation predicate. They are not proper-window holonomy claims.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def build_arg_parser() -> argparse.ArgumentParser:
    today = date.today().isoformat().replace("-", "")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-u", type=int, default=3)
    parser.add_argument("--max-u", type=int, default=12)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-interval", type=int, default=100)
    parser.add_argument(
        "--output-prefix", type=Path, default=Path(f"working_data/adversarial_pseudocycle/aps_geometry_{today}")
    )
    return parser


def run_probe(args: argparse.Namespace, out: TextIO | None) -> dict[str, int]:
    if args.min_u < 2 or args.min_u > args.max_u:
        raise ValueError("require 2 <= min-u <= max-u")
    if args.checkpoint_interval < 1:
        raise ValueError("checkpoint-interval must be positive")
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = {
        "profiles": Path(f"{prefix}_profiles.csv"),
        "rows": Path(f"{prefix}_rows.csv"),
        "events": Path(f"{prefix}_events.jsonl"),
        "checkpoint": Path(f"{prefix}_checkpoint.json"),
        "summary": Path(f"{prefix}_summary.md"),
    }
    totals = {"rows": 0, "profiles": 0, "positive": 0, "integral": 0, "coherent_nonintegral": 0, "failures": 0}
    _write_summary(paths["summary"], args=args, totals=totals, status="running")
    with (
        paths["profiles"].open("w", newline="", encoding="utf-8") as profile_handle,
        paths["rows"].open("w", newline="", encoding="utf-8") as row_handle,
        paths["events"].open("w", encoding="utf-8") as event_handle,
    ):
        profile_writer = csv.DictWriter(profile_handle, fieldnames=PROFILE_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        profile_writer.writeheader()
        row_writer.writeheader()
        event_handle.write(json.dumps({"event": "start", "arguments": vars(args)}, default=str) + "\n")
        for handle in (profile_handle, row_handle, event_handle):
            handle.flush()
        for u, z, denominator in coprime_positive_rows(args.min_u, args.max_u):
            row = scan_row(
                u=u,
                z=z,
                denominator=denominator,
                profile_writer=profile_writer,
                profile_handle=profile_handle,
                event_handle=event_handle,
                checkpoint_path=paths["checkpoint"],
                heartbeat_seconds=args.heartbeat_seconds,
                checkpoint_interval=args.checkpoint_interval,
                out=out,
            )
            row_writer.writerow(row)
            for handle in (profile_handle, row_handle):
                handle.flush()
            totals["rows"] += 1
            totals["profiles"] += int(row["profiles"])
            totals["positive"] += int(row["positive_shadows"])
            totals["integral"] += int(row["integral_shadows"])
            totals["coherent_nonintegral"] += int(row["valuation_coherent_nonintegral"])
            totals["failures"] += int(row["failure_profiles"])
            event_handle.write(json.dumps({"event": "row_complete", **row}) + "\n")
            event_handle.flush()
            paths["checkpoint"].write_text(
                json.dumps({"status": "running", "last_row": [u, z], "totals": totals}, indent=2) + "\n",
                encoding="utf-8",
            )
            _write_summary(paths["summary"], args=args, totals=totals, status="running")
            if out is not None:
                print(
                    f"[row] ({u},{z}) profiles={row['profiles']} failures={row['failure_profiles']} "
                    f"max_window={row['maximum_longest_coherent_window']}",
                    file=out,
                    flush=True,
                )
    paths["checkpoint"].write_text(
        json.dumps({"status": "completed", "totals": totals}, indent=2) + "\n", encoding="utf-8"
    )
    _write_summary(paths["summary"], args=args, totals=totals, status="completed")
    return totals


def main() -> None:
    run_probe(build_arg_parser().parse_args(), out=sys.stdout)


if __name__ == "__main__":
    main()
