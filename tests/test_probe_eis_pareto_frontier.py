from __future__ import annotations

import csv
import hashlib
import io
import json
from pathlib import Path

import pytest

from tools.probe_eis_pareto_frontier import (
    Coordinates,
    coordinates_from_record,
    dominates,
    is_prime,
    output_paths,
    run_probe,
)


def _record(
    necklace: str,
    *,
    gap: int,
    fiber_max: int,
    fiber_excess: int,
    critical_counts: tuple[int, ...],
) -> dict[str, object]:
    n = 8
    determinant = 13
    residues = tuple((gap + index) % determinant or 1 for index in range(n))
    multiplicities = [1] * n
    multiplicities[0] = fiber_max
    remaining = fiber_excess - (fiber_max - 1)
    index = 1
    while remaining:
        multiplicities[index] += 1
        remaining -= 1
        index += 1
    return {
        "n": n,
        "u": 5,
        "z": 3,
        "D": determinant,
        "necklace": necklace,
        "gcd_D_rho": 1,
        "target_cofactor": determinant,
        "rho": residues,
        "residue": residues,
        "fiber_multiplicity": multiplicities,
        "critical_reuse": {f"type_{index}": count for index, count in enumerate(critical_counts)},
    }


def _write_input(path: Path, records: tuple[dict[str, object], ...]) -> tuple[str, int]:
    content = "".join(json.dumps(record, separators=(",", ":"), sort_keys=True) + "\n" for record in records)
    path.write_text(content, encoding="utf-8")
    return hashlib.sha256(content.encode()).hexdigest(), len(records)


def test_primality_coordinates_and_dominance_are_exact() -> None:
    assert is_prime(13)
    assert not is_prime(1)
    assert not is_prime(15)

    hard = coordinates_from_record(_record("00010111", gap=1, fiber_max=3, fiber_excess=3, critical_counts=(6, 2)))
    easy = coordinates_from_record(_record("00011011", gap=2, fiber_max=2, fiber_excess=1, critical_counts=(5, 2, 1)))
    tradeoff = coordinates_from_record(
        _record("00100111", gap=1, fiber_max=4, fiber_excess=4, critical_counts=(4, 2, 1, 1))
    )
    assert dominates(hard, easy)
    assert not dominates(easy, hard)
    assert not dominates(hard, tradeoff)
    assert not dominates(tradeoff, hard)
    assert isinstance(hard, Coordinates)


def test_small_probe_streams_and_verifies_frontiers(tmp_path: Path) -> None:
    input_path = tmp_path / "atlas.jsonl"
    hard = _record("00010111", gap=1, fiber_max=3, fiber_excess=3, critical_counts=(6, 2))
    equivalent = _record("00011101", gap=1, fiber_max=3, fiber_excess=3, critical_counts=(6, 2))
    easy = _record("00011011", gap=2, fiber_max=2, fiber_excess=1, critical_counts=(5, 2, 1))
    tradeoff = _record("00100111", gap=1, fiber_max=4, fiber_excess=4, critical_counts=(4, 2, 1, 1))
    digest, count = _write_input(input_path, (easy, hard, equivalent, tradeoff))
    prefix = tmp_path / "frontier"
    output = io.StringIO()
    result = run_probe(
        input_path=input_path,
        output_prefix=prefix,
        checkpoint_records=1,
        heartbeat_seconds=0.001,
        expected_sha256=digest,
        expected_records=count,
        session_name="test-frontier",
        command="test command",
        out=output,
    )
    paths = output_paths(prefix)
    frontier = tuple(json.loads(line) for line in paths.frontier.read_text(encoding="utf-8").splitlines())
    strata = tuple(csv.DictReader(paths.strata.open(encoding="utf-8")))
    checkpoint = json.loads(paths.checkpoint.read_text(encoding="utf-8"))

    assert result["status"] == "complete"
    assert result["pass1_records"] == count == result["pass2_records"]
    assert result["strata"] == 4
    assert result["frontier_classes"] == {
        "all": 2,
        "composite_D": 0,
        "prime_D": 2,
        "row_8_5": 2,
    }
    assert len(frontier) == 6
    assert {int(row["final_classes"]) for row in strata} == {0, 2}
    assert {int(row["final_class_members"]) for row in strata} == {0, 3}
    assert checkpoint["status"] == "complete"
    assert all(path.exists() for path in paths.all_paths())
    assert "[progress]" in output.getvalue()
    assert "[complete]" in output.getvalue()


def test_probe_refuses_bad_identity_and_overwrite(tmp_path: Path) -> None:
    input_path = tmp_path / "atlas.jsonl"
    digest, count = _write_input(
        input_path,
        (_record("00010111", gap=1, fiber_max=3, fiber_excess=3, critical_counts=(6, 2)),),
    )
    with pytest.raises(ValueError, match="identity mismatch"):
        run_probe(
            input_path=input_path,
            output_prefix=tmp_path / "bad",
            checkpoint_records=1,
            heartbeat_seconds=1.0,
            expected_sha256="0" * 64,
            expected_records=count,
            session_name="test-frontier",
            command="test command",
        )

    prefix = tmp_path / "frontier"
    output_paths(prefix).events.write_text("partial\n", encoding="utf-8")
    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            input_path=input_path,
            output_prefix=prefix,
            checkpoint_records=1,
            heartbeat_seconds=1.0,
            expected_sha256=digest,
            expected_records=count,
            session_name="test-frontier",
            command="test command",
        )
