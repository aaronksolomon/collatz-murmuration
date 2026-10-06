#!/usr/bin/env python3
"""Classify primitive unit seams in completed APS mismatch censuses.

Inputs are exact legal inverse-top lift CSVs. Hits, completed-row summaries,
events, and progress checkpoints are flushed throughout the scan.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import dataclass, field
from datetime import date
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_prescribed_unit_seam import primitive_seam_templates
from tools.probe_aps_top_mask_parity_atlas import longest_cyclic_zero_run

HIT_FIELDS = [
    "source_csv",
    "n",
    "u",
    "z",
    "denominator",
    "lift_index",
    "parent_bridge",
    "child_bridge",
    "top_set",
    "quantizer_mismatch",
    "rotation",
    "sign",
    "mismatch_norm_infinity",
    "longest_mismatch_zero_run",
]
ROW_FIELDS = [
    "source_csv",
    "n",
    "u",
    "z",
    "denominator",
    "primitive_seam_eligible",
    "lifts_scanned",
    "seam_hits",
    "positive_hits",
    "negative_hits",
    "distinct_rotations",
    "first_hit_lift_index",
    "outcome",
]
REQUIRED_FIELDS = {
    "n",
    "u",
    "z",
    "denominator",
    "lift_index",
    "parent_bridge",
    "child_bridge",
    "top_set",
    "quantizer_mismatch",
}


@dataclass
class RowCounts:
    source_csv: str
    n: int
    u: int
    z: int
    denominator: int
    lifts: int = 0
    hits: int = 0
    positive: int = 0
    negative: int = 0
    rotations: set[int] = field(default_factory=set)
    first_hit: int | None = None


def seam_lookup(u: int) -> dict[tuple[int, ...], tuple[int, int]]:
    """Return exact signed primitive seams under the probe convention."""
    if u < 6:
        return {}
    return {item.delta: (item.rotation, item.sign) for item in primitive_seam_templates(u)}


def classify_mismatch(mismatch: Sequence[int]) -> tuple[int, int] | None:
    """Return ``(rotation, sign)`` exactly for a primitive seam."""
    return seam_lookup(len(mismatch)).get(tuple(mismatch))


def _write_checkpoint(path: Path, status: str, counters: dict[str, object], row: RowCounts | None) -> None:
    current = (
        None
        if row is None
        else {
            "source_csv": row.source_csv,
            "row": [row.u, row.z],
            "lifts_scanned": row.lifts,
            "seam_hits": row.hits,
        }
    )
    path.write_text(
        json.dumps({"status": status, "counters": counters, "current": current}, indent=2) + "\n",
        encoding="utf-8",
    )


def _row_record(row: RowCounts) -> dict[str, object]:
    eligible = row.u >= 6
    return {
        "source_csv": row.source_csv,
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "denominator": row.denominator,
        "primitive_seam_eligible": int(eligible),
        "lifts_scanned": row.lifts,
        "seam_hits": row.hits,
        "positive_hits": row.positive,
        "negative_hits": row.negative,
        "distinct_rotations": json.dumps(sorted(row.rotations)),
        "first_hit_lift_index": "" if row.first_hit is None else row.first_hit,
        "outcome": "ineligible-u<6" if not eligible else ("sat" if row.hits else "unsat"),
    }


def _write_summary(path: Path, status: str, counters: dict[str, object], rows: Sequence[dict[str, object]]) -> None:
    lines = [
        "# APS Existing-Census Unit-Seam Classification",
        "",
        f"Status: {status}",
        "",
        "Exact classification of previously completed legal inverse-top lift censuses.",
        "No claim is made outside the input CSV domains.",
        "",
        f"- input files: `{counters['input_files']}`",
        f"- lifts scanned: `{counters['lifts']}`",
        f"- completed rows: `{counters['rows']}`",
        f"- primitive seam hits: `{counters['hits']}`",
        "",
        "| $(u,z)$ | lifts | eligible | seam hits | rotations | outcome |",
        "|---|---:|---:|---:|---|---|",
    ]
    for row in rows:
        lines.append(
            f"| $({row['u']},{row['z']})$ | {row['lifts_scanned']} | "
            f"{row['primitive_seam_eligible']} | {row['seam_hits']} | "
            f"`{row['distinct_rotations']}` | {row['outcome']} |"
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def run_analysis(args: argparse.Namespace, *, out: TextIO | None = sys.stdout) -> dict[str, object]:  # noqa: C901
    """Scan input lift CSVs and stream exact seam classifications."""
    prefix = Path(args.output_prefix)
    prefix.parent.mkdir(parents=True, exist_ok=True)
    hits_path = Path(f"{prefix}_hits.csv")
    rows_path = Path(f"{prefix}_rows.csv")
    events_path = Path(f"{prefix}_events.jsonl")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    summary_path = Path(f"{prefix}_summary.md")
    counters: dict[str, object] = {"input_files": len(args.inputs), "lifts": 0, "rows": 0, "hits": 0}
    completed: list[dict[str, object]] = []
    _write_checkpoint(checkpoint_path, "starting", counters, None)
    _write_summary(summary_path, "running", counters, completed)
    started = last_progress = time.monotonic()

    with (
        hits_path.open("w", newline="", encoding="utf-8") as hit_handle,
        rows_path.open("w", newline="", encoding="utf-8") as row_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        hit_writer = csv.DictWriter(hit_handle, fieldnames=HIT_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        hit_writer.writeheader()
        row_writer.writeheader()
        hit_handle.flush()
        row_handle.flush()
        event_handle.write(json.dumps({"event": "start", "date": date.today().isoformat()}) + "\n")
        event_handle.flush()
        current: RowCounts | None = None
        lookups: dict[int, dict[tuple[int, ...], tuple[int, int]]] = {}

        def finish_row() -> None:
            nonlocal current
            if current is None:
                return
            record = _row_record(current)
            row_writer.writerow(record)
            row_handle.flush()
            completed.append(record)
            counters["rows"] = int(counters["rows"]) + 1
            event_handle.write(json.dumps({"event": "row_complete", **record}) + "\n")
            event_handle.flush()
            _write_checkpoint(checkpoint_path, "running", counters, None)
            _write_summary(summary_path, "running", counters, completed)
            if out is not None:
                print(
                    f"[row] u={current.u} z={current.z} lifts={current.lifts} "
                    f"hits={current.hits} outcome={record['outcome']}",
                    file=out,
                    flush=True,
                )
            current = None

        for input_path in args.inputs:
            source = str(input_path)
            with Path(input_path).open(newline="", encoding="utf-8") as source_handle:
                reader = csv.DictReader(source_handle)
                missing = REQUIRED_FIELDS.difference(reader.fieldnames or ())
                if missing:
                    raise ValueError(f"{input_path}: missing fields {sorted(missing)}")
                for raw in reader:
                    u, z = int(raw["u"]), int(raw["z"])
                    if current is None or (current.source_csv, current.u, current.z) != (source, u, z):
                        finish_row()
                        current = RowCounts(source, int(raw["n"]), u, z, int(raw["denominator"]))
                    mismatch = tuple(json.loads(raw["quantizer_mismatch"]))
                    if len(mismatch) != u:
                        raise ValueError(f"{input_path}: lift {raw['lift_index']} mismatch length != u")
                    current.lifts += 1
                    counters["lifts"] = int(counters["lifts"]) + 1
                    classification = lookups.setdefault(u, seam_lookup(u)).get(mismatch)
                    if classification is not None:
                        rotation, sign = classification
                        lift_index = int(raw["lift_index"])
                        current.hits += 1
                        current.positive += int(sign > 0)
                        current.negative += int(sign < 0)
                        current.rotations.add(rotation)
                        current.first_hit = lift_index if current.first_hit is None else current.first_hit
                        counters["hits"] = int(counters["hits"]) + 1
                        record = {
                            "source_csv": source,
                            "n": raw["n"],
                            "u": raw["u"],
                            "z": raw["z"],
                            "denominator": raw["denominator"],
                            "lift_index": raw["lift_index"],
                            "parent_bridge": raw["parent_bridge"],
                            "child_bridge": raw["child_bridge"],
                            "top_set": raw["top_set"],
                            "quantizer_mismatch": raw["quantizer_mismatch"],
                            "rotation": rotation,
                            "sign": sign,
                            "mismatch_norm_infinity": max(abs(value) for value in mismatch),
                            "longest_mismatch_zero_run": longest_cyclic_zero_run(mismatch),
                        }
                        hit_writer.writerow(record)
                        hit_handle.flush()
                        event_handle.write(json.dumps({"event": "hit", **record}) + "\n")
                        event_handle.flush()
                        if out is not None:
                            print(
                                f"[hit] u={u} z={z} lift={lift_index} rotation={rotation} sign={sign}",
                                file=out,
                                flush=True,
                            )
                    now = time.monotonic()
                    if (
                        int(counters["lifts"]) % args.checkpoint_interval == 0
                        or now - last_progress >= args.heartbeat_seconds
                    ):
                        _write_checkpoint(checkpoint_path, "running", counters, current)
                        if out is not None:
                            progress = (
                                f"[heartbeat] lifts={counters['lifts']} hits={counters['hits']} "
                                f"elapsed={now - started:.1f}s"
                            )
                            print(
                                progress,
                                file=out,
                                flush=True,
                            )
                        last_progress = now
        finish_row()

    counters["elapsed_seconds"] = time.monotonic() - started
    _write_checkpoint(checkpoint_path, "completed", counters, None)
    _write_summary(summary_path, "completed", counters, completed)
    if out is not None:
        print(
            f"[done] lifts={counters['lifts']} rows={counters['rows']} hits={counters['hits']} "
            f"elapsed={counters['elapsed_seconds']:.1f}s",
            file=out,
            flush=True,
        )
    return counters


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", dest="inputs", action="append", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-interval", type=int, default=10_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.checkpoint_interval < 1 or args.heartbeat_seconds <= 0:
        raise SystemExit("checkpoint interval and heartbeat must be positive")
    run_analysis(args)


if __name__ == "__main__":
    main()
