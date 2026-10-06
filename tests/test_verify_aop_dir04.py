"""Focused tests for the AOP Direction-04 theorem-return verifier."""

from __future__ import annotations

from tools.verify_aop_dir04 import (
    certify_basin_first_hit_floor,
    dyadic_optimizer_window,
    first_hit_lattice,
    optimizer_window_cylinder,
    raw_factor,
    verify_global_gap_polynomials,
    verify_global_profile_runner_up,
    verify_maximal_run_runner_up,
    verify_optimizer_window_cylinders,
    verify_profile_depth_bound,
    verify_radius_two_residues,
    verify_reported_champion,
)


def test_first_hit_solution_lattice_parameterizes_positive_solutions() -> None:
    determinant, lift, maximum_start = first_hit_lattice(4_161, 5)
    assert determinant == 13
    assert lift == 3
    assert maximum_start == 261

    solutions = []
    parameter = 0
    while (start := maximum_start - parameter * 2**8) > 0:
        displacement = lift + parameter * determinant
        assert 4_161 == determinant * start + 2**8 * displacement
        solutions.append((start, displacement))
        parameter += 1
    assert solutions == [(261, 3), (5, 16)]


def test_reported_first_hit_champion_has_no_positive_start() -> None:
    assert verify_reported_champion() == (13, 3, -37)


def test_basin_floor_uses_directed_intervals_and_farey_neighbors() -> None:
    certificate = certify_basin_first_hit_floor()
    assert certificate["frontier_denominator"] == 72_057_431_991


def test_radius_two_optimizer_residues_are_exact() -> None:
    assert verify_radius_two_residues() == ((43, 192), (379, 384))


def test_general_optimizer_window_cylinder_recovers_reported_classes() -> None:
    assert dyadic_optimizer_window((1,)) == (1, 8)
    assert dyadic_optimizer_window((2,)) == (11, 16)
    assert optimizer_window_cylinder(1, (2, 1)) == (43, 192)
    assert optimizer_window_cylinder(1, (2, 2)) == (379, 384)
    assert optimizer_window_cylinder(1, (2,)) == (43, 48)


def test_general_optimizer_window_cylinders_are_exact_through_radius_six() -> None:
    assert verify_optimizer_window_cylinders(6) == 2 * sum(2**radius for radius in range(1, 7))


def test_raw_run_factor_is_strictly_discretely_log_concave() -> None:
    for threshold in (1, 43, 174, 10_000):
        for run_length in range(2, 12):
            assert raw_factor(threshold, run_length) ** 2 > (
                raw_factor(threshold, run_length - 1) * raw_factor(threshold, run_length + 1)
            )


def test_maximal_run_face_has_the_claimed_exact_runner_up() -> None:
    assert verify_maximal_run_runner_up(7, 4, 174) == (
        (1, 2, 2, 2),
        (1, 1, 2, 3),
    )


def test_global_gap_comparison_has_positive_symbolic_coefficients() -> None:
    assert verify_global_gap_polynomials() == {
        "delta": (0, 2, 54),
        "gamma": (0, 3, 81),
        "two_gamma_minus_three_delta_derivative": (0, 150, 5_130),
    }


def test_global_runner_up_covers_both_cross_face_boundary_cases() -> None:
    for threshold in (1, 174, 10_000):
        assert verify_global_profile_runner_up(8, 5, threshold) == (
            (1, 1, 2, 2, 2),
            (1, 1, 1, 2, 3),
            (2, 2, 2, 2),
        )
        assert verify_global_profile_runner_up(7, 4, threshold) == (
            (1, 2, 2, 2),
            (1, 1, 2, 3),
            (2, 2, 3),
        )


def test_profile_depth_gap_and_equality_band_are_exact() -> None:
    for threshold in (1, 174, 10_000):
        assert verify_profile_depth_bound(8, 5, threshold) == 18
        assert verify_profile_depth_bound(11, 7, threshold) == 49
