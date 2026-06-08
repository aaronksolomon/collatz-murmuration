from tools.probe_latin_affine_ordering import (
    accelerated_parity_word,
    branch_index_matrix,
    diagonal_summaries,
    evaluated_branch_table,
    first_integral_branch,
    is_latin,
    latin_records,
    suffix_variation_classes,
    two_adic_valuation,
)


def test_fast_generator_matches_notebook_first_rows() -> None:
    expected_rows = {
        3: [0, 3, 1, 2],
        4: [0, 7, 2, 5, 1, 6, 3, 4],
        5: [0, 15, 5, 11, 2, 12, 7, 9, 1, 14, 4, 10, 3, 13, 6, 8],
    }

    for depth, expected in expected_rows.items():
        matrix = branch_index_matrix(latin_records(depth))
        assert matrix[0] == expected


def test_fast_generator_reproduces_latin_property() -> None:
    matrix = branch_index_matrix(latin_records(5))

    assert is_latin(matrix) == (True, True)


def test_direct_generator_matches_branch_tree_generator() -> None:
    for depth in range(2, 6):
        direct_matrix = branch_index_matrix(latin_records(depth, direct=True))
        branch_tree_matrix = branch_index_matrix(latin_records(depth, direct=False))

        assert direct_matrix == branch_tree_matrix


def test_direct_generator_is_target_parity_word() -> None:
    word = accelerated_parity_word(31, multiplier=5, offset=21, length=5)

    assert word == (1, 0, 0, 0, 1)


def test_selected_branch_carries_full_parity_word() -> None:
    branches = evaluated_branch_table(multiplier=3, offset=1, depth=5)[31]
    index, branch = first_integral_branch(branches)

    assert index == 15
    assert branch.word == (1, 1, 1, 1, 1)
    assert branch.exponent == 5


def test_latin_records_include_generalized_fiber_q0() -> None:
    records = latin_records(3)
    q0_values = sorted(record.q0 for record in records)

    assert q0_values[0] == 1
    assert all(record.absorbed > 0 for record in records)


def test_diagonal_summaries_track_relation_valuation() -> None:
    summaries = diagonal_summaries(latin_records(5))

    assert summaries[0].relation_v2 is None
    assert summaries[0].suffix_seed == 0
    assert summaries[0].suffix_seed_v2 is None
    assert summaries[1].relation_v2 == 1
    assert summaries[1].suffix_seed == 15
    assert summaries[1].suffix_seed_v2 == 0
    assert summaries[2].relation_v2 == 2
    assert summaries[2].suffix_seed == 14
    assert summaries[2].suffix_seed_v2 == 1
    assert summaries[4].relation_v2 == 3
    assert summaries[4].suffix_seed == 12
    assert summaries[4].suffix_seed_v2 == 2
    assert summaries[8].relation_v2 == 4
    assert summaries[8].suffix_seed == 8
    assert summaries[8].suffix_seed_v2 == 3


def test_two_adic_valuation() -> None:
    assert two_adic_valuation(0) is None
    assert two_adic_valuation(12) == 2
    assert two_adic_valuation(-32) == 5


def test_suffix_variation_classes_split_constant_low_rank_and_full() -> None:
    assert suffix_variation_classes(latin_records(6)) == {
        "constant": 10,
        "low_rank": 14,
        "full": 8,
    }
