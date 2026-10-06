from fractions import Fraction

import pytest

from collatz.v5_boundary import (
    build_v5_boundary_state,
    multiply_mod_xu_minus_2,
    polynomial_text,
    v5_geometric_factor,
    v5_phase_rows,
    v5_restriction_rows,
)


def test_manuscript_example_coordinate_chain() -> None:
    state = build_v5_boundary_state("11101100")

    assert (state.n, state.u, state.z, state.D) == (8, 5, 3, 13)
    assert state.canonical_root == 0
    assert state.w == (1, 1, 1, 0, 1, 1, 0, 0)
    assert state.gamma == (0, 0, 1, 0, 2)
    assert state.A == (0, 0, 1, 1, 2, 3)
    assert state.a == (0, 1, 0, 1, 1)
    assert state.P == (0, 0, 0, 1, 1, 3)
    assert state.L == (0, 0, 1, 0, 1, 0)
    assert state.j == (0, 1, 2, 4, 5)
    assert state.r == (0, 3, 1, 4, 2)
    assert state.t_of_r == (0, 2, 4, 1, 3)
    assert state.H == (0, 1, 1, 0, 0)
    assert state.M == 1
    assert state.d == (2, 1, 1, 2, 2)
    assert state.V_L == (2, 2, 1, 1, 2)
    assert state.Q_L == (2, 0, 1, 0, -1)
    assert state.K == 3


def test_manuscript_example_arithmetic_and_pullback() -> None:
    state = build_v5_boundary_state("11101100")

    assert state.e == (4, 1, 3, 0, 2)
    assert state.q == (-1, 0, 0, 2, 1)
    assert state.boundary_support_degrees == (0, 2, 4)
    assert state.boundary_support_phases == (0, 3, 4)
    assert state.boundary_spacings == (3, 1, 1)
    assert state.N_L == 251
    assert state.xi == 6
    assert state.V_at_xi == 11
    assert state.Q_at_xi == 3
    assert not state.integrally_realizable
    assert any(value.denominator != 1 for value in state.C_L_rational)


def test_canonical_root_is_rotation_invariant() -> None:
    base = build_v5_boundary_state("11101100")
    word = "11101100"

    for shift in range(len(word)):
        rotated_word = word[shift:] + word[:shift]
        rotated = build_v5_boundary_state(rotated_word)
        assert rotated.w == base.w
        assert rotated.gamma == base.gamma
        assert rotated.L == base.L
        assert rotated.Q_L == base.Q_L
        assert sum(check.is_canonical for check in rotated.root_checks) == 1


def test_geometric_factor_inverts_psi_up_to_D() -> None:
    u, z = 5, 3
    D = 2 ** (u + z) - 3**u
    W_n_u = v5_geometric_factor(u=u, z=z)
    psi = [-3, 0, 0, 2, 0]

    assert multiply_mod_xu_minus_2(psi, W_n_u) == (D, 0, 0, 0, 0)


def test_tables_preserve_v5_values_and_hypotheses() -> None:
    state = build_v5_boundary_state("11101100")
    phase_rows = v5_phase_rows(state)
    restrictions = v5_restriction_rows(state)

    assert phase_rows[2]["j_t"] == 2
    assert phase_rows[2]["r_t"] == 1
    assert phase_rows[2]["H_r_t"] == 1
    assert restrictions[-1]["status"] == "not applicable"
    assert "hypothesis inactive" in str(restrictions[-1]["value"])


def test_polynomial_text_uses_ascending_coefficient_vectors() -> None:
    assert polynomial_text((2, 2, 1, 1, 2)) == "2X^4 + X^3 + X^2 + 2X + 2"
    assert polynomial_text((2, 0, 1, 0, -1)) == "-X^4 + X^2 + 2"
    assert polynomial_text((Fraction(1, 2), -1)) == "-X + 1/2"


@pytest.mark.parametrize("word", ["", "10102", "1000", "1110"])
def test_invalid_v5_words_are_rejected(word: str) -> None:
    with pytest.raises(ValueError):
        build_v5_boundary_state(word)
