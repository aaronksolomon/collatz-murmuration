"""Tests for probe_scale_cap_ab_h2_endpoint_classification."""

import io

from tools.probe_scale_cap_ab_h2_endpoint_classification import (
    print_report,
    run_endpoint_classification,
)


def test_endpoint_classification_row_23_has_no_unresolved_ab_h2() -> None:
    result = run_endpoint_classification((23, 14), max_weighted_cost=10.0)

    assert result.ab_h2_count > 0
    assert result.adjacent_count > 0
    assert result.one_transfer_count > 0
    assert result.unresolved_count == 0
    assert result.adjacent_count + result.one_transfer_count == result.ab_h2_count


def test_endpoint_classification_row_12_all_ab_h2_are_adjacent() -> None:
    result = run_endpoint_classification((12, 7), max_weighted_cost=10.0)

    assert result.ab_h2_count > 0
    assert result.adjacent_count == result.ab_h2_count
    assert result.one_transfer_count == 0
    assert result.unresolved_count == 0


def test_endpoint_classification_prints_report() -> None:
    result = run_endpoint_classification((20, 12), max_weighted_cost=10.0)
    output = io.StringIO()

    print_report((result,), output)

    text = output.getvalue()
    assert "# AB H2 Endpoint Classification" in text
    assert "one-transfer" in text
    assert "unresolved" in text
