from collatz.resonant_transfer import (
    add,
    boundary,
    h_element,
    monomial,
    psi,
    sheet_parameters,
)


def test_coprime_rt_quotient_matches_re_two_relation_quotient() -> None:
    params = sheet_parameters(5, 3)
    y_to_n_minus_three = add(monomial(params, 0, params.n), monomial(params, 0, 0, -3))

    assert params.d == 1
    assert y_to_n_minus_three == h_element(params)


def test_coprime_rt_boundary_matches_cbr_wrap_normalization() -> None:
    params = sheet_parameters(5, 3)
    dyadic_profile = (4, 2, 1)
    temporal_profile = (4, 1, 2)

    representative = psi(params, temporal_profile)
    inner_boundary, sheet_boundary = boundary(params, representative)

    assert representative == (1, 2, 4)
    assert inner_boundary == (7, -1, -2)
    assert sheet_boundary == (0, 0, 0)
    assert inner_boundary[0] == 2 * dyadic_profile[0] - dyadic_profile[-1]


def test_reduced_blocks_do_not_have_the_full_sheet_determinant() -> None:
    params = sheet_parameters(10, 6)
    reduced_determinant = params.denominator // (
        sum(params.capital_u**index * params.capital_v ** (params.d - 1 - index) for index in range(params.d))
    )

    assert reduced_determinant == params.capital_u - params.capital_v == 5
    assert reduced_determinant**params.d == 25
    assert params.denominator == 295
