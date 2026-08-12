"""Verify exact arithmetic and local cylinder identities from AOP-R10/R13."""

from __future__ import annotations

from decimal import Decimal, getcontext


def v2(value: int) -> int:
    """Return the exact two-adic valuation of a positive integer."""
    if value <= 0:
        raise ValueError("value must be positive")
    return (value & -value).bit_length() - 1


def verify_local_cylinders(limit: int) -> int:
    """Exhaustively check AOP-R13 identities for eligible odd minima below limit."""
    if limit <= 1:
        raise ValueError("limit must exceed one")

    checked = 0
    for minimum in range(3, limit, 2):
        if minimum % 3 == 0:
            continue

        odd_length = v2(minimum + 1)
        odd_part = (minimum + 1) >> odd_length

        state = minimum
        for depth in range(odd_length):
            remaining = odd_length - depth
            expected = 3**depth * 2**remaining * odd_part - 1
            assert state == expected
            assert state % 2 ** (remaining + 1) == 2**remaining - 1
            assert (state + 1) % 3**depth == 0
            state = (3 * state + 1) // 2

        even_numerator = 3**odd_length * odd_part - 1
        even_length = v2(even_numerator)
        next_minimum = even_numerator >> even_length

        modulus_three = 3**odd_length
        incoming_residue = -pow(2**even_length, -1, modulus_three)
        assert next_minimum % modulus_three == incoming_residue % modulus_three

        modulus_two = 2 ** (odd_length + even_length + 1)
        outgoing_residue = 2**odd_length * pow(3**odd_length, -1, modulus_two) * (1 + 2**even_length) - 1
        assert minimum % modulus_two == outgoing_residue % modulus_two
        checked += 1

    return checked


def evaluated_bounds() -> dict[str, Decimal]:
    """Return the high-precision AOP-R10 right-hand sides."""
    getcontext().prec = 100
    two = Decimal(2)
    x_minimum = two**71
    expansion = Decimal(1915) / 48
    lambda_three = Decimal(3).ln() / two.ln()

    ground_u = (x_minimum - Decimal(5) / 2) / 3 * (expansion**9 - 1)
    ground_rank = x_minimum / 6 * ((-Decimal(12) / x_minimum).exp() * expansion**6 - 1)
    ground_n = ground_u * lambda_three
    unit_u = (x_minimum - Decimal(5) / 2) / 3 * (two**9 - 1)
    unit_rank = x_minimum / 6 * ((-Decimal(12) / x_minimum).exp() * two**6 - 1)

    return {
        "ground_u": ground_u,
        "ground_rank": ground_rank,
        "ground_n": ground_n,
        "unit_u": unit_u,
        "unit_rank": unit_rank,
    }


def verify_displayed_truncations() -> dict[str, Decimal]:
    """Check that every promoted decimal is a strict downward truncation."""
    values = evaluated_bounds()
    displayed = {
        "ground_u": Decimal("2.015377036247e35"),
        "ground_rank": Decimal("1.586878540675e30"),
        "ground_n": Decimal("3.194297027267e35"),
        "unit_u": Decimal("4.021882121243e23"),
        "unit_rank": Decimal("2.479242403506e22"),
    }
    for name, lower_bound in displayed.items():
        assert values[name] > lower_bound
    return values


def main() -> None:
    """Run the deterministic verification and print its exact scope."""
    checked = verify_local_cylinders(10_000)
    values = verify_displayed_truncations()
    print(f"local-cylinder cases checked: {checked} (odd m < 10000, 3 does not divide m)")
    for name, value in values.items():
        print(f"{name}: {value}")


if __name__ == "__main__":
    main()
