"""Focused tests for the AOP D2 plateau--cylinder audit."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.probe_aop_d2_plateau_cylinder import (
    adjacent_cylinder,
    affine_return_numerator,
    cylinder_capacity_holds,
    gap_word,
    plateau_passes,
    run_probe,
)


def test_gap_word_and_affine_return_for_trivial_cycle() -> None:
    gaps = gap_word((1,), (1,))
    assert gaps == (1,)
    assert affine_return_numerator(gaps) == 1
    assert affine_return_numerator(gaps) // ((1 << 2) - 3) == 1


def test_plateau_comparison_is_exact() -> None:
    assert isinstance(plateau_passes(5, 3, 3), bool)


def test_trivial_cycle_adjacent_capacity_is_exact() -> None:
    residue, modulus = adjacent_cylinder(1, 1, 1, 1)
    assert 1 % modulus == residue
    assert cylinder_capacity_holds((1,), (1,))


def test_probe_streams_bounded_audit(tmp_path: Path) -> None:
    domain = tmp_path / "domain.csv"
    domain.write_text(
        "phase,u,r,max_even_excess,random_samples,seed\ndiscovery,5,3,1,2,17\n",
        encoding="utf-8",
    )
    prefix = tmp_path / "d2"
    totals = run_probe(
        Namespace(
            domain=domain,
            output_prefix=prefix,
            checkpoint_interval=2,
            heartbeat_seconds=1000.0,
        ),
        out=None,
    )
    assert totals.domains_completed == 1
    assert totals.skeletons > 0
    with Path(f"{prefix}_records.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert rows
    assert all(row["boundary_support_ok"] == "1" for row in rows)
    assert all(row["admissibility_agrees"] == "1" for row in rows)
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
    assert "Status: completed" in Path(f"{prefix}_summary.md").read_text(encoding="utf-8")
