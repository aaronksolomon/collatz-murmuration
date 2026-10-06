from fractions import Fraction

import sympy as sp

from tools.probe_rll_selector_duality_n4 import (
    aggregate_height_levels,
    build_exact_case,
    cone_rows,
    parity_height_separator,
    verify_dual_separator,
)

G = (2, 1, 2, 2, 1, 2, 2, 1, 2, 0, 3, 0)


def test_exact_case_reproduces_realized_profile_values() -> None:
    case = build_exact_case(G)

    assert (case.q, case.r) == (10, 7)
    assert case.zero_returns == (0, 2, 4, 12)
    assert case.generator_names == ("L_2", "U_2", "L_4", "U_4")
    assert case.realized_target == sp.Rational(353725, 770431)
    assert case.realized_gaps == (
        sp.Rational(2424, 33497),
        sp.Rational(1698, 33497),
        sp.Rational(280, 817),
        sp.Rational(2, 817),
    )


def test_half_integral_height_separator_is_exact() -> None:
    case = build_exact_case(G)
    levels, target, generators = aggregate_height_levels(case)
    dual = parity_height_separator(levels)
    dual_target, dual_generators = verify_dual_separator(target, generators, dual)

    assert levels == (Fraction(0), Fraction(1, 2), Fraction(1), Fraction(3, 2))
    assert dual == (0, 1, 0, 1)
    assert dual_target == -2 * sp.sqrt(2) / 23
    assert dual_generators == (0, 0, 0, 0)


def test_site_and_height_tied_cones_both_have_dual_obstructions() -> None:
    rows = cone_rows(build_exact_case(G), case_id=1, source_row=2)

    assert [row["cone"] for row in rows] == [
        "independent_site_positive_forcing",
        "equal_height_tied_positive_forcing",
    ]
    assert [row["basis_dimension"] for row in rows] == [12, 4]
    assert all(row["exact_status"] == "infeasible_exact_dual" for row in rows)
    assert all(row["dual_target"] == "-2*sqrt(2)/23" for row in rows)
    assert all(row["dual_generator_pairings"] == '["0", "0", "0", "0"]' for row in rows)
