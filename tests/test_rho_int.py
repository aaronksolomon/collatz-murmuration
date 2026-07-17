import math

import pytest

from collatz.cycles import cyclic_numerator, cyclic_rotations, int_to_parity_vector
from collatz.rho_int import (
    cyclic_floor_log2_from_int,
    cyclic_floor_record_from_int,
    cyclic_numerator_from_int,
    cyclic_numerator_log2_from_int,
    cyclic_numerator_mod_from_int,
    denominator_log2,
)


@pytest.mark.parametrize("length", range(1, 11))
def test_integer_rho_engines_match_tuple_engine(length: int) -> None:
    for word_int in range(1, 2**length):
        word = int_to_parity_vector(word_int, length)
        expected = cyclic_numerator(word)
        assert cyclic_numerator_from_int(word_int, length) == expected
        assert cyclic_numerator_mod_from_int(word_int, length, 101) == expected % 101
        assert cyclic_numerator_log2_from_int(word_int, length) == pytest.approx(math.log2(expected), abs=2e-14)


def test_log_floor_matches_exact_rotation_floor() -> None:
    length = 13
    word_int = 0b1011010011010
    word = int_to_parity_vector(word_int, length)
    denominator = 2**length - 3 ** sum(word)
    exact_floor = min(cyclic_numerator(rotation) / denominator for rotation in cyclic_rotations(word))
    observed, closure_error = cyclic_floor_log2_from_int(word_int, length)

    assert observed == pytest.approx(math.log2(exact_floor), abs=2e-13)
    assert closure_error == pytest.approx(0.0, abs=2e-13)
    record = cyclic_floor_record_from_int(word_int, length)
    assert record.log2_floor == observed
    assert record.closure_error == closure_error
    assert record.log2_root_rho_over_d == pytest.approx(
        math.log2(cyclic_numerator(word) / denominator),
        abs=2e-13,
    )


def test_denominator_log_rejects_nonpositive_rows() -> None:
    assert denominator_log2(13, 8) == pytest.approx(math.log2(2**13 - 3**8))
    with pytest.raises(ValueError, match="positive"):
        denominator_log2(8, 6)
