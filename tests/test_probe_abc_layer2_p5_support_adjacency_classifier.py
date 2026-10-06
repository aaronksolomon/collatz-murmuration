from tools.probe_abc_layer2_p5_support_adjacency_classifier import (
    build_rows,
    nearest_support_index,
    selector_hit_or_gap_text,
)


def test_nearest_support_index_exact_match() -> None:
    support_positions = (2, 5, 9, 14)
    assert nearest_support_index(support_positions, target_q=9) == 2


def test_selector_hit_or_gap_text() -> None:
    assert selector_hit_or_gap_text(-3) == "hit"
    assert selector_hit_or_gap_text(0) == "gap:0"
    assert selector_hit_or_gap_text(5) == "gap:5"


def test_build_rows_baseline_smoke() -> None:
    rows = build_rows(
        cases_spec="149:94:84:53",
        h_values=(0, 1, 2),
        include_rows=None,
    )

    assert len(rows) == 3
    row = rows[0]
    assert row["p"] == 86
    assert row["nearest_support_q"] == 85
    assert row["nearest_support_j"] == 54
    assert row["p_minus_1_minus_qj"] == 0
    assert row["wall_delta"] == 1
    assert row["wall_class"] == "active-main"
    assert row["local_word"] == "2-2-1-2-1-2-1"
    assert row["endpoint_winners"] == "lower:center;upper:cap;t:2"
    assert row["selector_hit_or_gap"] == "hit"
