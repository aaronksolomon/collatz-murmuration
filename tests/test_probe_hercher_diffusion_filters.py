from math import isclose

from collatz.bridge_analysis import minimum_reciprocal_prefix_weight
from collatz.cycles import uniform_ab_parity_vector
from tools.probe_hercher_diffusion_filters import (
    as_word,
    filtered_cohorts,
    record_for_word,
    select_records,
)


def test_record_for_word_reports_block_diffusion_metrics() -> None:
    ab_word = uniform_ab_parity_vector(8, 5)
    record = record_for_word(
        (1, 1, 1, 0, 0, 1, 1, 0),
        ab_weight=minimum_reciprocal_prefix_weight(ab_word),
    )

    assert as_word(record.word) == "11100110"
    assert record.local_minima == 2
    assert record.max_one_run == 3
    assert record.max_zero_run == 2
    assert isclose(record.top_block_share, 0.5166163141993958, rel_tol=1e-12)
    assert isclose(record.effective_ratio, 0.9988968107802554, rel_tol=1e-12)


def test_filtered_cohorts_are_based_on_hercher_shape_fields() -> None:
    _source, records = select_records(
        row=(8, 5),
        samples=0,
        seed=1,
        primitive_only=True,
    )
    cohorts, thresholds = filtered_cohorts(
        records,
        m_quantile=0.5,
        run_quantile=0.5,
        load_quantile=0.5,
    )

    assert thresholds == {
        "m_min": 2,
        "max_one_cap": 3,
        "max_zero_cap": 2,
        "load_min": 0.6267604303622695,
    }
    assert [label for label, _records in cohorts] == [
        "all primitive",
        "m >= q0.5",
        "m high, max runs <= q0.5",
        "load >= q0.5",
        "combined non-diffusion filters",
    ]
    assert [as_word(record.word) for record in cohorts[-1][1]] == [
        "11101010",
        "11100110",
        "11011010",
    ]
