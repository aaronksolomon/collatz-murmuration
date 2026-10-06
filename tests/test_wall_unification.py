from fractions import Fraction
from itertools import product
from math import gcd

from collatz.wall_unification import (
    carry_profile,
    gap_carry_profile,
    gap_source_sum,
    knight_unit,
    lift_gap,
    locking_grid_minimum,
    phase_source_sum,
)


def positive_words(max_length: int = 8):
    for length in range(2, max_length + 1):
        for word in product((0, 1), repeat=length):
            if word[0] == 1 and 0 < sum(word) < length and 2**length > 3 ** sum(word):
                yield word


def test_source_and_gap_identities_hold_exhaustively() -> None:
    for word in positive_words():
        profile = carry_profile(word)
        gap_profile = gap_carry_profile(profile)
        assert phase_source_sum(profile) == profile.scaled_errors[0]
        assert gap_source_sum(gap_profile) == profile.scaled_errors[0]

        modulus = 1 << len(word)
        for index, (position, gap, compressed) in enumerate(
            zip(
                gap_profile.odd_positions,
                gap_profile.zero_gaps,
                gap_profile.compressed_carries,
                strict=True,
            )
        ):
            next_position = gap_profile.odd_positions[(index + 1) % len(gap_profile.odd_positions)]
            assert (1 << (gap + 1)) * profile.residues[next_position] == (
                3 * profile.residues[position] + 1 + modulus * compressed
            )
            assert -2 <= compressed <= (1 << (gap + 1)) - 1
            if compressed < 0:
                assert compressed in (-2, -1)
                assert all(profile.carries[(position + offset) % len(word)] == 0 for offset in range(1, gap + 1))
                assert profile.residues[position] >= ((-compressed) * modulus - 1) / 3


def test_lift_gap_respects_universal_bound() -> None:
    for word in positive_words():
        profile = carry_profile(word)
        gap = lift_gap(profile)
        integral = all(value.denominator == 1 and value >= 0 for value in profile.lifts)
        assert integral or gap >= Fraction(1, 5)


def test_knight_signed_congruence_matches_unsigned_polynomial() -> None:
    for word in positive_words(7):
        length = len(word)
        odd_steps = sum(word)
        if gcd(length, odd_steps) != 1:
            continue
        profile = carry_profile(word)
        gap_profile = gap_carry_profile(profile)
        gamma = knight_unit(length, odd_steps, profile.denominator)
        zero_steps = length - odd_steps

        unsigned = 0
        signed = 0
        prefix_zeros = 0
        for phase, (compressed, gap) in enumerate(
            zip(gap_profile.compressed_carries, gap_profile.zero_gaps, strict=True)
        ):
            residue = (phase * zero_steps) % odd_steps
            height = (phase * zero_steps) // odd_steps - prefix_zeros
            exponent = -(residue + odd_steps * height)
            unsigned += pow(gamma, exponent, profile.denominator)
            signed += compressed * pow(gamma, exponent, profile.denominator)
            prefix_zeros += gap
        assert ((1 << length) * signed + unsigned) % profile.denominator == 0


def test_locking_grid_minimum_matches_direct_fraction() -> None:
    value, phase = locking_grid_minimum(233, 147)
    direct = min((Fraction((t * 233) // 147 + 1, t) - Fraction(233, 147), t) for t in range(1, 147))
    assert (value, phase) == direct
