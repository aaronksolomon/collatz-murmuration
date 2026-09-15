from collections import Counter
from fractions import Fraction
from itertools import combinations, product

import pytest

from tools.probe_dx_family_lab import (
    Row,
    bridge_score,
    canonical_bridge_from_gaps,
    ceil_fraction,
    factor_count,
    localized_factor_test,
    power_threshold,
    row_panel,
    sparse_holes,
    thresholds,
    uniform_bridge,
    word_from_bridge,
)


def test_exact_panel_certificates():
    for row, _ in row_panel(10, 45):
        assert 2 ** (row.n - 1) < 3**row.u < 2**row.n
        assert row.root == sum(
            (Fraction(2 ** (t + t * row.z // row.u) * 3 ** (row.u - 1 - t), row.d) for t in range(row.u)),
            Fraction(0),
        )


def test_window_optimization_and_relaxation():
    for row, _ in row_panel(10, 60):
        result = thresholds(row)
        for c in range(1, row.z):
            ks = [k for k in range(1, row.u) if 2 ** (k * row.n // row.u) >= 2 * row.root]
            if ks:
                assert row.u - result["k"] - 1 - result["k"] * c == max(row.u - k - 1 - k * c for k in ks)
            ls = [ell for ell in range(1, row.n) if 2**ell >= 6 * row.root + Fraction(1, 2)]
            if ls:
                assert result["h1_component_floor"] == max(
                    1, max(ceil_fraction(Fraction(row.n - ell - 1, 2 * ell - 1)) for ell in ls)
                )


def test_legal_binary_geometric_relaxation():
    row = Row(13, 8)
    tau = ceil_fraction(Fraction(row.u, row.z))
    for middle in product((0, 1), repeat=row.u - 1):
        bridge = (0, *middle, 0)
        if any(bridge[t + 1] > bridge[t] + row.increments[t] for t in range(row.u)):
            continue
        support = sum(middle)
        c = sum(bridge[t] == 0 and bridge[t + 1] > 0 for t in range(row.u))
        assert support <= row.u - tau
        assert c <= min(row.z - 1, row.u - support, support)


def test_bad_rows():
    for n, u in [(2, 1), (10, 6), (9, 7)]:
        with pytest.raises(ValueError):
            Row(n, u)
    assert ceil_fraction(Fraction(-3, 2)) == -1


def test_hole_construction_and_factor_counts():
    row = Row(51, 32)
    for c in range(1, 6):
        bridge = sparse_holes(row, c, 73)
        result = bridge_score(row, bridge, thresholds(row))
        assert result["components"] == c
        assert result["support"] == row.u - c - 1
        assert result["packing_slack"] >= 0
        word = word_from_bridge(row, bridge)
        rho = 0
        for j, bit in enumerate(word):
            rho = 3**bit * rho + bit * 2**j
        assert str(rho) == result["rho"]
        for length in (1, 4, 9, row.n):
            assert factor_count(word, length) == len(
                {tuple(word[(i + j) % row.n] for j in range(length)) for i in range(row.n)}
            )


def test_localized_witness_is_an_exact_low_height_collision():
    row = Row(51, 32)
    bridge = sparse_holes(row, 1, None)
    result = localized_factor_test(row, bridge)
    assert result["local_reject"]
    t1, t2, height, length = (result[k] for k in ("local_t1", "local_t2", "local_h", "local_ell"))
    assert t1 != t2 and max(bridge[t1], bridge[t2]) <= height
    assert 2**length >= 2 ** (height + 1) * row.root
    word = word_from_bridge(row, bridge)
    starts = [row.positions[t] - bridge[t] for t in (t1, t2)]
    assert [word[(starts[0] + j) % row.n] for j in range(length)] == [
        word[(starts[1] + j) % row.n] for j in range(length)
    ]


def test_general_factor_edit_bound_on_small_complete_lattice():
    row = Row(13, 8)

    def extensions(prefix):
        if len(prefix) == row.u:
            yield (*prefix, 0)
            return
        for h in range(prefix[-1] + row.increments[len(prefix) - 1] + 1):
            yield from extensions((*prefix, h))

    for bridge in extensions((0,)):
        rise = sum(max(0, bridge[t + 1] - bridge[t]) for t in range(row.u))
        change = sum(bridge[t + 1] != bridge[t] for t in range(row.u))
        word = word_from_bridge(row, bridge)
        for length in range(1, row.n):
            assert factor_count(word, length) <= length + 1 + rise + (length - 1) * change


def test_full_hole_cube_endpoints_and_adjacent_holes():
    for row in (Row(13, 8), Row(11, 6), Row(17, 9)):
        sites = [r for r in range(2, row.u) if row.increments[r]]
        assert len(sites) == row.z - 1
        for flags in product((0, 1), repeat=len(sites)):
            holes = {r for r, flag in zip(sites, flags, strict=True) if flag}
            bridge = tuple(0 if t in (0, 1, row.u) or t in holes else 1 for t in range(row.u + 1))
            word = word_from_bridge(row, bridge)
            for length in range(1, row.n - 2):
                bound = (length + 3) * 2 ** ceil_fraction(Fraction((length + 2) * row.z, row.n)) + 2 * length
                assert factor_count(word, length) <= bound


def test_frontier_hole_bound_and_power_threshold():
    n, z, length = 217976794617, 80448749305, 78
    assert 6 * 2**75 + Fraction(1, 2) < 2**length
    bound = (length + 3) * 2 ** ceil_fraction(Fraction((length + 2) * z, n)) + 2 * length
    assert bound == 86973087900 < n
    for value in [Fraction(1, 3), Fraction(2), Fraction(9, 4), Fraction(2**80 + 1)]:
        b = power_threshold(value)
        assert 2**b >= value and (b == 1 or 2 ** (b - 1) < value)


def test_uniform_canonical_sampling_multiplicity():
    row = Row(13, 8)
    counts = Counter()
    for middle in combinations(range(1, row.n), row.u - 1):
        cuts = (0, *middle, row.n)
        gaps = tuple(cuts[t + 1] - cuts[t] - 1 for t in range(row.u))
        counts[canonical_bridge_from_gaps(row, gaps)] += 1
    assert len(counts) == 99
    assert set(counts.values()) == {row.u}
    assert uniform_bridge(row, 42) in counts
