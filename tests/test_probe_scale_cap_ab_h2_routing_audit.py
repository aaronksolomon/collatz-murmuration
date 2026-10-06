"""Tests for probe_scale_cap_ab_h2_routing_audit."""

import io

from tools.probe_scale_cap_ab_h2_routing_audit import (
    print_report,
    run_routing_audit,
)


def test_routing_audit_row_27_routes_floor_09_shell() -> None:
    result = run_routing_audit(
        (27, 17),
        floor_thresholds=(0.9,),
        gap_bits=(8.0,),
        max_weighted_cost=0.35,
    )

    cohort = result.cohorts[0]
    routes = {route: count for route, count, _lead in cohort.route_counts}

    assert cohort.best_h2 is not None
    assert cohort.best_h2.route == "adjacent"
    assert cohort.best_h2.adjacent_endpoint is not None
    endpoint = cohort.best_h2.adjacent_endpoint
    assert (endpoint.removed_one - endpoint.inserted_one) % 27 == 1
    assert endpoint.slack_times_n <= 1e-9
    assert routes["adjacent"] > 0
    assert routes["split-to-adjacent"] > 0
    assert routes["ab-one-transfer"] > 0
    assert routes["cleanup-to-adjacent"] > 0
    assert cohort.best_unresolved is None


def test_routing_audit_row_27_floor_095_maximizer_is_adjacent() -> None:
    result = run_routing_audit(
        (27, 17),
        floor_thresholds=(0.95,),
        gap_bits=(8.0,),
        max_weighted_cost=0.35,
    )

    cohort = result.cohorts[0]

    assert cohort.best_h2 is not None
    assert cohort.best_h2.route == "adjacent"
    assert cohort.best_h2.template == "adjacent-zero-slack"
    assert cohort.best_h2.adjacent_endpoint is not None
    assert cohort.best_non_adjacent is None


def test_routing_audit_prints_report() -> None:
    result = run_routing_audit(
        (16, 10),
        floor_thresholds=(0.9,),
        gap_bits=(8.0,),
        max_weighted_cost=0.35,
    )
    output = io.StringIO()

    print_report((result,), output)

    text = output.getvalue()
    assert "# AB Hamming-2 Routing Audit" in text
    assert "split-to-adjacent" in text
    assert "endpoint=shift" in text
    assert "best H2" in text
