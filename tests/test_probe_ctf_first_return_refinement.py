import csv
import json
import shutil
import signal
import sqlite3
from pathlib import Path

import pytest

import tools.probe_ctf_first_return_refinement as m4d
from tools.probe_ctf_cap_deletions import run_probe as run_m4b_probe
from tools.probe_ctf_cell_edit_charge import run_probe as run_m4c_probe
from tools.probe_ctf_first_return_refinement import (
    CAP_NAMESPACE,
    NORMALIZED_NAMESPACE,
    OUTPUT_BYTES_DEFINITION,
    OUTPUT_WARNING_BYTES,
    ROOTED_NAMESPACE,
    RUNTIME_WARNING_SECONDS,
    Endpoint,
    RowSpec,
    analyze_endpoint,
    analyze_transition,
    run_probe,
)
from tools.probe_ctf_root_phase_transport import run_probe as run_m4a_probe
from tools.probe_ctf_scale_orbits import run_probe as run_m1_probe


def _endpoint(
    row: RowSpec,
    levels: tuple[int, ...],
    *,
    input_id: int,
) -> Endpoint:
    analysis = analyze_endpoint(row, levels)
    return Endpoint(
        endpoint_id=input_id,
        namespace=CAP_NAMESPACE,
        input_vertex_id=input_id,
        row=row,
        levels=tuple(analysis["levels"]),
        height=int(analysis["height"]),
        source=tuple(analysis["source"]),
        response=tuple(analysis["response_numerators"]),
        character=int(analysis["character"]),
        residue=int(analysis["residue"]),
        integral_response=bool(analysis["integral_response"]),
        return_scope=str(analysis["return_scope"]),
        top_indicator=(
            tuple(analysis["top_indicator"])
            if analysis["top_indicator"] is not None
            else None
        ),
        peeled_source=(
            tuple(analysis["peeled_source"])
            if analysis["peeled_source"] is not None
            else None
        ),
        peeled_response=(
            tuple(analysis["peeled_response_numerators"])
            if analysis["peeled_response_numerators"] is not None
            else None
        ),
        boundaries=tuple(analysis["boundaries"]),
        arcs=list(analysis["arcs"]),
        integral_scope=str(analysis["integral_scope"]),
    )


def test_native_arcs_weighted_refinement_and_height_zero_scope() -> None:
    row = RowSpec(
        row_id=1,
        n=5,
        u=3,
        denominator=5,
        increments=(0, 1, 1),
        weights=(9, 6, 8),
        m4b_row_id=1,
        m4c_row_id=1,
    )
    source = _endpoint(row, (2, 0, 1), input_id=1)
    target = _endpoint(row, (1, 0, 1), input_id=2)
    assert source.boundaries == (2,)
    assert target.boundaries == (1,)
    assert source.integral_scope == "N/A_nonintegral_response"
    assert all(arc["all_valid"] for arc in source.arcs)

    transition = analyze_transition(source, target)
    assert transition["return_scope"] == "applicable_positive_endpoints"
    assert transition["partition_edit_type"] == "mixed_split_merge"
    assert transition["common_boundaries"] == (1, 2)
    assert len(transition["intervals"]) == 2
    assert transition["dense_holonomy_valid"]
    assert transition["peeled_holonomy_valid"]
    assert transition["top_indicator_correction_valid"]
    assert transition["weighted_native_refinement_valid"]
    assert len(transition["native_refinement_checks"]) == 2

    zero = _endpoint(row, (0, 0, 0), input_id=3)
    assert zero.return_scope == "N/A_height_zero_endpoint"
    assert zero.arcs == []
    not_applicable = analyze_transition(target, zero)
    assert not_applicable["return_scope"] == "N/A_height_zero_endpoint"
    assert not_applicable["common_boundaries"] is None
    assert not_applicable["intervals"] == []
    assert not_applicable["dense_holonomy_lhs"] is None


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


def _build_row5_inputs(
    tmp_path: Path,
) -> tuple[Path, Path, Path, Path]:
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

    m4b_prefix = tmp_path / "m4b"
    m4b_metadata = run_m4b_probe(
        input_database=m1_database,
        input_metadata=m1_metadata_path,
        rows=((5, 3),),
        output_prefix=m4b_prefix,
        checkpoint_every=10,
        progress_seconds=60,
        session_name="test-m4b",
        log_path=tmp_path / "m4b.log",
        command="test-m4b",
    )
    assert m4b_metadata["status"] == "complete"

    m4c_prefix = tmp_path / "m4c"
    m4c_metadata = run_m4c_probe(
        input_m1_database_path=m1_database,
        input_m1_metadata_path=m1_metadata_path,
        input_m4a_database_path=tmp_path / "m4a_transport.sqlite",
        input_m4a_metadata_path=tmp_path / "m4a_metadata.json",
        rows=((5, 3),),
        output_prefix=m4c_prefix,
        checkpoint_every=10,
        progress_seconds=60,
        session_name="test-m4c",
        log_path=tmp_path / "m4c.log",
        command="test-m4c",
    )
    assert m4c_metadata["status"] == "complete"
    return (
        tmp_path / "m4b_cap_deletions.sqlite",
        tmp_path / "m4b_metadata.json",
        tmp_path / "m4c_graphs.sqlite",
        tmp_path / "m4c_metadata.json",
    )


@pytest.fixture(scope="module")
def row5_inputs(
    tmp_path_factory: pytest.TempPathFactory,
) -> tuple[Path, Path, Path, Path]:
    return _build_row5_inputs(tmp_path_factory.mktemp("m4d-inputs"))


def _copy_input_bundle(
    inputs: tuple[Path, Path, Path, Path],
    destination: Path,
) -> tuple[Path, Path, Path, Path]:
    copied = tuple(
        destination / path.name
        for path in inputs
    )
    for source, target in zip(inputs, copied, strict=True):
        shutil.copy2(source, target)
    m4b_database, m4b_metadata, m4c_database, m4c_metadata = copied
    for metadata_path, database_path in (
        (m4b_metadata, m4b_database),
        (m4c_metadata, m4c_database),
    ):
        payload = json.loads(metadata_path.read_text(encoding="utf-8"))
        payload["database_path"] = str(database_path)
        payload["metadata_path"] = str(metadata_path)
        metadata_path.write_text(
            json.dumps(payload, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )
    return copied


def _m4d_kwargs(
    inputs: tuple[Path, Path, Path, Path],
    *,
    output_prefix: Path,
) -> dict[str, object]:
    m4b_database, m4b_metadata, m4c_database, m4c_metadata = inputs
    return {
        "input_m4b_database_path": m4b_database,
        "input_m4b_metadata_path": m4b_metadata,
        "input_m4c_database_path": m4c_database,
        "input_m4c_metadata_path": m4c_metadata,
        "rows": ((5, 3),),
        "output_prefix": output_prefix,
        "checkpoint_every": 5,
        "progress_seconds": 60,
        "session_name": "test-m4d",
        "log_path": output_prefix.with_suffix(".log"),
        "command": "test-m4d",
    }


def _mutate_sqlite(database_path: Path, statement: str) -> None:
    connection = sqlite3.connect(database_path)
    try:
        connection.execute(statement)
        connection.commit()
        connection.execute("PRAGMA wal_checkpoint(TRUNCATE)").fetchone()
    finally:
        connection.close()


def test_row5_refinement_atlas_preserves_namespaces_and_typed_cases(
    tmp_path: Path,
    row5_inputs: tuple[Path, Path, Path, Path],
) -> None:
    m4b_database, m4b_metadata, m4c_database, m4c_metadata = row5_inputs
    output_prefix = tmp_path / "m4d"
    metadata = run_probe(
        input_m4b_database_path=m4b_database,
        input_m4b_metadata_path=m4b_metadata,
        input_m4c_database_path=m4c_database,
        input_m4c_metadata_path=m4c_metadata,
        rows=((5, 3),),
        output_prefix=output_prefix,
        checkpoint_every=5,
        progress_seconds=60,
        session_name="test-m4d",
        log_path=tmp_path / "m4d.log",
        command="test-m4d",
    )

    assert metadata["status"] == "complete"
    assert metadata["endpoints"] == 14
    assert metadata["cap_transitions"] == 6
    assert metadata["normalized_transitions"] == 6
    assert metadata["rooted_transitions"] == 6
    assert metadata["rejected_cell_attempts"] == 24
    assert metadata["applicable_refinements"] > 0
    assert metadata["not_applicable_transitions"] > 0
    assert metadata["refinement_intervals"] > 0
    assert metadata["validation_failures"] == 0
    assert metadata["transitions_processed"] == 42
    assert metadata["transition_stream_records"] == 42
    assert metadata["failure_stream_records"] == 0
    assert (
        metadata["runtime_warning_threshold_seconds"]
        == RUNTIME_WARNING_SECONDS
    )
    assert (
        metadata["output_warning_threshold_bytes"] == OUTPUT_WARNING_BYTES
    )
    assert (
        metadata["output_bytes_scope"]["definition"]
        == OUTPUT_BYTES_DEFINITION
    )
    assert metadata["output_bytes_scope"]["excluded"] == [
        "metadata",
        "summary",
        "log",
        "launcher",
        "sqlite_wal",
        "sqlite_shm",
    ]
    assert set(metadata["sqlite_wal_checkpoint"]) == {
        "busy",
        "log_frames",
        "checkpointed_frames",
    }
    assert metadata["sqlite_wal_checkpoint"] == {
        "busy": 0,
        "log_frames": 0,
        "checkpointed_frames": 0,
    }
    assert metadata["launcher_path"] == str(tmp_path / "run_m4d.zsh")
    assert metadata["executable_command"].startswith(
        "uv run python tools/probe_ctf_first_return_refinement.py "
    )
    assert metadata["screen_launch_command"] == (
        f"screen -dmS test-m4d /bin/zsh {tmp_path / 'run_m4d.zsh'}"
    )
    assert metadata["screen_status_command"] == "screen -ls test-m4d"
    assert metadata["log_tail_command"] == (
        f"tail -n 40 {tmp_path / 'm4d.log'}"
    )
    assert len(metadata["row_facts"]) == 1
    row_fact = metadata["row_facts"][0]
    assert row_fact["endpoints"] == {
        CAP_NAMESPACE: 6,
        NORMALIZED_NAMESPACE: 6,
        ROOTED_NAMESPACE: 2,
    }
    assert row_fact["rejected_cell_attempts"] == 24
    for namespace, accepted in (
        (CAP_NAMESPACE, 6),
        (NORMALIZED_NAMESPACE, 6),
        (ROOTED_NAMESPACE, 6),
    ):
        namespace_fact = row_fact["namespaces"][namespace]
        assert namespace_fact["accepted_transitions"] == accepted
        assert (
            namespace_fact["applicable_positive_refinements"]
            + namespace_fact["not_applicable_transitions"]
            == accepted
        )
        assert (
            sum(namespace_fact["partition_edit_types"].values())
            == accepted
        )

    database_path = tmp_path / "m4d_refinement.sqlite"
    wal_path = database_path.with_name(database_path.name + "-wal")
    assert not wal_path.exists() or wal_path.stat().st_size == 0
    connection = sqlite3.connect(
        database_path.resolve().as_uri() + "?mode=ro&immutable=1",
        uri=True,
    )
    connection.row_factory = sqlite3.Row
    checkpoint = connection.execute(
        "SELECT * FROM checkpoints WHERE checkpoint_id = 1"
    ).fetchone()
    assert checkpoint["status"] == "complete"
    assert checkpoint["transitions_processed"] == 42
    assert checkpoint["transition_stream_records"] == 42
    assert checkpoint["failures"] == 0
    assert checkpoint["failure_stream_records"] == 0
    native_arc_columns = {
        row["name"]
        for row in connection.execute(
            "PRAGMA table_info(native_return_arcs)"
        )
    }
    assert {
        "integral_adjacent_congruence_scope",
        "integral_adjacent_start_state",
        "integral_adjacent_stop_state",
        "adjacent_congruence_left_valid",
        "adjacent_congruence_right_valid",
    } <= native_arc_columns
    assert {
        "integral_pin_scope",
        "integral_start_x",
        "integral_stop_x",
        "pin_left_valid",
        "pin_right_valid",
    }.isdisjoint(native_arc_columns)
    namespace_counts = {
        row["namespace"]: row["count"]
        for row in connection.execute(
            """
            SELECT namespace, COUNT(*) AS count FROM transitions
            WHERE transition_status = 'accepted'
            GROUP BY namespace
            """
        )
    }
    assert namespace_counts == {
        CAP_NAMESPACE: 6,
        NORMALIZED_NAMESPACE: 6,
        ROOTED_NAMESPACE: 6,
    }
    assert (
        connection.execute(
            "SELECT COUNT(*) FROM native_return_arcs WHERE all_valid != 1"
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM native_return_arcs
            WHERE integral_adjacent_congruence_scope LIKE 'N/A_%'
              AND (
                integral_adjacent_start_state IS NOT NULL
                OR integral_adjacent_stop_state IS NOT NULL
                OR adjacent_congruence_left_valid IS NOT NULL
                OR adjacent_congruence_right_valid IS NOT NULL
              )
            """
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM endpoints
            WHERE height > 0 AND divided_closure_valid != 1
            """
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            "SELECT COUNT(*) FROM refinement_intervals WHERE all_valid != 1"
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM native_refinement_checks
            WHERE reconstruction_valid != 1
            """
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM refinement_intervals
            WHERE CAST(top_boundary_term AS INTEGER) != 0
              AND top_indicator_correction_valid = 1
            """
        ).fetchone()[0]
        > 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM transitions
            WHERE transition_status = 'rejected'
              AND (
                target_endpoint_id IS NOT NULL
                OR return_scope != 'rejected_before_endpoint_pair'
                OR dense_holonomy_lhs IS NOT NULL
              )
            """
        ).fetchone()[0]
        == 0
    )
    assert (
        connection.execute(
            """
            SELECT COUNT(*) FROM endpoints
            WHERE integral_scope LIKE 'N/A_%'
              AND (
                integral_peeled_state IS NOT NULL
                OR integral_peeled_nonnegative IS NOT NULL
              )
            """
        ).fetchone()[0]
        == 0
    )
    connection.close()

    transition_lines = (
        tmp_path / "m4d_transitions.jsonl"
    ).read_text(encoding="utf-8").splitlines()
    assert len(transition_lines) == 42
    assert all(json.loads(line)["validation_ok"] for line in transition_lines)
    assert (tmp_path / "m4d_failures.jsonl").read_text(encoding="utf-8") == ""
    for suffix in (
        "_refinement.sqlite",
        "_transitions.jsonl",
        "_failures.jsonl",
        "_rows.csv",
        "_metadata.json",
        "_summary.md",
    ):
        assert (tmp_path / f"m4d{suffix}").exists()
    assert metadata["output_bytes"] == sum(
        (tmp_path / f"m4d{suffix}").stat().st_size
        for suffix in (
            "_refinement.sqlite",
            "_transitions.jsonl",
            "_failures.jsonl",
            "_rows.csv",
        )
    )
    summary = (tmp_path / "m4d_summary.md").read_text(encoding="utf-8")
    assert "## Endpoint census" in summary
    assert "## Transition and common-refinement census" in summary
    assert "`mixed_split_merge`" in summary
    assert "integral adjacent-congruence fields" in summary
    assert "pin" not in summary.lower()
    assert metadata["executable_command"] in summary
    assert metadata["screen_launch_command"] in summary
    assert metadata["screen_status_command"] in summary
    assert metadata["log_tail_command"] in summary

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            input_m4b_database_path=m4b_database,
            input_m4b_metadata_path=m4b_metadata,
            input_m4c_database_path=m4c_database,
            input_m4c_metadata_path=m4c_metadata,
            rows=((5, 3),),
            output_prefix=output_prefix,
            checkpoint_every=5,
            progress_seconds=60,
            session_name="test-m4d",
            log_path=tmp_path / "m4d.log",
            command="test-m4d",
        )


@pytest.mark.parametrize("metadata_index", (1, 3), ids=("m4b", "m4c"))
def test_probe_binds_database_to_its_metadata_path(
    tmp_path: Path,
    row5_inputs: tuple[Path, Path, Path, Path],
    metadata_index: int,
) -> None:
    inputs = list(_copy_input_bundle(row5_inputs, tmp_path))
    metadata_path = inputs[metadata_index]
    payload = json.loads(metadata_path.read_text(encoding="utf-8"))
    payload["database_path"] = str(tmp_path / "different.sqlite")
    metadata_path.write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    output_prefix = tmp_path / "path-mismatch"
    with pytest.raises(ValueError, match="database path"):
        run_probe(**_m4d_kwargs(tuple(inputs), output_prefix=output_prefix))
    assert not output_prefix.with_name(
        output_prefix.name + "_refinement.sqlite"
    ).exists()


@pytest.mark.parametrize(
    "mutation",
    (
        """
        DELETE FROM validation_checks
        WHERE check_name = 'complete_induced_target_membership'
          AND row_id = (SELECT row_id FROM rows WHERE n = 5 AND u = 3)
        """,
        """
        UPDATE edit_attempts SET target_membership_missing = 1
        WHERE attempt_id = (SELECT MIN(attempt_id) FROM edit_attempts)
        """,
    ),
    ids=("missing-validation-row", "stored-missing-target"),
)
def test_probe_requires_complete_induced_target_membership(
    tmp_path: Path,
    row5_inputs: tuple[Path, Path, Path, Path],
    mutation: str,
) -> None:
    inputs = _copy_input_bundle(row5_inputs, tmp_path)
    _mutate_sqlite(inputs[2], mutation)
    with pytest.raises(ValueError, match="induced-target membership"):
        run_probe(
            **_m4d_kwargs(
                inputs,
                output_prefix=tmp_path / "target-contract",
            )
        )


def test_mid_transition_failure_rolls_back_sql_and_jsonl(
    tmp_path: Path,
    row5_inputs: tuple[Path, Path, Path, Path],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    original_append = m4d._append_transition_record

    def append_then_fail(handle, record: dict[str, object]) -> None:
        original_append(handle, record)
        raise RuntimeError("injected transition stream failure")

    monkeypatch.setattr(m4d, "_append_transition_record", append_then_fail)
    output_prefix = tmp_path / "rollback"
    with pytest.raises(
        RuntimeError,
        match="injected transition stream failure",
    ):
        run_probe(
            **_m4d_kwargs(row5_inputs, output_prefix=output_prefix)
        )

    database_path = tmp_path / "rollback_refinement.sqlite"
    connection = sqlite3.connect(
        database_path.resolve().as_uri() + "?mode=ro&immutable=1",
        uri=True,
    )
    connection.row_factory = sqlite3.Row
    assert connection.execute(
        "SELECT COUNT(*) FROM transitions"
    ).fetchone()[0] == 0
    assert connection.execute(
        "SELECT COUNT(*) FROM refinement_intervals"
    ).fetchone()[0] == 0
    assert connection.execute(
        "SELECT COUNT(*) FROM native_refinement_checks"
    ).fetchone()[0] == 0
    assert connection.execute(
        "SELECT COUNT(*) FROM failures"
    ).fetchone()[0] == 1
    checkpoint = connection.execute(
        "SELECT * FROM checkpoints WHERE checkpoint_id = 1"
    ).fetchone()
    assert checkpoint["transitions_processed"] == 0
    assert checkpoint["transition_stream_records"] == 0
    assert checkpoint["failures"] == 1
    assert checkpoint["failure_stream_records"] == 1
    connection.close()
    assert (tmp_path / "rollback_transitions.jsonl").read_text(
        encoding="utf-8"
    ) == ""
    failure_lines = (tmp_path / "rollback_failures.jsonl").read_text(
        encoding="utf-8"
    ).splitlines()
    assert len(failure_lines) == 1
    metadata = json.loads(
        (tmp_path / "rollback_metadata.json").read_text(encoding="utf-8")
    )
    assert metadata["status"] == "failed / partial"
    assert metadata["transitions_processed"] == 0
    assert metadata["transition_stream_records"] == 0
    assert metadata["failure_stream_records"] == 1


def test_sigint_is_deferred_across_the_committed_counter_boundary(
    tmp_path: Path,
    row5_inputs: tuple[Path, Path, Path, Path],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def request_sigint() -> None:
        signal.raise_signal(signal.SIGINT)

    monkeypatch.setattr(m4d, "_after_transition_commit", request_sigint)
    output_prefix = tmp_path / "sigint"
    with pytest.raises(m4d.ProbeSignalInterruption) as caught:
        run_probe(
            **_m4d_kwargs(row5_inputs, output_prefix=output_prefix)
        )
    assert caught.value.signum == signal.SIGINT
    assert caught.value.signal_name == "SIGINT"

    database_path = tmp_path / "sigint_refinement.sqlite"
    connection = sqlite3.connect(
        database_path.resolve().as_uri() + "?mode=ro&immutable=1",
        uri=True,
    )
    connection.row_factory = sqlite3.Row
    database_transitions = connection.execute(
        "SELECT COUNT(*) FROM transitions"
    ).fetchone()[0]
    database_failures = connection.execute(
        "SELECT COUNT(*) FROM failures"
    ).fetchone()[0]
    checkpoint = connection.execute(
        "SELECT * FROM checkpoints WHERE checkpoint_id = 1"
    ).fetchone()
    connection.close()
    transition_records = (
        tmp_path / "sigint_transitions.jsonl"
    ).read_text(encoding="utf-8").splitlines()
    failure_records = (
        tmp_path / "sigint_failures.jsonl"
    ).read_text(encoding="utf-8").splitlines()
    assert database_transitions == len(transition_records) == 1
    assert checkpoint["transitions_processed"] == 1
    assert checkpoint["transition_stream_records"] == 1
    assert database_failures == len(failure_records) == 1
    assert checkpoint["failures"] == 1
    assert checkpoint["failure_stream_records"] == 1
    metadata = json.loads(
        (tmp_path / "sigint_metadata.json").read_text(encoding="utf-8")
    )
    assert metadata["transition_stream_records"] == 1
    assert metadata["failure_stream_records"] == 1


@pytest.mark.parametrize(
    "mutation",
    (
        """
        UPDATE normalized_edges
        SET edited_phase = (edited_phase + 1) % 3
        WHERE edge_id = (SELECT MIN(edge_id) FROM normalized_edges)
        """,
        """
        UPDATE rooted_edges
        SET source_root_shift = source_root_shift + 1
        WHERE rooted_edge_id = (
            SELECT MIN(rooted_edge_id) FROM rooted_edges
        )
        """,
    ),
    ids=("normalized-semantics", "rooted-origin-link"),
)
def test_probe_rejects_m4c_edge_provenance_tampering(
    tmp_path: Path,
    row5_inputs: tuple[Path, Path, Path, Path],
    mutation: str,
) -> None:
    inputs = _copy_input_bundle(row5_inputs, tmp_path)
    _mutate_sqlite(inputs[2], mutation)
    output_prefix = tmp_path / "provenance"
    with pytest.raises(
        m4d.ProbeInvariantError,
        match="provenance reconstruction",
    ):
        run_probe(**_m4d_kwargs(inputs, output_prefix=output_prefix))

    database_path = tmp_path / "provenance_refinement.sqlite"
    connection = sqlite3.connect(
        database_path.resolve().as_uri() + "?mode=ro&immutable=1",
        uri=True,
    )
    connection.row_factory = sqlite3.Row
    database_count = connection.execute(
        "SELECT COUNT(*) FROM transitions"
    ).fetchone()[0]
    checkpoint = connection.execute(
        "SELECT * FROM checkpoints WHERE checkpoint_id = 1"
    ).fetchone()
    connection.close()
    stream_count = len(
        (tmp_path / "provenance_transitions.jsonl").read_text(
            encoding="utf-8"
        ).splitlines()
    )
    assert database_count == stream_count
    assert checkpoint["transitions_processed"] == stream_count
    assert checkpoint["transition_stream_records"] == stream_count


def test_probe_rejects_rows_outside_frozen_panel(tmp_path: Path) -> None:
    missing = tmp_path / "missing"
    with pytest.raises(ValueError, match="frozen"):
        run_probe(
            input_m4b_database_path=missing,
            input_m4b_metadata_path=missing,
            input_m4c_database_path=missing,
            input_m4c_metadata_path=missing,
            rows=((12, 7),),
            output_prefix=tmp_path / "out",
            checkpoint_every=5,
            progress_seconds=60,
            session_name="test",
            log_path=tmp_path / "test.log",
            command="test",
        )
