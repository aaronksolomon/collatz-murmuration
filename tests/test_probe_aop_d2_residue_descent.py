"""Focused tests for AOP D2 residue-deficit descent Audit 02."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from pathlib import Path

from tools.probe_aop_d2_residue_descent import (
    Candidate,
    all_neighbors,
    exhaustive_candidates,
    normalize,
    run_probe,
)


def test_candidate_normalization_factors_excursion_rotation() -> None:
    first = Candidate((2, 1, 1), (1, 2, 1))
    second = Candidate((1, 1, 2), (2, 1, 1))
    assert normalize(first) == normalize(second)


def test_neighbors_preserve_run_profiles_and_masses() -> None:
    candidate = Candidate((2, 1, 1), (2, 1, 1))
    neighbors = tuple(all_neighbors(candidate))
    assert neighbors
    for _move, neighbor in neighbors:
        assert sorted(neighbor.odd) == sorted(candidate.odd)
        assert sum(neighbor.even) == sum(candidate.even)
        assert min(neighbor.even) >= 1


def test_small_exhaustive_domain_is_nonempty() -> None:
    from tools.probe_aop_d2_residue_descent import Domain

    domain = Domain("discovery", "exhaustive", 5, 3, 3, 1, 0, 0, 0, 0)
    assert exhaustive_candidates(domain)


def test_probe_streams_discovery_and_beam_outputs(tmp_path: Path) -> None:
    domain = tmp_path / "domain.csv"
    domain.write_text(
        "phase,mode,u,r,z,seed,seed_count,beam_width,max_depth,neighbors_per_candidate\n"
        "discovery,exhaustive,5,3,3,1,0,0,0,0\n"
        "validation,beam,8,5,7,2,3,2,2,4\n",
        encoding="utf-8",
    )
    prefix = tmp_path / "residue"
    totals = run_probe(Namespace(domain=domain, output_prefix=prefix), out=None)
    assert totals.rows_completed == 2
    assert totals.candidates_evaluated > 0
    with Path(f"{prefix}_rows.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 2
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
    assert "Status: completed" in Path(f"{prefix}_summary.md").read_text(encoding="utf-8")
