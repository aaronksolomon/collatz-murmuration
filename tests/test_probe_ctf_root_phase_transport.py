import csv
import json
import math
import sqlite3
from pathlib import Path

import pytest

from tools.probe_ctf_root_phase_transport import (
    canonical_root,
    character,
    cyclic_cap_tokens,
    physical_reroot_transport,
    profile_source,
    rotate,
    rotate_cap_tokens,
    run_probe,
    transport_unit,
)
from tools.probe_ctf_scale_orbits import apply_bridge, class_order
from tools.probe_ctf_scale_orbits import run_probe as run_m1_probe


def test_indexed_conjugacy_and_character_transport_unit() -> None:
    increments = (0, 1, 1)
    source = (2, 2, 1)
    denominator = 5

    for shift in range(len(increments)):
        shifted_increments = rotate(increments, shift)
        shifted_source = rotate(source, shift)
        assert apply_bridge(shifted_increments, shifted_source) == rotate(
            apply_bridge(increments, source),
            shift,
        )
        unit = transport_unit(increments, shift, denominator)
        shifted_residue = character(shifted_increments, shifted_source) % denominator
        assert shifted_residue == unit * character(increments, source) % denominator
        assert math.gcd(denominator, shifted_residue) == math.gcd(
            denominator,
            character(increments, source),
        )


def test_fixed_clock_root_uses_coboundary_and_exact_physical_unit() -> None:
    increments = (0, 1, 1)
    levels = (1, 0, 0)
    denominator = 5
    root = canonical_root(increments, levels)

    assert root.root_shift == 2
    assert root.rooted_levels == (0, 0, 0)
    assert root.inverse_levels == levels
    assert root.rooted_levels != rotate(levels, root.root_shift)

    indexed_unit, exponent, scale_unit, physical_unit = physical_reroot_transport(
        increments,
        levels,
        root,
        denominator,
    )
    assert indexed_unit == transport_unit(increments, root.root_shift, denominator)
    assert exponent == -1
    assert scale_unit == pow(2, -1, denominator)
    input_residue = character(increments, profile_source(levels)) % denominator
    root_residue = character(increments, profile_source(root.rooted_levels)) % denominator
    assert root_residue == physical_unit * input_residue % denominator
    assert (root_residue == 0) == (input_residue == 0)
    assert math.gcd(denominator, root_residue) == math.gcd(
        denominator,
        input_residue,
    )
    assert class_order(denominator, root_residue) == class_order(
        denominator,
        input_residue,
    )

    wraparound_tokens = cyclic_cap_tokens((1, 0, 1))
    assert wraparound_tokens == ((1, 2, 2),)
    for shift in range(3):
        assert tuple(sorted(cyclic_cap_tokens(rotate((1, 0, 1), shift)))) == (
            rotate_cap_tokens(wraparound_tokens, shift, 3)
        )


def _write_small_ctf_input(path: Path) -> None:
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=(
                "ordinal",
                "n",
                "u",
                "height",
                "bridge",
                "cap_residues",
                "proper_zero_depths",
                "cap_primitive",
                "full_zero",
            ),
        )
        writer.writeheader()
        writer.writerow(
            {
                "ordinal": 1,
                "n": 5,
                "u": 3,
                "height": 1,
                "bridge": "[0,0,1,0]",
                "cap_residues": "[3,3]",
                "proper_zero_depths": "[]",
                "cap_primitive": 1,
                "full_zero": 0,
            }
        )


def test_small_probe_reuses_m1_and_persists_separate_maps(tmp_path: Path) -> None:
    input_path = tmp_path / "ctf.csv"
    _write_small_ctf_input(input_path)
    m1_prefix = tmp_path / "m1"
    m1_metadata = run_m1_probe(
        input_path=input_path,
        rows=((5, 3),),
        output_prefix=m1_prefix,
        include_controls=True,
        checkpoint_every=10,
        progress_seconds=60,
        max_materialized_shadow_period=100,
        max_states_per_trace=1_000,
        threshold_max_states_per_profile=1_000,
        baseline_full_response_seconds=0,
        session_name="test-m1",
        log_path=tmp_path / "m1.log",
        command="test-m1",
    )
    assert m1_metadata["status"] == "complete"

    m4_prefix = tmp_path / "m4"
    metadata = run_probe(
        input_database_path=tmp_path / "m1_states.sqlite",
        input_metadata_path=tmp_path / "m1_metadata.json",
        rows=((5, 3),),
        output_prefix=m4_prefix,
        checkpoint_every=10,
        progress_seconds=60,
        session_name="test-m4",
        log_path=tmp_path / "m4.log",
        command="test-m4",
    )

    assert metadata["status"] == "complete"
    assert metadata["objects_processed"] == 72
    assert metadata["rooted_objects"] == 6
    assert metadata["source_only_objects"] == 66
    assert metadata["object_shift_checks"] == 216
    assert metadata["row_shift_checks"] == 3
    assert metadata["physical_transport_checks"] == 6
    assert metadata["physical_transport_failures"] == 0
    assert metadata["transport_failures"] == 0

    database_path = tmp_path / "m4_transport.sqlite"
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    assert connection.execute("SELECT COUNT(*) FROM indexed_objects").fetchone()[0] == 72
    assert connection.execute("SELECT COUNT(*) FROM phase_maps").fetchone()[0] == 72
    assert connection.execute("SELECT COUNT(*) FROM object_shift_checks").fetchone()[0] == 216
    assert connection.execute("SELECT COUNT(*) FROM object_shift_checks WHERE all_valid != 1").fetchone()[0] == 0
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM root_maps
            WHERE root_status = 'not_applicable_source_only'
              AND root_id IS NULL
              AND indexed_transport_unit IS NULL
              AND physical_reroot_unit IS NULL
              AND physical_transport_valid IS NULL
              AND cap_transport_status = 'not_applicable_source_only'
              AND return_transport_status = 'not_applicable_source_only'
            """
        ).fetchone()[0]
        == 66
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM root_maps
            WHERE root_status = 'rooted'
              AND indexed_transport_unit IS NOT NULL
              AND physical_reroot_unit IS NOT NULL
              AND physical_residue_valid = 1
              AND zero_status_valid = 1
              AND residue_gcd_valid = 1
              AND class_order_valid = 1
              AND physical_transport_valid = 1
              AND cap_transport_status = 'recomputed_normalized_legal_profile'
            """
        ).fetchone()[0]
        == 6
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM root_maps
            WHERE root_status = 'rooted' AND root_height = 0
              AND return_transport_status != 'not_applicable_root_height_zero'
            """
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM rooted_return_arcs ra
            JOIN rooted_profiles rp ON rp.root_id = ra.root_id
            WHERE rp.height = 0
            """
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM object_shift_checks osc
            JOIN indexed_objects io ON io.object_id = osc.object_id
            WHERE io.height = 0 AND osc.return_tokens_valid IS NOT NULL
            """
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM root_maps
            WHERE input_height > 0 AND roots_to_zero = 1
            """
        ).fetchone()[0]
        > 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM root_maps rm
            JOIN memberships m ON m.object_id = rm.object_id
            WHERE m.universe = 'U5' AND rm.already_rooted != 1
            """
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM root_maps rm
            JOIN phase_maps pm ON pm.object_id = rm.object_id
            WHERE rm.root_status = 'rooted'
              AND (pm.phase_key NOT LIKE 'phase:%' OR rm.root_key NOT LIKE 'root:%')
            """
        ).fetchone()[0]
        == 0
    )
    input_memberships = (
        sqlite3.connect(tmp_path / "m1_states.sqlite").execute("SELECT COUNT(*) FROM profile_memberships").fetchone()[0]
    )
    assert connection.execute("SELECT COUNT(*) FROM memberships").fetchone()[0] == (input_memberships)
    assert connection.execute("SELECT COUNT(*) FROM root_collisions").fetchone()[0] > 0
    table_names = {row[0] for row in connection.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
    assert "states" not in table_names
    assert "paired_states" not in table_names
    assert not any("rotated" in name for name in table_names)
    connection.close()

    for suffix in (
        "_transport.sqlite",
        "_objects.csv",
        "_collisions.csv",
        "_rows.csv",
        "_failures.jsonl",
        "_metadata.json",
        "_summary.md",
    ):
        assert (tmp_path / f"m4{suffix}").exists()
    persisted = json.loads((tmp_path / "m4_metadata.json").read_text(encoding="utf-8"))
    assert persisted["status"] == "complete"
    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            input_database_path=tmp_path / "m1_states.sqlite",
            input_metadata_path=tmp_path / "m1_metadata.json",
            rows=((5, 3),),
            output_prefix=m4_prefix,
            checkpoint_every=10,
            progress_seconds=60,
            session_name="test-m4",
            log_path=tmp_path / "m4.log",
            command="test-m4",
        )
