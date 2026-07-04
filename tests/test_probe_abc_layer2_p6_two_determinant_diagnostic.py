from tools.probe_abc_layer2_p6_two_determinant_diagnostic import (
    build_diagnostic_rows,
    nearest_support_indices,
)


def test_nearest_support_indices_orders_by_distance() -> None:
    support_positions = (2, 5, 9, 14)
    ordered = nearest_support_indices(support_positions, target_q=8, radius=2)
    assert ordered[:2] == (2, 1)
    assert set(ordered) == {0, 1, 2, 3}


def test_build_diagnostic_rows_smoke() -> None:
    detail_rows, summary_rows = build_diagnostic_rows(
        cases_spec="149:94:84:53",
        h_values=(0,),
        gap_threshold=2,
        support_radius=1,
        include_rows=None,
    )

    assert len(summary_rows) == 1
    assert summary_rows[0]["candidate_contact_count"] >= 1
    assert summary_rows[0]["independent_contact_count"] >= 1
    assert summary_rows[0]["near_t_count"] >= 1
    assert summary_rows[0]["best_near_source_class"]
    assert detail_rows
    assert any(int(row["same_ray_flag"]) == 0 for row in detail_rows)
    assert {int(row["candidate_rank"]) for row in detail_rows} == set(range(1, len(detail_rows) + 1))
    assert all("contradiction_margin" in row for row in detail_rows)


def test_build_diagnostic_rows_summary_only_mode() -> None:
    detail_rows, summary_rows = build_diagnostic_rows(
        cases_spec="149:94:84:53",
        h_values=(0,),
        gap_threshold=2,
        support_radius=1,
        include_rows=None,
        summary_only_min_n=100,
    )

    assert len(summary_rows) == 1
    assert summary_rows[0]["competition_rows_emitted"] == 0
    assert summary_rows[0]["near_t_count"] == 0
    assert detail_rows
