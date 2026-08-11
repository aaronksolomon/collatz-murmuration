import math
from collections import Counter

import pytest

from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_oac_variational_bottom_shapes import (
    legal_gap_word,
    lower_mechanical_increments,
)
from tools.probe_sza_adaptive_windows import compose_block, parse_arcs
from tools.probe_sza_legal_spectrum import apply_upward_subset
from tools.probe_sza_window_gluing_holonomy import all_proper_windows

ARCS = (
    '[{"A":256,"B":243,"index":0,"phases":[6,7,8,9,10],"q":347,"start":6,"stop":11},'
    '{"A":8,"B":9,"index":1,"phases":[11,12],"q":5,"start":11,"stop":13},'
    '{"A":8,"B":9,"index":2,"phases":[13,14],"q":5,"start":13,"stop":15},'
    '{"A":8192,"B":6561,"index":3,"phases":[15,16,0,1,2,3,4,5],"q":35293,"start":15,"stop":6}]'
)


@pytest.mark.parametrize(("u", "z"), ((5, 3), (7, 4), (8, 5)))
def test_canonical_cube_incidence_is_exact_power_of_two(u: int, z: int) -> None:
    increments = lower_mechanical_increments(u, z)
    incidences: Counter[tuple[int, ...]] = Counter()
    bridges = tuple(iter_legal_bridges(u, z))
    for bridge in bridges:
        gaps = legal_gap_word(bridge, increments)
        phases = tuple(phase for phase in range(1, u) if gaps[phase - 1] > 0)
        for mask in range(1 << len(phases)):
            incidences[apply_upward_subset(bridge, phases, mask)] += 1

    assert set(incidences) == set(bridges)
    for bridge in bridges:
        gaps = legal_gap_word(bridge, increments)
        removable = sum(bridge[phase] > 0 and gaps[phase] > 0 for phase in range(1, u))
        assert incidences[bridge] == 1 << removable


def test_cube_overlap_saddle_constant() -> None:
    theta = 1 / math.log2(3)
    rho = 1 - math.sqrt(1 - 2 * theta * (1 - theta))

    def entropy(value: float) -> float:
        return -value * math.log2(value) - (1 - value) * math.log2(1 - value)

    kappa = theta * entropy(rho / theta) + (1 - theta) * entropy(rho / (1 - theta)) + rho - entropy(theta)
    assert rho == pytest.approx(0.2690518481, abs=5e-11)
    assert kappa == pytest.approx(0.2512270195, abs=5e-11)


def test_ordinal_19468_window_classes_collapse_to_global_holonomy() -> None:
    arcs = parse_arcs(ARCS)
    entrance_index = 1
    denominator = (1 << 27) - 3**17
    full = compose_block(arcs, entrance_index, len(arcs), index=entrance_index)
    windows = all_proper_windows(arcs, entrance_index=entrance_index, cap=7053)

    expected_moduli = (2**3 * 3**5, 2**6 * 3**5, 2**3 * 3**13)
    assert tuple(window["modulus"] for window in windows) == expected_moduli
    maximal_modulus = math.lcm(*expected_moduli)
    assert maximal_modulus == 102_036_672

    global_residue = pow(denominator, -1, maximal_modulus) * full.source % maximal_modulus
    assert global_residue == 251
    for window in windows:
        modulus = int(window["modulus"])
        assert {candidate % modulus for candidate in window["candidates"]} == {global_residue % modulus}

    holonomy = denominator * global_residue - full.source
    assert holonomy == 408_146_688
    assert holonomy // maximal_modulus == 4


def test_rank_seven_is_excluded_by_the_exact_basin_scale_inequality() -> None:
    u_min = 137_500_000_001
    # Direct floating evaluation rounds delta_71 to zero; this safe analytic
    # upper bound follows from log(1+x) < x.
    delta_bound = math.ldexp(1.0, -71) / (3 * math.log(2))
    constant = math.log2(3 * math.log(2))

    def margin(u: int) -> float:
        epsilon_bound = u * delta_bound
        return (7 - 4 * math.log2(3)) * u + 49 - 14 * math.log2(u) + 7 * constant - 9 * epsilon_bound

    assert margin(u_min) > 90_000_000_000
    assert (7 - 4 * math.log2(3)) - 9 * delta_bound - 14 / (u_min * math.log(2)) > 0
