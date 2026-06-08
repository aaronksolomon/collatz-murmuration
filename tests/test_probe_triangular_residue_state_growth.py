from tools.probe_entry_trie_state_growth import count_row_starts_inclusive
from tools.probe_triangular_residue_state_growth import (
    build_result,
    count_triangular_residue_inclusive,
)


def test_triangular_count_matches_start_trie_on_small_row() -> None:
    row = (6, 3)

    triangular, layers = count_triangular_residue_inclusive(row=row, cap_bits=4)
    trie, _stats = count_row_starts_inclusive(row=row, cap_bits=4)

    assert triangular == trie
    assert layers[-1].weight >= triangular


def test_build_result_compares_to_exact_entry_counter() -> None:
    result = build_result(row=(12, 7), cap_bits=8, exact_limit=1000, max_states=None)

    assert result.count == result.exact_word_count
    assert result.states_peak > 0


def test_triangular_for_zero_cap_counts_start_one_only() -> None:
    row = (2, 1)

    triangular, _layers = count_triangular_residue_inclusive(row=row, cap_bits=0)

    assert triangular == 1
