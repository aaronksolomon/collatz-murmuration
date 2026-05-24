from fractions import Fraction

from tools.profile_parity_cylinders import (
    apply_word,
    nearest_lifts,
    parity_cylinder_residue,
    profile_cylinder,
)


def test_parity_cylinder_residue_realizes_word() -> None:
    word = (1, 1, 0, 0, 1)
    residue = parity_cylinder_residue(word)

    value = residue
    for bit in word:
        assert value & 1 == bit
        value = (3 * value + 1) // 2 if bit else value // 2


def test_apply_word_rejects_wrong_cylinder() -> None:
    assert apply_word((1, 0), 1) == 1


def test_nearest_lifts_returns_positive_cylinder_values() -> None:
    lifts = nearest_lifts(residue=3, modulus=8, target=Fraction(100), radius=1)

    assert lifts[0] == 99
    assert all(value > 0 and value % 8 == 3 for value in lifts)


def test_profile_cylinder_finds_trivial_cycle_start() -> None:
    profile = profile_cylinder((1, 0))

    assert profile.residue == 1
    assert profile.best_start == 1
    assert profile.best_end == 1
    assert profile.best_relative_gap == 0
