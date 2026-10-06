"""Exact feasibility and dual checks for the GC legal transport relaxation."""

from fractions import Fraction

import pytest

from tools.probe_dx_family_lab import Row, word_from_bridge
from tools.probe_eis_collision_circuits import iter_legal_bridges
from tools.probe_gc_histogram import histogram_of, kernel_row
from tools.probe_gc_legality import build_model, solve_model, verify_dual, verify_primal


@pytest.mark.parametrize("capped", [False, True])
def test_all_small_legal_profiles_fit(capped):
    row = Row(13, 8)
    for bridge in iter_legal_bridges(row.u, row.z):
        word = word_from_bridge(row, bridge)
        for length in (2, 4, 6, 8):
            prefix = int("".join(map(str, word[:length])), 2)
            model = build_model(row, histogram_of(bridge), length, prefix, capped)
            assignment = [Fraction(int(bridge[t] == h)) for t, h in model.pairs]
            assert verify_primal(model, assignment)


@pytest.mark.parametrize("capped", [False, True])
def test_preserved_carrier_certifies(capped):
    model = build_model(Row(18, 11), (4, 4, 3), 8, 248, capped)
    result = solve_model(model)
    assert result["status"] == "exact"
    assert verify_primal(model, list(map(Fraction, result["primal"])))
    assert verify_dual(model, list(map(Fraction, result["dual_eq"])), list(map(Fraction, result["dual_ub"])))
    assert Fraction(result["lower"]) >= Fraction(348635, 84997)


def test_exact_certificate_rejects_tampering():
    model = build_model(Row(13, 8), (4, 4), 4, 15, True)
    result = solve_model(model)
    assert result["status"] == "exact"
    values = list(map(Fraction, result["primal"]))
    values[0] += 1
    assert not verify_primal(model, values)
    assert not verify_dual(model, [Fraction(0)] * len(model.eq), [Fraction(0)] * len(model.ub))


@pytest.mark.parametrize("n,u", [(8, 5), (13, 8), (18, 11)])
def test_singleton_pair_formula(n, u):
    row = Row(n, u)
    weights = kernel_row(row, 0)
    heads = [t for t in range(2, u) if row.increments[t - 1] == 1]
    pairs = [t for t in heads if row.increments[t] == 0 and t + 1 not in (0, 1)]
    minimum = min([Fraction(weights[t]) for t in heads] + [Fraction(weights[t] + weights[t + 1], 2) for t in pairs])
    expected = (sum(weights) - minimum / 2) / row.d
    model = build_model(row, (u - 1, 1), 2, 3, True)
    result = solve_model(model)
    assert result["status"] == "exact"
    assert Fraction(result["lower"]) == expected
