from __future__ import annotations

from tools.probe_aop_d04_root_window import (
    certified_full_return_upper,
    combined_root_class,
    extend_state,
    first_candidate_at_least,
    full_return_upper_floor_interval,
    initial_state,
    is_proper_first_return_prefix,
)
from tools.verify_aop_dir04 import (
    balanced_ballot_word,
    balanced_root_modulus,
    first_possible_miss_radius,
    minimum_ballot_b_count,
    optimizer_window_cylinder,
)

ROOT_WINDOW_ROWS = (
    (114_208_327_604, 72_057_431_991, 25, 34, 34),
    (217_976_794_617, 137_528_045_312, 27, 36, 36),
    (1_411_629_234_715, 890_638_885_193, 28, 38, 38),
    (2_605_281_674_813, 1_643_749_725_074, 29, 38, 38),
    (3_798_934_114_911, 2_396_860_564_955, 29, 39, 38),
    (4_992_586_555_009, 3_149_971_404_836, 29, 39, 38),
)


def test_certified_full_return_upper_dominates_exact_small_row_bound() -> None:
    for n, u in ((27, 17), (233, 147), (485, 306)):
        exact = ((319 * u + 344) * 3**u) // (1215 * (2**n - 3**u))
        assert certified_full_return_upper(n, u) >= exact
        assert certified_full_return_upper(n, u) - exact <= 1


def test_incremental_cylinder_agrees_with_closed_window_constructor() -> None:
    state = initial_state()
    for letter in "ABBAAB":
        state = extend_state(state, letter)
        word = tuple(1 if symbol == "A" else 2 for symbol in state.word)
        assert combined_root_class(state) == optimizer_window_cylinder(1, word)


def test_first_return_prefix_condition_is_exact_at_excursion_boundaries() -> None:
    first = initial_state()
    assert is_proper_first_return_prefix(first)
    assert not is_proper_first_return_prefix(extend_state(first, "A"))
    assert is_proper_first_return_prefix(extend_state(first, "B"))


def test_first_candidate_in_progression_honors_lower_bound() -> None:
    assert first_candidate_at_least(43, 48, 1) == 43
    assert first_candidate_at_least(43, 48, 44) == 91
    assert first_candidate_at_least(0, 48, 1) == 48


def test_balanced_ballot_prefix_has_the_exact_claimed_modulus() -> None:
    for radius in range(1, 50):
        word = balanced_ballot_word(radius)
        assert word[0] == 2
        for prefix_radius in range(1, radius + 1):
            prefix = word[:prefix_radius]
            count_b = prefix.count(2)
            assert count_b == minimum_ballot_b_count(prefix_radius)
            assert 2 ** (2 * prefix_radius + count_b) < 3 ** (prefix_radius + count_b)
        assert optimizer_window_cylinder(1, word)[1] == balanced_root_modulus(radius)


def test_six_row_persistence_and_radius_conventions_are_exact() -> None:
    for n, u, expected_ballot, expected_unrestricted, reported_exclusion in ROOT_WINDOW_ROWS:
        lower_upper, upper_upper = full_return_upper_floor_interval(n, u)
        assert lower_upper == upper_upper
        interval_size = upper_upper - 2**71 + 1
        assert first_possible_miss_radius(interval_size, ballot=True) == expected_ballot
        assert first_possible_miss_radius(interval_size, ballot=False) == expected_unrestricted
        assert reported_exclusion >= expected_ballot

    # The last two reported radius-38 exclusions precede the unrestricted
    # radius-39 bound only because the probe correctly discarded nonballot
    # words such as B A^(R-1). Its radius counts literal word length.
    assert not is_proper_first_return_prefix(extend_state(initial_state(), "A"))
