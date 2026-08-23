from __future__ import annotations

import csv
import hashlib
import io
import json
from dataclasses import asdict
from pathlib import Path

import pytest

from tools.probe_eis_pareto_frontier import coordinates_from_record
from tools.probe_eis_replica_sync import (
    cyclic_support_runs,
    least_period,
    longest_cyclic_run,
    output_paths,
    pair_signature,
    roots_from_atlas,
    run_probe,
)


def _atlas_record(
    necklace: str,
    numerators: tuple[int, ...],
    multiplicities: tuple[int, ...],
    critical_reuse: dict[str, int],
) -> dict[str, object]:
    residues = tuple(value % 13 for value in numerators)
    critical = tuple((10, 5, 3, (index + 1) % 13, (index + 2) % 13) for index in range(8))
    return {
        "n": 8,
        "u": 5,
        "z": 3,
        "D": 13,
        "necklace": necklace,
        "gcd_D_rho": 1,
        "target_cofactor": 13,
        "rho": numerators,
        "residue": residues,
        "fiber_multiplicity": multiplicities,
        "critical": critical,
        "critical_reuse": critical_reuse,
    }


def _write_jsonl(path: Path, records: tuple[dict[str, object], ...]) -> tuple[str, int]:
    content = "".join(json.dumps(record, separators=(",", ":"), sort_keys=True) + "\n" for record in records)
    path.write_text(content, encoding="utf-8")
    return hashlib.sha256(content.encode()).hexdigest(), len(records)


def test_cyclic_signature_helpers_are_exact_and_symmetric() -> None:
    assert longest_cyclic_run((True, True, False, True), True) == 3
    assert longest_cyclic_run((False, False, False), False) == 3
    assert cyclic_support_runs((True, True, False, True)) == 1
    assert cyclic_support_runs((True, False, True, False)) == 2
    assert least_period((1, 0, 1, 0)) == 2
    assert least_period((1, 0, -1, 0)) == 4

    first = _atlas_record(
        "00011111",
        tuple(range(1, 9)),
        (2, 1, 1, 1, 1, 1, 1, 1),
        {"10:5": 8},
    )
    second = _atlas_record(
        "00101111",
        (14, 9, 10, 11, 12, 22, 23, 24),
        (2, 2, 2, 2, 1, 2, 2, 2),
        {"10:5": 8},
    )
    left = roots_from_atlas(first)[0]
    right = roots_from_atlas(second)[0]
    signature = pair_signature(left, right, 1)
    reverse = pair_signature(right, left, 2)
    assert signature["wrap_quotient"] == 1
    assert reverse["wrap_quotient"] == -1
    for field in (
        "same_necklace",
        "same_critical_type",
        "hamming_support",
        "support_runs",
        "difference_arc",
        "longest_common_cyclic_arc",
        "difference_period",
        "periodic_difference",
        "reuse_class",
    ):
        assert signature[field] == reverse[field]


def test_small_probe_recovers_complete_touched_fibers(tmp_path: Path) -> None:
    selected = _atlas_record(
        "00011111",
        tuple(range(1, 9)),
        (2, 1, 1, 1, 1, 1, 1, 1),
        {"10:5": 8},
    )
    control = _atlas_record(
        "00101111",
        (14, 9, 10, 11, 12, 22, 23, 24),
        (2, 2, 2, 2, 1, 2, 2, 2),
        {"10:5": 8},
    )
    atlas_path = tmp_path / "atlas.jsonl"
    atlas_sha, atlas_count = _write_jsonl(atlas_path, (selected, control))
    coordinates = coordinates_from_record(selected)
    frontier_record = {
        "stratum": "all",
        "class_members": 1,
        "coordinates": asdict(coordinates),
    }
    frontier_path = tmp_path / "frontier.jsonl"
    frontier_sha, frontier_count = _write_jsonl(frontier_path, (frontier_record,))
    prefix = tmp_path / "replica"
    output = io.StringIO()
    result = run_probe(
        atlas_path=atlas_path,
        frontier_path=frontier_path,
        output_prefix=prefix,
        checkpoint_records=1,
        heartbeat_seconds=0.001,
        expected_atlas_sha256=atlas_sha,
        expected_atlas_records=atlas_count,
        expected_frontier_sha256=frontier_sha,
        expected_frontier_records=frontier_count,
        expected_global_classes=1,
        expected_global_members=1,
        session_name="test-replica",
        command="test command",
        out=output,
    )
    paths = output_paths(prefix)
    pairs = tuple(json.loads(line) for line in paths.pairs.read_text(encoding="utf-8").splitlines())
    fibers = tuple(json.loads(line) for line in paths.fibers.read_text(encoding="utf-8").splitlines())
    row = next(csv.DictReader(paths.rows.open(encoding="utf-8")))
    checkpoint = json.loads(paths.checkpoint.read_text(encoding="utf-8"))

    assert result["status"] == "complete"
    assert result["selected_necklaces"] == 1
    assert result["selected_roots"] == 8
    assert result["touched_fibers"] == 8
    assert result["indexed_roots"] == 9
    assert result["pairs"] == 1
    assert result["triples"] == 0
    assert len(fibers) == 8 and len(pairs) == 1
    assert int(row["singleton_fibers"]) == 7
    assert int(row["multiple_fibers"]) == 1
    assert checkpoint["status"] == "complete"
    assert all(path.exists() for path in paths.all_paths())
    assert "[progress]" in output.getvalue()
    assert "[complete]" in output.getvalue()


def test_probe_refuses_bad_identity_and_overwrite(tmp_path: Path) -> None:
    record = _atlas_record(
        "00011111",
        tuple(range(1, 9)),
        (1,) * 8,
        {"10:5": 8},
    )
    atlas_path = tmp_path / "atlas.jsonl"
    atlas_sha, atlas_count = _write_jsonl(atlas_path, (record,))
    frontier_path = tmp_path / "frontier.jsonl"
    frontier_sha, frontier_count = _write_jsonl(
        frontier_path,
        (
            {
                "stratum": "all",
                "class_members": 1,
                "coordinates": asdict(coordinates_from_record(record)),
            },
        ),
    )
    with pytest.raises(ValueError, match="atlas input identity mismatch"):
        run_probe(
            atlas_path=atlas_path,
            frontier_path=frontier_path,
            output_prefix=tmp_path / "bad",
            checkpoint_records=1,
            heartbeat_seconds=1.0,
            expected_atlas_sha256="0" * 64,
            expected_atlas_records=atlas_count,
            expected_frontier_sha256=frontier_sha,
            expected_frontier_records=frontier_count,
            expected_global_classes=1,
            expected_global_members=1,
            session_name="test-replica",
            command="test command",
        )

    prefix = tmp_path / "replica"
    output_paths(prefix).events.write_text("partial\n", encoding="utf-8")
    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            atlas_path=atlas_path,
            frontier_path=frontier_path,
            output_prefix=prefix,
            checkpoint_records=1,
            heartbeat_seconds=1.0,
            expected_atlas_sha256=atlas_sha,
            expected_atlas_records=atlas_count,
            expected_frontier_sha256=frontier_sha,
            expected_frontier_records=frontier_count,
            expected_global_classes=1,
            expected_global_members=1,
            session_name="test-replica",
            command="test command",
        )
