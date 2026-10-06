"""Focused tests for the FS-2 structural-block lattice audit."""

from __future__ import annotations

import csv
import hashlib
import io
import json
from pathlib import Path

import pytest

from tools.probe_ia142_fs2 import (
    BLOCK_CODES,
    FiberFeatures,
    RowExpectation,
    blocks_for_mask,
    coordinatewise_comparable,
    evaluate_carrier,
    minimal_sufficient,
    output_paths,
    run_probe,
)


def _pair_row(*, residue: int, comparable: int, left: list[int], right: list[int]) -> dict[str, object]:
    return {
        "n": 7,
        "u": 4,
        "z": 3,
        "denominator": 101,
        "fixed_residue": residue,
        "fiber_size": 2,
        "left_member_key": f"left:{residue}",
        "right_member_key": f"right:{residue}",
        "left_height": 1,
        "right_height": 2,
        "left_bridge": json.dumps(left, separators=(",", ":")),
        "right_bridge": json.dumps(right, separators=(",", ":")),
        "rank": sum(abs(a - b) for a, b in zip(left, right, strict=True)),
        "edit_support": json.dumps([index for index, (a, b) in enumerate(zip(left, right, strict=True)) if a != b]),
        "comparable": comparable,
        "response_character_quotient": -1,
        "response_sign_pattern": "-----",
        "response_support_size": 5,
        "response_cyclic_span": 5,
        "response_l1": 20 + residue,
        "response_linf": 10 + residue,
        "least_standard_node_depth": 0,
        "least_standard_left_child_length": 2,
        "least_standard_right_child_length": 2,
        "least_standard_seam_location": 2,
        "least_standard_left_support": "[0,1]",
        "least_standard_right_support": "[2,3]",
        "integral_response": json.dumps([-residue - index for index in range(5)]),
        "validation_ok": 1,
    }


def _write_fixture(path: Path) -> str:
    records = [
        _pair_row(residue=10, comparable=1, left=[0, 0, 1, 1, 0], right=[0, 1, 1, 2, 0]),
        _pair_row(residue=20, comparable=0, left=[0, 0, 2, 0, 0], right=[0, 1, 0, 1, 0]),
    ]
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(records[0]))
        writer.writeheader()
        writer.writerows(records)
    return hashlib.sha256(path.read_bytes()).hexdigest()


def test_coordinatewise_comparability() -> None:
    assert coordinatewise_comparable((0, 0, 1), (0, 1, 2))
    assert coordinatewise_comparable((0, 2, 3), (0, 1, 3))
    assert not coordinatewise_comparable((0, 0, 2), (0, 1, 1))
    assert not coordinatewise_comparable((0, 1), (0, 1))


def test_mask_order_and_minimal_sufficiency() -> None:
    assert blocks_for_mask(0) == ()
    assert blocks_for_mask(1) == ("P",)
    assert blocks_for_mask(2) == ("B",)
    base = {code: 0 for code in BLOCK_CODES}
    features = [
        FiberFeatures(10, 1, {**base, "P": 10, "B": ((0, 1),), "M": 2}),
        FiberFeatures(20, 0, {**base, "P": 20, "B": ((1, 0),), "M": 2}),
    ]
    results = [evaluate_carrier(features, mask) for mask in range(1 << len(BLOCK_CODES))]
    assert results[0].classification == "alias"
    assert results[1].classification == "target_identifier"
    assert results[2].classification == "member_reconstructive"
    minimal = minimal_sufficient(results)
    assert {result.blocks for result in minimal} == {("P",), ("B",)}


def test_probe_streams_complete_synthetic_lattice(tmp_path: Path) -> None:
    input_path = tmp_path / "pairs.csv"
    digest = _write_fixture(input_path)
    prefix = tmp_path / "fs2"
    output = io.StringIO()
    state = run_probe(
        input_path=input_path,
        expected_input_sha256=digest,
        expected_panel={(7, 4, 3): RowExpectation(101, 2, 2, 1)},
        positive_row=(7, 4, 3),
        output_prefix=prefix,
        checkpoint_every=64,
        heartbeat_seconds=0.1,
        wall_seconds=30,
        session_name="test-fs2",
        log_path=tmp_path / "fs2.log",
        command="focused-test",
        out=output,
    )
    assert state["status"] == "complete"
    assert state["carriers_completed"] == 1024
    assert "[complete]" in output.getvalue()
    assert output_paths(prefix).failures.read_text(encoding="utf-8") == ""
    assert sum(1 for _line in output_paths(prefix).carriers.open(encoding="utf-8")) == 1025
    for path in output_paths(prefix).all_paths():
        assert path.exists()


def test_probe_refuses_to_overwrite(tmp_path: Path) -> None:
    input_path = tmp_path / "pairs.csv"
    digest = _write_fixture(input_path)
    prefix = tmp_path / "fs2"
    output_paths(prefix).carriers.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            input_path=input_path,
            expected_input_sha256=digest,
            expected_panel={(7, 4, 3): RowExpectation(101, 2, 2, 1)},
            positive_row=(7, 4, 3),
            output_prefix=prefix,
            checkpoint_every=64,
            heartbeat_seconds=0.1,
            wall_seconds=30,
            session_name="test-fs2",
            log_path=tmp_path / "fs2.log",
            command="focused-test",
            out=io.StringIO(),
        )
