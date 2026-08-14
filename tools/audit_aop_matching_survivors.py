#!/usr/bin/env python3
"""Materialize exact feasible-assignment witnesses for B0 matching survivors."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
import time
from dataclasses import dataclass
from decimal import Decimal
from fractions import Fraction
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aop_matching_exact import product_log  # noqa: E402
from tools.probe_aop_matching_fast_fail import (  # noqa: E402
    assignment_product,
    cylinder_states,
    demand_log,
    format_decimal,
    greedy_lower,
)

FIELDS = (
    "source_ordinal",
    "phase",
    "u",
    "z",
    "x_min",
    "rank",
    "design",
    "sample_index",
    "odd_lengths",
    "even_lengths",
    "skeleton_sha256",
    "assignment",
    "assignment_sha256",
    "assignment_distinct",
    "assignment_in_registered_candidates",
    "product_meets_demand",
    "greedy_margin",
    "product_numerator_bits",
    "product_denominator_bits",
    "distinct_cylinder_types",
    "homogeneous_excursions",
    "longest_homogeneous_block",
)


@dataclass
class Totals:
    source_rows: int = 0
    declared_survivors: int = 0
    witnesses_written: int = 0
    verification_failures: int = 0
    min_greedy_margin: str | None = None
    max_greedy_margin: str | None = None


def assignment_fingerprint(assignment: tuple[int, ...]) -> str:
    return hashlib.sha256(",".join(map(str, assignment)).encode()).hexdigest()


def audit_row(source_ordinal: int, row: dict[str, str]) -> dict[str, object]:
    u = int(row["u"])
    z = int(row["z"])
    odd = tuple(json.loads(row["odd_lengths"]))
    even = tuple(json.loads(row["even_lengths"]))
    states = cylinder_states(odd, even, int(row["x_min"]))
    _score, assignment = greedy_lower(states)
    product = assignment_product(states, assignment)
    demand = Fraction(2 ** (u + z), 3**u)
    margin = product_log(product) - demand_log(u, z)
    distinct = len(set(assignment)) == len(assignment)
    registered = all(value in state.candidates for state, value in zip(states, assignment, strict=True))
    return {
        "source_ordinal": source_ordinal,
        "phase": row["phase"],
        "u": u,
        "z": z,
        "x_min": row["x_min"],
        "rank": row["rank"],
        "design": row["design"],
        "sample_index": row["sample_index"],
        "odd_lengths": row["odd_lengths"],
        "even_lengths": row["even_lengths"],
        "skeleton_sha256": row["skeleton_sha256"],
        "assignment": json.dumps(assignment),
        "assignment_sha256": assignment_fingerprint(assignment),
        "assignment_distinct": int(distinct),
        "assignment_in_registered_candidates": int(registered),
        "product_meets_demand": int(product >= demand),
        "greedy_margin": format_decimal(margin),
        "product_numerator_bits": product.numerator.bit_length(),
        "product_denominator_bits": product.denominator.bit_length(),
        "distinct_cylinder_types": row["distinct_cylinder_types"],
        "homogeneous_excursions": row["homogeneous_excursions"],
        "longest_homogeneous_block": row["longest_homogeneous_block"],
    }


def update_totals(totals: Totals, row: dict[str, object]) -> None:
    totals.witnesses_written += 1
    verified = all(
        int(row[field]) == 1
        for field in ("assignment_distinct", "assignment_in_registered_candidates", "product_meets_demand")
    )
    totals.verification_failures += not verified
    margin = Decimal(str(row["greedy_margin"]))
    if totals.min_greedy_margin is None or margin < Decimal(totals.min_greedy_margin):
        totals.min_greedy_margin = str(row["greedy_margin"])
    if totals.max_greedy_margin is None or margin > Decimal(totals.max_greedy_margin):
        totals.max_greedy_margin = str(row["greedy_margin"])


def write_checkpoint(path: Path, status: str, totals: Totals, current: dict[str, object]) -> None:
    payload = {"status": status, "totals": vars(totals), "current": current, "updated_unix": time.time()}
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def write_manifest(path: Path, status: str, source: Path, prefix: Path, totals: Totals) -> None:
    path.write_text(
        "\n".join(
            (
                "# AOP Direction-02 Matching-Survivor Witness Audit Manifest",
                "",
                f"Status: {status}",
                "",
                f"- Frozen B0 source: `{source}`",
                f"- Witness stream: `{prefix}_records.csv`",
                f"- Checkpoint: `{prefix}_checkpoint.json`",
                "- Verification: exact rational demand comparison; distinct registered candidate assignment.",
                "- Scope: only B0 rows already classified `greedy_survivor`; no new skeleton generation.",
                f"- Terminal counters: `{json.dumps(vars(totals), sort_keys=True)}`",
                "",
            )
        ),
        encoding="utf-8",
    )


def run_audit(args: argparse.Namespace, *, out: TextIO | None = None) -> Totals:
    out = out or sys.stdout
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    records_path = Path(f"{prefix}_records.csv")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    manifest_path = Path(f"{prefix}_summary.md")
    with args.source.open(newline="", encoding="utf-8") as source_handle:
        source_rows = list(csv.DictReader(source_handle))
    totals = Totals(
        source_rows=len(source_rows),
        declared_survivors=sum(row["classification"] == "greedy_survivor" for row in source_rows),
    )
    with records_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        handle.flush()
        write_checkpoint(checkpoint_path, "starting", totals, {})
        write_manifest(manifest_path, "running", args.source, prefix, totals)
        last_heartbeat = time.monotonic()
        for source_ordinal, source_row in enumerate(source_rows, start=1):
            if source_row["classification"] != "greedy_survivor":
                continue
            row = audit_row(source_ordinal, source_row)
            update_totals(totals, row)
            writer.writerow(row)
            handle.flush()
            now = time.monotonic()
            if (
                totals.witnesses_written % args.checkpoint_interval == 0
                or now - last_heartbeat >= args.heartbeat_seconds
            ):
                write_checkpoint(
                    checkpoint_path,
                    "running",
                    totals,
                    {"source_ordinal": source_ordinal, "witnesses_written": totals.witnesses_written},
                )
                print(
                    f"[heartbeat] witnesses={totals.witnesses_written}/{totals.declared_survivors} "
                    f"failures={totals.verification_failures}",
                    file=out,
                    flush=True,
                )
                last_heartbeat = now
    write_checkpoint(checkpoint_path, "completed", totals, {})
    write_manifest(manifest_path, "completed", args.source, prefix, totals)
    print(f"[completed] {json.dumps(vars(totals), sort_keys=True)}", file=out, flush=True)
    return totals


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-interval", type=int, default=25)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    args = parser.parse_args()
    if args.checkpoint_interval <= 0 or args.heartbeat_seconds <= 0:
        parser.error("checkpoint interval and heartbeat must be positive")
    return args


if __name__ == "__main__":
    run_audit(parse_args())
