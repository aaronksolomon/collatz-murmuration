import numpy as np

from collatz.cycles import parity_vector_to_int
from tools.probe_large_row_log_floor import parse_row_spec, positions_to_word_int


def test_positions_to_word_int_uses_repository_orientation() -> None:
    positions = np.asarray([0, 2, 5])
    assert positions_to_word_int(7, positions) == parity_vector_to_int((1, 0, 1, 0, 0, 1, 0))


def test_parse_row_spec() -> None:
    spec = parse_row_spec("10000:25")
    assert spec.length == 10_000
    assert spec.samples == 25
