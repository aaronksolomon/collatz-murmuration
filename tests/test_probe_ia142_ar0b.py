"""Focused tests for the IA14.2 AR-0b last-hard control spike."""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path

import pytest

from tools.probe_ia14_hc0_reference import rho_by_definition
from tools.probe_ia142_ar0a import CarrierKey, parse_rows
from tools.probe_ia142_ar0b import (
    DEFAULT_ROWS,
    boundary_paths,
    chart_offsets,
    output_paths,
    root_multipliers,
    rotate_word,
    run_probe,
    target_jet_state,
)
from tools.probe_ut_charged_bridge import legal_bridges, rooted_numerator, word_from_bridge


def _write_hc0_fixture(prefix: Path, row_text: str) -> None:
    rows = parse_rows(row_text)
    words_path = prefix.with_name(prefix.name + "-words.csv")
    rows_path = prefix.with_name(prefix.name + "-rows.csv")
    words_path.parent.mkdir(parents=True, exist_ok=True)
    with words_path.open("w", newline="", encoding="utf-8") as handle:
        fields = (
            "schema_version",
            "row_index",
            "n",
            "u",
            "z",
            "denominator",
            "profile_index",
            "bridge",
            "word_key",
            "word",
            "rho",
            "rho_mod_D",
            "height",
            "support",
        )
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row_index, spec in enumerate(rows, start=1):
            for profile_index, bridge in enumerate(legal_bridges(spec.u, spec.z), start=1):
                word = word_from_bridge(bridge, u=spec.u, z=spec.z)
                numerator = rooted_numerator(bridge, u=spec.u, z=spec.z)
                writer.writerow(
                    {
                        "schema_version": "test-hc0",
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "denominator": spec.denominator,
                        "profile_index": profile_index,
                        "bridge": json.dumps(bridge, separators=(",", ":")),
                        "word_key": int("".join(map(str, word)), 2),
                        "word": "".join(map(str, word)),
                        "rho": numerator,
                        "rho_mod_D": numerator % spec.denominator,
                        "height": max(bridge),
                        "support": sum(height > 0 for height in bridge[:-1]),
                    }
                )
    with rows_path.open("w", newline="", encoding="utf-8") as handle:
        fields = (
            "schema_version",
            "row_index",
            "n",
            "u",
            "z",
            "denominator",
            "expected_profiles",
            "profiles",
            "unique_words",
            "incidences",
            "rho_checks",
            "affine_checks",
            "cut_count",
            "status",
        )
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for row_index, spec in enumerate(rows, start=1):
            writer.writerow(
                {
                    "schema_version": "test-hc0",
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "expected_profiles": spec.expected_profiles,
                    "profiles": spec.expected_profiles,
                    "unique_words": spec.expected_profiles,
                    "incidences": (spec.n - 1) * spec.expected_profiles,
                    "rho_checks": spec.expected_profiles,
                    "affine_checks": (spec.n - 1) * spec.expected_profiles,
                    "cut_count": spec.n - 1,
                    "status": "complete",
                }
            )


def test_default_panel_is_exact_staged_domain() -> None:
    rows = parse_rows(DEFAULT_ROWS)
    assert len(rows) == 12
    assert sum(row.expected_profiles for row in rows) == 4_085
    assert [(rows[-2].n, rows[-2].u), (rows[-1].n, rows[-1].u)] == [(17, 9), (17, 10)]


def test_general_target_state_recovers_exact_quotient_class() -> None:
    spec = parse_rows("11:6")[0]
    bridge = tuple(next(iter(legal_bridges(spec.u, spec.z))))
    word = word_from_bridge(bridge, u=spec.u, z=spec.z)
    numerator = rho_by_definition(word)
    residue = numerator % spec.denominator
    quotient = (numerator - residue) // spec.denominator
    positions = tuple(index for index, bit in enumerate(word) if bit)
    support = tuple(index for index, height in enumerate(bridge[:-1]) if height > 0)
    for b in range(1, spec.n + 1):
        for c in range(1, spec.u + 1):
            suffix_start = positions[spec.u - c]
            key = CarrierKey(support, word[:b], word[suffix_start:])
            state = target_jet_state(
                key,
                target_residue=residue,
                n=spec.n,
                u=spec.u,
                b=b,
                c=c,
            )
            assert state == quotient % ((1 << b) * 3**c)


def test_covariant_rotation_and_paths_are_exact() -> None:
    spec = parse_rows("9:5")[0]
    bridge = tuple(next(iter(legal_bridges(spec.u, spec.z))))
    word = word_from_bridge(bridge, u=spec.u, z=spec.z)
    residue = rho_by_definition(word) % spec.denominator
    multipliers = root_multipliers(word, spec.denominator)
    assert chart_offsets(spec.n) == (0, 4, 8)
    for offset in chart_offsets(spec.n):
        assert rho_by_definition(rotate_word(word, offset)) % spec.denominator == (
            multipliers[offset] * residue % spec.denominator
        )

    paths = boundary_paths(spec.n, spec.u)
    assert paths["suffix"][0] == (1, 1) and paths["suffix"][-1] == (1, spec.u)
    assert paths["prefix"][0] == (1, 1) and paths["prefix"][-1] == (spec.n, 1)
    assert paths["balanced"][0] == (1, 1) and paths["balanced"][-1] == (spec.n, spec.u)
    assert all(
        next_b >= b and next_c >= c and (next_b - b) + (next_c - c) == 1
        for (b, c), (next_b, next_c) in zip(paths["balanced"], paths["balanced"][1:])
    )


def test_tiny_probe_streams_control_frontiers(tmp_path: Path) -> None:
    input_prefix = tmp_path / "hc0"
    output_prefix = tmp_path / "ar0b"
    _write_hc0_fixture(input_prefix, "5:3,7:4")
    output = io.StringIO()
    state = run_probe(
        rows=parse_rows("5:3,7:4"),
        input_prefix=input_prefix,
        output_prefix=output_prefix,
        pair_checkpoint_every=10,
        heartbeat_seconds=0.001,
        wall_seconds=30,
        session_name="test-ar0b",
        log_path=tmp_path / "ar0b.log",
        command="focused-test",
        expected_hashes=None,
        out=output,
    )

    assert state["status"] == "complete"
    assert state["rows_completed"] == 2
    assert state["profiles"] == 7
    assert state["charts"] == 6
    assert state["targets"] == 24
    assert state["pair_records"] == (5 * 3 + 7 * 4) * 3 * 4
    assert state["frontiers"] == 2 * 3 * 4 * 3
    assert "[complete]" in output.getvalue()
    for path in output_paths(output_prefix).all_paths():
        assert path.exists()
    assert output_paths(output_prefix).failures.read_text(encoding="utf-8") == ""
    with output_paths(output_prefix).frontiers.open(newline="", encoding="utf-8") as handle:
        frontiers = list(csv.DictReader(handle))
    assert all(record["resolved_index"] != "" for record in frontiers)
    assert all(record["reconstruction_index"] != "" for record in frontiers)


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    input_prefix = tmp_path / "hc0"
    output_prefix = tmp_path / "ar0b"
    _write_hc0_fixture(input_prefix, "5:3")
    output_paths(output_prefix).targets.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            rows=parse_rows("5:3"),
            input_prefix=input_prefix,
            output_prefix=output_prefix,
            pair_checkpoint_every=1,
            heartbeat_seconds=1,
            wall_seconds=30,
            session_name="test-ar0b",
            log_path=tmp_path / "ar0b.log",
            command="focused-test",
            expected_hashes=None,
        )
