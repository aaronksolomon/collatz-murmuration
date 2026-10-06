from fractions import Fraction

from tools.probe_rt_sheet_crf_normalization import (
    legal_reduced_bridges,
    normalization_record,
    reduced_loss,
)


def test_reduced_bridge_language_is_exact_and_contains_zero() -> None:
    bridges = legal_reduced_bridges(5, 3)
    assert (0, 0, 0, 0) in bridges
    assert all(len(bridge) == 4 and bridge[0] == bridge[-1] == 0 for bridge in bridges)
    assert reduced_loss((0, 0, 0, 0), n0=5, u0=3) == 0


def test_sheet_boundary_functional_matches_loss_difference() -> None:
    zero = (0, 0, 0, 0)
    raised = (0, 1, 0, 0)
    record = normalization_record(n0=5, u0=3, blocks=(zero, raised))
    assert record["normalization_ok"]
    assert all(Fraction(value).denominator == 1 for value in record["expected_functionals"])
