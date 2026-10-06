import itertools
import json
import sqlite3

import pytest

from tools.probe_ctf_cap_deletions import (
    INDEXING_MODE,
    RowSpec,
    _validate_input_metadata,
    analyze_deletion,
    analyze_node,
    cap_tree,
    delete_layers_in_order,
    delete_original_layers,
    diamond_endpoints,
    integral_criterion_annotation,
    run_probe,
)
from tools.probe_ctf_global_scale_wall import response_numerators

ROW_5_3 = RowSpec(
    input_row_id=1,
    n=5,
    u=3,
    denominator=5,
    increments=(0, 1, 1),
    weights=(9, 6, 8),
)

ROW_7_4 = RowSpec(
    input_row_id=2,
    n=7,
    u=4,
    denominator=47,
    increments=(0, 1, 1, 1),
    weights=(27, 18, 24, 32),
)


def test_cap_deletion_separates_indexed_edit_from_height_renormalization() -> None:
    deletion = analyze_deletion(ROW_5_3, (2, 0, 1), 1)

    assert deletion["indexing_mode"] == INDEXING_MODE
    assert deletion["indicator"] == (1, 0, 1)
    assert deletion["source"] == (1, 4, 2)
    assert deletion["cap_source"] == (1, 0, 2)
    assert deletion["fixed_height_source"] == (2, 4, 4)
    assert deletion["target_levels"] == (1, 0, 0)
    assert deletion["target_source"] == (1, 2, 2)
    assert deletion["fixed_height_source"] == tuple(
        2 * value for value in deletion["target_source"]
    )
    assert deletion["fixed_height_response_numerators"] == tuple(
        2 * value for value in deletion["target_response_numerators"]
    )
    assert deletion["gap_delta"] == tuple(
        right - left
        for left, right in zip(
            deletion["source_gaps"],
            deletion["target_gaps"],
            strict=True,
        )
    )
    assert deletion["validation_ok"]
    assert deletion["validation_failures"] == ()


def test_cap_tree_reindexes_exact_superlevels_and_top_partition_cases() -> None:
    unchanged = analyze_deletion(ROW_5_3, (2, 0, 1), 1)
    expanded = analyze_deletion(ROW_5_3, (2, 0, 1), 2)
    zero = analyze_deletion(ROW_5_3, (0, 0, 1), 1)

    assert unchanged["cap_tree_level_map"] == ((1, 2),)
    assert unchanged["top_edit_type"] == "top_partition_unchanged"
    assert unchanged["source_top_support"] == unchanged["target_top_support"] == (0,)

    assert expanded["cap_tree_level_map"] == ((1, 1),)
    assert expanded["top_edit_type"] == "top_layer_expansion"
    assert expanded["source_top_support"] == (0,)
    assert expanded["target_top_support"] == (0, 2)
    assert expanded["top_support_added"] == (2,)

    assert zero["top_edit_type"] == "height_zero_target"
    assert zero["target_levels"] == (0, 0, 0)
    assert zero["target_top_support"] == ()
    assert zero["target_top_entrances"] == ()
    assert zero["validation_ok"]

    tokens = cap_tree((3, 0, 1, 2))
    assert [token["level"] for token in tokens] == [1, 2, 3]
    assert all(
        token["parent"] is not None
        for token in tokens
        if token["level"] > 1
    )


def test_every_deletion_order_matches_the_closed_subset_endpoint() -> None:
    levels = (3, 0, 1, 2)
    selected_layers = (1, 2, 3)
    endpoint = delete_original_layers(levels, selected_layers)

    assert analyze_node(ROW_7_4, levels)["gaps"] == (3, 0, 0, 0)
    assert [token["level"] for token in cap_tree(levels)] == [1, 2, 3]
    assert endpoint == (0, 0, 0, 0)
    for order in itertools.permutations(selected_layers):
        assert delete_layers_in_order(levels, order) == endpoint

    for lower, upper in itertools.combinations(selected_layers, 2):
        diamond = diamond_endpoints(levels, lower, upper)
        assert (
            diamond["lower_first"]
            == diamond["upper_first"]
            == diamond["subset_formula"]
        )


def test_rational_class_and_integral_criterion_scope_are_exact() -> None:
    nonintegral = analyze_deletion(ROW_5_3, (0, 0, 1), 1)
    assert nonintegral["source_integral"] is False
    assert nonintegral["integral_criterion_scope"] == "not_applicable_nonintegral_source"
    assert nonintegral["integral_criterion_status"] == "N/A"
    assert nonintegral["target_class_residue"] == (
        nonintegral["source_class_residue"] + nonintegral["cap_class_residue"]
    ) * pow(2, -1, ROW_5_3.denominator) % ROW_5_3.denominator
    assert nonintegral["edge_charge_residue"] == (
        nonintegral["cap_class_residue"] - nonintegral["source_class_residue"]
    ) * pow(2, -1, ROW_5_3.denominator) % ROW_5_3.denominator

    integral_zero_cap = integral_criterion_annotation(
        denominator=5,
        source_response=(10, 20),
        cap_response=(10, 20),
        target_response=(10, 20),
        cap_class_residue=0,
    )
    assert integral_zero_cap == {
        "source_integral": True,
        "cap_character_zero": True,
        "xi_integral": True,
        "target_integral": True,
        "integral_criterion_scope": "applicable_integral_source",
        "integral_criterion_status": "verified",
    }

    integral_nonzero_cap = integral_criterion_annotation(
        denominator=5,
        source_response=(10, 20),
        cap_response=(2, 4),
        target_response=(6, 12),
        cap_class_residue=2,
    )
    assert integral_nonzero_cap["source_integral"]
    assert not integral_nonzero_cap["cap_character_zero"]
    assert not integral_nonzero_cap["xi_integral"]
    assert not integral_nonzero_cap["target_integral"]
    assert integral_nonzero_cap["integral_criterion_status"] == "verified"


def _create_m1_fixture(path, metadata_path) -> None:
    connection = sqlite3.connect(path)
    connection.executescript(
        """
        CREATE TABLE rows (
            row_id INTEGER PRIMARY KEY,
            n INTEGER NOT NULL,
            u INTEGER NOT NULL,
            denominator INTEGER NOT NULL,
            increments TEXT NOT NULL,
            weights TEXT NOT NULL
        );
        CREATE TABLE profiles (
            profile_id INTEGER PRIMARY KEY,
            row_id INTEGER NOT NULL,
            input_ordinal INTEGER,
            source TEXT NOT NULL,
            levels TEXT,
            height INTEGER,
            status TEXT NOT NULL,
            response_numerators TEXT,
            residue INTEGER
        );
        CREATE TABLE profile_memberships (
            profile_id INTEGER NOT NULL,
            universe TEXT NOT NULL
        );
        """
    )
    connection.execute(
        """
        INSERT INTO rows (
            row_id, n, u, denominator, increments, weights
        ) VALUES (1, 5, 3, 5, '[0,1,1]', '[9,6,8]')
        """
    )
    profiles = (
        (1, None, (2, 0, 1), (1, 4, 2), "complete"),
        (2, 7, (0, 0, 1), (2, 2, 1), "complete"),
        (3, None, (0, 0, 0), (1, 1, 1), "complete"),
    )
    for profile_id, ordinal, levels, source, status in profiles:
        node = analyze_node(ROW_5_3, levels)
        connection.execute(
            """
            INSERT INTO profiles (
                profile_id, row_id, input_ordinal, source, levels, height,
                status, response_numerators, residue
            ) VALUES (?, 1, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                profile_id,
                ordinal,
                json.dumps(source, separators=(",", ":")),
                json.dumps(levels, separators=(",", ":")),
                max(levels),
                status,
                json.dumps(
                    response_numerators(ROW_5_3.increments, source),
                    separators=(",", ":"),
                ),
                node["class_residue"],
            ),
        )
    connection.executemany(
        "INSERT INTO profile_memberships (profile_id, universe) VALUES (?, ?)",
        ((1, "U4"), (2, "U4"), (3, "U4")),
    )
    connection.commit()
    connection.close()
    metadata_path.write_text(
        json.dumps(
            {
                "status": "complete",
                "rows": [[5, 3]],
                "database_path": str(path),
                "profile_certificate_schema": "ctf-m1-vector-profile-v1",
            }
        ),
        encoding="utf-8",
    )


@pytest.mark.parametrize(
    ("metadata_update", "message"),
    (
        ({"status": "running / partial"}, "completed M1 metadata"),
        ({"rows": [[7, 4]]}, "requested M4b rows"),
        ({"database_path": "different.sqlite"}, "different state database"),
    ),
)
def test_m1_metadata_must_be_complete_cover_rows_and_match_database(
    tmp_path,
    metadata_update,
    message,
) -> None:
    input_database = tmp_path / "m1.sqlite"
    input_metadata = tmp_path / "m1_metadata.json"
    _create_m1_fixture(input_database, input_metadata)
    payload = json.loads(input_metadata.read_text(encoding="utf-8"))
    payload.update(metadata_update)
    input_metadata.write_text(json.dumps(payload), encoding="utf-8")

    with pytest.raises(ValueError, match=message):
        _validate_input_metadata(input_metadata, input_database, ((5, 3),))


def test_small_probe_streams_fixed_index_nodes_edges_and_diamonds(tmp_path) -> None:
    input_database = tmp_path / "m1.sqlite"
    input_metadata = tmp_path / "m1_metadata.json"
    _create_m1_fixture(input_database, input_metadata)
    output_prefix = tmp_path / "m4b"

    metadata = run_probe(
        input_database=input_database,
        input_metadata=input_metadata,
        rows=((5, 3),),
        output_prefix=output_prefix,
        checkpoint_every=2,
        progress_seconds=60,
        session_name="test-m4b",
        log_path=tmp_path / "m4b.log",
        command="test",
    )

    assert metadata["status"] == "complete"
    assert metadata["input_metadata"] == str(input_metadata)
    assert metadata["selected_roots"] == 2
    assert metadata["selected_roots_processed"] == 2
    assert metadata["expected_root_edges"] == metadata["root_edges"] == 3
    assert metadata["expected_diamonds"] == metadata["diamonds"] == 1
    assert metadata["validation_failures"] == 0

    output_database = tmp_path / "m4b_cap_deletions.sqlite"
    connection = sqlite3.connect(output_database)
    assert connection.execute("SELECT COUNT(*) FROM nodes").fetchone()[0] == 5
    assert connection.execute("SELECT COUNT(*) FROM edges").fetchone()[0] == 5
    assert connection.execute("SELECT COUNT(*) FROM diamonds").fetchone()[0] == 1
    assert connection.execute(
        "SELECT COUNT(*) FROM nodes WHERE provenance = 'derived_indexed_target_absent_from_m1'"
    ).fetchone()[0] == 2
    assert connection.execute(
        "SELECT COUNT(*) FROM edges WHERE integral_criterion_status = 'N/A'"
    ).fetchone()[0] == 5
    checkpoint = connection.execute(
        """
        SELECT status, selected_roots_processed, nodes, edges, diamonds, failures
        FROM checkpoints
        """
    ).fetchone()
    assert checkpoint == ("complete", 2, 5, 5, 1, 0)

    edge_payloads = [
        json.loads(row[0])
        for row in connection.execute("SELECT payload FROM edges ORDER BY edge_id")
    ]
    assert all(payload["indexing_mode"] == INDEXING_MODE for payload in edge_payloads)
    assert all(payload["validation_ok"] for payload in edge_payloads)
    diamond_payload = json.loads(
        connection.execute("SELECT payload FROM diamonds").fetchone()[0]
    )
    assert diamond_payload["lower_first"]["dynamic_thresholds"] == [1, 1]
    assert diamond_payload["upper_first"]["dynamic_thresholds"] == [2, 1]
    assert diamond_payload["validation_ok"]
    connection.close()

    edge_records = [
        json.loads(line)
        for line in (tmp_path / "m4b_edges.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    diamond_records = [
        json.loads(line)
        for line in (tmp_path / "m4b_diamonds.jsonl").read_text(encoding="utf-8").splitlines()
    ]
    assert len(edge_records) == 5
    assert len(diamond_records) == 1
    assert (tmp_path / "m4b_nodes.csv").stat().st_size > 0
    assert (tmp_path / "m4b_rows.csv").stat().st_size > 0
    assert (tmp_path / "m4b_failures.jsonl").read_text(encoding="utf-8") == ""

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            input_database=input_database,
            input_metadata=input_metadata,
            rows=((5, 3),),
            output_prefix=output_prefix,
            checkpoint_every=2,
            progress_seconds=60,
            session_name="test-m4b",
            log_path=tmp_path / "m4b.log",
            command="test",
        )
