"""Tests for exact primitive-seam classification of existing APS censuses."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.analyze_aps_unit_seam_census import classify_mismatch, run_analysis
from tools.probe_aps_prescribed_unit_seam import primitive_seam_templates


def _write_input(path: Path) -> None:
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
    seam = primitive_seam_templates(8)[4]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for lift_index, mismatch in ((1, seam.delta), (2, (0,) * 8)):
            writer.writerow(
                {
                    "n": 13,
                    "u": 8,
                    "z": 5,
                    "denominator": 1631,
                    "lift_index": lift_index,
                    "parent_bridge": "[]",
                    "child_bridge": "[]",
                    "top_set": "[]",
                    "quantizer_mismatch": json.dumps(mismatch),
                }
            )


def test_classify_mismatch_uses_probe_rotation_convention() -> None:
    template = primitive_seam_templates(17)[20]
    assert classify_mismatch(template.delta) == (template.rotation, template.sign)
    assert classify_mismatch((0,) * 17) is None
    assert classify_mismatch((1, -2, 1, 0, 1)) is None


def test_analysis_streams_exact_hit_and_row_outputs(tmp_path: Path) -> None:
    source = tmp_path / "lifts.csv"
    _write_input(source)
    prefix = tmp_path / "classified"
    counters = run_analysis(
        Namespace(
            inputs=[source],
            output_prefix=prefix,
            checkpoint_interval=1,
            heartbeat_seconds=1000.0,
        ),
        out=None,
    )
    assert counters["lifts"] == 2
    assert counters["rows"] == 1
    assert counters["hits"] == 1
    with Path(f"{prefix}_hits.csv").open(newline="", encoding="utf-8") as handle:
        hits = list(csv.DictReader(handle))
    assert len(hits) == 1
    assert hits[0]["mismatch_norm_infinity"] == "2"
    with Path(f"{prefix}_rows.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert rows[0]["outcome"] == "sat"
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
