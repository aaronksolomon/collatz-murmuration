"""Tests for the Layer 1.5 AB/Sturmian report tool."""

from fractions import Fraction

from collatz.cycles import uniform_ab_parity_vector
from tools.probe_ab_sturmian_layer import (
    build_active_phase_support_rows,
    build_active_phase_summary_rows,
    build_row_cn_scan_rows,
    build_transport_table_to_entrance,
    build_row_bundles,
    build_factor_carry_interface_rows,
    build_foundation_rows,
    build_local_factor_language_rows,
    build_terminal_factor_exhaustion_rows,
    catalog_summaries,
    complexity_estimate,
    continued_fraction_of_fraction,
    is_ab_model_supported,
    ostrowski_digits,
    positive_d_grid_summaries,
    selected_catalog_summaries,
    support_gap_word,
    terminal_factor_context,
    transport_data_to_entrance,
)
from tools.probe_floor_phase_selector import (
    TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12,
    compute_row,
    compute_terminal_carry_core,
)


def test_support_gap_word_positive_d_rows_uses_gap_alphabet_one_two() -> None:
    assert support_gap_word(8, 5) == (1, 2, 1, 2, 2)
    assert set(support_gap_word(89, 56)) <= {1, 2}


def test_continued_fraction_and_ostrowski_digits_are_stable() -> None:
    partials = continued_fraction_of_fraction(Fraction(89, 56))
    assert partials == (1, 1, 1, 2, 3, 3)

    digits = ostrowski_digits(7, convergent_denominators=(1, 1, 2, 3, 5, 8))
    assert len(digits) == 6
    assert sum(d * q for d, q in zip(digits, (1, 1, 2, 3, 5, 8))) == 7


def test_transport_table_matches_direct_transport() -> None:
    word = tuple(uniform_ab_parity_vector(89, 56))
    entrance = 17
    table = build_transport_table_to_entrance(word, entrance=entrance)

    for start, entry in enumerate(table):
        assert (entry.ell, entry.odd, entry.offset) == transport_data_to_entrance(
            word,
            start=start,
            entrance=entrance,
        )


def test_terminal_factor_context_matches_terminal_window() -> None:
    rec = compute_row(89, 56)
    core = compute_terminal_carry_core(rec, terminal_radius=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12)

    factor = terminal_factor_context(core, radius=4)

    assert factor
    assert set(factor) <= {1, 2}


def test_foundation_rows_include_expected_fields() -> None:
    rows = build_foundation_rows(
        catalog_items=catalog_summaries(max_n=89, positive_d_only=True),
        radius_list=(4, 6),
    )

    row = next(item for item in rows if item["n"] == 65 and item["u"] == 41)
    assert row["positive_D"] == 1
    assert row["terminal_J"] >= 0
    assert row["terminal_d0"] >= 1
    assert row["AB_word_convention"].startswith("support_q_j")


def test_local_factor_language_rows_capture_terminal_and_carry_flags() -> None:
    rows = build_local_factor_language_rows(
        catalog_items=catalog_summaries(max_n=89, positive_d_only=True),
        radius_list=(4,),
        state_bits=12,
    )

    assert rows
    assert all("carry_bad_seen" in row for row in rows)
    assert any(int(row["terminal_seen"]) in (0, 1) for row in rows)


def test_terminal_factor_exhaustion_rows_are_monotone_by_cutoff() -> None:
    rows = build_terminal_factor_exhaustion_rows(
        max_n_list=(89, 233),
        positive_d_only=True,
        radius_list=(4,),
        state_bits=12,
    )

    assert len(rows) == 2
    assert int(rows[1]["terminal_factor_count"]) >= int(rows[0]["terminal_factor_count"])


def test_active_phase_support_rows_emit_current_proxy_fields() -> None:
    rows = build_active_phase_support_rows(
        catalog_items=catalog_summaries(max_n=89, positive_d_only=True),
        entrance_stride=8,
    )

    assert rows
    row = rows[0]
    assert "entrance" in row
    assert "phase_offset_from_p_star" in row
    assert "alpha_p" in row
    assert "beta_p" in row
    assert "W_p" in row
    assert "tau_p" in row
    assert "selector_gap" in row
    assert "selector_ratio" in row
    assert "ell_p" in row
    assert "o_p" in row
    assert "expected_corridor_type" in row


def test_active_phase_summary_rows_cluster_by_entrance() -> None:
    rows = build_active_phase_summary_rows(
        catalog_items=catalog_summaries(max_n=89, positive_d_only=True),
        entrance_stride=8,
    )

    assert rows
    row = rows[0]
    assert "active_cell_count" in row
    assert "window_type_hist" in row
    assert "min_selector_gap" in row


def test_factor_carry_interface_rows_join_factors_to_state_families() -> None:
    rows = build_factor_carry_interface_rows(
        catalog_items=catalog_summaries(max_n=89, positive_d_only=True),
        radius=4,
        state_bits=12,
        entrance_stride=8,
    )

    assert rows
    assert {row["terminal_or_active"] for row in rows} >= {"terminal", "active"}
    row = rows[0]
    assert row["possible_carry_states"].startswith("[")


def test_complexity_estimate_reports_quadratic_active_scan() -> None:
    bundles = build_row_bundles(
        catalog_items=catalog_summaries(max_n=89, positive_d_only=True)
    )
    estimate = complexity_estimate(
        report="ab-active-phase-support",
        bundles=bundles,
        entrance_stride=8,
        radius_list=(4, 6),
    )

    assert estimate.row_count > 0
    assert "n^2" in estimate.dominant_term
    assert estimate.estimated_units > 0


def test_selected_catalog_summaries_prefers_catalog_row() -> None:
    rows = selected_catalog_summaries(
        max_n=89,
        positive_d_only=True,
        row_n=65,
        row_u=41,
    )

    assert len(rows) == 1
    assert rows[0]["n"] == 65
    assert rows[0]["u"] == 41
    assert str(rows[0]["row_type"]) != "manual-positive-d"


def test_positive_d_grid_summaries_support_manual_and_grid_rows() -> None:
    rows = positive_d_grid_summaries(
        max_n=10,
        min_n=10,
        u_min=1,
        u_max=4,
        u_step=2,
    )

    assert [(row["n"], row["u"]) for row in rows] == [(10, 1), (10, 3)]

    manual = positive_d_grid_summaries(
        max_n=10,
        row_n=10,
        row_u=4,
    )
    assert len(manual) == 1
    assert manual[0]["n"] == 10
    assert manual[0]["u"] == 4


def test_row_cn_scan_marks_rows_outside_ab_strip() -> None:
    rows = build_row_cn_scan_rows(
        catalog_items=[
            *positive_d_grid_summaries(max_n=8, row_n=8, row_u=5),
            *positive_d_grid_summaries(max_n=10, row_n=10, row_u=4),
        ],
        entrance_stride=8,
        centered_gate_list=(Fraction(10, 1),),
        floor_gate=Fraction(3, 20),
    )

    supported = next(row for row in rows if row["n"] == 8 and row["u"] == 5)
    unsupported = next(row for row in rows if row["n"] == 10 and row["u"] == 4)

    assert is_ab_model_supported(8, 5)
    assert supported["ab_model_supported"] == 1
    assert supported["sampled_cn_status"] in {"sampled-no-harmful-middle", "sampled-harmful-middle", "no-active-cells-sampled"}

    assert not is_ab_model_supported(10, 4)
    assert unsupported["ab_model_supported"] == 0
    assert unsupported["sampled_cn_status"] == "unsupported-outside-ab-strip"
