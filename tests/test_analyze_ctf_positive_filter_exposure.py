import csv
import gzip
import hashlib
import json
from pathlib import Path

import pytest

from tools.analyze_ctf_neutral_filter_hierarchy import (
    Profile,
    build_cell_poset,
    filter_generator_indices,
    lower_mechanical_increments,
)
from tools.analyze_ctf_positive_filter_exposure import (
    AGGREGATE_FIELDS,
    CONTROL_OUTPUT_FIELDS,
    analyze_profile,
    positive_cell_weight,
    run_analyzer,
)
from tools.probe_constrained_rho_floor_loss import mechanical_weights

N = 27
U = 17
Z = 10
D = (1 << N) - 3**U
PARENT = (0, 0, 1, 1, 2, 2, 3, 3, 2, 3, 3, 4, 5, 5, 6, 5, 2, 0)


def _source_row(bridge: tuple[int, ...] = PARENT) -> dict[str, object]:
    return {
        "ordinal": 1,
        "n": N,
        "u": U,
        "height": max(bridge),
        "bridge": json.dumps(bridge, separators=(",", ":")),
        "cap_residues": "[]",
        "proper_zero_depths": "[]",
        "cap_primitive": 1,
        "full_zero": 0,
    }


def _control_row(minimum: int = 6) -> dict[str, object]:
    return {
        "schema_version": "ctf-full-neutral-filter-atoms-v2",
        "n": N,
        "u": U,
        "z": Z,
        "denominator": D,
        "parent_bridge": json.dumps(PARENT, separators=(",", ":")),
        "minimum_filter_generators": minimum,
    }


def _as_strings(row: dict[str, object]) -> dict[str, str]:
    return {key: str(value) for key, value in row.items()}


def _write_rows(path: Path, rows: list[dict[str, object]]) -> None:
    with path.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _write_gzip_rows(path: Path, rows: list[dict[str, object]]) -> None:
    with gzip.open(path, "xt", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=tuple(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _profile() -> Profile:
    return Profile(
        source_label="test",
        scope="test",
        input_ordinal=1,
        n=N,
        u=U,
        z=Z,
        denominator=D,
        modulus=D,
        complement=1,
        height=max(PARENT),
        bridge=PARENT,
        increments=lower_mechanical_increments(U, Z),
        weights=mechanical_weights(U, Z),
        cap_zero_depths=(),
    )


def test_profile_reconstruction_matches_independent_gap_poset() -> None:
    exposure = analyze_profile(_as_strings(_source_row()))
    poset = build_cell_poset(_profile())
    full_mask = (1 << len(poset.cells)) - 1
    minima = filter_generator_indices(poset, full_mask)

    weights = []
    for cell in poset.cells:
        a, b, weight = positive_cell_weight(u=U, z=Z, phase=cell.phase, height=cell.height)
        assert cell.label == U * Z - a * U - b * Z
        weights.append(weight)

    assert exposure.area == len(poset.cells) == sum(PARENT)
    assert exposure.ideal_weight == sum(weights)
    assert exposure.minimal_gap_weight == min(weights[index] for index in minima)
    assert exposure.maximum_proper_filter_weight == exposure.ideal_weight - exposure.minimal_gap_weight
    assert exposure.exposure_pass
    assert exposure.profile_earliest_phase == 2
    assert exposure.profile_terminal_distance == 1
    assert exposure.profile_seam_factor == 4
    assert exposure.heavy_seam_candidates[5]


def test_one_cell_profile_has_exact_no_wrap_certificate() -> None:
    row = {
        "ordinal": "1",
        "n": "5",
        "u": "3",
        "height": "1",
        "bridge": "[0,0,1,0]",
        "full_zero": "0",
    }
    exposure = analyze_profile(row)

    assert exposure.area == 1
    assert exposure.ideal_weight == exposure.minimal_gap_weight == 24
    assert exposure.maximum_proper_filter_weight == 0
    assert not exposure.exposure_pass


def test_high_rank_three_cell_profile_falsifies_geometry_only_exposure() -> None:
    u = 43
    z = u - 1
    bridge = [0] * (u + 1)
    bridge[2:5] = [1, 1, 1]
    exposure = analyze_profile(
        {
            "ordinal": "1",
            "n": str(u + z),
            "u": str(u),
            "height": "1",
            "bridge": json.dumps(bridge, separators=(",", ":")),
            "full_zero": "0",
        }
    )

    assert exposure.area == 3
    assert exposure.descent_rank == 41
    assert exposure.maximum_proper_filter_weight == 224 * 3 ** (u - 4)
    assert not exposure.exposure_pass


def test_high_rank_two_level_cap_profile_also_has_no_wrap() -> None:
    u = 44
    z = u - 1
    bridge = [0] * (u + 1)
    bridge[2] = 1
    bridge[3] = 2
    exposure = analyze_profile(
        {
            "ordinal": "1",
            "n": str(u + z),
            "u": str(u),
            "height": "2",
            "bridge": json.dumps(bridge, separators=(",", ":")),
            "full_zero": "0",
        }
    )

    assert exposure.area == 3
    assert exposure.descent_rank == 41
    assert exposure.maximum_proper_filter_weight == 16 * 3 ** (u - 2)
    assert not exposure.exposure_pass


@pytest.mark.parametrize(("minimum", "staged_bound"), [(5, 6), (7, 9), (8, 9)])
def test_nonstaged_exact_control_minimum_uses_next_bound(tmp_path: Path, minimum: int, staged_bound: int) -> None:
    source_path = tmp_path / f"profiles_{minimum}.csv.gz"
    control_path = tmp_path / f"controls_{minimum}.csv"
    _write_gzip_rows(source_path, [_source_row()])
    _write_rows(control_path, [_control_row(minimum)])
    prefix = tmp_path / f"exposure_{minimum}"

    run_analyzer(
        source_path=source_path,
        source_sha256=_sha256(source_path),
        expected_source_records=1,
        control_path=control_path,
        control_sha256=_sha256(control_path),
        expected_controls=1,
        output_prefix=prefix,
        checkpoint_every=1,
        progress_seconds=1.0,
        session_name=f"test-exposure-{minimum}",
        log_path=tmp_path / f"exposure_{minimum}.log",
        command=f"test exposure {minimum}",
    )

    controls = _csv_rows(prefix.with_name(prefix.name + "_neutral_controls.csv"))
    assert controls[0]["exact_minimum_filter_generators"] == str(minimum)
    assert controls[0][f"heavy_seam_candidate_k{staged_bound}"] == "1"


def test_small_run_streams_controls_aggregates_extrema_and_provenance(tmp_path: Path) -> None:
    source_path = tmp_path / "profiles.csv.gz"
    control_path = tmp_path / "controls.csv"
    _write_gzip_rows(source_path, [_source_row()])
    _write_rows(control_path, [_control_row()])
    prefix = tmp_path / "exposure"
    metadata = run_analyzer(
        source_path=source_path,
        source_sha256=_sha256(source_path),
        expected_source_records=1,
        control_path=control_path,
        control_sha256=_sha256(control_path),
        expected_controls=1,
        output_prefix=prefix,
        checkpoint_every=1,
        progress_seconds=1.0,
        session_name="test-exposure",
        log_path=tmp_path / "exposure.log",
        command="test exposure",
    )

    assert metadata["status"] == "complete"
    assert metadata["profiles_completed"] == 1
    assert metadata["neutral_controls_recovered"] == 1
    assert metadata["exposure_passes"] == 1
    assert metadata["no_wrap_certificates"] == 0
    assert "weakest_exposure_ratio" in metadata["extrema"]
    controls = _csv_rows(prefix.with_name(prefix.name + "_neutral_controls.csv"))
    aggregates = _csv_rows(prefix.with_name(prefix.name + "_aggregates.csv"))
    assert len(controls) == len(aggregates) == 1
    assert tuple(controls[0]) == CONTROL_OUTPUT_FIELDS
    assert tuple(aggregates[0]) == AGGREGATE_FIELDS
    assert controls[0]["exact_minimum_filter_generators"] == "6"
    assert controls[0]["heavy_seam_candidate_k6"] == "1"
    assert prefix.with_name(prefix.name + "_failures.jsonl").read_text(encoding="utf-8") == ""
    assert json.loads(prefix.with_name(prefix.name + "_metadata.json").read_text()) == json.loads(
        prefix.with_name(prefix.name + "_checkpoint.json").read_text()
    )

    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_analyzer(
            source_path=source_path,
            source_sha256=_sha256(source_path),
            expected_source_records=1,
            control_path=control_path,
            control_sha256=_sha256(control_path),
            expected_controls=1,
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=1.0,
            session_name="test-exposure",
            log_path=tmp_path / "exposure.log",
            command="test duplicate",
        )


def test_bad_full_zero_flag_leaves_a_durable_failure(tmp_path: Path) -> None:
    source_path = tmp_path / "bad.csv.gz"
    control_path = tmp_path / "controls.csv"
    row = _source_row()
    row["full_zero"] = 1
    _write_gzip_rows(source_path, [row])
    _write_rows(control_path, [_control_row()])
    prefix = tmp_path / "failed"

    with pytest.raises(ArithmeticError, match="full-zero"):
        run_analyzer(
            source_path=source_path,
            source_sha256=_sha256(source_path),
            expected_source_records=1,
            control_path=control_path,
            control_sha256=_sha256(control_path),
            expected_controls=1,
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=1.0,
            session_name="test-failed",
            log_path=tmp_path / "failed.log",
            command="test failed",
        )
    metadata = json.loads(prefix.with_name(prefix.name + "_metadata.json").read_text())
    assert metadata["status"] == "failed / partial"
    failures = [json.loads(line) for line in prefix.with_name(prefix.name + "_failures.jsonl").read_text().splitlines()]
    assert failures[-1]["error_type"] == "ArithmeticError"


def test_hash_mismatch_stops_before_outputs(tmp_path: Path) -> None:
    source_path = tmp_path / "profiles.csv.gz"
    control_path = tmp_path / "controls.csv"
    _write_gzip_rows(source_path, [_source_row()])
    _write_rows(control_path, [_control_row()])
    prefix = tmp_path / "bad_hash"

    with pytest.raises(ValueError, match="SHA-256 mismatch"):
        run_analyzer(
            source_path=source_path,
            source_sha256="0" * 64,
            expected_source_records=1,
            control_path=control_path,
            control_sha256=_sha256(control_path),
            expected_controls=1,
            output_prefix=prefix,
            checkpoint_every=1,
            progress_seconds=1.0,
            session_name="test-bad-hash",
            log_path=tmp_path / "bad.log",
            command="test bad hash",
        )
    assert not prefix.with_name(prefix.name + "_metadata.json").exists()
