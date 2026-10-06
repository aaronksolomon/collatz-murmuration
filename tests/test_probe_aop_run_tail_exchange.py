"""Focused tests for AOP D1 one-box-exchange Round 02."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from fractions import Fraction
from pathlib import Path

from tools.probe_aop_run_tail_exchange import (
    adjacent_graph,
    greedy_endpoint,
    greedy_endpoint_by_exchange,
    one_box_neighbors,
    oriented_improvements,
    right_exchange_ratio,
    run_probe,
)
from tools.probe_aop_run_tail_extremizer import cleared_score, enumerate_profiles


def test_right_exchange_and_exact_ratio_match_round01_witness() -> None:
    profile = (3, 3, 2)
    assert (3, 4, (3, 3, 1, 1)) in tuple(one_box_neighbors(profile))
    ratio = right_exchange_ratio(profile, 3, 5)
    assert ratio == Fraction(4913, 4205)
    assert ratio > 1


def test_adjacent_graph_and_greedy_reach_exact_global_maximum() -> None:
    profiles = tuple(enumerate_profiles(8, 3))
    depth = 6
    scores = {profile: cleared_score(profile, 5, depth) for profile in profiles}
    neighbors, edges = adjacent_graph(profiles, scores, 5)
    assert edges
    assert all(edge[5] for edge in edges)
    endpoint, steps = greedy_endpoint((3, 3, 2), neighbors, scores)
    assert endpoint == (3, 3, 1, 1)
    assert steps == 1
    improving = oriented_improvements(profiles, edges)
    assert greedy_endpoint_by_exchange((3, 3, 2), improving) == (endpoint, steps)


def test_probe_streams_profile_edge_and_summary_artifacts(tmp_path: Path) -> None:
    domain = tmp_path / "domain.csv"
    domain.write_text("phase,x_min,u,r\ndiscovery,5,8,3\nvalidation,31,16,10\n", encoding="utf-8")
    prefix = tmp_path / "exchange"
    totals = run_probe(
        Namespace(
            domain=domain,
            output_prefix=prefix,
            checkpoint_interval=2,
            heartbeat_seconds=1000.0,
        ),
        out=None,
    )
    assert totals.triples_completed == 2
    assert totals.edges_seen > 0
    assert totals.exchange_identity_failures == 0
    with Path(f"{prefix}_edges.csv").open(newline="", encoding="utf-8") as handle:
        edges = list(csv.DictReader(handle))
    assert all(edge["ratio_fingerprint"] for edge in edges)
    assert all(int(edge["ratio_numerator_bits"]) > 0 for edge in edges)
    with Path(f"{prefix}_triples.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert all(row["local_equals_global"] == "true" for row in rows)
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
    assert "Status: completed" in Path(f"{prefix}_summary.md").read_text(encoding="utf-8")
