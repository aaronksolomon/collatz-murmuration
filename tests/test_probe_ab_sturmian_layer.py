"""Tests for the Layer 1.5 AB/Sturmian report tool."""

from fractions import Fraction

from tools.probe_ab_sturmian_layer import (
    build_active_phase_support_rows,
    build_active_phase_summary_rows,
    build_factor_carry_interface_rows,
    build_foundation_rows,
    build_local_factor_language_rows,
    build_terminal_factor_exhaustion_rows,
    continued_fraction_of_fraction,
    ostrowski_digits,
    support_gap_word,
    terminal_factor_context,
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


def test_terminal_factor_context_matches_terminal_window() -> None:
    rec = compute_row(89, 56)
    core = compute_terminal_carry_core(rec, terminal_radius=TERMINAL_RADIUS_AUTO_ACTIVE_PLUS_12)

    factor = terminal_factor_context(core, radius=4)

    assert factor
    assert set(factor) <= {1, 2}


def test_foundation_rows_include_expected_fields() -> None:
    rows = build_foundation_rows(max_n=89, positive_d_only=True, radius_list=(4, 6))

    row = next(item for item in rows if item["n"] == 65 and item["u"] == 41)
    assert row["positive_D"] == 1
    assert row["terminal_J"] >= 0
    assert row["terminal_d0"] >= 1
    assert row["AB_word_convention"].startswith("support_q_j")


def test_local_factor_language_rows_capture_terminal_and_carry_flags() -> None:
    rows = build_local_factor_language_rows(
        max_n=89,
        positive_d_only=True,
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
    rows = build_active_phase_support_rows(max_n=89, positive_d_only=True, entrance_stride=8)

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
    rows = build_active_phase_summary_rows(max_n=89, positive_d_only=True, entrance_stride=8)

    assert rows
    row = rows[0]
    assert "active_cell_count" in row
    assert "window_type_hist" in row
    assert "min_selector_gap" in row


def test_factor_carry_interface_rows_join_factors_to_state_families() -> None:
    rows = build_factor_carry_interface_rows(
        max_n=89,
        positive_d_only=True,
        radius=4,
        state_bits=12,
        entrance_stride=8,
    )

    assert rows
    assert {row["terminal_or_active"] for row in rows} >= {"terminal", "active"}
    row = rows[0]
    assert row["possible_carry_states"].startswith("[")
