"""Focused tests for the exact SDP low-area full-D probe."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from tools.probe_sdp_low_area_full_d import (
    PRODUCTION_FAMILY_MAX_U,
    PRODUCTION_FAMILY_MIN_U,
    PRODUCTION_FAMILY_PROFILES,
    PRODUCTION_ONE_CELL_MAX_U,
    PRODUCTION_ONE_CELL_PROFILES,
    PRODUCTION_ONE_CELL_ROWS,
    analytic_cutoff_certificate,
    coprime_positive_rows,
    evaluate_one_cell_row,
    evaluate_three_cell_family,
    legal_one_cell_positions,
    mechanical_increments,
    mechanical_weights,
    output_paths,
    rooted_numerator,
    run_probe,
)


def test_analytic_cutoff_certificate_is_exact_and_complete() -> None:
    certificate = analytic_cutoff_certificate()

    assert certificate["nonterminal_singleton_cutoff_u"] == 489
    assert certificate["terminal_singleton_cutoff_u"] == 189
    assert certificate["three_cell_cutoff_u"] == 495
    assert all(value for value in certificate.values() if isinstance(value, bool))


def test_coprime_positive_rows_and_singleton_legality_counts() -> None:
    rows = list(coprime_positive_rows(8))
    assert [(u, z) for u, z, _denominator in rows] == [
        (3, 2),
        (4, 3),
        (5, 3),
        (5, 4),
        (6, 5),
        (7, 5),
        (7, 6),
        (8, 5),
        (8, 7),
    ]
    assert sum(len(legal_one_cell_positions(u, z)) for u, z, _denominator in rows) == 31

    assert mechanical_increments(5, 3) == (0, 1, 0, 1, 1)
    assert legal_one_cell_positions(5, 3) == (2, 4)
    for u, z, _denominator in rows:
        assert len(legal_one_cell_positions(u, z)) == z - 1


def test_declared_production_domain_cardinalities_are_exact() -> None:
    rows = list(coprime_positive_rows(PRODUCTION_ONE_CELL_MAX_U))
    assert len(rows) == PRODUCTION_ONE_CELL_ROWS
    assert sum(z - 1 for _u, z, _denominator in rows) == PRODUCTION_ONE_CELL_PROFILES
    assert PRODUCTION_FAMILY_MAX_U - PRODUCTION_FAMILY_MIN_U + 1 == PRODUCTION_FAMILY_PROFILES


def test_known_small_singleton_rows_use_exact_full_denominator() -> None:
    first = evaluate_one_cell_row(3, 2)
    assert first.denominator == 5
    assert first.profiles_checked == 1
    assert first.closest_positions == (2,)
    assert first.closest_numerator == 19
    assert first.closest_remainder == 4
    assert first.minimum_abs_residue == 1
    assert first.full_d_hits == 0

    second = evaluate_one_cell_row(4, 3)
    assert second.denominator == 47
    assert second.profiles_checked == 2
    assert second.closest_positions == (2,)
    assert second.closest_numerator == 89
    assert second.closest_remainder == 42
    assert second.minimum_abs_residue == 5
    assert second.full_d_hits == 0

    with pytest.raises(ValueError, match="coprime positive"):
        evaluate_one_cell_row(4, 2)


@pytest.mark.parametrize("u", [8, 9, 20])
def test_three_cell_family_formula_matches_direct_rooted_numerator(u: int) -> None:
    z = u - 1
    heights = [0] * (u + 1)
    heights[2] = heights[3] = heights[4] = 1
    weights = mechanical_weights(u, z)
    expected_loss = sum(weights[position] // 2 for position in (2, 3, 4))

    result = evaluate_three_cell_family(u)

    assert result.n == 2 * u - 1
    assert result.denominator == (1 << (2 * u - 1)) - 3**u
    assert result.profiles_checked == 1
    assert result.closest_positions == (2, 3, 4)
    assert result.closest_numerator == rooted_numerator(u, z, heights)
    assert result.closest_numerator == sum(weights) - expected_loss
    assert result.closest_remainder == result.closest_numerator % result.denominator
    assert result.full_d_hits == 0
    if u == 8:
        assert (result.denominator, result.closest_numerator, result.closest_remainder) == (26_207, 26_585, 378)


def test_streamed_partial_run_resumes_without_duplicate_units(tmp_path: Path) -> None:
    prefix = tmp_path / "sdp-low-area"
    partial = run_probe(
        output_prefix=prefix,
        one_cell_max_u=5,
        family_min_u=8,
        family_max_u=10,
        checkpoint_units=1,
        progress_seconds=10,
        stop_after_units=2,
        session_name="sdp-low-area-test",
        log_path=tmp_path / "sdp-low-area.log",
        command="test partial",
    )
    paths = output_paths(prefix)

    assert partial["status"] == "stopped / partial (unit cap reached)"
    assert partial["one_cell_rows_checked"] == 2
    assert partial["one_cell_profiles_checked"] == 3
    assert paths.checkpoint.exists()
    assert paths.metadata.exists()
    assert paths.summary.exists()
    assert paths.records.stat().st_size > 0
    assert paths.events.stat().st_size > 0

    with paths.records.open("a", encoding="utf-8") as handle:
        handle.write('{"crash_truncated"')

    complete = run_probe(
        output_prefix=prefix,
        one_cell_max_u=5,
        family_min_u=8,
        family_max_u=10,
        checkpoint_units=1,
        progress_seconds=10,
        resume=True,
        session_name="sdp-low-area-test",
        log_path=tmp_path / "sdp-low-area.log",
        command="test resume",
    )

    assert complete["status"] == "complete / zero full-D hits"
    assert complete["one_cell_rows_checked"] == 4
    assert complete["one_cell_profiles_checked"] == 8
    assert complete["family_profiles_checked"] == 3
    assert complete["full_d_hits"] == 0
    assert complete["malformed_record_lines_ignored"] == 1
    assert complete["recovered_truncated_streams"] == (str(paths.records),)
    assert complete["initial_run_command"] == "test partial"
    assert complete["command"] == "test resume"
    assert float(complete["initial_run_elapsed_seconds"]) > 0
    assert paths.hits.read_text(encoding="utf-8") == ""

    records = []
    for line in paths.records.read_text(encoding="utf-8").splitlines():
        try:
            records.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    keys = [(record["phase"], record["u"], record["z"]) for record in records]
    assert len(keys) == 7
    assert len(keys) == len(set(keys))
    events = [json.loads(line)["event"] for line in paths.events.read_text(encoding="utf-8").splitlines()]
    assert "resumed" in events
    assert events[-1] == "completed"

    with pytest.raises(ValueError, match="configuration"):
        run_probe(
            output_prefix=prefix,
            one_cell_max_u=6,
            family_min_u=8,
            family_max_u=10,
            resume=True,
        )


def test_new_run_refuses_to_overwrite_streamed_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "sdp-low-area"
    run_probe(
        output_prefix=prefix,
        run_family=False,
        one_cell_max_u=3,
        checkpoint_units=1,
        progress_seconds=10,
    )
    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            output_prefix=prefix,
            run_family=False,
            one_cell_max_u=3,
            checkpoint_units=1,
            progress_seconds=10,
        )
