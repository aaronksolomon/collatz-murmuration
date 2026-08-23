from __future__ import annotations

import csv
import io
import json
from pathlib import Path

import pytest

from tools.probe_eis_full_gap import (
    dense_gap,
    full_gap_witness,
    output_paths,
    run_probe,
)
from tools.probe_eis_two_step_gap import affine_permutation


def test_matrix_free_witness_matches_dense_small_moduli() -> None:
    for modulus in (5, 7, 17):
        second = affine_permutation(modulus, 2)
        witness = full_gap_witness(modulus, second, start_seed=modulus)
        assert witness.gamma_upper == pytest.approx(dense_gap(modulus, second), abs=1e-11)
        assert witness.eigen_residual <= 1e-8
        assert witness.mean_residual <= 1e-8


def test_full_probe_streams_small_panel(tmp_path: Path) -> None:
    prefix = tmp_path / "full-gap"
    output = io.StringIO()
    result = run_probe(
        moduli=(5, 7),
        null_seeds=(0,),
        output_prefix=prefix,
        heartbeat_seconds=0.001,
        solver_tolerance=1e-11,
        max_iterations=1000,
        session_name="test-full-gap",
        command="test command",
        out=output,
    )
    assert result["status"] == "complete"
    assert result["completed_moduli"] == 2
    assert result["completed_nulls"] == 2
    paths = output_paths(prefix)
    assert all(path.exists() for path in paths.all_paths())
    assert len(tuple(csv.DictReader(paths.rows.open(encoding="utf-8")))) == 2
    assert len(tuple(csv.DictReader(paths.nulls.open(encoding="utf-8")))) == 2
    assert json.loads(paths.checkpoint.read_text(encoding="utf-8"))["status"] == "complete"
    assert "[complete]" in output.getvalue()


def test_full_probe_refuses_overwrite(tmp_path: Path) -> None:
    prefix = tmp_path / "full-gap"
    output_paths(prefix).events.write_text("partial\n", encoding="utf-8")
    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            moduli=(5,),
            null_seeds=(0,),
            output_prefix=prefix,
            heartbeat_seconds=0.001,
            solver_tolerance=1e-11,
            max_iterations=1000,
            session_name="test-full-gap",
            command="test command",
            out=io.StringIO(),
        )
