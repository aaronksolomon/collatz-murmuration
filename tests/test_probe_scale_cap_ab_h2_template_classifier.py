"""Tests for probe_scale_cap_ab_h2_template_classifier."""

import io

from tools.probe_scale_cap_ab_h2_template_classifier import (
    classify_template,
    print_report,
    run_template_classification,
)


def test_template_classifier_uses_best_proof_alignment_for_row_27_tie() -> None:
    result = run_template_classification(
        (27, 17),
        floor_thresholds=(0.9,),
        gap_bits=(8.0,),
        max_weighted_cost=0.35,
        top=3,
    )

    witness = result.cohorts[0].witnesses[0]
    assert witness.template == "adjacent-zero-slack"
    assert witness.lead_bits > 0
    assert classify_template(witness.diagnostic) == witness.template


def test_template_classifier_prints_template_summary() -> None:
    result = run_template_classification(
        (16, 10),
        floor_thresholds=(0.9,),
        gap_bits=(8.0,),
        max_weighted_cost=0.35,
        top=2,
    )
    output = io.StringIO()

    print_report((result,), output)

    text = output.getvalue()
    assert "# AB Hamming-2 Template Classifier" in text
    assert "| template | count | best lead | best lead*n |" in text
