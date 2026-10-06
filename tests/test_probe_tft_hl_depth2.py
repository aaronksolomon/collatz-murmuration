from tools.probe_tft_hl_depth2 import (
    intersect_intervals,
    interval_contains,
    interval_distance,
    interval_size,
    normalize_intervals,
)


def test_normalize_intervals_clips_and_merges() -> None:
    assert normalize_intervals([(-2, 3), (4, 7), (10, 12)], lower=0, upper=10) == [(0, 7), (10, 10)]


def test_interval_intersection_is_normalized() -> None:
    left = [(0, 4), (8, 12)]
    right = [(3, 9), (11, 20)]
    assert intersect_intervals(left, right) == [(3, 4), (8, 9), (11, 12)]


def test_interval_statistics() -> None:
    intervals = [(3, 4), (8, 9)]
    assert interval_size(intervals) == 4
    assert interval_contains(intervals, 8)
    assert not interval_contains(intervals, 6)
    assert interval_distance(intervals, 6) == 2
    assert interval_distance([], 6) is None
