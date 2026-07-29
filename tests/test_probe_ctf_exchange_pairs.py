import csv
import json
import sqlite3
from collections import Counter
from itertools import combinations

import pytest

from tools.probe_constrained_rho_floor_loss import mechanical_weights
from tools.probe_ctf_cap_towers import cap_residues
from tools.probe_ctf_exchange_pairs import parse_rows, run_probe

REAL_FIXTURE = (
    (58001, 27, 17, (0, 0, 0, 0, 0, 0, 1, 2, 2, 3, 3, 4, 2, 2, 2, 2, 2, 0)),
    (213948, 27, 17, (0, 0, 1, 1, 1, 1, 2, 3, 3, 2, 2, 3, 4, 3, 3, 3, 0, 0)),
    (295189, 27, 17, (0, 0, 1, 1, 2, 2, 2, 3, 3, 2, 2, 0, 1, 1, 2, 1, 0, 0)),
    (326892, 27, 17, (0, 0, 1, 1, 2, 2, 3, 4, 0, 0, 0, 1, 2, 2, 2, 0, 1, 0)),
    (1, 5, 3, (0, 0, 1, 0)),
    (7, 8, 5, (0, 0, 1, 0, 0, 0)),
)


def _write_fixture(path) -> None:
    fields = (
        "ordinal",
        "n",
        "u",
        "height",
        "bridge",
        "cap_residues",
        "proper_zero_depths",
        "cap_primitive",
        "full_zero",
    )
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for ordinal, n, u, bridge in REAL_FIXTURE:
            denominator = (1 << n) - 3**u
            residues = cap_residues(
                bridge,
                weights=mechanical_weights(u, n - u),
                denominator=denominator,
            )
            writer.writerow(
                {
                    "ordinal": ordinal,
                    "n": n,
                    "u": u,
                    "height": max(bridge),
                    "bridge": json.dumps(bridge, separators=(",", ":")),
                    "cap_residues": json.dumps(residues, separators=(",", ":")),
                    "proper_zero_depths": json.dumps(
                        tuple(index for index, residue in enumerate(residues[:-1]) if residue == 0),
                        separators=(",", ":"),
                    ),
                    "cap_primitive": int(all(residue != 0 for residue in residues[:-1])),
                    "full_zero": int(residues[-1] == 0),
                }
            )


def _write_e6_fixture(path) -> None:
    counts: Counter[tuple[int, int, int]] = Counter()
    for _, n, u, bridge in REAL_FIXTURE:
        denominator = (1 << n) - 3**u
        residue = cap_residues(
            bridge,
            weights=mechanical_weights(u, n - u),
            denominator=denominator,
        )[-1]
        counts[(n, u, residue)] += 1
    connection = sqlite3.connect(path)
    connection.execute(
        "CREATE TABLE classes (n INTEGER, u INTEGER, residue TEXT, count INTEGER)"
    )
    connection.executemany(
        "INSERT INTO classes VALUES (?, ?, ?, ?)",
        ((n, u, str(residue), count) for (n, u, residue), count in counts.items()),
    )
    connection.commit()
    connection.close()


def test_parse_rows_requires_complete_unique_row_keys() -> None:
    assert parse_rows("5:3,27:17") == ((5, 3), (27, 17))
    with pytest.raises(Exception, match="unique"):
        parse_rows("5:3,5:3")


def test_complete_size_four_pairs_controls_holonomy_and_checkpoints(tmp_path) -> None:
    input_path = tmp_path / "ctf_e1_fixture.csv"
    _write_fixture(input_path)
    e6_path = tmp_path / "e6.sqlite"
    _write_e6_fixture(e6_path)
    output_prefix = tmp_path / "m3"
    metadata = run_probe(
        input_path=input_path,
        output_prefix=output_prefix,
        rows=(),
        e6_database_path=e6_path,
        checkpoint_every=2,
        progress_seconds=3,
        session_name="pytest_m3",
        log_path=tmp_path / "m3.log",
        command="pytest synthetic M3 fixture",
    )

    pair_path = tmp_path / "m3_pairs.csv"
    with pair_path.open(newline="", encoding="utf-8") as handle:
        pairs = list(csv.DictReader(handle))
    assert len(pairs) == 6
    endpoint_pairs = {
        (int(row["endpoint1_ordinal"]), int(row["endpoint2_ordinal"]))
        for row in pairs
    }
    assert len(endpoint_pairs) == 6
    assert all(first != second for first, second in endpoint_pairs)
    expected_ordinals = sorted(
        (ordinal for ordinal, n, _, _ in REAL_FIXTURE if n == 27),
        key=lambda ordinal: next(
            (max(bridge), bridge, ordinal)
            for candidate, _, _, bridge in REAL_FIXTURE
            if candidate == ordinal
        ),
    )
    assert endpoint_pairs == set(combinations(expected_ordinals, 2))
    assert all(row["rational_contraction_valid"] == "1" for row in pairs)
    assert all(row["full_lap_holonomy_valid"] == "1" for row in pairs)
    assert all(row["full_lap_holonomy_lhs"] == row["full_lap_holonomy_rhs"] for row in pairs)
    assert all(row["integral_pin_status"].startswith("not_applicable") for row in pairs)
    assert {
        json.loads(row["endpoint1_modular_certificate"])["cycle_period"]
        for row in pairs
    } == {1_001_140}
    assert all(
        json.loads(row["signed_digit_debt_history"])["tail_shared_exactly"]
        for row in pairs
    )

    with (tmp_path / "m3_controls.csv").open(newline="", encoding="utf-8") as handle:
        controls = list(csv.DictReader(handle))
    assert len(controls) == 2
    assert {(int(row["n"]), int(row["u"])) for row in controls} == {(5, 3), (8, 5)}
    assert all(int(row["endpoint1_ordinal"]) == 0 for row in controls)
    assert all(row["full_lap_holonomy_valid"] == "1" for row in controls)

    assert metadata["status"] == "complete"
    assert metadata["vertices_indexed"] == 6
    assert metadata["expected_positive_pairs"] == 6
    assert metadata["written_positive_pairs"] == 6
    assert metadata["controls_checked"] == 3
    assert metadata["control_incidences"] == 2
    assert metadata["e6_check_status"] == "passed"
    assert metadata["duplicate_pairs"] == 0
    assert metadata["positive_self_pairs"] == 0

    connection = sqlite3.connect(tmp_path / "m3_members.sqlite")
    assert connection.execute("SELECT COUNT(*) FROM members").fetchone()[0] == 6
    assert connection.execute("SELECT COUNT(*) FROM emitted").fetchone()[0] == 8
    assert connection.execute("SELECT value FROM run_state WHERE key = 'status'").fetchone()[0] == "complete"
    connection.close()

    with (tmp_path / "m3_classes.csv").open(newline="", encoding="utf-8") as handle:
        class_rows = list(csv.DictReader(handle))
    size_four = [row for row in class_rows if int(row["positive_members"]) == 4]
    assert len(size_four) == 1
    assert int(size_four[0]["expected_positive_pairs"]) == 6
    assert int(size_four[0]["written_positive_pairs"]) == 6

    persisted_metadata = json.loads((tmp_path / "m3_metadata.json").read_text(encoding="utf-8"))
    assert persisted_metadata["status"] == "complete"
    assert persisted_metadata["written_positive_pairs"] == 6

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            input_path=input_path,
            output_prefix=output_prefix,
            rows=(),
            e6_database_path=None,
            checkpoint_every=2,
            progress_seconds=3,
            session_name="pytest_m3",
            log_path=tmp_path / "m3.log",
            command="pytest overwrite check",
        )
