from fractions import Fraction
from itertools import product

from tools.probe_dx_family_lab import Row, factor_values, word_from_bridge
from tools.probe_dx_prefix_cover import interval_count
from tools.probe_dx_small_atlas import cylinder, cylinder_filters, phase_minima, prefix_depth, root_interval
from tools.probe_eis_collision_circuits import iter_legal_bridges


def test_cylinders_independent_integer_iteration():
    for length in range(1, 8):
        for bits in product((0, 1), repeat=length):
            pattern = int("".join(map(str, bits)), 2)
            residue, endpoint, weight = cylinder(length, pattern)
            current = residue
            for bit in bits:
                assert current % 2 == bit
                current = (3 * current + 1) // 2 if bit else current // 2
            assert current == endpoint and weight == sum(bits)
            rho = 0
            for j, bit in enumerate(bits):
                rho = 3**bit * rho + bit * 2**j
            assert (3**weight * residue + rho) % (1 << length) == 0


def test_true_positive_periodic_cylinder():
    for length in range(1, 9):
        bits = tuple(1 - j % 2 for j in range(length))
        pattern = int("".join(map(str, bits)), 2)
        residue = cylinder(length, pattern)[0]
        assert interval_count(residue, 1 << length, 1, 1) == 1


def test_minimality_including_incomparables():
    members = [(1, (0, 0, 1, 0)), (2, (0, 1, 0, 0)), (3, (0, 1, 1, 0))]
    assert phase_minima(members) == [1, 2]
    assert phase_minima([(4, (0, 1, 0))]) == [4]


def test_complete_small_lattice_cylinder_witnesses():
    row = Row(13, 8)
    lower, upper = root_interval(row)
    assert lower == max(1, -(-(3**row.u - 2**row.u) // row.d))
    assert upper <= row.root < upper + 1
    for bridge in iter_legal_bridges(row.u, row.z):
        word = word_from_bridge(row, bridge)
        result = cylinder_filters(row, bridge, 12)
        assert result["root_depth"] == prefix_depth(row, word, 12)
        depth = result["cylinder_depth"]
        if depth:
            t = result["cylinder_t"]
            start = row.positions[t] - bridge[t]
            pattern = factor_values(word, depth)[start]
            residue = cylinder(depth, pattern)[0]
            bound = row.root if t == 0 else 2 ** (bridge[t] + 1) * row.root
            cap = result["cylinder_cap"]
            assert Fraction(cap) <= bound
            assert interval_count(residue, 1 << depth, 1, cap) == 0
        hall = result["capacity_depth"]
        if hall:
            assert not depth or hall <= depth
            pattern = result["capacity_pattern"]
            assert result["capacity_available"] < result["capacity_demand"]
            assert (
                interval_count(cylinder(hall, pattern)[0], 1 << hall, 1, result["capacity_cap"])
                == result["capacity_available"]
            )


def test_positive_zero_residue_is_not_integer_zero():
    assert interval_count(0, 8, 1, 7) == 0
    assert interval_count(0, 8, 1, 8) == 1
