"""Focused tests for the RWZ two-generator scalar envelope."""

from __future__ import annotations

import csv
import io
from pathlib import Path

import pytest

from tools.probe_rwz_k2_envelope import (
    asymptotic_low_upper,
    feasible_first_generators,
    output_paths,
    run_probe,
    second_generator_floor,
    second_phase_floor,
)
from tools.verify_rwz_bounds import ROW_N, ROW_U, ROW_Z, low_height_floor


def test_multiscale_controls_and_integral_child_run_floor() -> None:
    assert {height: low_height_floor(height)[0] for height in (3, 4, 8)} == {
        3: 176_343_262,
        4: 3_370_832_656,
        8: 6_183_983_786,
    }
    assert asymptotic_low_upper(384) == 6_365_666_463
    assert second_generator_floor(3_370_832_656, 24, 4) == 1_971_810_682

    generator_floor, run_floor, combined_floor = second_phase_floor(
        second_generator=3_723_676_124,
        edge_3=24,
        child_root_power=75,
    )
    expected_run = -(-((ROW_U + 3_723_676_124 - 24 - 75 - 1) * ROW_U) // ROW_N)
    assert generator_floor == (3_723_676_124 * ROW_U) // ROW_Z + 1
    assert run_floor == expected_run == 89_119_913_735
    assert combined_floor == run_floor


def test_first_contact_enumerator_matches_direct_integer_conditions() -> None:
    for edge_2 in range(2, 42):
        expected = []
        for first_phase in range(edge_2 + 1):
            prefix_depth = edge_2 - first_phase
            for first_generator in range(1, 24):
                if prefix_depth < first_generator and first_generator * ROW_U < first_phase * ROW_Z:
                    expected.append((first_phase, first_generator))

        actual = [
            (first_phase, first_generator)
            for first_phase, generator_min, generator_max in feasible_first_generators(edge_2)
            for first_generator in range(generator_min, generator_max + 1)
        ]
        assert actual == expected


def test_end_to_end_scalar_envelope_and_overwrite_guard(tmp_path: Path) -> None:
    prefix = tmp_path / "RWZ-k2-env-test"
    output = io.StringIO()
    metadata = run_probe(
        output_prefix=prefix,
        precision=384,
        heartbeat_seconds=0.0,
        session_name="rwz_k2_env_test",
        log_path=tmp_path / "run.log",
        command="focused-test",
        out=output,
    )

    assert metadata["status"] == "complete"
    assert metadata["last_height"] == 35
    assert metadata["height_count"] == 36
    assert metadata["edge_pair_count"] == 1_000
    assert metadata["feasible_edge_mode_count"] == 512
    assert metadata["top_phase_cell_count"] == 2_767
    assert metadata["top_tuple_count"] == 18_206
    assert metadata["multiplier_max"] == 556_387_125_038
    assert metadata["multiplier_eliminations"] == 488
    assert metadata["first_generator_eliminations"] == 0
    assert metadata["geometry_eliminations"] == 0
    assert metadata["survivor_count"] == 512
    assert metadata["all_survivor_second_generator_floor"] == 3_723_676_124
    assert metadata["all_survivor_second_phase_floor"] == 89_119_913_735
    assert metadata["child_root_power_min"] == 75
    assert metadata["child_root_power_max"] == 75

    paths = output_paths(prefix)
    with paths.heights.open(newline="", encoding="utf-8") as handle:
        height_rows = list(csv.DictReader(handle))
    assert height_rows[33]["low_floor"] == "6365666458"
    assert height_rows[34]["low_floor"] == "6365666461"
    assert height_rows[35]["low_floor"] == "6365666462"
    assert low_height_floor(36)[0] == 6_365_666_463

    with paths.survivors.open(newline="", encoding="utf-8") as handle:
        survivor_rows = list(csv.DictReader(handle))
    extreme = [row for row in survivor_rows if row["edge_3"] == "24"]
    assert len(extreme) == 1
    assert extreme[0]["edge_2"] == "2"
    assert extreme[0]["odd_multiplier_count"] == "1"
    assert extreme[0]["largest_compatible_multiplier"] == str(3**24)
    assert extreme[0]["second_generator_min"] == "3723676124"
    assert extreme[0]["second_phase_min"] == "89119913735"

    assert "[complete] edges=1000 survivors=512" in output.getvalue()
    assert paths.summary.read_text(encoding="utf-8").startswith(
        "# RWZ K2 Envelope 01 Operational Manifest\n\nStatus: complete"
    )
    with pytest.raises(FileExistsError):
        run_probe(
            output_prefix=prefix,
            precision=384,
            heartbeat_seconds=2.0,
            session_name="rwz_k2_env_test",
            log_path=tmp_path / "run.log",
            command="focused-test",
            out=io.StringIO(),
        )
