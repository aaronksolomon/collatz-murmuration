from itertools import product

import pytest

from collatz.christoffel import (
    lower_mechanical_parity_summary,
    mechanical_interval_summary,
)
from collatz.cylinders import (
    compose_cylinder_pairs,
    cylinder_pair,
    word_summary,
)


def apply_word(word: tuple[int, ...], start: int) -> int:
    value = start
    for bit in word:
        assert value % 2 == bit
        value = (3 * value + 1) // 2 if bit else value // 2
    return value


def mechanical_word(odd_steps: int, zero_steps: int) -> tuple[int, ...]:
    length = odd_steps + zero_steps
    one_positions = {(phase * length) // odd_steps for phase in range(odd_steps)}
    return tuple(int(position in one_positions) for position in range(length))


def test_cylinder_pair_matches_explicit_iteration() -> None:
    for length in range(7):
        for word in product((0, 1), repeat=length):
            pair = cylinder_pair(word_summary(word))
            assert apply_word(word, pair.residue) == pair.endpoint
            assert pair.residue < 2**length
            assert pair.endpoint < 3 ** sum(word)


def test_cylinder_pair_composition_and_no_lift() -> None:
    for word in product((0, 1), repeat=7):
        for split in range(8):
            left = cylinder_pair(word_summary(word[:split]))
            right = cylinder_pair(word_summary(word[split:]))
            composition = compose_cylinder_pairs(left, right)
            assert composition.combined == cylinder_pair(word_summary(word))
            if composition.ternary_lift == 0 and 3**left.summary.odd_steps > 2**right.summary.length:
                assert composition.binary_lift == 0
                assert left.endpoint == right.residue


def test_compressed_mechanical_interval_composition() -> None:
    for odd_steps in range(2, 18):
        for zero_steps in range(1, odd_steps + 1):
            word = mechanical_word(odd_steps, zero_steps)
            blocks = tuple((phase * len(word)) // odd_steps for phase in range(odd_steps + 1))
            full = lower_mechanical_parity_summary(odd_steps, zero_steps)
            assert word_summary(word) == full
            for split in range(odd_steps + 1):
                left_summary = mechanical_interval_summary(
                    odd_steps,
                    zero_steps,
                    0,
                    split,
                )
                right_summary = mechanical_interval_summary(
                    odd_steps,
                    zero_steps,
                    split,
                    odd_steps,
                )
                assert left_summary == word_summary(word[: blocks[split]])
                assert right_summary == word_summary(word[blocks[split] :])
                composition = compose_cylinder_pairs(
                    cylinder_pair(left_summary),
                    cylinder_pair(right_summary),
                )
                assert composition.combined.summary == full


def test_invalid_mechanical_interval_summary_is_rejected() -> None:
    with pytest.raises(ValueError):
        mechanical_interval_summary(0, 0, 0, 0)
    with pytest.raises(ValueError):
        mechanical_interval_summary(4, 0, 0, 1)
    with pytest.raises(ValueError):
        mechanical_interval_summary(4, 2, 0, 1, modulus=0)
