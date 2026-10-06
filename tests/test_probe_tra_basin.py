import pytest

from tools.probe_tra_basin import capture_depth, power_of_two, retained_advantage
from tools.probe_tra_couple import step


def test_power_control_is_uniform_and_includes_one():
    assert not any(power_of_two(x) for x in (-4, -1, 0, 3, 6, 12))
    for r in range(12):
        value = 2**r
        assert power_of_two(value)
        for _ in range(r):
            value = step(value)
        assert value == 1
    assert step(1) == 2 and step(2) == 1


def test_capture_stops_at_first_known_state():
    assert capture_depth([5, 8, 4, 2, 1]) == 1
    assert capture_depth([5, 8, 4, 2, 1], False) == 3
    assert capture_depth([7, 11, 17]) == 3


def test_only_strictly_earlier_policies_count():
    panel = [(9, None), (10, None), (11, 2), (12, 2)]
    assert retained_advantage(panel, 9, 13, 13) == 11
    assert retained_advantage(panel, 9, 13, 12) == 11
    assert retained_advantage(panel, 9, 13, 11) is None
    assert retained_advantage(panel, 9, 13, 9) is None


def test_incomplete_policy_domain_is_not_an_obstruction():
    with pytest.raises(ValueError):
        retained_advantage([(9, None), (11, 1)], 9, 12, 11)
    with pytest.raises(ValueError):
        retained_advantage([(9, None)], 9, 10, 11)
