from fractions import Fraction
from itertools import product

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


def test_rotated_residue_transition_has_branch_dependent_carry_range() -> None:
    allowed = {0: {0, 1}, 1: {-2, -1, 0, 1}}
    seen = {0: set(), 1: set()}

    for length in range(2, 7):
        half_modulus = 1 << (length - 1)
        for word in product((0, 1), repeat=length):
            residues = tuple(parity_cylinder_residue(word[root:] + word[:root]) for root in range(length))
            for root, bit in enumerate(word):
                residue = residues[root]
                branch_value = residue // 2 if bit == 0 else (3 * residue + 1) // 2
                difference = residues[(root + 1) % length] - branch_value

                assert difference % half_modulus == 0
                kappa = difference // half_modulus
                assert kappa in allowed[bit]
                seen[bit].add(kappa)

    assert seen == allowed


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
