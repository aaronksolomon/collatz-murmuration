from tools.probe_abc_layer2_christoffel_run_extremal_search import (
    a_to_b_cuts,
    analyze_pair,
    lower_christoffel_word,
    run_skeleton,
)


def test_lower_christoffel_word_has_requested_counts() -> None:
    word = lower_christoffel_word(5, 8)

    assert len(word) == 13
    assert sum(word) == 8
    assert len(word) - sum(word) == 5


def test_run_skeleton_records_ab_cuts_and_run_sums() -> None:
    word = lower_christoffel_word(5, 8)
    records = run_skeleton(word)

    assert len(records) == len(a_to_b_cuts(word))
    assert sum(int(record["a_run"]) for record in records) == 5
    assert sum(int(record["b_run"]) for record in records) == 8


def test_analyze_pair_finds_endpoint_root_for_observed_scale_pair() -> None:
    word_row, root_rows = analyze_pair(217, 521)

    assert word_row["m"] == 217
    assert word_row["rho_run_lt_rho_star"] == 1
    assert word_row["any_success"] == 1
    assert int(word_row["success_root_count"]) > 0
    assert root_rows
