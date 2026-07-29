from tools.probe_ctf_global_scale_wall import (
    analyze_global_scale,
    modular_wall_carry,
    response_numerators,
    strict_dyadic_depth,
)


def test_response_numerators_recover_exact_cyclic_solution() -> None:
    increments = (0, 1, 1)
    values = (11, 17, 13)
    source = tuple((1 << (increments[index] + 1)) * values[(index + 1) % 3] - 3 * values[index] for index in range(3))
    assert source == (1, 1, 5)
    assert response_numerators(increments, source) == tuple(5 * value for value in values)


def test_strict_dyadic_depth_handles_exact_and_strict_thresholds() -> None:
    assert strict_dyadic_depth(7, 1) == 3
    assert strict_dyadic_depth(8, 1) == 4
    assert strict_dyadic_depth(15, 2) == 3
    assert strict_dyadic_depth(16, 2) == 4


def test_modular_wall_carry_vanishes_for_in_box_integral_response() -> None:
    increments = (0, 1, 1)
    source = (1, 1, 5)
    response = (55, 85, 65)
    low, carry = modular_wall_carry(
        increments=increments,
        source=source,
        denominator=5,
        response=response,
        depth=5,
    )
    assert low == (11, 17, 13)
    assert carry == (0, 0, 0)


def test_global_scale_detects_exact_rational_overshoot() -> None:
    analysis = analyze_global_scale(n=8, u=5, bridge=(0, 0, 1, 1, 0, 0))
    assert analysis.denominator == 13
    assert analysis.response_numerators == (518, 790, 599, 905, 682)
    assert analysis.top_depth == 6
    assert analysis.overshoot
    assert analysis.top_high == (0, 0, 0, 1, 0)
    assert analysis.primitive_excursions == 1
    assert analysis.elementary_excursions == 1
    assert analysis.wall_carry != (0, 0, 0)
