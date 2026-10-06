from __future__ import annotations

from tools.probe_eis_anchor_lift import (
    determinant_coefficients,
    divide_two_minus_x,
    evaluate,
    multiply_two_minus_x,
    numerator_coefficients,
    polynomial_stats,
    primitive_core,
    sign_class,
    subtract,
)
from tools.probe_eis_cyclic_atlas import numerator_from_word


def test_rooted_numerator_and_reciprocal_coefficients() -> None:
    for word in ("10100", "00111", "0101011"):
        coefficients = numerator_coefficients(word)
        assert evaluate(coefficients, 2) == numerator_from_word(word)
        assert tuple(reversed(coefficients))[::-1] == coefficients


def test_exact_pair_anchoring_and_integral_carry() -> None:
    left = "00111100110101110"
    right = "10110101100111010"
    n = 17
    u = 10
    determinant = 72_023
    left_rho = numerator_from_word(left)
    right_rho = numerator_from_word(right)
    plus, minus = (left, right) if left_rho > right_rho else (right, left)
    quotient = abs(left_rho - right_rho) // determinant
    delta = subtract(numerator_coefficients(plus), numerator_coefficients(minus))
    residual = subtract(delta, determinant_coefficients(n, u), quotient)
    carry = divide_two_minus_x(residual)

    assert quotient == 3
    assert evaluate(residual, 2) == 0
    assert multiply_two_minus_x(carry) == residual
    assert next(index for index, value in enumerate(reversed(delta)) if value) <= n - u


def test_primitive_core_and_polynomial_statistics() -> None:
    coefficients = (0, 6, -12, 0, 18, 0)
    core = (1, -2, 0, 3)
    assert primitive_core(coefficients) == core
    assert primitive_core(core) == core
    assert polynomial_stats(coefficients) == {
        "coefficients": [0, 6, -12, 0, 18, 0],
        "support": 3,
        "span": 4,
        "l1": 36,
        "max_abs": 18,
        "sign_changes": 2,
        "content": 6,
        "core": [1, -2, 0, 3],
    }
    assert sign_class((1, 2, 3)) == "positive"
    assert sign_class((0, 2, 3)) == "nonnegative"
    assert sign_class((-1, -2, -3)) == "negative"
    assert sign_class((0, -2, -3)) == "nonpositive"
    assert sign_class((1, -1)) == "mixed"
