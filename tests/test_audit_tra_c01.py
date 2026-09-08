import pytest

from tools.audit_tra_c01 import check_equal, cut, lag_counts


def test_floor_cut_including_negative_strip_and_hits() -> None:
    assert [cut(m, 2, 5) for m in (0, 1, 2, 3, 6, 7, 8)] == [-1, -1, 0, 1, 1, 2, 3]


def test_cut_classes_exhaustively_on_small_wrapped_support() -> None:
    masses, denominator = [0, 2, 7, 12], 5
    cuts = [tuple(cut(m, t, denominator) for m in masses) for t in range(denominator)]
    assert cuts[3] == cuts[4]
    assert len(set(cuts)) == 4  # two attained singletons, one missing singleton, one missing pair


def test_lag_pairs_and_fibers_are_distinct_statistics() -> None:
    pairs, fibers = lag_counts([0, 1, 2])
    assert pairs == {1: 2, 2: 1}
    assert fibers == {1: 1, 2: 1}


def test_oracle_disagreement_fails_with_locator() -> None:
    with pytest.raises(ArithmeticError, match="profile-7"):
        check_equal(12, 13, "profile-7")
