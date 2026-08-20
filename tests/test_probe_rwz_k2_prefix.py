"""Focused tests for the exact RWZ two-cap prefix probe."""

from __future__ import annotations

import pytest

from tools.probe_rwz_k2_prefix import (
    Schedule,
    TopTuple,
    certify_boundary_controls,
    direct_collision_residue,
    direct_target_residue,
    evaluate_tuple,
    generate_top_tuples,
    normalized_term,
    path_residue,
    reachable_residues,
    reconstruct_target_path,
    schedules,
    upper_zero,
)


def brute_residues(item: TopTuple, schedule: Schedule, depth: int) -> set[int]:
    """Directly enumerate every legal prefix for a small control."""
    paths = [(item.prefix_depth, (item.prefix_depth,))]
    for offset in range(1, depth):
        phase = item.first_phase + offset
        ceiling = upper_zero(phase)
        if schedule.second_phase is not None:
            assert schedule.second_generator is not None
            ceiling = min(ceiling, schedule.second_generator - 1)
        next_paths = []
        for previous, path in paths:
            for prefix in range(previous, ceiling + 1):
                next_paths.append((prefix, (*path, prefix)))
        paths = next_paths
    return {path_residue(item, schedule, path, depth) for _, path in paths}


def bits_to_set(bits: int) -> set[int]:
    """Expand one small residue bitset for testing."""
    result = set()
    while bits:
        least = bits & -bits
        result.add(least.bit_length() - 1)
        bits ^= least
    return result


def test_exact_top_tuple_cardinalities_are_reconstructed() -> None:
    tuples = generate_top_tuples()
    edge_modes = {(item.edge_2, item.edge_3) for item in tuples}
    phase_cells = {(item.edge_2, item.edge_3, item.first_phase, item.prefix_depth) for item in tuples}
    assert len(tuples) == 18_206
    assert len(edge_modes) == 512
    assert len(phase_cells) == 2_767
    assert sum(item.edge_3 == 24 for item in tuples) == 1
    assert sum(item.edge_3 == 23 for item in tuples) == 4


def test_bitset_dp_matches_direct_two_cap_enumeration() -> None:
    item = TopTuple(4, 23, 4, 0, 1)
    for schedule in (Schedule(None, None), Schedule(6, 3), Schedule(7, 4)):
        bits, _ = reachable_residues(item, schedule, 6)
        assert bits_to_set(bits) == brute_residues(item, schedule, 6)


def test_normalized_terms_have_the_sharp_contact_horizon() -> None:
    item = TopTuple(7, 10, 5, 2, 3)
    depth = 6
    assert (
        normalized_term(
            item,
            phase=item.first_phase,
            prefix=item.prefix_depth,
            cap=item.first_generator,
            depth=depth,
        )
        % 2
        == 1
    )
    assert (
        normalized_term(
            item,
            phase=item.first_phase + depth,
            prefix=item.prefix_depth,
            cap=item.first_generator,
            depth=depth,
        )
        == 0
    )
    assert all(
        schedule.second_phase is None or item.first_phase < schedule.second_phase < item.first_phase + depth
        for schedule in schedules(item, depth)
    )


def test_barina_independent_boundary_controls() -> None:
    controls = certify_boundary_controls()
    assert controls == {
        "r24_residual_depth": 3,
        "r24_status": "eliminated",
        "r24_multiplier": 3**24,
        "r24_q_max": 1,
        "r24_schedule_count": 2,
        "r24_normalized_residues": [1, 3, 7],
        "r24_normalized_target": 5,
        "r24_direct_residues": [1, 3, 5],
        "r24_direct_target": 7,
        "r23_residual_depth": 6,
        "r23_normalized_residue": 15,
        "r23_direct_residue": 53,
        "r23_raw_mass_residue": 212,
        "r23_q": 1,
        "r23_path": (0, 0, 1, 2, 2, 2),
    }

    item = TopTuple(4, 23, 4, 0, 1)
    schedule = Schedule(6, 3)
    path = (0, 0, 1, 2, 2, 2)
    direct, scaled = direct_collision_residue(item, schedule, path, 6)
    assert direct == scaled == direct_target_residue(item, 1, 6) == 53


def test_bitset_target_path_is_reconstructed_and_checked() -> None:
    item = TopTuple(4, 23, 4, 0, 1)
    schedule = Schedule(6, 3)
    path = reconstruct_target_path(item, schedule, 6, 1)
    assert path is not None
    assert path_residue(item, schedule, path, 6) == 15
    direct, scaled = direct_collision_residue(item, schedule, path, 6)
    assert direct == scaled == direct_target_residue(item, 1, 6)


def test_automatic_open_and_early_occupation_controls() -> None:
    automatic = TopTuple(2, 0, 2, 0, 1)
    match, stats = evaluate_tuple(automatic, 3)
    assert match is not None
    assert match.mode == "automatic"
    assert match.path is not None
    assert stats["automatic"] == 1

    early = TopTuple(4, 23, 4, 0, 1)
    with pytest.raises(ValueError, match="bottom occupation"):
        path_residue(early, Schedule(6, 3), (0, 0, 3, 3, 3, 3), 6)
