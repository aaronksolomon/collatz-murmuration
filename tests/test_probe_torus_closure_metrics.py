from math import log2

from collatz.maps import accelerated_collatz_step
from tools.probe_torus_closure_metrics import (
    odd_step_values,
    torus_target,
    xi_for_odd_values,
)


def values_for_word(start: int, word: tuple[int, ...]) -> tuple[int, ...]:
    values = [start]
    value = start
    for bit in word:
        assert value & 1 == bit
        value = accelerated_collatz_step(value)
        values.append(value)
    return tuple(values)


def test_torus_gap_matches_endpoint_log_ratio() -> None:
    word = (1, 1, 0, 0, 1)
    start = 19
    values = values_for_word(start, word)
    xi, _contributions = xi_for_odd_values(odd_step_values(values, word))
    target = torus_target((len(word), sum(word)))

    assert abs((xi - target) - log2(values[-1] / values[0])) < 1e-12


def test_odd_step_values_selects_start_values_for_odd_bits() -> None:
    word = (1, 1, 0)
    values = values_for_word(3, word)

    assert odd_step_values(values, word) == (3, 5)
