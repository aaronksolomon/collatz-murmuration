"""Focused tests for the IA14.2 AR-1c prefix-transition audit."""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path

import pytest

from tools.probe_ia142_ar0a import parse_rows
from tools.probe_ia142_ar0b import input_paths, load_profiles
from tools.probe_ia142_ar1c import output_paths, pair_prefix_fibers, run_probe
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


def _fixture_profiles(prefix: Path):
    spec = parse_rows("11:6")[0]
    _write_hc0_fixture(prefix, "11:6")
    profiles = load_profiles(
        inputs=input_paths(prefix),
        rows=(spec,),
        expected_hashes=None,
    )[(spec.n, spec.u)]
    return spec, profiles


def test_prefix_partitions_pair_by_exact_membership(tmp_path: Path) -> None:
    spec, profiles = _fixture_profiles(tmp_path / "hc0")
    paired = pair_prefix_fibers(profiles, spec)
    assert sum(len(pair.profile_indexes) for pair in paired) == len(profiles)
    assert len({index for pair in paired for index in pair.profile_indexes}) == len(profiles)
    assert all(pair.second.fiber.key.prefix[:1] == pair.first.fiber.key.prefix for pair in paired)
    assert all(pair.first.fiber.rho_minus == pair.second.fiber.rho_minus for pair in paired)
    assert all(pair.first.fiber.rho_plus == pair.second.fiber.rho_plus for pair in paired)


def test_tiny_probe_streams_exact_transition_audit(tmp_path: Path) -> None:
    input_prefix = tmp_path / "hc0"
    spec, profiles = _fixture_profiles(input_prefix)
    paired = pair_prefix_fibers(profiles, spec)
    output_prefix = tmp_path / "ar1c"
    output = io.StringIO()
    state = run_probe(
        rows=(spec,),
        input_prefix=input_prefix,
        output_prefix=output_prefix,
        target_checkpoint_every=2,
        heartbeat_seconds=0.001,
        wall_seconds=30,
        session_name="test-ar1c",
        log_path=tmp_path / "ar1c.log",
        command="focused-test",
        expected_hashes=None,
        pinned_fibers=None,
        pinned_zero_counts=None,
        out=output,
    )

    targets = len(profiles) + 1
    assert state["status"] == "complete"
    assert state["rows_completed"] == 1
    assert state["fibers"] == len(paired)
    assert state["targets"] == targets
    assert state["fiber_checks"] == targets * len(paired)
    assert "[complete]" in output.getvalue()
    for path in output_paths(output_prefix).all_paths():
        assert path.exists()
    assert output_paths(output_prefix).failures.read_text(encoding="utf-8") == ""

    with output_paths(output_prefix).targets.open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    legal = [record for record in records if record["target_kind"] == "planted"]
    assert all(record["count_invariant"] == "1" for record in legal)
    assert all(int(record["drop"]) == int(record["enter"]) for record in legal)
    assert all(int(record["target_bearing_stay"]) == 1 for record in legal)

    with output_paths(output_prefix).transitions.open(newline="", encoding="utf-8") as handle:
        transitions = list(csv.DictReader(handle))
    assert len(transitions) == int(state["transitions"])
    assert all(record["hard_1"] == "1" or record["hard_2"] == "1" for record in transitions)
    assert all(int(record["state_2"]) - int(record["state_1"]) in {0, 6} for record in transitions)


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    input_prefix = tmp_path / "hc0"
    spec, _ = _fixture_profiles(input_prefix)
    output_prefix = tmp_path / "ar1c"
    output_paths(output_prefix).targets.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            rows=(spec,),
            input_prefix=input_prefix,
            output_prefix=output_prefix,
            target_checkpoint_every=1,
            heartbeat_seconds=1,
            wall_seconds=30,
            session_name="test-ar1c",
            log_path=tmp_path / "ar1c.log",
            command="focused-test",
            expected_hashes=None,
            pinned_fibers=None,
            pinned_zero_counts=None,
        )
