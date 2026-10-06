"""Focused tests for the FS-3c counter-lobe defect audit."""

from __future__ import annotations

import math
from pathlib import Path

import pytest

from tools.probe_ia142_fs3c import (
    classify_audit,
    collision_detection_probability,
    output_paths,
    run_probe,
)


def _audit_record(*, coherent: bool) -> dict[str, object]:
    if coherent:
        signs = "[-1]"
        sizes = "[1]"
        masses = "[100]"
        cells = "[[70]]"
    else:
        signs = "[-1,1]"
        sizes = "[1,3]"
        masses = "[110,10]"
        cells = "[[70],[29,17,5]]"
    return {
        "u": 19,
        "z": 12,
        "denominator": 100,
        "component_signs_json": signs,
        "component_sizes_json": sizes,
        "component_masses_json": masses,
        "component_cells_json": cells,
        "signed_mass": -100,
        "coherent_signs": int(coherent),
    }


def test_classify_audit_recognizes_terminal_counter_lobe() -> None:
    result = classify_audit(_audit_record(coherent=False))
    assert result["coherent"] == 0
    assert result["main_mass"] == 110
    assert result["defect_mass"] == 10
    assert result["defect_cardinality"] == 3
    assert result["terminal_triple"] == 1


def test_classify_audit_recognizes_coherent_wrap() -> None:
    result = classify_audit(_audit_record(coherent=True))
    assert result["coherent"] == 1
    assert result["defect_mass"] == 0
    assert result["terminal_triple"] == 0


def test_disjoint_pair_sampling_probability_is_exact() -> None:
    probability = collision_detection_probability(4, 1, 2)
    assert math.isclose(probability, 1 / 6)
    assert collision_detection_probability(100, 10, 0) == 0
    assert collision_detection_probability(100, 10, 100) == 1


def test_probe_refuses_to_overwrite(tmp_path: Path) -> None:
    prefix = tmp_path / "fs3c"
    output_paths(prefix).pairs.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            catalog_path=tmp_path / "missing-catalog.csv",
            fs3b_path=tmp_path / "missing-fs3b.jsonl",
            output_prefix=prefix,
            checkpoint_every=1,
            heartbeat_seconds=1,
            wall_seconds=1,
            session_name="test-fs3c",
            log_path=tmp_path / "fs3c.log",
            command="focused-test",
        )
