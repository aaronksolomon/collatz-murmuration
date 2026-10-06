from collatz.resonant_transfer import (
    add,
    boundary,
    evaluate,
    green_apply,
    green_factors,
    h_element,
    monomial,
    multiply,
    psi,
    psi_inverse,
    reconstruct_boundary,
    scalar_character,
    scale,
    sheet_parameters,
    temporal_basis_indices,
)


def test_temporal_basis_and_intertwining_on_noncoprime_rows() -> None:
    for n, u in ((10, 6), (24, 15), (104, 65)):
        params = sheet_parameters(n, u)
        assert sorted(temporal_basis_indices(params)) == list(range(u))
        vector = tuple((7 * index + 3) % 19 - 9 for index in range(u))
        assert psi_inverse(params, psi(params, vector)) == vector
        assert multiply(params, h_element(params), psi(params, vector)) == psi(params, green_apply(params, vector))


def test_green_factorization_and_scalar_character() -> None:
    params = sheet_parameters(10, 6)
    within, outer, combined = green_factors(params)
    scalar_d = monomial(params, 0, 0, params.denominator)
    assert multiply(params, h_element(params), combined) == scalar_d
    assert multiply(params, within, outer) == combined

    sigma, gamma, modulus = scalar_character(params)
    assert pow(sigma, params.d, modulus) == 1
    assert pow(gamma, params.u0, modulus) == 2 * pow(sigma, params.k, modulus) % modulus
    assert 2 * pow(sigma, params.c, modulus) * pow(gamma, params.z0, modulus) % modulus == 3
    assert evaluate(params, h_element(params)) == 0


def test_boundary_reconstruction_and_curl() -> None:
    params = sheet_parameters(24, 15)
    value = tuple((index * index + 2 * index - 5) for index in range(params.rank))
    q_y, q_s = boundary(params, value)
    assert reconstruct_boundary(params, q_y, q_s) == value

    s_minus_one = add(monomial(params, 1, 0), monomial(params, 0, 0, -1))
    y_minus_one = add(monomial(params, 0, 1), monomial(params, 0, 0, -1))
    assert multiply(params, s_minus_one, q_y) == multiply(params, y_minus_one, q_s)


def test_bezout_gauge_gives_same_scalar_relations() -> None:
    params = sheet_parameters(16, 10)
    sigma, gamma, modulus = scalar_character(params)
    assert evaluate(params, scale(h_element(params), -7)) == 0
    assert pow(gamma, params.u0, modulus) == 2 * pow(sigma, params.k, modulus) % modulus
