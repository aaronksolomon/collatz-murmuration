from fractions import Fraction
from itertools import permutations

import pytest

from tools.probe_dx_family_lab import Row, thresholds, uniform_bridge
from tools.probe_eis_collision_circuits import iter_legal_bridges
from tools.probe_gc_histogram import Kernel, histogram_of, kernel_row, odd_numerators, score


def test_rearrangement_is_exact_permutation_maximum():
    row = Row(5, 3)
    kernel = Kernel.build(row)
    histogram = (1, 1, 1)
    actual = kernel.histogram_numerators(histogram)
    values = [1, 2, 4]
    for t in range(row.u):
        weights = kernel_row(row, t)
        expected = max(sum(a * b for a, b in zip(weights, order, strict=True)) for order in permutations(values))
        assert actual[t] == expected


def test_green_formula_matches_independent_physical_recurrence():
    for row in (Row(5, 3), Row(8, 5), Row(13, 8)):
        kernel = Kernel.build(row)
        for bridge in iter_legal_bridges(row.u, row.z):
            numerators = odd_numerators(row, bridge)
            hist = histogram_of(bridge)
            upper = kernel.histogram_numerators(hist)
            height = max(bridge)
            for t, numerator in enumerate(numerators):
                weights = kernel_row(row, t)
                green = (
                    sum(
                        (Fraction(value, 1 << bridge[(t + s) % row.u]) for s, value in enumerate(weights)),
                        Fraction(),
                    )
                    * 2 ** bridge[t]
                )
                assert green == numerator
                assert numerator << height <= upper[t] << bridge[t]
                assert (upper[t] << bridge[t]) * 3**row.u < (numerator << height) * (2 << row.n)


def test_mechanical_histogram_recovers_phase_ceiling():
    row = Row(13, 8)
    kernel = Kernel.build(row)
    values = kernel.histogram_numerators((row.u,))
    assert values == tuple(sum(kernel_row(row, t)) for t in range(row.u))


def test_nested_capacity_monotonicity_and_exact_witnesses():
    row = Row(13, 8)
    kernel = Kernel.build(row)
    import json

    for bridge in iter_legal_bridges(row.u, row.z):
        record = score(kernel, bridge, (4, 8, 12), thresholds(row))
        for depth, outcomes in json.loads(record["audits"]).items():
            assert outcomes["mechanical"]["passed"] >= outcomes["histogram"]["passed"] >= outcomes["oracle"]["passed"]
            for outcome in outcomes.values():
                witness = outcome["witness"]
                if witness:
                    depth = int(depth)
                    candidates = [
                        x for x in range(1, witness["ceiling"] + 1) if x % (1 << depth) == witness["entrance"]
                    ]
                    assert len(candidates) == witness["available"] < witness["demand"]


def test_sampled_larger_row_bounds():
    row = Row(100, 63)
    record = score(Kernel.build(row), uniform_bridge(row, 42), (8, 12), thresholds(row))
    assert Fraction(record["min_gain"]) >= 1
    assert Fraction(record["max_relaxation_ratio"]) < Fraction(2 << row.n, 3**row.u)


def test_invalid_histogram_rejected():
    kernel = Kernel.build(Row(5, 3))
    for histogram in ((), (2,), (4, -1)):
        with pytest.raises(ValueError):
            kernel.histogram_numerators(histogram)
