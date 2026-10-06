import pytest

from collatz.correction_budget import (
    candidate_cycle_correction_records,
    candidate_cycle_correction_share,
    candidate_cycle_correction_shares,
    candidate_cycle_corrections,
    candidate_cycle_effective_support,
    candidate_cycle_lorenz_prefixes,
    candidate_cycle_min_bits,
    candidate_cycle_numerators,
    candidate_cycle_xi_ratio,
    dominant_candidate_correction_index,
    low_candidate_coordinate_count,
    max_fraction_from_min_odd,
    odd_correction,
    odd_value_after_consecutive_odd_steps,
    one_run_budget,
    row_min_odd_cap,
    run_profile_max_fraction,
    run_profile_minimum_cap,
)
from collatz.cycles import cycle_denominator, rho_vector


def test_trivial_cycle_row_forces_minimum_one() -> None:
    assert row_min_odd_cap(2, 1) == pytest.approx(1.0)
    assert max_fraction_from_min_odd(2, 1, 1) == pytest.approx(1.0)


def test_odd_run_budget_matches_explicit_odd_iterates() -> None:
    assert odd_value_after_consecutive_odd_steps(5, 0) == 5
    assert odd_value_after_consecutive_odd_steps(5, 1) == 8
    assert one_run_budget(5, 2) == pytest.approx(odd_correction(5) + odd_correction(8))


def test_run_profile_cap_tightens_row_only_cap() -> None:
    row_cap = row_min_odd_cap(317, 200)
    profile_cap = run_profile_minimum_cap(317, 200, (1,) * 200)

    assert profile_cap == pytest.approx(row_cap)
    assert run_profile_minimum_cap(317, 200, (2,) * 100) < row_cap


def test_run_profile_max_fraction_decreases_with_local_minimum_floor() -> None:
    one_runs = (2, 1, 1)

    assert run_profile_max_fraction(8, 4, one_runs, 10) < run_profile_max_fraction(
        8,
        4,
        one_runs,
        2,
    )


def test_candidate_cycle_xi_ratio_is_identity_for_positive_denominator_words() -> None:
    words = (
        (1, 0),
        (1, 1, 0, 1, 0, 1, 1, 0),
        (1, 0, 1, 1, 0, 1, 0, 1, 1, 0),
    )

    for word in words:
        assert cycle_denominator(word) > 0
        assert candidate_cycle_xi_ratio(word) == pytest.approx(1.0)


def test_candidate_cycle_numerators_match_cyclic_rho_vector() -> None:
    word = (1, 1, 0, 1, 0, 1, 1, 0)

    assert candidate_cycle_numerators(word) == rho_vector(word)


def test_candidate_cycle_corrections_reject_negative_denominator_words() -> None:
    with pytest.raises(ValueError, match="positive cycle denominator"):
        candidate_cycle_corrections((1, 1, 0))


def test_candidate_cycle_correction_distribution_helpers() -> None:
    word = (1, 1, 0, 1, 0, 1, 1, 0)
    records = candidate_cycle_correction_records(word)

    assert [index for index, _correction in records] == [0, 1, 3, 5, 6]
    assert candidate_cycle_correction_share(word, 1) == pytest.approx(
        max(correction for _index, correction in records) / sum(
            correction for _index, correction in records
        )
    )
    assert dominant_candidate_correction_index(word) in {0, 1, 3, 5, 6}
    assert candidate_cycle_min_bits(word) > 0


def test_candidate_cycle_lorenz_prefixes_are_sorted_cumulative_shares() -> None:
    word = (1, 1, 0, 1, 0)
    shares = candidate_cycle_correction_shares(word)
    prefixes = candidate_cycle_lorenz_prefixes(word)

    assert shares == tuple(sorted(shares, reverse=True))
    assert prefixes[-1] == pytest.approx(1.0)
    assert prefixes[0] == pytest.approx(shares[0])
    assert candidate_cycle_effective_support(word) >= 1.0


def test_low_candidate_coordinate_count_tracks_rho_tail() -> None:
    word = (1, 1, 0, 1, 0)

    assert low_candidate_coordinate_count(word, 1.0) == 1
    assert low_candidate_coordinate_count(word, 2.0) == 4
    with pytest.raises(ValueError, match="at least 1"):
        low_candidate_coordinate_count(word, 0.9)
