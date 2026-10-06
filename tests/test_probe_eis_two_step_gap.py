from __future__ import annotations

import csv
import io
import json
from pathlib import Path

import numpy as np
import pytest

from tools.probe_eis_two_step_gap import (
    P_STAR,
    affine_permutation,
    gap_witness,
    output_paths,
    run_probe,
)


def dense_gap(modulus: int) -> float:
    """Return the exact dense two-step mean-zero singular gap for a small M."""
    identity = np.eye(modulus)
    matrices = []
    for offset in (1, 2):
        permutation = affine_permutation(modulus, offset)
        matrix = np.zeros((modulus, modulus))
        matrix[permutation, np.arange(modulus)] = 1.0
        matrices.append((1.0 - P_STAR) * identity + P_STAR * matrix)
    two_step = matrices[1] @ matrices[0]
    constant = np.ones((modulus, 1)) / np.sqrt(modulus)
    projection = identity - constant @ constant.T
    singular_values = np.linalg.svd(projection @ two_step @ projection, compute_uv=False)
    return 1.0 - singular_values[0]


def test_w0_fixed_witness_is_a_valid_upper_bound_on_small_moduli() -> None:
    for modulus in (5, 7, 11):
        witness = gap_witness(modulus, affine_permutation(modulus, 2))
        assert 0.0 <= witness.gamma_upper < 1.0
        assert dense_gap(modulus) <= witness.gamma_upper + 1e-12
        assert witness.eigen_residual <= 1e-8
        assert witness.mean_residual <= 1e-9


def test_run_probe_streams_complete_small_panel(tmp_path: Path) -> None:
    prefix = tmp_path / "gap"
    output = io.StringIO()
    result = run_probe(
        moduli=(5, 7),
        null_seeds=(0, 1),
        output_prefix=prefix,
        heartbeat_seconds=0.001,
        max_orbits=64,
        session_name="test-gap",
        command="test command",
        out=output,
    )
    assert result["status"] == "complete"
    assert result["completed_moduli"] == 2
    assert result["completed_nulls"] == 4
    paths = output_paths(prefix)
    assert all(path.exists() for path in paths.all_paths())
    assert len(tuple(csv.DictReader(paths.rows.open(encoding="utf-8")))) == 2
    assert len(tuple(csv.DictReader(paths.nulls.open(encoding="utf-8")))) == 4
    checkpoint = json.loads(paths.checkpoint.read_text(encoding="utf-8"))
    assert checkpoint["status"] == "complete"
    assert "[complete]" in output.getvalue()


def test_probe_refuses_to_overwrite_partial_output(tmp_path: Path) -> None:
    prefix = tmp_path / "gap"
    paths = output_paths(prefix)
    paths.rows.write_text("partial\n", encoding="utf-8")
    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            moduli=(5,),
            null_seeds=(0,),
            output_prefix=prefix,
            heartbeat_seconds=0.001,
            max_orbits=64,
            session_name="test-gap",
            command="test command",
            out=io.StringIO(),
        )
