"""Focused tests for the exact Apéry global split-cover probe."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from tools.probe_apery_split_cover import (
    classify_profile,
    exact_squarefree_metrics,
    factor_denominator,
    output_paths,
    polynomial_gcd_degree,
    row_denominator,
    run_probe,
)


def test_polynomial_gcd_degree_over_prime_field() -> None:
    # (Y-1)(Y-2) and (Y-1)(Y-3) over F_5 share one linear factor.
    assert polynomial_gcd_degree([2, 2, 1], [3, 1, 1], 5) == 1
    assert polynomial_gcd_degree([1, 0, 1], [2, 0, 1], 5) == 0


def test_unramified_local_witness_reconciles_exactly() -> None:
    u, z = 10, 9
    bridge = (0, 0, 0, 1, 2, 3, 4, 5, 3, 1, 0)
    factors = factor_denominator(row_denominator(u, z))
    exponents, local = classify_profile(u, z, bridge, factors)
    at_17 = next(profile for profile in local if profile.prime == 17)

    assert exponents == (0, 11, 32, 53, 44, 35, 26, 17, 8, 9)
    assert (at_17.binary_gcd_degree, at_17.ternary_gcd_degree) == (1, 2)
    assert at_17.off_saturated
    assert at_17.ramification == "tame"


def test_ramified_local_witness_reconciles_exactly() -> None:
    u, z = 11, 10
    bridge = (0, 0, 0, 0, 0, 1, 0, 1, 1, 2, 1, 0)
    factors = factor_denominator(row_denominator(u, z))
    metrics = exact_squarefree_metrics(u, z, bridge, factors)
    at_5 = next(profile for profile in metrics["local"] if profile.prime == 5)

    assert metrics["exponents"] == (0, 12, 24, 14, 15, 5, 17, 7, 8, 9, 10)
    assert (at_5.binary_gcd_degree, at_5.ternary_gcd_degree) == (5, 1)
    assert at_5.off_saturated
    assert at_5.ramification == "p_divides_z"
    assert not metrics["global_hit"]


def _args(prefix: Path, *, stop_after_profiles: int | None = None, resume: bool = False) -> argparse.Namespace:
    return argparse.Namespace(
        min_u=3,
        max_u=5,
        output_prefix=prefix,
        checkpoint_profiles=1,
        heartbeat_seconds=1000.0,
        stop_after_profiles=stop_after_profiles,
        resume=resume,
        session_name="test-apery-split",
        launch_script=Path("test-launch.zsh"),
        log_path=Path("test.log"),
        command="test command",
    )


def test_streamed_partial_run_resumes_without_overwrite(tmp_path: Path) -> None:
    prefix = tmp_path / "split-cover"
    partial = run_probe(_args(prefix, stop_after_profiles=3))
    paths = output_paths(prefix)

    assert partial["status"] == "stopped / profile cap reached"
    assert partial["profiles_checked"] == 3
    assert paths.checkpoint.exists()
    assert paths.summary.exists()
    assert paths.events.stat().st_size > 0

    resumed = run_probe(_args(prefix, resume=True))
    assert resumed["status"] == "complete / no global split-cover hit"
    assert resumed["profiles_checked"] == 18  # Catalan counts 2+5+14, minus one zero per row.
    events = [json.loads(line)["event"] for line in paths.events.read_text().splitlines()]
    assert "resumed" in events
    assert events[-1] == "completed"
