"""Focused tests for the exact AOP D1 run-tail probe."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from fractions import Fraction
from pathlib import Path

from tools.probe_aop_run_tail_extremizer import (
    cleared_score,
    enumerate_profiles,
    front_loaded_profile,
    frontload_exchange,
    run_probe,
    score_fingerprint,
)


def test_enumerates_every_profile_once() -> None:
    assert tuple(enumerate_profiles(8, 3)) == (
        (3, 3, 2),
        (3, 3, 1, 1),
        (3, 2, 2, 1),
        (3, 2, 1, 1, 1),
        (3, 1, 1, 1, 1, 1),
    )


def test_exact_score_clears_weight_denominators() -> None:
    score = cleared_score((2, 1), x_min=5, depth=2)
    assert score == Fraction(11, 5) ** 3 * Fraction(11, 5)
    assert len(score_fingerprint(score)) == 20


def test_frontload_exchange_moves_toward_balanced_runs() -> None:
    assert front_loaded_profile(8, 3) == (3, 3, 2)
    assert frontload_exchange((3, 2, 1, 1, 1)) == (3, 3, 1, 1)
    assert frontload_exchange((3, 3, 2)) is None


def test_probe_streams_exact_outputs(tmp_path: Path) -> None:
    domain_path = tmp_path / "domain.csv"
    domain_path.write_text("phase,x_min,u,r\ndiscovery,101,8,3\nvalidation,1009,10,4\n", encoding="utf-8")
    prefix = tmp_path / "aop_d1"
    totals = run_probe(
        Namespace(
            domain=domain_path,
            output_prefix=prefix,
            near_numerator=999,
            near_denominator=1000,
            checkpoint_interval=2,
            heartbeat_seconds=1000.0,
        ),
        out=None,
    )
    assert totals.triples_completed == 2
    assert totals.profiles_seen > 2
    with Path(f"{prefix}_triples.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == 2
    assert rows[0]["maximizers"]
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
    assert "Status: completed" in Path(f"{prefix}_summary.md").read_text(encoding="utf-8")
