"""Focused tests for the IA14.2 AR-1b target-selectivity spectrum."""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path

import pytest

from tools.probe_ia142_ar0a import parse_rows
from tools.probe_ia142_ar0b import _chart_profiles, input_paths, load_profiles, target_jet_state
from tools.probe_ia142_ar1b import (
    SELECTED_PAIRS,
    compile_fibers,
    compiled_state,
    output_paths,
    run_probe,
    spectrum_targets,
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


def _fixture_profiles(prefix: Path):
    spec = parse_rows("11:6")[0]
    _write_hc0_fixture(prefix, "11:6")
    profiles = load_profiles(
        inputs=input_paths(prefix),
        rows=(spec,),
        expected_hashes=None,
    )[(spec.n, spec.u)]
    return spec, profiles


def test_selected_panel_is_fixed() -> None:
    assert SELECTED_PAIRS == ((1, 1), (2, 1), (1, 5), (1, 6))
    rows = parse_rows("19:10,19:11,20:11")
    assert sum(row.expected_profiles for row in rows) == 17_238


def test_compiled_states_match_reference_for_complete_tiny_spectrum(tmp_path: Path) -> None:
    spec, profiles = _fixture_profiles(tmp_path / "hc0")
    chart = _chart_profiles(profiles, spec, 0)
    targets = spectrum_targets(profiles, spec)
    for b, c in SELECTED_PAIRS:
        for compiled in compile_fibers(chart, spec=spec, b=b, c=c):
            for target in targets:
                assert compiled_state(compiled, target.residue) == target_jet_state(
                    compiled.fiber.key,
                    target_residue=target.residue,
                    n=spec.n,
                    u=spec.u,
                    b=b,
                    c=c,
                )


def test_tiny_probe_streams_complete_target_spectrum(tmp_path: Path) -> None:
    input_prefix = tmp_path / "hc0"
    spec, profiles = _fixture_profiles(input_prefix)
    output_prefix = tmp_path / "ar1b"
    output = io.StringIO()
    state = run_probe(
        rows=(spec,),
        input_prefix=input_prefix,
        output_prefix=output_prefix,
        target_checkpoint_every=2,
        heartbeat_seconds=0.001,
        wall_seconds=30,
        session_name="test-ar1b",
        log_path=tmp_path / "ar1b.log",
        command="focused-test",
        expected_hashes=None,
        expected_zero_signatures=None,
        out=output,
    )

    targets = len(profiles) + 1
    assert state["status"] == "complete"
    assert state["rows_completed"] == 1
    assert state["targets"] == targets
    assert state["pair_records"] == targets * len(SELECTED_PAIRS)
    assert state["spectra"] == len(SELECTED_PAIRS)
    assert "[complete]" in output.getvalue()
    for path in output_paths(output_prefix).all_paths():
        assert path.exists()
    assert output_paths(output_prefix).failures.read_text(encoding="utf-8") == ""

    with output_paths(output_prefix).pairs.open(newline="", encoding="utf-8") as handle:
        pairs = list(csv.DictReader(handle))
    assert all(int(record["target_bearing_fibers"]) == (record["target_kind"] == "planted") for record in pairs)
    assert all(
        int(record["false_hard_fibers"]) == int(record["envelope_hard_fibers"]) - int(record["target_bearing_fibers"])
        for record in pairs
    )
    assert sum(int(record["false_hard_fibers"]) > 0 for record in pairs) == int(state["witnesses"])

    with output_paths(output_prefix).spectra.open(newline="", encoding="utf-8") as handle:
        spectra = list(csv.DictReader(handle))
    assert all(sum(json.loads(record["histogram_json"]).values()) == len(profiles) for record in spectra)


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    input_prefix = tmp_path / "hc0"
    spec, _ = _fixture_profiles(input_prefix)
    output_prefix = tmp_path / "ar1b"
    output_paths(output_prefix).targets.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            rows=(spec,),
            input_prefix=input_prefix,
            output_prefix=output_prefix,
            target_checkpoint_every=1,
            heartbeat_seconds=1,
            wall_seconds=30,
            session_name="test-ar1b",
            log_path=tmp_path / "ar1b.log",
            command="focused-test",
            expected_hashes=None,
            expected_zero_signatures=None,
        )
