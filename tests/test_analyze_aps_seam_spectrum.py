"""Focused tests for exact APS seam-spectrum extraction."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.analyze_aps_seam_spectrum import longest_zero_corridor, run_analysis, seam_data
from tools.probe_aps_prescribed_unit_seam import primitive_seam_templates
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments, row_denominator


def test_known_unit_seam_has_charge_one_and_full_order() -> None:
    u, z = 17, 10
    delta = primitive_seam_templates(u)[20].delta
    data = seam_data(delta, lower_mechanical_increments(u, z), row_denominator(u, z))
    assert data.corridor_length == 12
    assert abs(data.charge or 0) == 1
    assert data.class_order == row_denominator(u, z)
    assert data.support_size == 4
    assert data.active_span == 5


def test_longest_zero_corridor_tie_breaks_by_start() -> None:
    assert longest_zero_corridor((0, 0, 1, 0, 0, -1)) == (0, 2)
    assert longest_zero_corridor((1, -1, 1)) == (0, 0)
    assert longest_zero_corridor((0, 0, 0)) == (0, 3)


def test_analysis_streams_candidates_histograms_and_checkpoint(tmp_path: Path) -> None:
    u, z = 17, 10
    source = tmp_path / "lifts.csv"
    fields = [
        "n",
        "u",
        "z",
        "denominator",
        "lift_index",
        "parent_bridge",
        "child_bridge",
        "top_set",
        "quantizer_mismatch",
    ]
    with source.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerow(
            {
                "n": u + z,
                "u": u,
                "z": z,
                "denominator": row_denominator(u, z),
                "lift_index": 1,
                "parent_bridge": "[]",
                "child_bridge": "[]",
                "top_set": "[]",
                "quantizer_mismatch": json.dumps(primitive_seam_templates(u)[20].delta),
            }
        )
    prefix = tmp_path / "spectrum"
    counters = run_analysis(
        Namespace(
            inputs=[source],
            output_prefix=prefix,
            rank_threshold=4,
            charge_threshold=1,
            checkpoint_interval=1,
            heartbeat_seconds=1000.0,
        ),
        out=None,
    )
    assert counters == {"input_files": 1, "lifts": 1, "rows": 1, "candidates": 1}
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
    with Path(f"{prefix}_rows.csv").open(newline="", encoding="utf-8") as handle:
        row = next(csv.DictReader(handle))
    assert row["unit_charge_lifts"] == "1"
    assert row["full_order_lifts"] == "1"
    assert Path(f"{prefix}_histograms.csv").stat().st_size > 0
