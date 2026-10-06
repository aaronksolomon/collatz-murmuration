from collatz.resonant_transfer import (
    compose_transfer_window,
    pin_defects,
    positive_crt_normalization,
    two_sided_pin_modulus,
)


def test_positive_crt_affine_defect_and_budget_conjugacy() -> None:
    coefficients_a = (2, 4)
    coefficients_b = (3, 9)
    sources = (-3, 4)
    nonnegative = (0, 1)
    moduli = (12, 18)

    positive, indicators = positive_crt_normalization(nonnegative, moduli)
    defects_zero = pin_defects(coefficients_a, coefficients_b, sources, nonnegative)
    defects_positive = pin_defects(coefficients_a, coefficients_b, sources, positive)

    assert positive == (12, 1)
    assert indicators == (1, 0)
    assert defects_zero == (0, 0)
    assert defects_positive == tuple(
        defects_zero[index]
        - coefficients_a[index - 1] * indicators[index]
        + coefficients_b[(index + 1) % 2] * indicators[(index + 1) % 2]
        for index in range(2)
    )

    coordinate_weights = (5, 7)
    digit_weights = tuple(weight * modulus for weight, modulus in zip(coordinate_weights, moduli, strict=True))
    raw_constant = -565
    base_zero = raw_constant + sum(
        weight * value for weight, value in zip(coordinate_weights, nonnegative, strict=True)
    )
    base_positive = raw_constant + sum(
        weight * value for weight, value in zip(coordinate_weights, positive, strict=True)
    )
    positive_digits = (2, 3)
    nonnegative_digits = tuple(digit + indicator for digit, indicator in zip(positive_digits, indicators, strict=True))

    assert base_positive == base_zero + sum(
        weight * indicator for weight, indicator in zip(digit_weights, indicators, strict=True)
    )
    assert (
        base_zero + sum(weight * digit for weight, digit in zip(digit_weights, nonnegative_digits, strict=True))
        == base_positive + sum(weight * digit for weight, digit in zip(digit_weights, positive_digits, strict=True))
        == 0
    )


def test_exact_window_composition_and_two_sided_modulus() -> None:
    coefficients_a = (2, 4, 8)
    coefficients_b = (3, 9, 27)
    values = (7, 3, 1)
    sources = tuple(
        coefficients_a[index] * values[index] - coefficients_b[index] * values[(index + 1) % 3] for index in range(3)
    )

    left, right, composed_source = compose_transfer_window(coefficients_a, coefficients_b, sources, start=0, radius=2)
    assert left * values[0] - right * values[2] == composed_source == 29
    assert (
        two_sided_pin_modulus(
            coefficients_a,
            coefficients_b,
            index=1,
            backward_radius=2,
            forward_radius=2,
        )
        == 3888
    )
