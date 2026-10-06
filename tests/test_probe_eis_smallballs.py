from __future__ import annotations

import io
import itertools
import random
from pathlib import Path

from tools.probe_eis_adversarial_intervals import root_legal_bridge
from tools.probe_eis_smallballs import (
    RowSpec,
    centered_distance,
    circular_count,
    discovery_triggers,
    output_paths,
    rotation_residues,
    run_probe,
    target_labels,
    word_and_residue,
)
from tools.probe_xrs_attainable_defects import numerator


def weak_compositions(total: int, parts: int):
    for cuts in itertools.combinations(range(total + parts - 1), parts - 1):
        previous = -1
        values = []
        for cut in (*cuts, total + parts - 1):
            values.append(cut - previous - 1)
            previous = cut
        yield tuple(values)


def test_uniform_maximum_root_has_constant_preimage_size() -> None:
    row = RowSpec(8, 5, "test", "test")
    counts: dict[tuple[int, ...], int] = {}
    for composition in weak_compositions(row.z, row.u):
        bridge = root_legal_bridge(composition)
        counts[bridge] = counts.get(bridge, 0) + 1
    assert len(counts) == row.profiles == 7
    assert set(counts.values()) == {row.u}


def test_actual_numerator_and_rotation_recurrence_match_direct_evaluation() -> None:
    for row in (RowSpec(5, 3, "test", "test"), RowSpec(8, 5, "test", "test")):
        bridges = {root_legal_bridge(composition) for composition in weak_compositions(row.z, row.u)}
        for bridge in bridges:
            bits, residue = word_and_residue(bridge, row)
            word = "".join(str(bit) for bit in bits)
            assert residue == numerator(word) % row.determinant
            recurrence = rotation_residues(bits, residue, row.determinant)
            direct = tuple(
                numerator(word[offset:] + word[:offset]) % row.determinant for offset in range(row.n)
            )
            assert recurrence == direct


def test_circular_count_matches_naive_distances() -> None:
    rng = random.Random(7)
    for determinant in (5, 13, 47):
        residues = sorted(rng.randrange(determinant) for _ in range(50))
        for label in range(determinant):
            for radius in range(determinant + 1):
                expected = sum(centered_distance(value, label, determinant) <= radius for value in residues)
                assert circular_count(residues, label, radius, determinant) == expected


def test_labels_are_deterministic_distinct_and_zero_anchored() -> None:
    row = RowSpec(13, 8, "test", "test")
    first = target_labels(row, master_seed=11, count=32)
    second = target_labels(row, master_seed=11, count=32)
    assert first == second
    assert first[0] == 0
    assert len(first) == len(set(first)) == 32


def test_discovery_gate_requires_three_consecutive_extreme_cells() -> None:
    rows = []
    for n in range(4):
        cell = {
            "resolvable": True,
            "p_mc_numerator": 1 if n < 3 else 2,
            "direction": "low" if n < 3 else "none",
        }
        rows.append(
            {
                "n": n + 5,
                "u": n + 3,
                "common_panel_names": ["fixed-k4"],
                "metrics": {
                    "fixed-k4": {
                        "canonical": cell,
                        "rooted_count": {**cell, "p_mc_numerator": 2},
                        "rooted_any": {**cell, "p_mc_numerator": 2},
                    }
                },
            }
        )
    triggers = discovery_triggers(rows)
    assert triggers == [
        {
            "panel": "fixed-k4",
            "metric": "canonical",
            "direction": "low",
            "rows": [[5, 3], [6, 4], [7, 5]],
        }
    ]


def test_tiny_probe_streams_and_completes(tmp_path: Path) -> None:
    prefix = tmp_path / "smallball"
    state = run_probe(
        rows=(RowSpec(5, 3, "discovery", "test"),),
        discovery_rows=1,
        output_prefix=prefix,
        samples_per_row=10,
        label_count=4,
        checkpoint_every=2,
        heartbeat_seconds=0.001,
        seed=17,
        session_name="test-smallball",
        log_path=tmp_path / "smallball.log",
        command="test command",
        out=io.StringIO(),
    )
    assert state["status"] == "complete"
    assert state["rows_completed"] == 1
    assert state["profiles_accepted"] == 10
    assert state["rooted_residues"] == 50
    for path in output_paths(prefix).all_paths():
        assert path.exists()


def test_probe_refuses_to_overwrite(tmp_path: Path) -> None:
    prefix = tmp_path / "smallball"
    output_paths(prefix).profiles.touch()
    try:
        run_probe(
            rows=(RowSpec(5, 3, "discovery", "test"),),
            discovery_rows=1,
            output_prefix=prefix,
            samples_per_row=1,
            label_count=2,
            checkpoint_every=1,
            heartbeat_seconds=1,
            seed=1,
            session_name="test-smallball",
            log_path=tmp_path / "smallball.log",
            command="test command",
        )
    except FileExistsError:
        pass
    else:
        raise AssertionError("probe overwrote an existing artifact")
