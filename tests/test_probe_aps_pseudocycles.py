"""Focused tests for the streamed APS pseudocycle probe."""

from __future__ import annotations

import csv
import json
import math
from argparse import Namespace
from fractions import Fraction
from pathlib import Path

from tools.probe_aps_pseudocycles import (
    compositions,
    proper_signature_period,
    run_probe,
    shortest_closed_residual_window,
    shortest_repeated_state_window,
    solve_defect_quotient_circuit,
    top_return_signatures,
)


def test_compositions_cover_positive_and_nonnegative_cases() -> None:
    assert tuple(compositions(4, 2, positive=True)) == ((1, 3), (2, 2), (3, 1))
    assert tuple(compositions(2, 2, positive=False)) == ((0, 2), (1, 1), (2, 0))


def test_circuit_solver_satisfies_every_equation() -> None:
    denominator = 47
    ell = (2, 2)
    gaps = (1, 2)
    values = solve_defect_quotient_circuit(denominator, ell, gaps)
    assert all(isinstance(value, Fraction) for value in values)
    for index, value in enumerate(values):
        assert (1 << (ell[index] + gaps[index])) * values[(index + 1) % 2] + 3 ** ell[index - 1] * value == denominator


def test_even_rank_circuit_is_automatically_integral_and_coprime() -> None:
    denominator = 47
    for ell in compositions(4, 4, positive=True):
        for gaps in compositions(3, 4, positive=False):
            values = solve_defect_quotient_circuit(denominator, ell, gaps)
            assert all(value.denominator == 1 for value in values)
            assert all(math.gcd(value.numerator, 6) == 1 for value in values)


def test_bounded_witness_diagnostics() -> None:
    assert shortest_repeated_state_window((1, 5, 1, 7)) == 2
    assert shortest_repeated_state_window((1, 3, 5, 7)) is None
    assert proper_signature_period((1, 2, 1, 2), (0, 1, 0, 1)) == 2
    assert proper_signature_period((1, 1), (0, 1)) is None
    assert shortest_closed_residual_window((2, -2, 0), (0, 1, 0)) in {1, 2}


def test_top_return_realizability_is_a_separate_legal_gate() -> None:
    signatures = top_return_signatures(((0, 0, 0, 0),), u=3, z=2, rank=2)
    assert ((1, 2), (0, 2)) in signatures
    assert ((2, 1), (2, 0)) in signatures


def test_probe_streams_all_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "aps"
    totals = run_probe(
        Namespace(
            min_u=3,
            max_u=5,
            max_rank=4,
            max_configurations=0,
            heartbeat_seconds=1000.0,
            output_prefix=prefix,
        ),
        out=None,
    )
    assert totals["bridges"] > 0
    for suffix in ("rows.csv", "bridges.csv", "circuits.csv", "events.jsonl", "checkpoint.json", "summary.md"):
        assert Path(f"{prefix}_{suffix}").exists()
    with Path(f"{prefix}_rows.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert any(row["source"] == "bridge" for row in rows)
    assert any(row["source"] == "circuit" for row in rows)
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
    assert "Status: completed" in Path(f"{prefix}_summary.md").read_text(encoding="utf-8")
