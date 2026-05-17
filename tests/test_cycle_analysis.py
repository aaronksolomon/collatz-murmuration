from fractions import Fraction

from collatz.cycle_analysis import (
    adjacent_exchange_constant,
    block_boundary_values,
    block_exchange_frame,
    block_family_extrema_summary,
    block_pattern_frame,
    block_transfer_map,
    boundary_height_frame,
    boundary_summary,
    boundary_transition_frame,
    compose_affine_maps,
    distinguished_rotations,
    is_ab_candidate,
    is_safe_decluster_residual,
    multiplicative_walk,
    rooted_b_prefix_counts,
    rooted_block_pattern,
    rooted_decluster_delta,
    rooted_linear_log_walk,
    rooted_prefix_discrepancy,
    rooted_prefix_maps,
    rooted_prefix_terms,
    rooted_trough_formula,
    safe_decluster_moves,
    structural_class,
    swap_flip_table,
)


def test_swap_flip_table_classifies_distinct_swap_mechanisms() -> None:
    table_with_long_run = swap_flip_table((1, 1, 0, 1, 1, 0, 1, 0))
    table_with_block_imbalance = swap_flip_table((1, 1, 0, 1, 0, 1, 1, 0, 1, 0))

    assert {"gap", "long_run"} <= set(table_with_long_run["swap_class"])
    assert {"gap", "ab_imbalance"} <= set(table_with_block_imbalance["swap_class"])
    assert table_with_long_run.loc[table_with_long_run["swap_class"] == "gap", "creates_00"].all()
    assert (
        table_with_long_run.loc[table_with_long_run["swap_class"] == "long_run", "max_one_run"] >= 3
    ).all()
    assert (
        table_with_block_imbalance.loc[
            table_with_block_imbalance["swap_class"] == "ab_imbalance", "max_one_run"
        ]
        <= 2
    ).all()


def test_structural_class_and_distinguished_rotations() -> None:
    assert structural_class((1, 1, 1, 1, 1, 0, 0, 0)) == "has_00"
    assert structural_class((1, 1, 1, 0, 1, 0, 1, 0)) == "long_one_run"
    assert structural_class((1, 1, 0, 1, 0, 1, 0)) == "ab_admissible"

    views = distinguished_rotations((1, 1, 0, 1, 0))
    assert set(views) == {"canonical", "min_first", "max_first"}
    assert views["canonical"] == (1, 1, 0, 1, 0)


def test_is_ab_candidate_recognizes_cyclic_representatives() -> None:
    assert is_ab_candidate((1, 1, 0, 1, 0, 1, 0))
    assert is_ab_candidate((1, 0, 1, 0, 1, 1, 0))
    assert not is_ab_candidate((1, 1, 1, 0, 1, 0, 0))


def test_boundary_height_helpers_track_extrema_boundaries() -> None:
    frame = boundary_height_frame((1, 1, 0, 1, 0))
    summary = boundary_summary((1, 1, 0, 1, 0))

    assert set(frame["boundary"]) == {"01", "10"}
    assert frame.loc[frame["boundary"] == "01", "is_global_min"].any()
    assert summary["n_min_boundaries"] == 2
    assert summary["min_boundary_floor"] == 23


def test_boundary_transition_frame_closes_between_01_boundaries() -> None:
    frame = boundary_transition_frame((1, 1, 0, 1, 0))

    assert frame["transition_ok"].all()
    run_pairs = list(frame[["one_run", "zero_run"]].itertuples(index=False, name=None))
    assert run_pairs == [(2, 1), (1, 1)]


def test_block_affine_helpers_match_ab_boundary_values() -> None:
    coefficient, offset = compose_affine_maps([block_transfer_map("B"), block_transfer_map("A")])

    assert coefficient == Fraction(27, 32)
    assert offset == Fraction(23, 32)
    assert block_boundary_values("BA") == (Fraction(23, 5), Fraction(29, 5))


def test_block_pattern_frame_orders_balanced_pattern_first() -> None:
    frame = block_pattern_frame(3, 2)

    assert frame.iloc[0]["block_pattern"] == "BABAA"


def test_block_family_extrema_summary_identifies_shared_balanced_winner() -> None:
    summary = block_family_extrema_summary(4, 3)

    assert summary["floor_winner"] == "BABABAA"
    assert summary["same_winner"]
    assert summary["winner_gap_spread"] == 1


def test_adjacent_exchange_helpers_track_order_effects() -> None:
    assert adjacent_exchange_constant("A", "B") == Fraction(-3, 16)
    assert adjacent_exchange_constant("B", "A") == Fraction(3, 16)

    exchanges = block_exchange_frame(3, 2)
    assert set(exchanges["pair"]) == {"AB", "BA"}


def test_multiplicative_walk_tracks_linear_coefficients() -> None:
    assert multiplicative_walk("BA") == (Fraction(1), Fraction(9, 8), Fraction(27, 32))


def test_rooted_block_helpers_start_at_lowest_boundary() -> None:
    assert rooted_block_pattern("BBAAA") == "BBAAA"
    assert rooted_linear_log_walk("BA") == (Fraction(1), Fraction(9, 8), Fraction(27, 32))
    assert rooted_b_prefix_counts("BABAA") == (0, 1, 1, 2, 2, 2)
    assert rooted_prefix_discrepancy("BABAA") == Fraction(4, 5)


def test_rooted_trough_formula_reconstructs_minimum_boundary_value() -> None:
    assert rooted_prefix_maps("BA") == (
        (Fraction(1), Fraction(0)),
        (Fraction(9, 8), Fraction(5, 8)),
        (Fraction(27, 32), Fraction(23, 32)),
    )
    assert rooted_prefix_terms("BA") == (Fraction(15, 32), Fraction(1, 4))
    assert rooted_trough_formula("BA") == Fraction(23, 5)


def test_rooted_decluster_delta_is_positive_in_simple_case() -> None:
    assert rooted_decluster_delta("", 3, "") == Fraction(432, 1909)


def test_safe_decluster_move_detection() -> None:
    assert safe_decluster_moves("BBAAA") == ((0, 3, "BABAA"),)
    assert is_safe_decluster_residual("BABAA")
    assert is_safe_decluster_residual("BABABA")
