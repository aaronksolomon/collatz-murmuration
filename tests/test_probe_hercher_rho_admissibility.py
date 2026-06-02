from tools.probe_hercher_rho_admissibility import (
    baseline_records,
    largest_term_share,
    percentile_leq,
)


def test_percentile_leq_counts_ties_on_left() -> None:
    assert percentile_leq((1.0, 2.0, 2.0, 4.0), 2.0) == 0.75
    assert percentile_leq((1.0, 2.0, 2.0, 4.0), 3.0) == 0.75


def test_largest_term_share_uses_run_block_numerator_terms() -> None:
    assert largest_term_share((1, 1, 0, 1, 0)) == 15 / 23


def test_baseline_records_are_reproducible() -> None:
    records = baseline_records((8, 5), samples=3, seed=1)

    assert len(records) == 3
    assert records == baseline_records((8, 5), samples=3, seed=1)
    assert all(record.local_minima > 0 for record in records)
