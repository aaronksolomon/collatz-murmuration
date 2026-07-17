#!/usr/bin/env python3
"""Promote compact canonical tables used by the explainer rho figures.

This is intentionally pinned to reviewed 2026-07-12 runs.  It never selects
the newest file in ``working_data``: changing a figure's source requires an
explicit source update and a new tracked dataset.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKING = ROOT / "working_data" / "rho_divisibility"
DATA = ROOT / "data"

PANEL_SOURCES = {
    "long_range": WORKING / "rho_cf_long_range_panel_overnight_6h_20260712_20260712T053036Z.csv",
    "uniform_adaptive": WORKING / "rho_cf_uniform_adaptive_panel_6h_20260712_20260712T053217Z.csv",
}
HIGH_EPOCH_SOURCE = WORKING / "high_epoch_A1e4_graph_panel_6h_20260712T041623Z.aggregate.jsonl"

PANEL_FIELDS = (
    "panel",
    "run_id",
    "row_n",
    "row_u",
    "denominator",
    "total_words",
    "samples",
    "occupied",
    "occupied_frac",
    "poisson_pred",
    "collisions",
    "collision_rate",
    "collision_pred",
    "collision_ratio",
    "cf_rms_est",
    "cf_rms_pred",
    "cf_rms_ratio",
    "seed",
)

FAMILY_ORDER = (
    "uniform_fixed_row",
    "exchange_shell",
    "discrepancy_band",
    "run_defect",
    "integer_suffix",
)


def final_panel_rows(path: Path, panel: str) -> list[dict[str, object]]:
    """Return the last durable checkpoint for each row in one sampled panel."""
    latest: dict[tuple[int, int], dict[str, str]] = {}
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            latest[(int(row["row_n"]), int(row["row_u"]))] = row
    return [
        {field: panel if field == "panel" else row[field] for field in PANEL_FIELDS}
        for _key, row in sorted(latest.items())
    ]


def promote_sampled_panels() -> Path:
    """Write final-row checkpoints from both reviewed sampled panels."""
    output = DATA / "rho_divisibility_sampled_panels_20260712.csv"
    rows = []
    for panel, path in PANEL_SOURCES.items():
        rows.extend(final_panel_rows(path, panel))
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=PANEL_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    print(f"saved {output} ({len(rows)} rows)", flush=True)
    return output


def promote_high_epoch() -> Path:
    """Write a compact family-by-snapshot convergence table."""
    snapshots = [json.loads(line) for line in HIGH_EPOCH_SOURCE.read_text().splitlines() if line.strip()]
    output = DATA / "rho_high_epoch_gcd_panel_20260712.csv"
    fields = (
        "run_id",
        "row_n",
        "row_u",
        "records_scanned",
        "family",
        "records",
        "hits",
        "hit_rate",
        "gcd_1_count",
        "gcd_47_count",
        "gcd_9277_count",
        "max_absorbed_bits",
        "min_q0_bits",
    )
    rows = []
    last_kept_bucket = -1
    for index, snapshot in enumerate(snapshots):
        scanned = int(snapshot["records_scanned"])
        bucket = scanned // 2500
        keep = scanned <= 100 or bucket > last_kept_bucket or index == len(snapshots) - 1
        if not keep:
            continue
        last_kept_bucket = max(last_kept_bucket, bucket)
        for family in FAMILY_ORDER:
            stats = snapshot["families"][family]
            gcd_counts = stats["gcd_counts"]
            rows.append(
                {
                    "run_id": snapshot["run_id"],
                    "row_n": snapshot["row_n"],
                    "row_u": snapshot["row_u"],
                    "records_scanned": scanned,
                    "family": family,
                    "records": stats["records"],
                    "hits": stats["hits"],
                    "hit_rate": stats["hit_rate"],
                    "gcd_1_count": gcd_counts.get("1", 0),
                    "gcd_47_count": gcd_counts.get("47", 0),
                    "gcd_9277_count": gcd_counts.get("9277", 0),
                    "max_absorbed_bits": stats["max_absorbed_bits"],
                    "min_q0_bits": stats["min_q0_bits"],
                }
            )
    with output.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"saved {output} ({len(rows)} rows)", flush=True)
    return output


def main() -> None:
    missing = [path for path in (*PANEL_SOURCES.values(), HIGH_EPOCH_SOURCE) if not path.exists()]
    if missing:
        raise FileNotFoundError("missing reviewed source(s): " + ", ".join(map(str, missing)))
    promote_sampled_panels()
    promote_high_epoch()


if __name__ == "__main__":
    main()
