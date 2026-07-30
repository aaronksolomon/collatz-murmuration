from __future__ import annotations

import hashlib
import json
import signal
import sqlite3
from pathlib import Path

import pytest

from tools import probe_ctf_rooted_edit_blocks as probe
from tools.probe_ctf_first_return_refinement import (
    RowSpec as ReturnRowSpec,
)
from tools.probe_ctf_first_return_refinement import (
    analyze_endpoint,
)
from tools.probe_ctf_root_phase_transport import (
    canonical_root,
    character_weights,
)


def _encoded(values) -> str:
    return json.dumps(tuple(values), separators=(",", ":"))


def _create_m4c(path: Path) -> list[dict[str, object]]:
    connection = sqlite3.connect(path)
    connection.executescript(
        """
        CREATE TABLE rows (
            row_id INTEGER PRIMARY KEY,
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            z INTEGER NOT NULL,
            denominator INTEGER NOT NULL,
            increments TEXT NOT NULL,
            weights TEXT NOT NULL
        );
        CREATE TABLE normalized_vertices (
            vertex_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            levels TEXT NOT NULL,
            height INTEGER NOT NULL
        );
        CREATE TABLE normalized_edges (
            edge_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            left_vertex_id INTEGER NOT NULL,
            right_vertex_id INTEGER NOT NULL,
            edited_phase INTEGER NOT NULL,
            sign_left_to_right INTEGER NOT NULL
        );
        CREATE TABLE rooted_vertices (
            root_vertex_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            levels TEXT NOT NULL,
            height INTEGER NOT NULL
        );
        CREATE TABLE root_origin_maps (
            normalized_vertex_id INTEGER PRIMARY KEY,
            root_vertex_id INTEGER NOT NULL,
            root_shift INTEGER NOT NULL,
            inverse_phase INTEGER NOT NULL
        );
        CREATE TABLE rooted_edges (
            rooted_edge_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            normalized_edge_id INTEGER NOT NULL,
            source_root_id INTEGER NOT NULL,
            target_root_id INTEGER NOT NULL,
            source_normalized_vertex_id INTEGER NOT NULL,
            target_normalized_vertex_id INTEGER NOT NULL,
            source_inverse_phase INTEGER NOT NULL,
            target_inverse_phase INTEGER NOT NULL,
            target_root_shift INTEGER NOT NULL,
            self_loop INTEGER NOT NULL,
            parallel_key TEXT NOT NULL,
            parallel_multiplicity INTEGER NOT NULL
        );
        """
    )
    specs = (
        (1, 5, 3, (0, 1, 1)),
        (2, 7, 4, (0, 1, 1, 1)),
        (3, 8, 5, (0, 1, 0, 1, 1)),
    )
    rows: list[dict[str, object]] = []
    for row_id, n, u, increments in specs:
        z = n - u
        denominator = 2**n - 3**u
        weights = character_weights(increments)
        source_levels = (0,) * u
        target_normalized = (1,) + (0,) * (u - 1)
        target_root = canonical_root(increments, target_normalized)
        source_normalized_id = 10 * row_id + 1
        target_normalized_id = 10 * row_id + 2
        source_root_id = 100 * row_id + 1
        target_root_id = source_root_id if target_root.rooted_levels == source_levels else 100 * row_id + 2
        edge_ids = tuple(
            1000 * row_id + occurrence_index
            for occurrence_index in range(
                1,
                probe.EXPECTED_ROOTED_COUNTS[(n, u)] + 1,
            )
        )
        connection.execute(
            "INSERT INTO rows VALUES (?, ?, ?, ?, ?, ?, ?)",
            (
                row_id,
                n,
                u,
                z,
                denominator,
                _encoded(increments),
                _encoded(weights),
            ),
        )
        connection.executemany(
            "INSERT INTO normalized_vertices VALUES (?, ?, ?, ?)",
            (
                (
                    source_normalized_id,
                    row_id,
                    _encoded(source_levels),
                    0,
                ),
                (
                    target_normalized_id,
                    row_id,
                    _encoded(target_normalized),
                    1,
                ),
            ),
        )
        connection.executemany(
            "INSERT INTO normalized_edges VALUES (?, ?, ?, ?, 0, 1)",
            (
                (
                    edge_id,
                    row_id,
                    source_normalized_id,
                    target_normalized_id,
                )
                for edge_id in edge_ids
            ),
        )
        connection.execute(
            "INSERT INTO rooted_vertices VALUES (?, ?, ?, ?)",
            (
                source_root_id,
                row_id,
                _encoded(source_levels),
                0,
            ),
        )
        if target_root_id != source_root_id:
            connection.execute(
                "INSERT INTO rooted_vertices VALUES (?, ?, ?, ?)",
                (
                    target_root_id,
                    row_id,
                    _encoded(target_root.rooted_levels),
                    max(target_root.rooted_levels),
                ),
            )
        connection.executemany(
            "INSERT INTO root_origin_maps VALUES (?, ?, ?, ?)",
            (
                (source_normalized_id, source_root_id, 0, 0),
                (
                    target_normalized_id,
                    target_root_id,
                    target_root.root_shift,
                    target_root.inverse_phase,
                ),
            ),
        )
        connection.executemany(
            """
            INSERT INTO rooted_edges VALUES (
                ?, ?, ?, ?, ?, ?, ?, 0, ?, ?, ?, ?, 1
            )
            """,
            (
                (
                    edge_id,
                    row_id,
                    edge_id,
                    source_root_id,
                    target_root_id,
                    source_normalized_id,
                    target_normalized_id,
                    target_root.inverse_phase,
                    target_root.root_shift,
                    int(source_root_id == target_root_id),
                    (f"{n}:{u}:{min(source_root_id, target_root_id)}:{max(source_root_id, target_root_id)}"),
                )
                for edge_id in edge_ids
            ),
        )
        rows.append(
            {
                "row_id": row_id,
                "n": n,
                "u": u,
                "z": z,
                "denominator": denominator,
                "increments": increments,
                "weights": weights,
                "edge_ids": edge_ids,
                "target_root_id": target_root_id,
                "target_rooted_levels": target_root.rooted_levels,
            }
        )
    connection.commit()
    connection.close()
    return rows


def _endpoint_schema(connection: sqlite3.Connection) -> None:
    connection.executescript(
        """
        CREATE TABLE rows (
            row_id INTEGER PRIMARY KEY,
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            m4c_row_id INTEGER NOT NULL
        );
        CREATE TABLE endpoints (
            endpoint_id INTEGER PRIMARY KEY,
            namespace TEXT NOT NULL,
            input_vertex_id INTEGER NOT NULL,
            levels TEXT NOT NULL,
            height INTEGER NOT NULL,
            return_scope TEXT NOT NULL,
            top_indicator TEXT,
            top_support TEXT,
            top_entrances TEXT,
            peeled_source TEXT,
            peeled_response_numerators TEXT,
            peel_sign_valid INTEGER,
            native_arc_count INTEGER NOT NULL,
            divided_product_numerator TEXT,
            divided_product_denominator TEXT,
            divided_closure_valid INTEGER,
            integral_scope TEXT NOT NULL,
            integral_peeled_state TEXT,
            integral_peeled_nonnegative INTEGER,
            proper_crt_status TEXT NOT NULL
        );
        CREATE TABLE transitions (
            transition_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            namespace TEXT NOT NULL,
            input_object_kind TEXT NOT NULL,
            input_transition_id INTEGER NOT NULL,
            transition_status TEXT NOT NULL,
            source_endpoint_id INTEGER NOT NULL,
            target_endpoint_id INTEGER NOT NULL,
            return_scope TEXT NOT NULL,
            validation_ok INTEGER NOT NULL
        );
        CREATE TABLE native_return_arcs (
            native_arc_id INTEGER PRIMARY KEY,
            endpoint_id INTEGER NOT NULL,
            arc_index INTEGER NOT NULL,
            start_phase INTEGER NOT NULL,
            stop_phase INTEGER NOT NULL,
            length INTEGER NOT NULL,
            phases TEXT NOT NULL,
            dyadic INTEGER NOT NULL,
            ternary INTEGER NOT NULL,
            dense_theta TEXT NOT NULL,
            dense_start_numerator TEXT NOT NULL,
            dense_stop_numerator TEXT NOT NULL,
            dense_contraction_lhs TEXT NOT NULL,
            dense_contraction_valid INTEGER NOT NULL,
            peeled_theta TEXT NOT NULL,
            peeled_start_numerator TEXT NOT NULL,
            peeled_stop_numerator TEXT NOT NULL,
            peeled_contraction_lhs TEXT NOT NULL,
            peeled_contraction_valid INTEGER NOT NULL,
            positive_rational_endpoints INTEGER NOT NULL,
            one_ninth_lower_bound_valid INTEGER NOT NULL,
            factor_numerator TEXT NOT NULL,
            factor_denominator TEXT NOT NULL,
            integral_adjacent_congruence_scope TEXT NOT NULL,
            integral_adjacent_start_state TEXT,
            integral_adjacent_stop_state TEXT,
            adjacent_congruence_left_valid INTEGER,
            adjacent_congruence_right_valid INTEGER,
            all_valid INTEGER NOT NULL
        );
        """
    )


def _create_m4d(path: Path, rows: list[dict[str, object]]) -> None:
    connection = sqlite3.connect(path)
    _endpoint_schema(connection)
    for row in rows:
        row_spec = ReturnRowSpec(
            row_id=int(row["row_id"]),
            n=int(row["n"]),
            u=int(row["u"]),
            denominator=int(row["denominator"]),
            increments=tuple(row["increments"]),
            weights=tuple(row["weights"]),
            m4b_row_id=0,
            m4c_row_id=int(row["row_id"]),
        )
        analysis = analyze_endpoint(row_spec, row["target_rooted_levels"])
        endpoint_id = 10000 + int(row["row_id"])
        connection.execute(
            "INSERT INTO rows VALUES (?, ?, ?, ?)",
            (
                row["row_id"],
                row["n"],
                row["u"],
                row["row_id"],
            ),
        )
        connection.execute(
            """
            INSERT INTO endpoints VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
            )
            """,
            (
                endpoint_id,
                probe.ROOTED_NAMESPACE,
                row["target_root_id"],
                _encoded(analysis["levels"]),
                analysis["height"],
                analysis["return_scope"],
                (_encoded(analysis["top_indicator"]) if analysis["top_indicator"] is not None else None),
                (_encoded(analysis["top_support"]) if analysis["top_indicator"] is not None else None),
                (_encoded(analysis["boundaries"]) if analysis["top_indicator"] is not None else None),
                (_encoded(analysis["peeled_source"]) if analysis["peeled_source"] is not None else None),
                (
                    _encoded(analysis["peeled_response_numerators"])
                    if analysis["peeled_response_numerators"] is not None
                    else None
                ),
                (int(analysis["peel_sign_valid"]) if analysis["peel_sign_valid"] is not None else None),
                len(analysis["arcs"]),
                (
                    str(analysis["divided_product_numerator"])
                    if analysis["divided_product_numerator"] is not None
                    else None
                ),
                (
                    str(analysis["divided_product_denominator"])
                    if analysis["divided_product_denominator"] is not None
                    else None
                ),
                (int(analysis["divided_closure_valid"]) if analysis["divided_closure_valid"] is not None else None),
                analysis["integral_scope"],
                (
                    _encoded(analysis["integral_peeled_state"])
                    if analysis["integral_peeled_state"] is not None
                    else None
                ),
                (
                    int(analysis["integral_peeled_nonnegative"])
                    if analysis["integral_peeled_nonnegative"] is not None
                    else None
                ),
                analysis["proper_crt_status"],
            ),
        )
        connection.executemany(
            """
            INSERT INTO transitions VALUES (
                ?, ?, ?, 'accepted_edge', ?, 'accepted', ?, ?,
                'N/A_height_zero_endpoint', 1
            )
            """,
            (
                (
                    edge_id,
                    row["row_id"],
                    probe.ROOTED_NAMESPACE,
                    edge_id,
                    endpoint_id,
                    endpoint_id,
                )
                for edge_id in row["edge_ids"]
            ),
        )
        for arc in analysis["arcs"]:
            connection.execute(
                """
                INSERT INTO native_return_arcs VALUES (
                    NULL, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?,
                    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1
                )
                """,
                (
                    endpoint_id,
                    arc["arc_index"],
                    arc["start"],
                    arc["stop"],
                    arc["length"],
                    _encoded(arc["phases"]),
                    arc["dyadic"],
                    arc["ternary"],
                    str(arc["dense_theta"]),
                    str(arc["dense_start_numerator"]),
                    str(arc["dense_stop_numerator"]),
                    str(arc["dense_contraction_lhs"]),
                    int(arc["dense_contraction_valid"]),
                    str(arc["peeled_theta"]),
                    str(arc["peeled_start_numerator"]),
                    str(arc["peeled_stop_numerator"]),
                    str(arc["peeled_contraction_lhs"]),
                    int(arc["peeled_contraction_valid"]),
                    int(arc["positive_rational_endpoints"]),
                    int(arc["one_ninth_lower_bound_valid"]),
                    str(arc["factor_numerator"]),
                    str(arc["factor_denominator"]),
                    arc["integral_adjacent_congruence_scope"],
                    (
                        str(arc["integral_adjacent_start_state"])
                        if arc["integral_adjacent_start_state"] is not None
                        else None
                    ),
                    (
                        str(arc["integral_adjacent_stop_state"])
                        if arc["integral_adjacent_stop_state"] is not None
                        else None
                    ),
                    (
                        int(arc["adjacent_congruence_left_valid"])
                        if arc["adjacent_congruence_left_valid"] is not None
                        else None
                    ),
                    (
                        int(arc["adjacent_congruence_right_valid"])
                        if arc["adjacent_congruence_right_valid"] is not None
                        else None
                    ),
                ),
            )
    connection.commit()
    connection.close()


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _fixture(tmp_path: Path) -> dict[str, Path]:
    m4c_database = tmp_path / "m4c.sqlite"
    m4d_database = tmp_path / "m4d.sqlite"
    m4c_metadata = tmp_path / "m4c.json"
    m4d_metadata = tmp_path / "m4d.json"
    rows = _create_m4c(m4c_database)
    _create_m4d(m4d_database, rows)
    m4c_payload = {
        "status": "complete",
        "schema_version": probe.M4C_SCHEMA,
        "database_path": str(m4c_database),
        "metadata_path": str(m4c_metadata),
        "rows": probe.DEFAULT_ROWS,
        "rooted_edges": probe.EXPECTED_ROOTED_TOTAL,
        "validation_failures": 0,
    }
    m4c_metadata.write_text(
        json.dumps(m4c_payload, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    m4d_payload = {
        "status": "complete",
        "schema_version": probe.M4D_SCHEMA,
        "database_path": str(m4d_database),
        "metadata_path": str(m4d_metadata),
        "input_m4c_database_path": str(m4c_database),
        "input_m4c_metadata_path": str(m4c_metadata),
        "input_m4c_database_sha256": _sha256(m4c_database),
        "input_m4c_metadata_sha256": _sha256(m4c_metadata),
        "rows": probe.DEFAULT_ROWS,
        "rooted_transitions": probe.EXPECTED_ROOTED_TOTAL,
        "validation_failures": 0,
    }
    m4d_metadata.write_text(
        json.dumps(m4d_payload, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    return {
        "m4c_database": m4c_database,
        "m4c_metadata": m4c_metadata,
        "m4d_database": m4d_database,
        "m4d_metadata": m4d_metadata,
    }


def _invoke(
    inputs: dict[str, Path],
    output_prefix: Path,
    *,
    session_name: str = "test-rooted-blocks",
) -> dict[str, object]:
    return probe.run_probe(
        input_m4c_database=inputs["m4c_database"],
        input_m4c_metadata=inputs["m4c_metadata"],
        input_m4d_database=inputs["m4d_database"],
        input_m4d_metadata=inputs["m4d_metadata"],
        rows=probe.DEFAULT_ROWS,
        output_prefix=output_prefix,
        checkpoint_every=1,
        progress_seconds=60,
        session_name=session_name,
        log_path=output_prefix.with_suffix(".log"),
    )


def _run(tmp_path: Path, monkeypatch: pytest.MonkeyPatch | None = None):
    inputs = _fixture(tmp_path)
    output_prefix = tmp_path / "blocks"
    if monkeypatch is not None:
        database_path = tmp_path / "blocks_blocks.sqlite"
        barrier_edges: list[int] = []

        def barrier() -> None:
            connection = sqlite3.connect(database_path)
            prediction = connection.execute(
                """
                SELECT rooted_edge_id, truth_joined
                FROM structural_predictions
                ORDER BY prediction_id DESC LIMIT 1
                """
            ).fetchone()
            assert prediction is not None
            assert prediction[1] == 0
            assert (
                connection.execute(
                    """
                    SELECT COUNT(*) FROM truth_comparisons
                    WHERE rooted_edge_id = ?
                    """,
                    (prediction[0],),
                ).fetchone()[0]
                == 0
            )
            barrier_edges.append(int(prediction[0]))
            connection.close()

        monkeypatch.setattr(probe, "_after_structural_barrier", barrier)
    else:
        barrier_edges = []
    metadata = _invoke(inputs, output_prefix)
    return metadata, output_prefix, barrier_edges, inputs


def test_prefix_extrema_monoid_is_associative_and_left_tied() -> None:
    words = ((1, -1), (0, 2, -2), (-1, 3, -2))
    summaries = [probe.summarize(word) for word in words]
    assert probe.combine(
        probe.combine(summaries[0], summaries[1]),
        summaries[2],
    ) == probe.combine(
        summaries[0],
        probe.combine(summaries[1], summaries[2]),
    )
    assert probe.combine(*summaries[:2]) == probe.summarize(words[0] + words[1])
    tied = probe.summarize((1, -1, 1, -1))
    assert tied.high == 1
    assert tied.arg_high == 1


def test_wrap_edit_uses_exact_orientation_and_root() -> None:
    row = probe.RowContext(
        row_id=1,
        n=5,
        u=3,
        z=2,
        denominator=5,
        increments=(0, 1, 1),
        weights=character_weights((0, 1, 1)),
    )
    occurrence = probe.SourceOccurrence(
        rooted_edge_id=1,
        row=row,
        source_root_id=1,
        source_normalized_vertex_id=1,
        source_inverse_phase=0,
        source_rooted_levels=(0, 0, 0),
        edited_phase=0,
        sign=1,
    )
    prediction = probe.decode_structural(occurrence, probe.BlockStore())
    assert prediction.target_normalized_gap == (1, 1, 0)
    assert prediction.target_normalized_levels == (1, 0, 0)
    expected = canonical_root(row.increments, (1, 0, 0))
    assert prediction.target_root_shift == expected.root_shift
    assert prediction.target_inverse_phase == expected.inverse_phase
    assert prediction.target_rooted_levels == expected.rooted_levels


def test_end_to_end_freezes_before_row8_and_barrier_precedes_truth(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    metadata, prefix, barrier_edges, _inputs = _run(tmp_path, monkeypatch)
    assert metadata["status"] == "complete"
    assert metadata["evidence_status"] == "hierarchical_recomputation_baseline"
    assert len(barrier_edges) == probe.EXPECTED_ROOTED_TOTAL
    assert metadata["comparison_records"] == probe.EXPECTED_ROOTED_TOTAL
    assert metadata["failure_records"] == 0
    database = sqlite3.connect(prefix.with_name(prefix.name + "_blocks.sqlite"))
    assert (
        database.execute("SELECT COUNT(*) FROM truth_comparisons WHERE exact = 1").fetchone()[0]
        == probe.EXPECTED_ROOTED_TOTAL
    )
    freeze = database.execute(
        """
        SELECT after_row, before_row, dictionary_sha256,
               codec_header_sha256, codec_header_bytes
        FROM freeze_events
        """
    ).fetchone()
    assert freeze[:2] == ("7:4", "8:5")
    assert freeze[2] == metadata["dictionary_sha256"]
    assert freeze[3] == metadata["codec_header_sha256"]
    assert freeze[4] == metadata["codec_header_bytes"]
    row8_prediction = database.execute(
        """
        SELECT sp.prediction_id
        FROM structural_predictions AS sp
        JOIN rows AS r USING(row_id)
        WHERE r.n=8 AND r.u=5
        """
    ).fetchone()[0]
    assert row8_prediction == 36
    database.close()
    structural_records = [
        json.loads(line)
        for line in prefix.with_name(prefix.name + "_structural.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    freeze_index = next(
        index for index, record in enumerate(structural_records) if record["record_type"] == "dictionary_freeze"
    )
    freeze_record = structural_records[freeze_index]
    assert freeze_record["codec_header_sha256"] == metadata["codec_header_sha256"]
    assert freeze_record["codec_header_bytes"] == metadata["codec_header_bytes"]
    assert "opcode_sha256" not in freeze_record
    assert "opcode_bytes" not in freeze_record
    row8_index = next(index for index, record in enumerate(structural_records) if record.get("n") == 8)
    assert freeze_index < row8_index
    assert all(
        not record.get("target_fields_read", False)
        for record in structural_records
        if record["record_type"] == "structural_barrier"
    )
    comparison_records = [
        json.loads(line)
        for line in prefix.with_name(prefix.name + "_comparisons.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert all(record["fallback_bytes"] == 0 for record in comparison_records)
    assert all(record["fallback_sha256"] == "" for record in comparison_records)
    assert all(record["prospective_fallback_bytes"] > 0 for record in comparison_records)
    assert all(record["prospective_fallback_sha256"] for record in comparison_records)
    compressed_path = Path(metadata["compressed_stream_path"])
    raw_path = Path(metadata["raw_stream_path"])
    dictionary_path = Path(metadata["dictionary_path"])
    assert compressed_path.stat().st_size == metadata["compressed_stream_bytes"]
    assert raw_path.stat().st_size == metadata["raw_stream_bytes"]
    assert dictionary_path.stat().st_size == metadata["dictionary_bytes"]
    assert _sha256(compressed_path) == metadata["compressed_stream_sha256"]
    assert _sha256(raw_path) == metadata["raw_stream_sha256"]
    assert _sha256(dictionary_path) == metadata["dictionary_sha256"]
    compressed_frames = probe._framed_stream(compressed_path)
    assert compressed_frames[0][3]["record_type"] == "codec_header"
    root_references = [frame for frame in compressed_frames if frame[3]["record_type"] == "target_root_reference"]
    assert len(root_references) == probe.EXPECTED_ROOTED_TOTAL
    assert all(frame[1] > 32 for frame in root_references)
    assert len(probe._framed_stream(raw_path)) == probe.EXPECTED_ROOTED_TOTAL
    summary = Path(metadata["summary_path"]).read_text(encoding="utf-8")
    for expected_text in (
        "calibration-5-3__7-4",
        "Target-specific cross-occurrence reuse",
        "compressed stream",
        "raw stream",
        "dependency-manifest SHA-256",
        "detached launch",
        "SQLite checkpoint table",
    ):
        assert expected_text in summary
    assert metadata["status"] == "complete"
    assert metadata["output_sqlite_quick_check"] == "ok"
    assert metadata["input_rooted_occurrences"]["per_row"] == {
        "5:3": 6,
        "7:4": 29,
        "8:5": 58,
    }
    finalized_database = sqlite3.connect(prefix.with_name(prefix.name + "_blocks.sqlite"))
    checkpoint_status = finalized_database.execute("SELECT status FROM checkpoints").fetchone()[0]
    finalized_database.close()
    assert checkpoint_status == "finalizing"


def test_overwrite_guard_preserves_completed_artifacts(tmp_path: Path) -> None:
    metadata, prefix, _barriers, inputs = _run(tmp_path)
    assert metadata["status"] == "complete"
    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        probe.run_probe(
            input_m4c_database=inputs["m4c_database"],
            input_m4c_metadata=inputs["m4c_metadata"],
            input_m4d_database=inputs["m4d_database"],
            input_m4d_metadata=inputs["m4d_metadata"],
            rows=probe.DEFAULT_ROWS,
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=60,
            session_name="test-rooted-blocks",
            log_path=tmp_path / "blocks.log",
        )


def test_rows_must_match_preregistered_order_exactly(tmp_path: Path) -> None:
    inputs = _fixture(tmp_path)
    with pytest.raises(ValueError, match="exact order"):
        probe.run_probe(
            input_m4c_database=inputs["m4c_database"],
            input_m4c_metadata=inputs["m4c_metadata"],
            input_m4d_database=inputs["m4d_database"],
            input_m4d_metadata=inputs["m4d_metadata"],
            rows=((7, 4), (5, 3), (8, 5)),
            output_prefix=tmp_path / "wrong-order",
            checkpoint_every=1,
            progress_seconds=60,
            session_name="wrong-order",
            log_path=tmp_path / "wrong-order.log",
        )


def test_dependency_manifest_locks_full_sources_and_proof() -> None:
    manifest = probe._dependency_manifest()
    expected_files = {
        "rooted_edit_block_tool",
        "first_return_analyzer",
        "root_phase_transport",
        "mechanical_increments",
        "mechanical_weights",
        "proof_audit",
    }
    assert set(manifest["files"]) == expected_files
    assert {
        "decode_structural",
        "analyze_endpoint",
        "canonical_root",
        "mechanical_increments",
        "mechanical_weights",
    } <= set(manifest["functions"])
    for name in (
        "summarize",
        "combine",
        "BlockStore",
        "mechanical_gap",
        "normalized_levels_from_gap",
        "decode_structural",
    ):
        assert manifest["functions"][name]["module"] == "tools.probe_ctf_rooted_edit_blocks"
    for record in manifest["files"].values():
        path = Path(record["path"])
        assert path.is_file()
        assert record["sha256"] == _sha256(path)
        assert record["bytes"] == path.stat().st_size
    payload = {
        "manifest_version": manifest["manifest_version"],
        "files": manifest["files"],
        "functions": manifest["functions"],
    }
    assert manifest["manifest_sha256"] == probe.payload_sha256(payload)


@pytest.mark.parametrize(
    (
        "n",
        "u",
        "z",
        "denominator",
        "increments",
        "weights",
    ),
    (
        (
            5,
            3,
            2,
            0,
            (0, 1, 1),
            character_weights((0, 1, 1)),
        ),
        (
            5,
            3,
            2,
            5,
            (1, 0, 1),
            character_weights((0, 1, 1)),
        ),
        (
            10,
            6,
            4,
            (1 << 10) - 3**6,
            probe.mechanical_increments(6, 4),
            probe.mechanical_weights(6, 4),
        ),
    ),
)
def test_row_scope_rejects_nonpositive_nonmechanical_or_noncoprime(
    n: int,
    u: int,
    z: int,
    denominator: int,
    increments: tuple[int, ...],
    weights: tuple[int, ...],
) -> None:
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.execute(
        """
        CREATE TABLE rows (
            row_id INTEGER PRIMARY KEY,
            n INTEGER,
            u INTEGER,
            z INTEGER,
            denominator INTEGER,
            increments TEXT,
            weights TEXT
        )
        """
    )
    connection.execute(
        "INSERT INTO rows VALUES (1, ?, ?, ?, ?, ?, ?)",
        (
            n,
            u,
            z,
            denominator,
            _encoded(increments),
            _encoded(weights),
        ),
    )
    with pytest.raises(
        probe.ProbeInvariantError,
        match="coprime mechanical positive-D",
    ):
        probe._load_rows(connection, ((n, u),))
    connection.close()


def test_input_occurrence_and_metadata_counts_are_fatal(
    tmp_path: Path,
) -> None:
    metadata_dir = tmp_path / "metadata"
    metadata_dir.mkdir()
    metadata_inputs = _fixture(metadata_dir)
    metadata_payload = json.loads(metadata_inputs["m4c_metadata"].read_text(encoding="utf-8"))
    metadata_payload["rooted_edges"] = probe.EXPECTED_ROOTED_TOTAL - 1
    metadata_inputs["m4c_metadata"].write_text(
        json.dumps(metadata_payload, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="rooted_edges"):
        _invoke(metadata_inputs, metadata_dir / "out")

    occurrence_dir = tmp_path / "occurrence"
    occurrence_dir.mkdir()
    occurrence_inputs = _fixture(occurrence_dir)
    connection = sqlite3.connect(occurrence_inputs["m4d_database"])
    connection.execute("DELETE FROM transitions WHERE transition_id = (SELECT MAX(transition_id) FROM transitions)")
    connection.commit()
    connection.close()
    with pytest.raises(
        probe.ProbeInvariantError,
        match="one-to-one",
    ):
        _invoke(occurrence_inputs, occurrence_dir / "out")


def test_calibration_dictionary_is_independent_of_return_truth(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    exact_dir = tmp_path / "exact"
    exact_dir.mkdir()
    exact_metadata, _prefix, _barriers, _inputs = _run(exact_dir)

    mismatch_dir = tmp_path / "return-mismatch"
    mismatch_dir.mkdir()
    mismatch_inputs = _fixture(mismatch_dir)
    original_compare = probe.compare_after_barrier

    def return_mismatch(**kwargs):
        comparison = dict(original_compare(**kwargs))
        checks = dict(comparison["checks"])
        checks["m4d_return"] = False
        comparison.update(
            {
                "checks": checks,
                "return_exact": False,
                "exact": False,
            }
        )
        return comparison

    monkeypatch.setattr(probe, "compare_after_barrier", return_mismatch)
    mismatch_metadata = _invoke(
        mismatch_inputs,
        mismatch_dir / "blocks",
    )
    assert mismatch_metadata["status"] == "complete"
    assert mismatch_metadata["failure_records"] == probe.EXPECTED_ROOTED_TOTAL
    assert mismatch_metadata["dictionary_sha256"] == exact_metadata["dictionary_sha256"]
    assert mismatch_metadata["dictionary_node_count"] == exact_metadata["dictionary_node_count"]
    assert mismatch_metadata["metrics"]["calibration"]["false_reconstructions"] == sum(
        probe.EXPECTED_ROOTED_COUNTS[key] for key in probe.CALIBRATION_ROWS
    )
    mismatch_comparisons = [
        json.loads(line)
        for line in (mismatch_dir / "blocks_comparisons.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert all(record["fallback_bytes"] > 0 for record in mismatch_comparisons)
    assert all(record["fallback_bytes"] == record["prospective_fallback_bytes"] for record in mismatch_comparisons)
    assert all(record["fallback_sha256"] == record["prospective_fallback_sha256"] for record in mismatch_comparisons)


def test_structural_falsification_is_persisted_then_fatal(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    inputs = _fixture(tmp_path)
    original_compare = probe.compare_after_barrier

    def structural_mismatch(**kwargs):
        comparison = dict(original_compare(**kwargs))
        checks = dict(comparison["checks"])
        checks["normalized_levels"] = False
        comparison.update(
            {
                "checks": checks,
                "structural_exact": False,
                "exact": False,
            }
        )
        return comparison

    monkeypatch.setattr(
        probe,
        "compare_after_barrier",
        structural_mismatch,
    )
    output_prefix = tmp_path / "structural-false"
    with pytest.raises(
        probe.ProbeInvariantError,
        match="fatal preregistered",
    ):
        _invoke(inputs, output_prefix)
    metadata = json.loads(output_prefix.with_name(output_prefix.name + "_metadata.json").read_text(encoding="utf-8"))
    assert metadata["status"] == "failed"
    database = sqlite3.connect(output_prefix.with_name(output_prefix.name + "_blocks.sqlite"))
    assert database.execute("SELECT COUNT(*) FROM truth_comparisons").fetchone()[0] == 1
    assert database.execute("SELECT kind FROM failures").fetchone()[0] == "structural_falsification"
    database.close()


def test_target_specific_reuse_excludes_source_and_within_tree() -> None:
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row
    connection.executescript(
        """
        CREATE TABLE block_nodes (
            digest TEXT PRIMARY KEY,
            kind TEXT,
            length INTEGER,
            byte_count INTEGER
        );
        CREATE TABLE structural_predictions (
            rooted_edge_id INTEGER PRIMARY KEY,
            row_id INTEGER
        );
        CREATE TABLE occurrence_nodes (
            rooted_edge_id INTEGER,
            node_digest TEXT,
            role TEXT,
            reference_count INTEGER,
            source_shared INTEGER
        );
        """
    )
    connection.executemany(
        "INSERT INTO block_nodes VALUES (?, ?, ?, ?)",
        (
            ("a", "branch", 2, 100),
            ("b", "leaf", 1, 20),
            ("c", "branch", 3, 120),
            ("d", "branch", 2, 90),
        ),
    )
    connection.executemany(
        "INSERT INTO structural_predictions VALUES (?, 1)",
        ((1,), (2,)),
    )
    connection.executemany(
        "INSERT INTO occurrence_nodes VALUES (?, ?, 'target', ?, ?)",
        (
            (1, "a", 3, 0),
            (2, "a", 1, 0),
            (1, "b", 5, 0),
            (1, "c", 1, 1),
            (2, "c", 1, 1),
            (1, "d", 1, 0),
            (2, "d", 1, 1),
        ),
    )
    reuse = probe._target_specific_cross_occurrence_reuse(
        connection,
        row_ids=(1,),
    )
    branch_two = next(
        record
        for record in reuse["by_kind_and_block_length"]
        if record["kind"] == "branch" and record["block_length"] == 2
    )
    assert branch_two == {
        "kind": "branch",
        "block_length": 2,
        "unique_nodes": 2,
        "cross_occurrence_uses": 3,
        "cross_occurrence_reused_nodes": 1,
        "cross_occurrence_reuse_excess": 1,
        "cross_occurrence_reuse_bytes": 100,
    }
    assert all(record["block_length"] != 3 for record in reuse["by_kind_and_block_length"])
    connection.close()


def test_summary_failure_never_publishes_complete_status(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    inputs = _fixture(tmp_path)

    def fail_summary(_path: Path, _text: str) -> None:
        raise OSError("injected summary failure")

    monkeypatch.setattr(probe, "_write_text_atomic", fail_summary)
    output_prefix = tmp_path / "finalization"
    with pytest.raises(OSError, match="injected summary failure"):
        _invoke(inputs, output_prefix)
    metadata = json.loads(output_prefix.with_name(output_prefix.name + "_metadata.json").read_text(encoding="utf-8"))
    assert metadata["status"] == "failed_finalization"
    assert metadata["checkpoint_label"] == "failed-finalization"
    database = sqlite3.connect(output_prefix.with_name(output_prefix.name + "_blocks.sqlite"))
    assert database.execute("SELECT status FROM checkpoints").fetchone()[0] == "finalizing"
    database.close()


def test_signal_after_barrier_leaves_pending_structural_record(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    inputs = _fixture(tmp_path)
    output_prefix = tmp_path / "signal"
    called = False

    def interrupt_after_barrier() -> None:
        nonlocal called
        if not called:
            called = True
            signal.raise_signal(signal.SIGINT)

    monkeypatch.setattr(
        probe,
        "_after_structural_barrier",
        interrupt_after_barrier,
    )
    with pytest.raises(probe.ProbeSignalInterruption) as caught:
        probe.run_probe(
            input_m4c_database=inputs["m4c_database"],
            input_m4c_metadata=inputs["m4c_metadata"],
            input_m4d_database=inputs["m4d_database"],
            input_m4d_metadata=inputs["m4d_metadata"],
            rows=probe.DEFAULT_ROWS,
            output_prefix=output_prefix,
            checkpoint_every=10,
            progress_seconds=60,
            session_name="test-rooted-block-signal",
            log_path=tmp_path / "signal.log",
        )
    assert caught.value.signum == signal.SIGINT
    database = sqlite3.connect(output_prefix.with_name(output_prefix.name + "_blocks.sqlite"))
    checkpoint = database.execute(
        "SELECT status, structural_records, comparison_records, pending_truth_records FROM checkpoints"
    ).fetchone()
    assert checkpoint == ("interrupted", 1, 0, 1)
    database.close()
    metadata = json.loads(output_prefix.with_name(output_prefix.name + "_metadata.json").read_text(encoding="utf-8"))
    assert metadata["status"] == "interrupted"


def test_authoritative_source_roots_are_canonical_when_available() -> None:
    database_path = Path("working_data/cap_tower_first_return/ctf_m4c_cell_edit_charge_pilot_v2_20260728_graphs.sqlite")
    if not database_path.exists():
        pytest.skip("authoritative local M4c artifact is unavailable")
    connection = sqlite3.connect(
        database_path.resolve().as_uri() + "?mode=ro&immutable=1",
        uri=True,
    )
    connection.row_factory = sqlite3.Row
    records = tuple(
        connection.execute(
            """
            SELECT re.rooted_edge_id, r.n, r.u, r.z, r.denominator,
                   r.increments, r.weights, re.source_root_id,
                   re.source_normalized_vertex_id,
                   re.source_inverse_phase, rv.levels,
                   ne.edited_phase, ne.sign_left_to_right
            FROM rooted_edges AS re
            JOIN rows AS r ON r.row_id = re.row_id
            JOIN rooted_vertices AS rv
              ON rv.root_vertex_id = re.source_root_id
            JOIN normalized_edges AS ne
              ON ne.edge_id = re.normalized_edge_id
            ORDER BY re.rooted_edge_id
            """
        )
    )
    assert len(records) == 93
    store = probe.BlockStore()
    for record in records:
        row = probe.RowContext(
            row_id=0,
            n=int(record["n"]),
            u=int(record["u"]),
            z=int(record["z"]),
            denominator=int(record["denominator"]),
            increments=tuple(json.loads(record["increments"])),
            weights=tuple(json.loads(record["weights"])),
        )
        occurrence = probe.SourceOccurrence(
            rooted_edge_id=int(record["rooted_edge_id"]),
            row=row,
            source_root_id=int(record["source_root_id"]),
            source_normalized_vertex_id=int(record["source_normalized_vertex_id"]),
            source_inverse_phase=int(record["source_inverse_phase"]),
            source_rooted_levels=tuple(json.loads(record["levels"])),
            edited_phase=int(record["edited_phase"]),
            sign=int(record["sign_left_to_right"]),
        )
        prediction = probe.decode_structural(occurrence, store)
        assert probe.summarize(tuple(row.u * gap - row.z for gap in prediction.source_rooted_gap)).arg_high == 0
    connection.close()


def test_authoritative_provenance_contract_when_available() -> None:
    base = Path("working_data/cap_tower_first_return")
    paths = {
        "m4c_database": base / "ctf_m4c_cell_edit_charge_pilot_v2_20260728_graphs.sqlite",
        "m4c_metadata": base / "ctf_m4c_cell_edit_charge_pilot_v2_20260728_metadata.json",
        "m4d_database": base / "ctf_m4d_first_return_refinement_pilot_20260728_refinement.sqlite",
        "m4d_metadata": base / "ctf_m4d_first_return_refinement_pilot_20260728_metadata.json",
    }
    if not all(path.exists() for path in paths.values()):
        pytest.skip("authoritative local M4c/M4d artifacts are unavailable")
    m4c, m4d, _m4c_metadata, _m4d_metadata, assertions = probe._load_inputs(
        m4c_database_path=paths["m4c_database"],
        m4c_metadata_path=paths["m4c_metadata"],
        m4d_database_path=paths["m4d_database"],
        m4d_metadata_path=paths["m4d_metadata"],
        rows=probe.DEFAULT_ROWS,
    )
    try:
        assert assertions["input_sqlite_quick_check"] == {
            "m4c": "ok",
            "m4d": "ok",
        }
        assert assertions["input_rooted_occurrences"] == {
            "m4c_m4d_one_to_one": True,
            "total": 93,
            "per_row": {"5:3": 6, "7:4": 29, "8:5": 58},
        }
    finally:
        m4c.close()
        m4d.close()


def test_authoritative_predictions_match_all_truth_when_available() -> None:
    m4c_path = Path("working_data/cap_tower_first_return/ctf_m4c_cell_edit_charge_pilot_v2_20260728_graphs.sqlite")
    m4d_path = Path(
        "working_data/cap_tower_first_return/ctf_m4d_first_return_refinement_pilot_20260728_refinement.sqlite"
    )
    if not m4c_path.exists() or not m4d_path.exists():
        pytest.skip("authoritative local M4c/M4d artifacts are unavailable")
    m4c = probe._open_readonly(m4c_path)
    m4d = probe._open_readonly(m4d_path)
    try:
        rows = probe._load_rows(m4c, probe.DEFAULT_ROWS)
        store = probe.BlockStore()
        comparisons = []
        for row in sorted(
            rows.values(),
            key=lambda candidate: probe.DEFAULT_ROWS.index(candidate.key),
        ):
            for occurrence in probe._source_occurrences(m4c, row):
                prediction = probe.decode_structural(occurrence, store)
                comparisons.append(
                    probe.compare_after_barrier(
                        m4c=m4c,
                        m4d=m4d,
                        prediction=prediction,
                    )
                )
        assert len(comparisons) == 93
        assert all(comparison["exact"] for comparison in comparisons)
        assert all(comparison["checks"]["top_indicator"] for comparison in comparisons)
    finally:
        m4c.close()
        m4d.close()
