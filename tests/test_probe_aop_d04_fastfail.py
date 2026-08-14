"""Focused tests for the AOP Direction-04 fast-fail probe."""

from __future__ import annotations

from fractions import Fraction

from tools.probe_aop_d04_fastfail import (
    LiftRecord,
    combined_root_class,
    extend_state,
    first_joint_counterexample,
    first_single_metric_counterexample,
    initial_state,
    profile_multiplicities,
    profile_return_upper,
    root_minimum_at,
    start_residue,
)


def lift_record(
    ordinal: int,
    *,
    max_delay: int,
    support: int,
    defect: Fraction,
    lift: int,
) -> LiftRecord:
    return LiftRecord(
        ordinal=ordinal,
        n=47,
        u=29,
        k=8,
        shell="synthetic",
        positions="[]",
        delays="[]",
        max_delay=max_delay,
        support=support,
        defect=defect,
        lift=lift,
        determinant=97,
    )


def test_run_length_start_residues_are_exact() -> None:
    assert start_residue(1) == (1, 8)
    assert start_residue(2) == (11, 16)
    assert start_residue(3) == (7, 32)
    assert initial_state(3).endpoint == 13


def test_general_root_lifts_recover_optimizer_radius_two_classes() -> None:
    state_ba = extend_state(initial_state(2), 1)
    state_bb = extend_state(initial_state(2), 2)
    assert combined_root_class(state_ba) == (43, 192)
    assert combined_root_class(state_bb) == (379, 384)


def test_root_minimum_pruning_distinguishes_two_exact_words() -> None:
    assert not root_minimum_at((2, 1), 43)
    assert root_minimum_at((2, 2), 379)


def test_profile_multiplicities_and_depth_upper_are_typed() -> None:
    n, u = 114_208_327_604, 72_057_431_991
    z = n - u
    a, b = 2 * z - u, u - z
    assert profile_multiplicities(n, u, 3) == (a + 3, b - 6, 3)
    assert profile_return_upper(n, u, 3) < profile_return_upper(n, u, 0)


def test_lift_monotonicity_counterexamples_are_detected() -> None:
    lower = lift_record(1, max_delay=0, support=0, defect=Fraction(0), lift=91)
    upper = lift_record(2, max_delay=2, support=1, defect=Fraction(3, 8), lift=7)
    records = [lower, upper]
    assert first_joint_counterexample(records) == (lower, upper)
    assert first_single_metric_counterexample(records, "max_delay") == (lower, upper)
    assert first_single_metric_counterexample(records, "support") == (lower, upper)
    assert first_single_metric_counterexample(records, "defect") == (lower, upper)
