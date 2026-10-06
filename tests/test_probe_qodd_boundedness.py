from fractions import Fraction

from collatz.cycles import affine_for_parity_vector
from tools.probe_qodd_boundedness import (
    apply_word_to_numerator,
    denominator_trace,
    fixed_denominator_step,
    numerator_affine_value,
    profile_q_cylinder,
    q_cylinder_residue,
    qodd_step,
)
from tools.profile_parity_cylinders import parity_cylinder_residue


def test_qodd_step_strips_one_three_factor_on_odd_step() -> None:
    value = Fraction(11, 45)

    assert qodd_step(value).denominator == 15


def test_denominator_trace_stabilizes_after_three_part_is_removed() -> None:
    assert denominator_trace(11, 45, steps=6) == (45, 15, 5, 5, 5, 5)


def test_fixed_denominator_step_matches_rational_step_on_numerator() -> None:
    numerator = 17
    denominator = 35

    rational_next = qodd_step(Fraction(numerator, denominator))

    assert rational_next == Fraction(
        fixed_denominator_step(numerator, denominator),
        denominator,
    )


def test_q_cylinder_residue_scales_integer_residue_by_denominator() -> None:
    word = (1, 0, 1, 1, 0)
    denominator = 35
    modulus = 1 << len(word)

    assert q_cylinder_residue(word, denominator) == (
        denominator * parity_cylinder_residue(word)
    ) % modulus


def test_q_cylinder_profile_finds_exact_rational_cycle_when_available() -> None:
    word = (1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0)
    profile = profile_q_cylinder(word, denominator=5)

    assert profile.best_start == profile.best_end
    assert profile.relative_gap == 0


def test_word_affine_value_matches_iterated_numerator_map() -> None:
    word = (1, 0, 1, 1, 0)
    denominator = 35
    start = q_cylinder_residue(word, denominator)
    affine = affine_for_parity_vector(word)

    assert numerator_affine_value(word, start, denominator) == Fraction(
        affine.coefficient * start + denominator * affine.offset,
        affine.denominator,
    )
    assert numerator_affine_value(word, start, denominator) == apply_word_to_numerator(
        word,
        start,
        denominator,
    )
