#!/usr/bin/env python3
"""Measure the coupled APS mismatch map on legal one-cell bridge edges.

Vertices come from a completed canonical inverse-top census.  Two parents are
adjacent when one is obtained from the other by adding one cell at one
non-root phase.  The scan records how far the coupled mismatch jumps, whether
unit-charge/low-support adversaries cluster on those edges, and whether an
exact zero is reached.  Loading and edge progress are checkpointed and all
accepted edge witnesses are flushed immediately.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from collections import Counter
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.analyze_aps_seam_spectrum import SeamData, seam_data
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments

REQUIRED_FIELDS = {
    "n",
    "u",
    "z",
    "denominator",
    "lift_index",
    "parent_bridge",
    "quantizer_mismatch",
}

EDGE_FIELDS = [
    "source_csv",
    "n",
    "u",
    "z",
    "denominator",
    "phase",
    "lower_lift_index",
    "upper_lift_index",
    "lower_parent",
    "upper_parent",
    "lower_mismatch",
    "upper_mismatch",
    "mismatch_jump",
    "jump_support",
    "jump_norm_infinity",
    "lower_support",
    "upper_support",
    "lower_active_span",
    "upper_active_span",
    "lower_charge",
    "upper_charge",
    "incident_unit_charge",
    "incident_low_support",
    "zero_endpoint",
    "candidate_reasons",
]

ROW_FIELDS = [
    "source_csv",
    "n",
    "u",
    "z",
    "denominator",
    "vertices",
    "one_cell_edges",
    "minimum_jump_support",
    "maximum_jump_support",
    "minimum_jump_norm",
    "maximum_jump_norm",
    "unit_charge_incident_edges",
    "low_support_incident_edges",
    "zero_endpoint_edges",
]


@dataclass(frozen=True)
class Vertex:
    lift_index: int
    parent: tuple[int, ...]
    mismatch: tuple[int, ...]
    seam: SeamData


def _write_checkpoint(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def _write_summary(path: Path, status: str, counters: dict[str, int], rows: list[dict[str, object]]) -> None:
    lines = [
        "# APS Coupled Mismatch Adjacency Analysis",
        "",
        f"Status: {status}",
        "",
        "Exact one-cell adjacency analysis on completed coupled parent censuses.",
        "No graph completeness is claimed outside the input vertex domains.",
        "",
        f"- vertices loaded: `{counters['vertices']}`",
        f"- one-cell edges scanned: `{counters['edges']}`",
        f"- streamed edge candidates: `{counters['candidates']}`",
        "",
        "| $(u,z)$ | vertices | edges | jump support min/max | jump norm min/max | unit edges | low-rank edges |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for row in rows:
        lines.append(
            f"| $({row['u']},{row['z']})$ | {row['vertices']} | {row['one_cell_edges']} | "
            f"{row['minimum_jump_support']}/{row['maximum_jump_support']} | "
            f"{row['minimum_jump_norm']}/{row['maximum_jump_norm']} | "
            f"{row['unit_charge_incident_edges']} | {row['low_support_incident_edges']} |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _candidate_reasons(
    lower: Vertex,
    upper: Vertex,
    jump_support: int,
    jump_norm: int,
    minimum_support: int | None,
    minimum_norm: int | None,
    rank_threshold: int,
) -> tuple[str, ...]:
    reasons = []
    if abs(lower.seam.charge or 0) == 1 or abs(upper.seam.charge or 0) == 1:
        reasons.append("incident_unit_charge")
    if min(lower.seam.support_size, upper.seam.support_size) <= rank_threshold:
        reasons.append("incident_low_support")
    if minimum_support is None or jump_support < minimum_support:
        reasons.append("new_minimum_jump_support")
    if minimum_norm is None or jump_norm < minimum_norm:
        reasons.append("new_minimum_jump_norm")
    return tuple(reasons)


def _load_rows(
    path: Path,
    *,
    counters: dict[str, int],
    checkpoint_path: Path,
    heartbeat_seconds: float,
    out: TextIO | None,
) -> list[tuple[tuple[str, int, int], int, int, dict[tuple[int, ...], Vertex]]]:
    groups: list[tuple[tuple[str, int, int], int, int, dict[tuple[int, ...], Vertex]]] = []
    current_key: tuple[str, int, int] | None = None
    current_n = current_denominator = 0
    vertices: dict[tuple[int, ...], Vertex] = {}
    last_progress = time.monotonic()
    increments_cache: dict[tuple[int, int], tuple[int, ...]] = {}
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        missing = REQUIRED_FIELDS.difference(reader.fieldnames or ())
        if missing:
            raise ValueError(f"{path}: missing fields {sorted(missing)}")
        for raw in reader:
            u, z = int(raw["u"]), int(raw["z"])
            key = (str(path), u, z)
            if current_key is not None and key != current_key:
                groups.append((current_key, current_n, current_denominator, vertices))
                vertices = {}
            if key != current_key:
                current_key = key
                current_n = int(raw["n"])
                current_denominator = int(raw["denominator"])
            parent = tuple(json.loads(raw["parent_bridge"]))
            mismatch = tuple(json.loads(raw["quantizer_mismatch"]))
            if parent in vertices:
                raise ValueError(f"duplicate parent bridge in {path}: {parent}")
            vertices[parent] = Vertex(
                lift_index=int(raw["lift_index"]),
                parent=parent,
                mismatch=mismatch,
                seam=seam_data(
                    mismatch,
                    increments_cache.setdefault((u, z), lower_mechanical_increments(u, z)),
                    current_denominator,
                ),
            )
            counters["vertices"] += 1
            now = time.monotonic()
            if now - last_progress >= heartbeat_seconds:
                _write_checkpoint(
                    checkpoint_path,
                    {"status": "loading", "counters": counters, "current": {"u": u, "z": z}},
                )
                if out is not None:
                    print(f"[heartbeat] stage=load vertices={counters['vertices']}", file=out, flush=True)
                last_progress = now
    if current_key is not None:
        groups.append((current_key, current_n, current_denominator, vertices))
    return groups


def run_analysis(args: argparse.Namespace, *, out: TextIO | None = sys.stdout) -> dict[str, int]:  # noqa: C901
    prefix = Path(args.output_prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    edges_path = Path(f"{prefix}_candidates.csv")
    rows_path = Path(f"{prefix}_rows.csv")
    histograms_path = Path(f"{prefix}_histograms.csv")
    events_path = Path(f"{prefix}_events.jsonl")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    summary_path = Path(f"{prefix}_summary.md")
    counters = {"vertices": 0, "edges": 0, "candidates": 0}
    _write_checkpoint(checkpoint_path, {"status": "starting", "counters": counters, "current": None})
    _write_summary(summary_path, "running", counters, [])
    groups = []
    for input_path in args.inputs:
        groups.extend(
            _load_rows(
                Path(input_path),
                counters=counters,
                checkpoint_path=checkpoint_path,
                heartbeat_seconds=args.heartbeat_seconds,
                out=out,
            )
        )

    completed: list[dict[str, object]] = []
    with (
        edges_path.open("w", newline="", encoding="utf-8") as edge_handle,
        rows_path.open("w", newline="", encoding="utf-8") as row_handle,
        histograms_path.open("w", newline="", encoding="utf-8") as histogram_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        edge_writer = csv.DictWriter(edge_handle, fieldnames=EDGE_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        histogram_writer = csv.DictWriter(
            histogram_handle, fieldnames=("source_csv", "u", "z", "metric", "value", "count")
        )
        edge_writer.writeheader()
        row_writer.writeheader()
        histogram_writer.writeheader()
        edge_handle.flush()
        row_handle.flush()
        histogram_handle.flush()
        event_handle.write(json.dumps({"event": "start", "date": date.today().isoformat()}) + "\n")
        event_handle.flush()
        last_progress = time.monotonic()
        for (source, u, z), n, denominator, vertices in groups:
            jump_support_hist: Counter[int] = Counter()
            jump_norm_hist: Counter[int] = Counter()
            row_edges = unit_edges = low_edges = zero_edges = 0
            minimum_support: int | None = None
            maximum_support = 0
            minimum_norm: int | None = None
            maximum_norm = 0
            for parent, lower in vertices.items():
                for phase in range(1, u):
                    neighbor_list = list(parent)
                    neighbor_list[phase] += 1
                    upper = vertices.get(tuple(neighbor_list))
                    if upper is None:
                        continue
                    jump = tuple(b - a for a, b in zip(lower.mismatch, upper.mismatch, strict=True))
                    jump_support = sum(value != 0 for value in jump)
                    jump_norm = max(map(abs, jump))
                    reasons = _candidate_reasons(
                        lower,
                        upper,
                        jump_support,
                        jump_norm,
                        minimum_support,
                        minimum_norm,
                        args.rank_threshold,
                    )
                    minimum_support = jump_support if minimum_support is None else min(minimum_support, jump_support)
                    maximum_support = max(maximum_support, jump_support)
                    minimum_norm = jump_norm if minimum_norm is None else min(minimum_norm, jump_norm)
                    maximum_norm = max(maximum_norm, jump_norm)
                    jump_support_hist[jump_support] += 1
                    jump_norm_hist[jump_norm] += 1
                    incident_unit = int(abs(lower.seam.charge or 0) == 1 or abs(upper.seam.charge or 0) == 1)
                    incident_low = int(
                        min(lower.seam.support_size, upper.seam.support_size) <= args.rank_threshold
                    )
                    zero_endpoint = int(not any(lower.mismatch) or not any(upper.mismatch))
                    row_edges += 1
                    unit_edges += incident_unit
                    low_edges += incident_low
                    zero_edges += zero_endpoint
                    counters["edges"] += 1
                    if reasons:
                        record = {
                            "source_csv": source,
                            "n": n,
                            "u": u,
                            "z": z,
                            "denominator": denominator,
                            "phase": phase,
                            "lower_lift_index": lower.lift_index,
                            "upper_lift_index": upper.lift_index,
                            "lower_parent": json.dumps(lower.parent),
                            "upper_parent": json.dumps(upper.parent),
                            "lower_mismatch": json.dumps(lower.mismatch),
                            "upper_mismatch": json.dumps(upper.mismatch),
                            "mismatch_jump": json.dumps(jump),
                            "jump_support": jump_support,
                            "jump_norm_infinity": jump_norm,
                            "lower_support": lower.seam.support_size,
                            "upper_support": upper.seam.support_size,
                            "lower_active_span": lower.seam.active_span,
                            "upper_active_span": upper.seam.active_span,
                            "lower_charge": "" if lower.seam.charge is None else lower.seam.charge,
                            "upper_charge": "" if upper.seam.charge is None else upper.seam.charge,
                            "incident_unit_charge": incident_unit,
                            "incident_low_support": incident_low,
                            "zero_endpoint": zero_endpoint,
                            "candidate_reasons": json.dumps(reasons),
                        }
                        edge_writer.writerow(record)
                        edge_handle.flush()
                        counters["candidates"] += 1
                        if incident_unit:
                            event_handle.write(json.dumps({"event": "unit_edge", **record}) + "\n")
                            event_handle.flush()
                    now = time.monotonic()
                    if now - last_progress >= args.heartbeat_seconds:
                        _write_checkpoint(
                            checkpoint_path,
                            {"status": "scanning", "counters": counters, "current": {"u": u, "z": z}},
                        )
                        if out is not None:
                            print(f"[heartbeat] stage=edges edges={counters['edges']}", file=out, flush=True)
                        last_progress = now
            row_record = {
                "source_csv": source,
                "n": n,
                "u": u,
                "z": z,
                "denominator": denominator,
                "vertices": len(vertices),
                "one_cell_edges": row_edges,
                "minimum_jump_support": minimum_support,
                "maximum_jump_support": maximum_support,
                "minimum_jump_norm": minimum_norm,
                "maximum_jump_norm": maximum_norm,
                "unit_charge_incident_edges": unit_edges,
                "low_support_incident_edges": low_edges,
                "zero_endpoint_edges": zero_edges,
            }
            row_writer.writerow(row_record)
            row_handle.flush()
            for metric, histogram in (("jump_support", jump_support_hist), ("jump_norm", jump_norm_hist)):
                for value, count in sorted(histogram.items()):
                    histogram_writer.writerow(
                        {"source_csv": source, "u": u, "z": z, "metric": metric, "value": value, "count": count}
                    )
            histogram_handle.flush()
            completed.append(row_record)
            event_handle.write(json.dumps({"event": "row_complete", **row_record}) + "\n")
            event_handle.flush()
            _write_summary(summary_path, "running", counters, completed)
            if out is not None:
                print(
                    f"[row] u={u} z={z} vertices={len(vertices)} edges={row_edges} "
                    f"jump_support={minimum_support}..{maximum_support}",
                    file=out,
                    flush=True,
                )

    _write_checkpoint(checkpoint_path, {"status": "completed", "counters": counters, "current": None})
    _write_summary(summary_path, "completed", counters, completed)
    if out is not None:
        print(f"[done] counters={counters}", file=out, flush=True)
    return counters


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", dest="inputs", action="append", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--rank-threshold", type=int, default=4)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.rank_threshold < 0 or args.heartbeat_seconds <= 0:
        raise SystemExit("rank threshold must be nonnegative and heartbeat must be positive")
    run_analysis(args)


if __name__ == "__main__":
    main()
