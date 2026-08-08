"""Focused tests for the APS top-mask parity atlas."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.probe_aps_pseudocycles import transfer_character
from tools.probe_aps_top_mask_parity_atlas import (
    count_legal_binary_masks,
    cycle_facing_rows,
    iter_legal_binary_masks,
    mask_record,
    parity_quantizer,
    run_probe,
)
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments, row_denominator


def test_binary_mask_count_matches_enumeration() -> None:
    for u, z in ((5, 3), (8, 5), (11, 7)):
        masks = tuple(iter_legal_binary_masks(u, z))
        assert len(masks) == count_legal_binary_masks(u, z)
        assert len(masks) == len(set(masks))
        assert all(mask[0] == 0 and any(mask) for mask in masks)


def test_cycle_facing_rows_apply_exact_strip() -> None:
    rows = cycle_facing_rows(3, 14)
    assert rows
    assert all(2 * z > u and 3 * z < 2 * u for u, z, _ in rows)
    assert (13, 8, row_denominator(13, 8)) in rows
    assert all((u, z) != (13, 10) for u, z, _ in rows)


def test_parity_quantizer_has_exact_class_and_bounded_residual() -> None:
    u, z = 8, 5
    denominator = row_denominator(u, z)
    increments = lower_mechanical_increments(u, z)
    mask = next(iter_legal_binary_masks(u, z))
    _, state, residual = parity_quantizer(mask, increments, denominator)
    assert all((state[phase] - mask[phase]) % 2 == 0 for phase in range(u))
    assert all(abs(value) <= 3 for value in residual)
    source = tuple(mask[phase] + 2 * residual[phase] for phase in range(u))
    assert transfer_character(source, increments) % denominator == 0


def test_mask_record_exhausts_proper_component_unions() -> None:
    u, z = 11, 7
    denominator = row_denominator(u, z)
    for index, mask in enumerate(iter_legal_binary_masks(u, z), start=1):
        record = mask_record(
            mask,
            u=u,
            z=z,
            denominator=denominator,
            mask_index=index,
            maximum_union_components=20,
        )
        components = int(record["positive_state_component_count"])
        if components > 1:
            assert int(record["proper_component_unions_tested"]) <= (1 << components) - 2
        assert int(record["top_atomic"]) == (int(record["proper_neutral_component_unions"]) == 0)


def test_probe_streams_exact_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "atlas"
    counters = run_probe(
        Namespace(
            min_u=3,
            max_u=8,
            maximum_union_components=20,
            checkpoint_interval=2,
            heartbeat_seconds=1000.0,
            output_prefix=prefix,
            session_name="test",
            log_path=tmp_path / "test.log",
        ),
        out=None,
    )
    assert counters["rows"] > 0
    assert counters["masks"] > 0
    for suffix in ("masks.csv", "rows.csv", "events.jsonl", "checkpoint.json", "summary.md"):
        assert Path(f"{prefix}_{suffix}").exists()
    with Path(f"{prefix}_masks.csv").open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    assert len(records) == counters["masks"]
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
