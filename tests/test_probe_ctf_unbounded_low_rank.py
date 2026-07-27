from tools.probe_ctf_unbounded_low_rank import (
    ArcGroup,
    matching_rank_two_sources,
    rank_one_state,
    rank_two_states,
)


def test_rank_one_state_requires_positive_determinant_and_exact_division() -> None:
    assert rank_one_state(dyadic=16, ternary=9, source=7) == 1
    assert rank_one_state(dyadic=16, ternary=9, source=5) is None
    assert rank_one_state(dyadic=8, ternary=9, source=1) is None


def test_rank_two_states_close_without_a_state_bound() -> None:
    first = ArcGroup(8, 9, 2, 3)
    second = ArcGroup(16, 9, 2, 4)
    assert rank_two_states(
        first=first,
        first_source=1,
        second=second,
        second_source=40,
    ) == (7, 8)
    assert (
        rank_two_states(
            first=first,
            first_source=1,
            second=second,
            second_source=5,
        )
        is None
    )


def test_matching_rank_two_sources_counts_all_matches_and_bounds_witnesses() -> None:
    first = ArcGroup(8, 9, 2, 3)
    second = ArcGroup(16, 9, 2, 4)
    matches, witnesses = matching_rank_two_sources(
        first=first,
        first_sources=(1, 48),
        second=second,
        second_sources=(40, 87),
        witness_limit=2,
    )
    assert matches == 4
    assert witnesses == ((1, 40, 7, 8), (1, 87, 15, 17))
