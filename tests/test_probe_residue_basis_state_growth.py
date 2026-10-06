from collatz.cycles import all_words_with_u
from tools.probe_residue_basis_state_growth import (
    build_result,
    count_residue_basis,
    prepend_residue,
)
from tools.profile_parity_cylinders import parity_cylinder_residue


def residue_from_right(word: tuple[int, ...]) -> int:
    residue = 0
    suffix_length = 0
    for bit in reversed(word):
        residue = prepend_residue(
            suffix_residue=residue,
            suffix_length=suffix_length,
            bit=bit,
        )
        suffix_length += 1
    return residue


def test_prepend_residue_reconstructs_parity_cylinder_residue() -> None:
    for word in ((1, 0), (0, 1, 1), (1, 0, 1, 0), (1, 1, 0, 0, 1)):
        assert residue_from_right(word) == parity_cylinder_residue(word)


def test_count_residue_basis_matches_brute_row_residue_count() -> None:
    row = (6, 3)
    cap_bits = 3

    count, layers = count_residue_basis(row=row, cap_bits=cap_bits)
    brute = sum(
        1
        for word in all_words_with_u(*row)
        if 1 <= parity_cylinder_residue(word) <= (1 << cap_bits)
    )

    assert count == brute
    assert layers[-1].states >= count


def test_build_result_compares_to_exact_entry_counter() -> None:
    result = build_result(row=(12, 7), cap_bits=8, exact_limit=1000, max_states=None)

    assert result.count == result.exact_word_count
    assert result.states_peak > 0
