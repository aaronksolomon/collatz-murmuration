import pytest
import sympy as sp

from tools.probe_largest_prime_binomial_profiles import X, classify_row, factor_profile
from tools.probe_two_knight_prime_local import build_row_plans

pytestmark = pytest.mark.filterwarnings("ignore::sympy.utilities.exceptions.SymPyDeprecationWarning")


def test_factor_profile_preserves_degree_with_multiplicity() -> None:
    poly = sp.Poly((X - 1) ** 2 * (X**2 + 1), X, modulus=3)
    encoded, distinct, minimum, count = factor_profile(poly)
    assert encoded == "1^2;2^1"
    assert distinct == "1;2"
    assert minimum == 1
    assert count == 3


def test_small_row_profile_uses_the_largest_prime() -> None:
    plan = build_row_plans(12, 12)[0]
    record = classify_row(plan)
    assert (record["n"], record["u"], record["largest_prime"]) == (12, 7, 83)
    assert record["tame"] == 1
    assert record["two_min_factor_degree"] >= 1
    assert record["three_min_factor_degree"] >= 1
