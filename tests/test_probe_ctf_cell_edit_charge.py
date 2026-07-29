import csv
import json
import sqlite3
from pathlib import Path

import pytest

import tools.probe_ctf_cell_edit_charge as cell_edit_probe
from tools.probe_ctf_cell_edit_charge import (
    OUTPUT_WARNING_BYTES,
    RUNTIME_WARNING_SECONDS,
    SCHEMA_VERSION,
    _lift_failure_label,
    _source_formula_valid,
    classify_edit,
    profile_source,
    run_probe,
)
from tools.probe_ctf_root_phase_transport import run_probe as run_m4a_probe
from tools.probe_ctf_scale_orbits import run_probe as run_m1_probe


def test_lift_failure_labels_preserve_ambiguous_candidate_sets() -> None:
    assert _lift_failure_label(()) == (
        "no_local_cell_candidate_with_required_charge",
        (),
    )
    assert _lift_failure_label(("incoming_legality",)) == (
        "incoming_legality",
        ("incoming_legality",),
    )
    assert _lift_failure_label(
        ("outgoing_legality", "incoming_legality", "outgoing_legality")
    ) == (
        "multiple_candidate_failures",
        ("incoming_legality", "outgoing_legality"),
    )


def test_edit_predicates_and_source_height_cases() -> None:
    increments = (0, 1, 1)

    accepted = classify_edit((0, 0, 0), increments, 0, 1)
    assert accepted["target"] == (1, 0, 0)
    assert accepted["first_failure"] is None
    assert accepted["mathematically_accepted"] == 1

    below = classify_edit((0, 0, 0), increments, 0, -1)
    assert below["first_failure"] == "outside_box_lower"

    above = classify_edit((2, 0, 0), increments, 0, 1)
    assert above["first_failure"] == "outside_box_upper"

    lost_normalization = classify_edit((1, 1, 0), increments, 2, 1)
    assert lost_normalization["first_failure"] == "normalization_lost"

    incoming = classify_edit((0, 0, 0), increments, 1, 1)
    assert incoming["first_failure"] == "incoming_legality"
    assert incoming["incoming_legality_failed"] == 1

    outgoing = classify_edit((1, 1, 0), increments, 0, -1)
    assert outgoing["first_failure"] == "outgoing_legality"
    assert outgoing["outgoing_legality_failed"] == 1

    zero = (0, 0, 0)
    raised = (1, 0, 0)
    fixed_left = (1, 0, 0)
    fixed_right = (1, 1, 0)
    assert _source_formula_valid(
        zero,
        raised,
        profile_source(zero),
        profile_source(raised),
    )
    assert _source_formula_valid(
        raised,
        zero,
        profile_source(raised),
        profile_source(zero),
    )
    assert _source_formula_valid(
        fixed_left,
        fixed_right,
        profile_source(fixed_left),
        profile_source(fixed_right),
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


def _build_row5_inputs(tmp_path: Path) -> tuple[Path, Path, Path, Path]:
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
    m1_database = tmp_path / "m1_states.sqlite"
    m1_metadata_path = tmp_path / "m1_metadata.json"

    m4a_prefix = tmp_path / "m4a"
    m4a_metadata = run_m4a_probe(
        input_database_path=m1_database,
        input_metadata_path=m1_metadata_path,
        rows=((5, 3),),
        output_prefix=m4a_prefix,
        checkpoint_every=10,
        progress_seconds=60,
        session_name="test-m4a",
        log_path=tmp_path / "m4a.log",
        command="test-m4a",
    )
    assert m4a_metadata["status"] == "complete"
    return (
        m1_database,
        m1_metadata_path,
        tmp_path / "m4a_transport.sqlite",
        tmp_path / "m4a_metadata.json",
    )


def test_row5_probe_persists_separate_graphs_and_exact_checks(
    tmp_path: Path,
) -> None:
    (
        m1_database,
        m1_metadata,
        m4a_database,
        m4a_metadata,
    ) = _build_row5_inputs(tmp_path)
    output_prefix = tmp_path / "m4c"
    metadata = run_probe(
        input_m1_database_path=m1_database,
        input_m1_metadata_path=m1_metadata,
        input_m4a_database_path=m4a_database,
        input_m4a_metadata_path=m4a_metadata,
        rows=((5, 3),),
        output_prefix=output_prefix,
        checkpoint_every=5,
        progress_seconds=60,
        session_name="test-m4c",
        log_path=tmp_path / "m4c.log",
        command=(
            "uv run python tools/probe_ctf_cell_edit_charge.py "
            "--output-prefix /tmp/m4c"
        ),
    )

    assert metadata["status"] == "complete"
    assert metadata["schema_version"] == SCHEMA_VERSION
    assert metadata["normalized_vertices"] == 6
    assert metadata["directed_attempts"] == 36
    assert metadata["rooted_vertices"] == 2
    assert metadata["rooted_edges"] == metadata["normalized_edges"]
    assert metadata["rooted_self_loops"] > 0
    assert metadata["validation_failures"] == 0
    assert (
        metadata["runtime_warning_threshold_seconds"]
        == RUNTIME_WARNING_SECONDS
    )
    assert metadata["output_warning_threshold_bytes"] == OUTPUT_WARNING_BYTES
    assert "metadata" in metadata["output_bytes_scope"]["excluded"]
    wal_checkpoint = metadata["sqlite_wal_checkpoint"]
    assert set(wal_checkpoint) == {
        "busy",
        "log_frames",
        "checkpointed_frames",
    }
    assert wal_checkpoint["busy"] == 0
    assert len(metadata["row_facts"]) == 1
    assert metadata["row_facts"][0]["target_membership_missing"] == 0
    assert set(metadata["row_facts"][0]["graphs"]) == {"normalized", "rooted"}

    database_path = tmp_path / "m4c_graphs.sqlite"
    connection = sqlite3.connect(database_path)
    connection.row_factory = sqlite3.Row
    normalized_edges = connection.execute(
        "SELECT COUNT(*) FROM normalized_edges"
    ).fetchone()[0]
    accepted_attempts = connection.execute(
        "SELECT COUNT(*) FROM edit_attempts WHERE accepted = 1"
    ).fetchone()[0]
    assert accepted_attempts == 2 * normalized_edges
    assert (
        connection.execute(
            "SELECT COUNT(*) FROM normalized_edges WHERE all_valid != 1"
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            "SELECT COUNT(*) FROM rooted_edges WHERE all_valid != 1"
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM edit_attempts
            WHERE accepted = 0 AND first_failure IS NULL
            """
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM validation_checks
            WHERE check_name = 'complete_induced_target_membership'
              AND valid = 1
            """
        ).fetchone()[0]
        == 1
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*)
            FROM rooted_edges re
            JOIN normalized_vertices left_vertex
              ON left_vertex.vertex_id = re.source_normalized_vertex_id
            JOIN normalized_vertices right_vertex
              ON right_vertex.vertex_id = re.target_normalized_vertex_id
            WHERE re.self_loop = 1
              AND (
                (left_vertex.levels = '[0,0,0]'
                 AND right_vertex.levels = '[1,0,0]')
                OR
                (left_vertex.levels = '[1,0,0]'
                 AND right_vertex.levels = '[0,0,0]')
              )
            """
        ).fetchone()[0]
        == 1
    )
    assert (
        connection.execute(
            "SELECT COUNT(*) FROM cayley_residues"
        ).fetchone()[0]
        == 10
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM fundamental_cycles
            WHERE telescoping_valid != 1
            """
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM neutral_pairs
            WHERE connected = 1
              AND (charge_valid != 1 OR endpoint_valid != 1)
            """
        ).fetchone()[0]
        == 0
    )
    table_names = {
        row[0]
        for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'table'"
        )
    }
    assert "states" not in table_names
    assert "paired_states" not in table_names
    connection.close()

    for suffix in (
        "_graphs.sqlite",
        "_rows.csv",
        "_residues.csv",
        "_charges.csv",
        "_components.csv",
        "_neutral_paths.csv",
        "_failures.jsonl",
        "_metadata.json",
        "_summary.md",
    ):
        assert (tmp_path / f"m4c{suffix}").exists()
    persisted = json.loads((tmp_path / "m4c_metadata.json").read_text())
    assert persisted["status"] == "complete"
    assert (tmp_path / "m4c_failures.jsonl").read_text() == ""
    summary = (tmp_path / "m4c_summary.md").read_text()
    assert "## Directed attempt census" in summary
    assert "## Graph, charge, and lift facts" in summary
    assert "No disconnected same-residue vertex pair occurs" in summary
    assert "uv run python tools/probe_ctf_cell_edit_charge.py" in summary
    assert "screen -dmS test-m4c" in summary
    assert "screen -ls test-m4c" in summary
    assert "tail -n 40" in summary

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            input_m1_database_path=m1_database,
            input_m1_metadata_path=m1_metadata,
            input_m4a_database_path=m4a_database,
            input_m4a_metadata_path=m4a_metadata,
            rows=((5, 3),),
            output_prefix=output_prefix,
            checkpoint_every=5,
            progress_seconds=60,
            session_name="test-m4c",
            log_path=tmp_path / "m4c.log",
            command="test-m4c",
        )


def test_missing_induced_target_aborts_and_persists_partial_artifacts(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    (
        m1_database,
        m1_metadata,
        m4a_database,
        m4a_metadata,
    ) = _build_row5_inputs(tmp_path)
    output_prefix = tmp_path / "m4c-missing-target"

    def inject_missing_target(**kwargs: object) -> list[object]:
        output = kwargs["output"]
        rows = kwargs["rows"]
        assert isinstance(output, sqlite3.Connection)
        assert isinstance(rows, dict)
        row_id = min(rows)
        vertex_id = int(
            output.execute(
                "SELECT MIN(vertex_id) FROM normalized_vertices"
            ).fetchone()[0]
        )
        output.execute(
            """
            INSERT INTO edit_attempts (
                row_id, source_vertex_id, phase, sign, target_levels,
                formal_target_source, formal_target_residue, formal_charge,
                outside_box_lower, outside_box_upper, normalization_lost,
                incoming_legality_failed, outgoing_legality_failed,
                target_membership_missing, first_failure, accepted,
                target_vertex_id
            ) VALUES (?, ?, 0, 1, '[1,0,0]', '[1,0,0]', 1, 1,
                      0, 0, 0, 0, 0, 1,
                      'target_membership_missing', 0, NULL)
            """,
            (row_id, vertex_id),
        )
        cell_edit_probe._require_complete_induced_target_membership(
            output,
            row_id=row_id,
        )
        return []

    monkeypatch.setattr(
        cell_edit_probe,
        "_enumerate_normalized_graph",
        inject_missing_target,
    )
    with pytest.raises(
        ArithmeticError,
        match="complete_induced_target_membership: missing_targets=1",
    ):
        run_probe(
            input_m1_database_path=m1_database,
            input_m1_metadata_path=m1_metadata,
            input_m4a_database_path=m4a_database,
            input_m4a_metadata_path=m4a_metadata,
            rows=((5, 3),),
            output_prefix=output_prefix,
            checkpoint_every=5,
            progress_seconds=60,
            session_name="test-m4c-missing-target",
            log_path=tmp_path / "m4c-missing-target.log",
            command="test-m4c-missing-target",
        )

    metadata = json.loads(
        (tmp_path / "m4c-missing-target_metadata.json").read_text()
    )
    assert metadata["status"] == "failed / partial"
    assert metadata["validation_failures"] == 1
    assert metadata["row_facts"][0]["target_membership_missing"] == 1
    failure_rows = [
        json.loads(line)
        for line in (
            tmp_path / "m4c-missing-target_failures.jsonl"
        ).read_text().splitlines()
    ]
    assert failure_rows[-1]["kind"] == "fatal"
    assert "complete_induced_target_membership" in failure_rows[-1]["detail"]
    connection = sqlite3.connect(
        tmp_path / "m4c-missing-target_graphs.sqlite"
    )
    failed_check = connection.execute(
        """
        SELECT valid, detail FROM validation_checks
        WHERE check_name = 'complete_induced_target_membership'
        """
    ).fetchone()
    missing_attempts = connection.execute(
        """
        SELECT COUNT(*) FROM edit_attempts
        WHERE target_membership_missing = 1
        """
    ).fetchone()[0]
    connection.close()
    assert failed_check == (0, "missing_targets=1")
    assert missing_attempts == 1


def test_probe_rejects_rows_outside_frozen_panel(tmp_path: Path) -> None:
    missing = tmp_path / "missing"
    with pytest.raises(ValueError, match="frozen"):
        run_probe(
            input_m1_database_path=missing,
            input_m1_metadata_path=missing,
            input_m4a_database_path=missing,
            input_m4a_metadata_path=missing,
            rows=((12, 7),),
            output_prefix=tmp_path / "out",
            checkpoint_every=5,
            progress_seconds=60,
            session_name="test",
            log_path=tmp_path / "test.log",
            command="test",
        )
