from fractions import Fraction

from tools.probe_hercher_local_affine import (
    block_start_residue,
    local_affine_system,
    transition_equation,
)


def test_block_start_residue_solves_local_integrality_congruence() -> None:
    residue = block_start_residue(coefficient=9, denominator=8, offset=5)

    assert residue == 3
    assert (9 * residue + 5) % 8 == 0


def test_local_affine_system_builds_block_equations() -> None:
    system = local_affine_system((1, 1, 0, 1, 0))

    assert system.run_pairs == ((2, 1), (1, 1))
    assert system.coefficient == 27
    assert system.denominator == 32
    assert system.cycle_denominator == 5
    assert system.fixed_point == Fraction(23, 5)
    assert transition_equation(system.transitions[0]) == "8 x_1 - 9 x_0 = 5"
    assert transition_equation(system.transitions[1]) == "4 x_2 - 3 x_1 = 1"
