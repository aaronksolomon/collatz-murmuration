from __future__ import annotations

from tools.probe_adversarial_admissibility_deficit import gaps_from_bridge
from tools.probe_ia15_pl1 import (
    audit_target_gaps,
    enumerate_hasse_ball,
    legal_hasse_neighbors,
    signed_residue,
)


def brute_gap(phases: set[int], target: int, modulus: int) -> int | None:
    candidates = phases - {target} if target in phases else phases
    if not candidates:
        return None
    return min(min((target - phase) % modulus, (phase - target) % modulus) for phase in candidates)


def test_complete_control_audit_matches_bruteforce() -> None:
    modulus = 29
    phases = {3, 11, 20}
    audit = audit_target_gaps(phases, modulus)
    assert audit.zero_gap == brute_gap(phases, 0, modulus)
    controls = [brute_gap(phases, target, modulus) for target in range(1, modulus)]
    defined = [value for value in controls if value is not None]
    assert audit.defined_controls == len(defined)
    assert audit.empty_lt + audit.occupied_lt == sum(value < audit.zero_gap for value in defined)
    assert audit.empty_eq + audit.occupied_eq == sum(value == audit.zero_gap for value in defined)
    assert audit.empty_gt + audit.occupied_gt == sum(value > audit.zero_gap for value in defined)
    assert audit.control_max_gap == max(defined)
    assert brute_gap(phases, audit.control_max_target, modulus) == audit.control_max_gap


def test_singleton_phase_has_one_undefined_occupied_control() -> None:
    audit = audit_target_gaps({5}, 17)
    assert audit.defined_controls == 15
    assert audit.undefined_controls == 1
    assert audit.spacing_sum == 17


def test_hasse_neighbors_and_breadth_first_distances() -> None:
    seed = (0, 0, 1, 0)
    z = 2
    gaps_from_bridge(seed, z=z)
    neighbors = tuple(legal_hasse_neighbors(seed, z=z))
    assert neighbors
    assert all(
        sum(abs(left - right) for left, right in zip(seed, bridge, strict=True)) == 1 for bridge, _, _ in neighbors
    )
    distances, parents, layers = enumerate_hasse_ball(seed, z=z, max_radius=2, max_nodes=100)
    assert len(layers) == 3
    assert set(distances) == {bridge for layer in layers for bridge in layer}
    for bridge, distance in distances.items():
        if distance:
            assert parents[bridge].parent is not None
            assert distances[parents[bridge].parent] == distance - 1


def test_signed_residue_convention() -> None:
    assert signed_residue(8, 13) == -5
    assert signed_residue(6, 13) == 6
