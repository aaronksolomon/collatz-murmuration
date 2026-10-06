"""Focused tests for the IA14.2 ND-0 comparable-collision spike."""

from __future__ import annotations

import csv
import io
import json
from pathlib import Path

import pytest

from tools.probe_ia11_endpoint_audit import ideal_from_bridge
from tools.probe_ia142_ar0a import RowSpec, parse_rows
from tools.probe_ia142_ar0b import CanonicalProfile, input_paths, load_profiles
from tools.probe_ia142_nd0 import (
    ProfileAudit,
    bridge_contains,
    minimal_saturated_pair,
    neutral_pair_record,
    output_paths,
    run_probe,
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


def _loaded_profiles(prefix: Path, row_text: str):
    rows = parse_rows(row_text)
    _write_hc0_fixture(prefix, row_text)
    profiles = load_profiles(
        inputs=input_paths(prefix),
        rows=rows,
        expected_hashes=None,
    )
    return rows, profiles


def test_neutral_pair_certificate_reconciles_mass_and_carrier(tmp_path: Path) -> None:
    rows, loaded = _loaded_profiles(tmp_path / "hc0", "11:6")
    source_spec = rows[0]
    profiles = loaded[(source_spec.n, source_spec.u)]
    parent_profile = max(profiles, key=lambda profile: sum(profile.bridge))
    child_profile = min(
        (
            profile
            for profile in profiles
            if sum(profile.bridge) > 0 and bridge_contains(parent_profile.bridge, profile.bridge)
        ),
        key=lambda profile: sum(profile.bridge),
    )
    assert bridge_contains(parent_profile.bridge, child_profile.bridge)
    mass = (child_profile.numerator - parent_profile.numerator) // 4
    assert mass > 1
    spec = RowSpec(source_spec.n, source_spec.u, source_spec.z, mass, len(profiles))

    def audit(profile: CanonicalProfile) -> ProfileAudit:
        ideal = ideal_from_bridge(spec.u, spec.z, profile.bridge)
        return ProfileAudit(
            profile=profile,
            ideal=ideal,
            residue=profile.numerator % spec.denominator,
            area=len(ideal),
            height=max(profile.bridge),
            support_size=len(profile.support),
        )

    parent = audit(parent_profile)
    child = audit(child_profile)
    assert parent.residue == child.residue
    record = neutral_pair_record(
        spec=spec,
        row_index=1,
        pair_index=1,
        target_residue=parent.residue,
        parent=parent,
        child=child,
        saturated_pair=minimal_saturated_pair(spec, max(profile.numerator for profile in profiles)),
    )
    assert record["mass"] == mass
    assert record["multiplier_m"] == 1
    assert record["carrier_changed"] == 1
    assert record["filter_cardinality"] == parent.area - child.area


def test_tiny_probe_streams_complete_target_isolation_audit(tmp_path: Path) -> None:
    input_prefix = tmp_path / "hc0"
    rows, _ = _loaded_profiles(input_prefix, "5:3,8:5")
    output_prefix = tmp_path / "nd0"
    output = io.StringIO()
    state = run_probe(
        rows=rows,
        input_prefix=input_prefix,
        output_prefix=output_prefix,
        profile_checkpoint_every=2,
        heartbeat_seconds=0.001,
        wall_seconds=30,
        session_name="test-nd0",
        log_path=tmp_path / "nd0.log",
        command="focused-test",
        expected_hashes=None,
        pinned_profile_total=None,
        out=output,
    )

    expected_profiles = sum(row.expected_profiles for row in rows)
    assert state["status"] == "complete"
    assert state["profiles"] == expected_profiles
    assert state["targets"] == expected_profiles
    assert state["pairs"] == 0
    assert state["panel_disposition"] == "target_isolation"
    assert state["target_neutral_fast_fail"] is True
    assert "[complete]" in output.getvalue()
    for path in output_paths(output_prefix).all_paths():
        assert path.exists()
    assert output_paths(output_prefix).failures.read_text(encoding="utf-8") == ""

    with output_paths(output_prefix).rows.open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    assert len(records) == len(rows)
    assert all(record["disposition"] == "target_isolation" for record in records)


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    input_prefix = tmp_path / "hc0"
    rows, _ = _loaded_profiles(input_prefix, "5:3")
    output_prefix = tmp_path / "nd0"
    output_paths(output_prefix).targets.parent.mkdir(parents=True, exist_ok=True)
    output_paths(output_prefix).targets.touch()
    with pytest.raises(FileExistsError):
        run_probe(
            rows=rows,
            input_prefix=input_prefix,
            output_prefix=output_prefix,
            profile_checkpoint_every=1,
            heartbeat_seconds=1,
            wall_seconds=30,
            session_name="test-nd0",
            log_path=tmp_path / "nd0.log",
            command="focused-test",
            expected_hashes=None,
            pinned_profile_total=None,
        )
