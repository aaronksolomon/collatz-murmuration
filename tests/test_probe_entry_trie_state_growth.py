from tools.probe_entry_trie_state_growth import (
    build_results,
    count_row_starts_inclusive,
    deterministic_one_count,
)


def brute_row_count(row: tuple[int, int], cap_bits: int) -> int:
    length, odd_steps = row
    return sum(
        1
        for start in range(1, (1 << cap_bits) + 1)
        if deterministic_one_count(start, length) == odd_steps
    )


def test_deterministic_one_count_handles_zero_and_powers_of_two() -> None:
    assert deterministic_one_count(0, 5) == 0
    assert deterministic_one_count(4, 3) == 1


def test_count_row_starts_inclusive_matches_brute_force() -> None:
    row = (5, 2)

    count, stats = count_row_starts_inclusive(row=row, cap_bits=4)

    assert count == brute_row_count(row, 4)
    assert stats.states > 0


def test_build_results_compares_against_exact_word_counter() -> None:
    row = (5, 3)
    results = build_results(row=row, cap_bits_values=(2, 4), exact_limit=100)

    assert [result.count for result in results] == [
        brute_row_count(row, 2),
        brute_row_count(row, 4),
    ]
    assert all(result.exact_word_count == result.count for result in results)
