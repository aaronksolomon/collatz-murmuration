from __future__ import annotations

from tools.probe_xrs_ap_hulls import ProgressionHull, progression_zero


def test_progression_hull_is_smallest_one_coset_interval() -> None:
    hull = ProgressionHull.from_values((7, 11, 19))
    assert hull == ProgressionHull(minimum=7, maximum=19, residue=3, step=4)
    assert hull.size == 4
    assert hull.contains(15)
    assert not hull.contains(13)


def test_progression_hull_preserves_singleton() -> None:
    hull = ProgressionHull.from_values((5, 5))
    assert hull.size == 1
    assert hull.contains(5)
    assert not hull.contains(6)


def test_progression_solver_removes_prior_integer_box_false_zero() -> None:
    left = ProgressionHull.from_values((239, 243))
    right = ProgressionHull.from_values((-135, -133))
    assert progression_zero(left, right, 9, 16) is None


def test_progression_solver_finds_bounded_pair() -> None:
    left = ProgressionHull.from_values((-6, 0, 6))
    right = ProgressionHull.from_values((-3, 3))
    pair = progression_zero(left, right, 1, 2)
    assert pair is not None
    assert left.contains(pair[0])
    assert right.contains(pair[1])
    assert pair[0] + 2 * pair[1] == 0


def test_progression_solver_matches_small_exhaustive_search() -> None:
    hulls = [ProgressionHull(value, value, value, 0) for value in range(-3, 4)]
    for minimum in range(-4, 2):
        for step in range(1, 4):
            for length in range(1, 4):
                maximum = minimum + step * length
                hulls.append(ProgressionHull(minimum, maximum, minimum % step, step))
    for left in hulls:
        left_values = range(left.minimum, left.maximum + 1, left.step or 1)
        for right in hulls:
            right_values = range(right.minimum, right.maximum + 1, right.step or 1)
            for left_weight in range(1, 4):
                for right_weight in range(1, 4):
                    expected = any(
                        left_weight * left_value + right_weight * right_value == 0
                        for left_value in left_values
                        for right_value in right_values
                    )
                    actual = progression_zero(left, right, left_weight, right_weight)
                    assert (actual is not None) == expected
