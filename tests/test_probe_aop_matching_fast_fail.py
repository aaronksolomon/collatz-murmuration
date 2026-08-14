"""Focused tests for the AOP Direction-02 matching fast-fail probe."""

from __future__ import annotations

import csv
import json
from argparse import Namespace
from fractions import Fraction
from itertools import permutations
from pathlib import Path

from tools.audit_aop_matching_survivors import audit_row
from tools.probe_aop_matching_exact import collision_components, exact_matching
from tools.probe_aop_matching_fast_fail import (
    Domain,
    assignment_product,
    classify,
    collision_free_upper,
    cylinder_states,
    domain_skeletons,
    greedy_lower,
    run_probe,
    structured_compositions,
)


def test_trivial_skeleton_bounds_are_feasible_and_ordered() -> None:
    states = cylinder_states((1,), (1,), 6)
    upper = collision_free_upper(states)
    greedy, values = greedy_lower(states)
    assert values == (25,)
    assert greedy == upper
    assert assignment_product(states, values) == Fraction(76, 75)
    assert classify(Fraction(76, 75), Fraction(76, 75), 1, 1) == "upper_exclusion"


def test_exact_product_classifier_distinguishes_all_three_branches() -> None:
    demand = Fraction(4, 3)
    assert classify(Fraction(5, 4), Fraction(6, 5), 1, 1) == "upper_exclusion"
    assert classify(Fraction(3, 2), demand, 1, 1) == "greedy_survivor"
    assert classify(Fraction(3, 2), Fraction(5, 4), 1, 1) == "ambiguous"


def test_adversarial_designs_are_valid_and_reproducible() -> None:
    designs = structured_compositions(29, 17)
    assert {"single_lump", "unit_cluster", "unit_spaced", "double_spaced", "two_lumps"} <= {
        name for name, _values in designs
    }
    assert all(len(values) == 17 and sum(values) == 29 and min(values) >= 1 for _name, values in designs)
    domain = Domain("discovery", "adversarial_rank", 29, 17, 174, 17, 8, 33001)
    first = list(domain_skeletons(domain))
    second = list(domain_skeletons(domain))
    assert first == second
    assert sum(design == "random_control" for design, _index, _odd, _even in first) == 8
    assert all(even == (1,) * 17 for _design, _index, _odd, even in first)


def test_survivor_audit_materializes_exact_witness() -> None:
    source = {
        "phase": "discovery",
        "u": "29",
        "z": "17",
        "x_min": "174",
        "rank": "17",
        "design": "test",
        "sample_index": "0",
        "odd_lengths": "[1,1,1,2,1,1,3,1,3,4,2,1,1,2,1,2,2]",
        "even_lengths": "[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]",
        "skeleton_sha256": "test",
        "distinct_cylinder_types": "8",
        "homogeneous_excursions": "9",
        "longest_homogeneous_block": "3",
    }
    audited = audit_row(1, source)
    assert audited["assignment_distinct"] == 1
    assert audited["assignment_in_registered_candidates"] == 1
    assert audited["product_meets_demand"] == 1


def test_exact_matching_splits_independent_collision_components() -> None:
    states = cylinder_states((1, 1, 1), (1, 1, 1), 6)
    components = collision_components(states)
    assert components == ((0, 1, 2),)
    product, assignment, sizes, nodes = exact_matching(states)
    brute_products = (
        assignment_product(states, candidate_assignment) for candidate_assignment in permutations(states[0].candidates)
    )
    assert sizes == (3,)
    assert len(set(assignment)) == 3
    assert assignment_product(states, assignment) == product
    assert product == max(brute_products)
    assert nodes > 0


def test_probe_streams_exact_small_domain(tmp_path: Path) -> None:
    domain = tmp_path / "domain.csv"
    domain.write_text(
        "phase,mode,u,z,x_min,rank,sample_count,seed\ndiscovery,exhaustive_all_ranks,5,3,30,0,0,31001\n",
        encoding="utf-8",
    )
    prefix = tmp_path / "matching"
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
    assert totals.primitive_skeletons > 0
    assert totals.upper_exclusions + totals.greedy_survivors + totals.ambiguous == totals.primitive_skeletons
    with Path(f"{prefix}_records.csv").open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert len(rows) == totals.primitive_skeletons
    assert {row["classification"] for row in rows} <= {
        "upper_exclusion",
        "greedy_survivor",
        "ambiguous",
    }
    checkpoint = json.loads(Path(f"{prefix}_checkpoint.json").read_text(encoding="utf-8"))
    assert checkpoint["status"] == "completed"
    assert "Status: completed" in Path(f"{prefix}_summary.md").read_text(encoding="utf-8")
