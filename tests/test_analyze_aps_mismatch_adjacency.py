"""Focused test for exact one-cell APS mismatch adjacency."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.analyze_aps_mismatch_adjacency import run_analysis
from tools.probe_aps_quantizer_mismatch import mismatch_record
from tools.probe_aps_snap_lift_collisions import iter_legal_inverse_top_pairs
from tools.probe_oac_variational_bottom_shapes import row_denominator


def test_adjacency_analysis_streams_complete_small_row(tmp_path: Path) -> None:
    u, z = 5, 3
    source = tmp_path / "lifts.csv"
    fields = ["n", "u", "z", "denominator", "lift_index", "parent_bridge", "quantizer_mismatch"]
    with source.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for lift_index, (parent, child, top_set) in enumerate(iter_legal_inverse_top_pairs(u, z), start=1):
            record = mismatch_record(
                parent,
                child,
                top_set,
                u=u,
                z=z,
                denominator=row_denominator(u, z),
                lift_index=lift_index,
                parity_cache={},
            )
            writer.writerow(
                {
                    "n": u + z,
                    "u": u,
                    "z": z,
                    "denominator": row_denominator(u, z),
                    "lift_index": lift_index,
                    "parent_bridge": json.dumps(parent),
                    "quantizer_mismatch": record["quantizer_mismatch"],
                }
            )
    prefix = tmp_path / "adjacency"
    counters = run_analysis(
        Namespace(inputs=[source], output_prefix=prefix, rank_threshold=4, heartbeat_seconds=1000.0),
        out=None,
    )
    assert counters["vertices"] == 6
    assert counters["edges"] > 0
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
    with Path(f"{prefix}_rows.csv").open(newline="", encoding="utf-8") as handle:
        row = next(csv.DictReader(handle))
    assert int(row["one_cell_edges"]) == counters["edges"]
    assert Path(f"{prefix}_histograms.csv").stat().st_size > 0
