"""Focused tests for the APS direct quantizer-mismatch census."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.probe_aps_quantizer_mismatch import candidate_key, mismatch_record, run_probe
from tools.probe_aps_snap_lift_collisions import iter_legal_inverse_top_pairs
from tools.probe_oac_variational_bottom_shapes import row_denominator


def test_mismatch_record_is_coordinatewise_and_exactly_typed() -> None:
    u, z = 8, 5
    parent, child, top_set = next(iter_legal_inverse_top_pairs(u, z))
    record = mismatch_record(
        parent,
        child,
        top_set,
        u=u,
        z=z,
        denominator=row_denominator(u, z),
        lift_index=1,
        parity_cache={},
    )
    snap = json.loads(str(record["snap_residual"]))
    parity = json.loads(str(record["parity_residual"]))
    mismatch = json.loads(str(record["quantizer_mismatch"]))
    assert mismatch == [left - right for left, right in zip(snap, parity, strict=True)]
    assert int(record["mismatch_support_size"]) == sum(value != 0 for value in mismatch)
    assert int(record["exact_quantizer_collision"]) == (not any(mismatch))


def test_candidate_key_prefers_sparse_long_zero_mismatch() -> None:
    base = {
        "exact_quantizer_collision": 0,
        "mismatch_support_size": 3,
        "longest_mismatch_zero_run": 4,
        "mismatch_norm_infinity": 2,
        "mismatches_at_top_entrances": 0,
        "mismatches_at_top_exits": 0,
        "parent_bridge": "a",
    }
    sparse = base | {"mismatch_support_size": 2}
    long = base | {"longest_mismatch_zero_run": 5}
    assert candidate_key(sparse) < candidate_key(base)
    assert candidate_key(long) < candidate_key(base)


def test_small_exact_panel_has_no_quantizer_collision() -> None:
    for u, z in ((5, 3), (8, 5)):
        cache = {}
        for index, (parent, child, top_set) in enumerate(iter_legal_inverse_top_pairs(u, z), start=1):
            record = mismatch_record(
                parent,
                child,
                top_set,
                u=u,
                z=z,
                denominator=row_denominator(u, z),
                lift_index=index,
                parity_cache=cache,
            )
            assert not int(record["exact_quantizer_collision"])


def test_probe_streams_exact_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "mismatch"
    counters = run_probe(
        Namespace(
            min_u=3,
            max_u=8,
            top_k=5,
            checkpoint_interval=2,
            heartbeat_seconds=1000.0,
            output_prefix=prefix,
            session_name="test",
            log_path=tmp_path / "test.log",
        ),
        out=None,
    )
    assert counters["rows"] > 0
    assert counters["lifts"] > 0
    for suffix in ("lifts.csv", "candidates.csv", "rows.csv", "events.jsonl", "checkpoint.json", "summary.md"):
        assert Path(f"{prefix}_{suffix}").exists()
    with Path(f"{prefix}_rows.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == counters["rows"]
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
