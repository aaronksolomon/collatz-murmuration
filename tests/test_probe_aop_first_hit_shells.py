"""Focused tests for the adaptive AOP first-hit shell probe."""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

from tools.probe_aop_first_hit_shells import (
    Domain,
    affine_numerator,
    delayed_positions,
    eligible_k_values,
    evaluate_word,
    first_hit_positions_valid,
    load_domains,
    mechanical_envelope,
    mechanical_positions,
    prefix_length,
    terminal_congruence,
)


def domain(n: int, u: int) -> Domain:
    return Domain("discovery", "proper", n, u, 4, Fraction(3), 8, 2, Fraction(5, 4), 4)


def test_exact_mechanical_positions_and_envelope() -> None:
    assert mechanical_positions(5) == (0, 1, 3, 4, 6)
    assert prefix_length(5) == 8
    positions = mechanical_positions(5)
    assert affine_numerator(positions) == 319
    assert Fraction(affine_numerator(positions), 3**5) == mechanical_envelope(5)


def test_delayed_shell_preserves_exact_first_hit_constraints() -> None:
    base = mechanical_positions(5)
    delayed = delayed_positions(base, ((4, 1),))
    assert delayed == (0, 1, 3, 4, 5)
    assert first_hit_positions_valid(delayed)
    assert delayed_positions(base, ((1, 1),)) is None


def test_eligible_k_split_distinguishes_record_and_elevated_rows() -> None:
    assert eligible_k_values(domain(27, 17)) == ()
    assert eligible_k_values(domain(47, 29)) == tuple(range(1, 30))


def test_strict_branch_ratio_matches_known_one_delay_case() -> None:
    probe_domain = domain(47, 29)
    positions = delayed_positions(mechanical_positions(5), ((4, 1),))
    assert positions is not None
    row, ratio = evaluate_word(probe_domain, 5, "one_delay", positions, ((4, 1),))
    assert row["lift"] == 3
    assert row["branch"] == "strict_K_lt_u"
    assert not row["lift_filter_survivor"]
    assert Fraction(5, 2) < ratio < Fraction(13, 5)


def test_terminal_congruence_reduces_exactly() -> None:
    assert terminal_congruence(3, 5, 1) == (True, 3, 5)
    assert terminal_congruence(1, 6, 2) == (False, None, None)


def test_frozen_domain_is_valid() -> None:
    path = Path("working_data/actual-orbit-packing/first-hit-shell-01/domain.csv")
    domains = load_domains(path)
    assert len(domains) == 13
