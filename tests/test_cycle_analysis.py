from fractions import Fraction

from collatz.cycle_analysis import (
    adjacent_exchange_constant,
    ba_to_ab_harmonic_gain,
    block_boundary_values,
    block_exchange_frame,
    block_family_extrema_summary,
    block_pattern_frame,
    block_prefix_products,
    block_transfer_map,
    boundary_height_frame,
    boundary_summary,
    boundary_transition_frame,
    ceiling_arc_rotation_indices,
    compose_affine_maps,
    cyclic_gap_factor_discrepancy,
    discrepancy_numerators,
    distinguished_rotations,
    gap_block_transfer_map,
    gap_boundary_values,
    gap_ceiling_envelope_x,
    gap_ceiling_profile,
    gap_crest_converse_prefixes,
    gap_crest_envelope_margin,
    gap_exchange_constant,
    gap_extreme_arc_increment_differences,
    gap_extreme_arc_sum_differences,
    gap_extreme_arc_surplus_prefixes,
    gap_extreme_modified_lex_profile,
    gap_extreme_weighted_surplus_prefixes,
    gap_predecessor_arc_sums,
    gap_transfer_delta_profile,
    gap_truncated_suffix_product_sum,
    has_nonnegative_discrepancy_path,
    interior_suffix_product_sum,
    is_ab_candidate,
    is_safe_decluster_residual,
    long_run_ascent_candidates,
    max_predecessor_gap_ascent,
    minimizing_suffix_sum_rotations,
    multiplicative_walk,
    predecessor_gap_transfer_frame,
    rooted_b_prefix_counts,
    rooted_block_pattern,
    rooted_decluster_delta,
    rooted_linear_log_walk,
    rooted_prefix_discrepancy,
    rooted_prefix_maps,
    rooted_prefix_terms,
    rooted_trough_formula,
    rotation_minimality_margins,
    safe_decluster_moves,
    shifted_boundary_run_map,
    shifted_root_height,
    structural_class,
    suffix_sum_ba_to_ab_delta,
    swap_flip_table,
    upper_mechanical_block_pattern,
    upper_mechanical_gap_lengths,
    upper_mechanical_prefix_excess,
    zero_defect_ascent_candidates,
)
from collatz.cycles import a_run_lengths_between_b_blocks, cyclic_block_rotations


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


def test_shifted_boundary_run_map_tracks_y_coordinate_formula() -> None:
    assert shifted_boundary_run_map(2, 1) == (Fraction(9, 8), Fraction(1, 2))
    assert shifted_boundary_run_map(1, 3) == (Fraction(3, 16), Fraction(7, 8))


def test_outer_ascent_helpers_offer_strict_improving_moves() -> None:
    zero_defect = (1, 1, 0, 1, 0, 0, 1, 0)
    long_run = (1, 1, 1, 0, 1, 0, 1, 0)

    zero_candidates = zero_defect_ascent_candidates(zero_defect)
    long_candidates = long_run_ascent_candidates(long_run)

    assert zero_candidates == ((1, 0, 1, 0, 1, 0, 1, 0),)
    assert long_candidates == ((1, 1, 0, 1, 1, 0, 1, 0),)


def test_block_affine_helpers_match_ab_boundary_values() -> None:
    coefficient, offset = compose_affine_maps([block_transfer_map("B"), block_transfer_map("A")])

    assert coefficient == Fraction(27, 32)
    assert offset == Fraction(23, 32)
    assert block_boundary_values("BA") == (Fraction(23, 5), Fraction(29, 5))


def test_gap_block_transfer_map_composes_one_b_with_following_as() -> None:
    assert gap_block_transfer_map(0) == (Fraction(9, 8), Fraction(5, 8))
    assert gap_block_transfer_map(2) == (Fraction(81, 128), Fraction(101, 128))


def test_gap_exchange_constant_prefers_shorter_gap_before_longer_gap() -> None:
    assert gap_exchange_constant(0, 1) == Fraction(3, 16)
    assert gap_exchange_constant(1, 0) == Fraction(-3, 16)
    assert gap_exchange_constant(2, 4) == Fraction(189, 1024)


def test_gap_transfer_has_one_dangerous_b_root() -> None:
    gaps = (4, 2, 5)
    deltas = gap_transfer_delta_profile(gaps, 2)

    assert gap_boundary_values(gaps)[0] == Fraction(2728507583, 2018343485)
    assert deltas == (
        Fraction(127401984, 2018343485),
        Fraction(45349632, 2018343485),
        Fraction(-307113984, 2018343485),
    )


def test_gap_factor_discrepancy_and_crest_margin_separate_balanced_words() -> None:
    balanced = (1, 2, 1, 2, 2)
    unbalanced = (1, 1, 2, 2, 2)

    assert cyclic_gap_factor_discrepancy(balanced) == 1
    assert cyclic_gap_factor_discrepancy(unbalanced) == 2
    assert gap_crest_envelope_margin(balanced) == 0
    assert gap_crest_envelope_margin(unbalanced) > 0
    assert gap_extreme_arc_sum_differences(balanced) == (1, 1, 1, 1)
    assert gap_extreme_arc_sum_differences(unbalanced) == (1, 2, 2, 1)


def test_gap_extreme_surplus_helpers_expose_residual_profile_shape() -> None:
    residual = (0, 2, 0, 2)
    peeled = (0, 0, 1, 0, 1, 1, 0, 1)

    assert gap_extreme_arc_sum_differences(residual) == (2, 0, 2)
    assert gap_extreme_arc_increment_differences(residual) == (2, -2, 2)
    assert gap_extreme_modified_lex_profile(residual) == (1, -2, 2)
    assert gap_extreme_arc_surplus_prefixes(residual) == (1, 0, 1)
    assert all(prefix >= 0 for prefix in gap_extreme_weighted_surplus_prefixes(residual))
    assert all(prefix <= 0 for prefix in gap_crest_converse_prefixes(residual))
    assert gap_crest_converse_prefixes((1, 2, 1, 2, 2)) == (0, 0, 0, 0)
    assert gap_extreme_arc_increment_differences(peeled) == (1, 1, -1, 1, -1, -1, 1)
    assert gap_extreme_modified_lex_profile(peeled) == (0, 1, -1, 1, -1, -1, 1)
    assert max_predecessor_gap_ascent(residual) == 2
    assert max_predecessor_gap_ascent((0, 1, 2, 1)) == 1


def test_gap_truncated_suffix_product_sum_tracks_rooted_horizons() -> None:
    gaps = (0, 2, 0, 2)

    assert gap_truncated_suffix_product_sum(gaps, 0, 0) == 0
    assert gap_truncated_suffix_product_sum(gaps, 0, 1) == Fraction(81, 128)
    assert gap_truncated_suffix_product_sum(gaps, 0, 3) == Fraction(235305, 131072)


def test_gap_ceiling_helpers_capture_count_only_envelope() -> None:
    assert gap_ceiling_profile(3, 2) == (2,)
    assert gap_predecessor_arc_sums((1, 2), 0) == (2,)
    assert ceiling_arc_rotation_indices((1, 2)) == (0,)
    assert gap_ceiling_envelope_x(3, 2) == Fraction(5095, 1909)


def test_upper_mechanical_gap_lengths_match_rooted_block_pattern() -> None:
    assert upper_mechanical_gap_lengths(3, 2) == (1, 2)
    assert upper_mechanical_gap_lengths(8, 5) == (1, 2, 1, 2, 2)
    assert a_run_lengths_between_b_blocks(upper_mechanical_block_pattern(8, 5)) == (
        upper_mechanical_gap_lengths(8, 5)
    )


def test_block_pattern_frame_orders_balanced_pattern_first() -> None:
    frame = block_pattern_frame(3, 2)

    assert frame.iloc[0]["block_pattern"] == "BABAA"


def test_block_family_extrema_summary_identifies_shared_balanced_winner() -> None:
    summary = block_family_extrema_summary(4, 3)

    assert summary["floor_winner"] == "BABABAA"
    assert summary["same_winner"]
    assert summary["winner_gap_spread"] == 1


def test_upper_mechanical_word_gives_balanced_sawtooth_path() -> None:
    assert upper_mechanical_block_pattern(3, 2) == "BABAA"
    assert upper_mechanical_block_pattern(4, 3) == "BABABAA"
    assert discrepancy_numerators("BABAA") == (0, 3, 1, 4, 2, 0)
    assert discrepancy_numerators("BABABA") == (0, 3, 0, 3, 0, 3, 0)


def test_upper_mechanical_prefix_excess_tracks_a3_defects() -> None:
    assert has_nonnegative_discrepancy_path("BABABABAA")
    assert upper_mechanical_prefix_excess("BABABABAA") == (0,) * 10

    rooted_defect = "BABBBBBAAAA"
    assert not has_nonnegative_discrepancy_path(rooted_defect)
    assert upper_mechanical_prefix_excess(rooted_defect) == (
        0,
        0,
        -1,
        0,
        0,
        1,
        1,
        2,
        1,
        1,
        0,
        0,
    )


def test_rotation_minimality_margins_match_direct_rotation_differences() -> None:
    word = "BABBBBBAAAA"
    root_sum = interior_suffix_product_sum(word)
    direct = tuple(
        interior_suffix_product_sum(rotation) - root_sum
        for rotation in cyclic_block_rotations(word)
    )

    assert block_prefix_products("BA") == (
        Fraction(1),
        Fraction(9, 8),
        Fraction(27, 32),
    )
    assert rotation_minimality_margins(word) == direct
    assert min(rotation_minimality_margins(word)) == 0
    assert min(rotation_minimality_margins("ABBBAA")) < 0


def test_ba_to_ab_swap_raises_explicit_root_height() -> None:
    left = "BAB" + "BA" + "BAA"
    right = "BAB" + "AB" + "BAA"

    assert shifted_root_height(right) > shifted_root_height(left)
    assert ba_to_ab_harmonic_gain("BAB") == Fraction(1024, 2187)


def test_predecessor_gap_transfer_frame_tracks_rerooted_improvement() -> None:
    frame = predecessor_gap_transfer_frame(11, 3)
    row = frame[
        (frame["from_pattern"] == "BAABAAAAABAAAA") & (frame["to_pattern"] == "BAAABAAAABAAAA")
    ].iloc[0]

    assert row["gaps_before"] == (4, 2, 5)
    assert row["gaps_after"] == (4, 3, 4)
    assert row["source_boundary_slack"] == Fraction(120877056, 403668697)
    assert row["dangerous_root_delta"] == Fraction(-307113984, 2018343485)
    assert row["source_survival_margin"] == Fraction(297271296, 2018343485)
    assert row["all_other_gap_roots_gain"]
    assert row["same_root_gain"] > 0
    assert row["delta_min_boundary_x"] == Fraction(66935808, 2018343485)
    assert row["improves_min_boundary_x"]


def test_affine_trough_root_minimizes_suffix_product_sum() -> None:
    assert minimizing_suffix_sum_rotations("BBAAABA") == ("BABBAAA",)
    assert interior_suffix_product_sum("BABBAAA") < interior_suffix_product_sum("BBAAABA")


def test_positive_balanced_word_is_its_own_suffix_sum_minimizer() -> None:
    balanced = upper_mechanical_block_pattern(4, 3)

    assert balanced == "BABABAA"
    assert minimizing_suffix_sum_rotations(balanced) == (balanced,)


def test_ba_to_ab_swap_strictly_raises_suffix_sum() -> None:
    left = "BAB" + "BA" + "BAA"
    right = "BAB" + "AB" + "BAA"

    assert interior_suffix_product_sum(right) - interior_suffix_product_sum(left) == (
        suffix_sum_ba_to_ab_delta("BAA")
    )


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
