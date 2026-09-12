"""Independent verifier arithmetic fixtures."""

import pytest

from tools.probe_tra_wcheck import component_status, steps


def test_literal_dense_trajectory() -> None:
    word, path = steps(537, 10)
    assert word == "1011001100"
    assert path == [537, 806, 403, 605, 908, 454, 227, 341, 512, 256, 128]


def test_component_failure_priority() -> None:
    word, path = steps(1343, 17)
    assert component_status(word, path, 17, 5, 1, 22, 26017, 5657) == "critical_type"
    assert component_status(word, path, 17, 5, 1, 22, 100, 5657) == "component_window"
    assert component_status(word, path, 18, 5, 1, 22, 26017, 5657) == "component_weight"


def test_invalid_trajectory_input() -> None:
    with pytest.raises(ValueError):
        steps(-1, 3)
