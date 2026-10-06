"""Tests for shifted A-difference identity verification."""

from tools.probe_shifted_a_identity import (
    check_identity,
    shifted_a_corrected_formula,
    shifted_a_direct,
    shifted_a_displayed_formula,
)


def test_displayed_shifted_a_formula_failure_is_detected() -> None:
    g = (0, 0, 2)

    assert shifted_a_direct(g, root=0, shift=1) == -12
    assert shifted_a_displayed_formula(g, root=0, shift=1) == -9


def test_corrected_shifted_a_formula_matches_failure_witness() -> None:
    g = (0, 0, 2)

    assert shifted_a_corrected_formula(g, root=0, shift=1) == -12
    check = check_identity(g, root=0, shift=1)
    assert check.displayed_ok is False
    assert check.corrected_ok is True


def test_corrected_shifted_a_formula_matches_wrapped_shift() -> None:
    g = (0, 1, 1, 2, 1, 1)

    for root in range(len(g)):
        for shift in range(1, len(g)):
            assert shifted_a_corrected_formula(g, root, shift) == shifted_a_direct(
                g,
                root,
                shift,
            )
