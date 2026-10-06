"""Independent exact checks for anchored histogram and joint support bounds."""

from fractions import Fraction
from itertools import permutations, product

import pytest

from tools.probe_dx_family_lab import Row, thresholds, word_from_bridge
from tools.probe_eis_collision_circuits import iter_legal_bridges
from tools.probe_gc_histogram import Kernel, histogram_of, odd_numerators, score
from tools.probe_gc_joint import (
    anchored_support,
    joint_audit,
    legal_envelope,
    phase_weights,
    relaxed_size,
    window_anchors,
)


@pytest.mark.parametrize("weights", [(7, -3, 5, 2), (-7, -3, -5, -2), (0, 1, 0, 2)])
def test_signed_support_matches_all_permutations(weights):
    hist = (1, 2, 1)
    for anchors in ({}, {0: 1}, {0: 1, 3: 0}):
        heights = [p for p in set(permutations((0, 1, 1, 2))) if all(p[i] == h for i, h in anchors.items())]
        expected = max(sum(w << (2 - h) for w, h in zip(weights, p, strict=True)) for p in heights)
        assert anchored_support(weights, hist, anchors) == expected
        assert relaxed_size(hist, anchors)[0] == len(heights)


def test_green_inverse_on_arbitrary_signed_source():
    row = Row(13, 8)
    matrix = phase_weights(row)
    source = tuple(Fraction((-1) ** t * (t + 1), 1 << t) for t in range(row.u))
    response = tuple(
        sum((Fraction(w, row.d) * y for w, y in zip(weights, source, strict=True)), Fraction()) for weights in matrix
    )
    for t in range(row.u):
        assert (1 << (1 + row.increments[t])) * response[(t + 1) % row.u] - 3 * response[t] == source[t]


def test_anchored_joint_bound_and_exact_full_anchors():
    row = Row(13, 8)
    matrix = phase_weights(row)
    for bridge in iter_legal_bridges(row.u, row.z):
        histogram = histogram_of(bridge)
        height = len(histogram) - 1
        actual = odd_numerators(row, bridge)
        sites = (0, 2, 5)
        weights = tuple(sum(matrix[t][i] << bridge[t] for t in sites) for i in range(row.u))
        anchors = {i: h for t in sites for i, h in window_anchors(row, bridge, t, 4).items()}
        upper = anchored_support(weights, histogram, anchors)
        exact = sum(actual[t] for t in sites) << height
        assert exact <= upper <= anchored_support(weights, histogram, {})
        assert exact == anchored_support(weights, histogram, dict(enumerate(bridge[:-1])))


def test_root_prefix_determines_anchors():
    row = Row(13, 8)
    carriers = {}
    for bridge in iter_legal_bridges(row.u, row.z):
        word = word_from_bridge(row, bridge)
        for length in (2, 4, 6, 8):
            key = (histogram_of(bridge), word[:length])
            anchors = window_anchors(row, bridge, 0, length)
            if key in carriers:
                assert anchors == carriers[key]
            carriers[key] = anchors


def test_bad_anchors_rejected():
    with pytest.raises(ValueError, match="exceed"):
        anchored_support((1, 2), (1, 1), {0: 0, 1: 0})
    with pytest.raises(ValueError, match="invalid anchor"):
        anchored_support((1, 2), (1, 1), {2: 0})


@pytest.mark.parametrize("envelope", [False, True])
def test_joint_audit_all_tiny_bridges(envelope):
    row = Row(8, 5)
    matrix = phase_weights(row)
    kernel = Kernel.build(row)
    for bridge in iter_legal_bridges(row.u, row.z):
        record = dict(index="1", seed="-1", **score(kernel, bridge, (4,), thresholds(row)))
        outcome = joint_audit(row, record, 4, matrix, envelope)
        assert outcome["cuts"] == row.u


def test_capped_greedy_against_exhaustive_assignments():
    hist = (1, 2, 1)
    for caps in product(range(3), repeat=4):
        for weights in ((7, -3, 5, 2), (-7, -3, -5, -2)):
            for fixed in ({}, {1: 1}):
                feasible = [
                    p
                    for p in set(permutations((0, 1, 1, 2)))
                    if all(p[i] <= caps[i] for i in range(4)) and all(p[i] == h for i, h in fixed.items())
                ]
                if not feasible:
                    with pytest.raises(ValueError):
                        anchored_support(weights, hist, fixed, caps)
                else:
                    exact = max(sum(w << (2 - h) for w, h in zip(weights, p, strict=True)) for p in feasible)
                    assert anchored_support(weights, hist, fixed, caps) == exact


def test_linear_envelope_matches_all_cyclic_anchors():
    row = Row(13, 8)
    for bridge in iter_legal_bridges(row.u, row.z):
        for phase in (0, 3, 7):
            anchors = window_anchors(row, bridge, phase, 4)
            caps = legal_envelope(row, anchors)
            direct = tuple(
                min(
                    h + sum(row.increments[(a + k) % row.u] for k in range((i - a) % row.u)) for a, h in anchors.items()
                )
                for i in range(row.u)
            )
            assert caps == direct
            assert all(bridge[i] <= caps[i] for i in range(row.u))
