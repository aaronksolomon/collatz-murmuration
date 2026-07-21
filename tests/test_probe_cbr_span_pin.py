from decimal import Decimal

from tools.probe_cbr_span_pin import (
    actual_orientation_gap_polynomial,
    add_reduced_term,
    certify_polynomial_sign,
    crt_minimum_amplitude,
    longest_cyclic_true_run,
    target_gap_polynomial,
)


def test_crt_minimum_amplitude_satisfies_both_pins() -> None:
    value = crt_minimum_amplitude(
        alpha_prev=3,
        m_i=2,
        q_prev=-1,
        alpha_i=2,
        m_next=2,
        q_i=1,
    )
    assert value == 25
    assert value % 8 == (-pow(9, -1, 8) * -1) % 8
    assert value % 9 == (pow(4, -1, 9) * 1) % 9


def test_reduced_polynomial_sign_is_certified() -> None:
    coefficients: dict[int, int] = {}
    add_reduced_term(coefficients, coefficient=1, exponent=7, u=3)
    add_reduced_term(coefficients, coefficient=-5, exponent=0, u=3)
    assert coefficients == {1: 4, 0: -5}
    sign, lower, upper = certify_polynomial_sign(coefficients, u=3)
    assert sign == "positive"
    assert Decimal(0) < lower < upper


def test_cyclic_runs_and_target_gap_polynomial() -> None:
    assert longest_cyclic_true_run((True, True, False, True)) == 3
    assert longest_cyclic_true_run((True, True)) == 2
    assert longest_cyclic_true_run((False, False)) == 0
    coefficients = target_gap_polynomial(
        pins=(1,),
        spans=(1,),
        order=(0,),
        heights=(0, 1, 0),
        n=5,
        u=3,
        M=1,
    )
    assert coefficients
    actual = actual_orientation_gap_polynomial(
        pins=(1,),
        spans=(1,),
        sigmas=(2,),
        heights=(0, 1, 0),
        n=5,
        u=3,
        M=1,
    )
    assert actual
