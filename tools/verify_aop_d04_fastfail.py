#!/usr/bin/env python3
"""Verify the completed and partial AOP Direction-04 fast-fail outputs."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aop_d04_fastfail import read_lift_records

ROOT_RADII = (34, 36, 38, 38, 38, 38)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def read_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def main() -> int:
    base = Path("working_data/actual-orbit-packing")
    fast_dir = base / "d04-fastfail-02"
    depth_dir = base / "d04-depth-03"
    source = base / "first-hit-shell-01/probe_records.csv"
    fast_rows = read_rows(fast_dir / "radius.csv")
    depth_rows = read_rows(depth_dir / "radius.csv")

    root_terminal = [
        row for row in fast_rows if row["gate"] == "R" and row["status"] == "excluded"
    ]
    assert tuple(int(row["radius"]) for row in root_terminal) == ROOT_RADII
    assert all(int(row["root_minimum_pruned"]) == 0 for row in fast_rows + depth_rows)

    depth_one_terminal = [
        row
        for row in fast_rows
        if row["gate"] == "S" and row["depth"] == "1" and row["status"] in {"excluded", "state_cap"}
    ]
    assert depth_one_terminal[0]["status"] == "excluded"
    assert int(depth_one_terminal[0]["radius"]) == 38
    assert all(row["status"] == "state_cap" for row in depth_one_terminal[1:])
    assert all(int(row["radius"]) == 26 for row in depth_one_terminal[1:])

    depth_terminal = [row for row in depth_rows if row["status"] == "state_cap"]
    depth_cap_tuples = [
        (int(row["depth"]), int(row["radius"]), int(row["survivor_states"]))
        for row in depth_terminal
    ]
    assert depth_cap_tuples == [
        (2, 21, 5_000_001),
        (3, 19, 5_000_001),
    ]

    lift_records = read_lift_records(source)
    mechanical, delayed = lift_records[:2]
    assert (mechanical.k, mechanical.determinant, mechanical.lift, mechanical.defect) == (3, 5, 4, 0)
    assert (delayed.k, delayed.determinant, delayed.lift, str(delayed.defect)) == (3, 5, 2, "4/27")
    assert delayed.max_delay > mechanical.max_delay
    assert delayed.support > mechanical.support
    assert delayed.defect > mechanical.defect

    payload = {
        "status": "verified",
        "lift_joint_witness": {
            "K": 3,
            "D_K": 5,
            "lower_metrics_lift": 4,
            "higher_metrics_lift": 2,
            "higher_defect": "4/27",
        },
        "optimizer_exclusion_radii": ROOT_RADII,
        "root_minimum_pruned": 0,
        "depth_one_completed_terminal_records": len(depth_one_terminal),
        "sharp_depth_caps": {"S2": 21, "S3": 19},
        "artifacts": {
            "fast_radius_sha256": sha256(fast_dir / "radius.csv"),
            "fast_events_sha256": sha256(fast_dir / "events.jsonl"),
            "depth_radius_sha256": sha256(depth_dir / "radius.csv"),
            "depth_events_sha256": sha256(depth_dir / "events.jsonl"),
        },
        "scope": "finite output replay; the S=1 sweep is intentionally partial",
    }
    output = depth_dir / "verification.json"
    temporary = output.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(output)
    print(json.dumps(payload, sort_keys=True), flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
