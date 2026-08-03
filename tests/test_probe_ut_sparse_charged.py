"""Focused tests for the exact UT-R21 sparse charged probe."""

from __future__ import annotations

import json

import pytest

from tools.probe_ut_sparse_charged import (
    SCHEMA_VERSION,
    analyze_profile,
    analyze_row,
    output_paths,
    run_probe,
    sparse_specs,
    top_row,
)


def _jsonl(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line]


def test_top_row_enumerates_every_legal_singleton_and_adjacent_pair() -> None:
    geometry = top_row(5)

    assert (
        geometry.n,
        geometry.z,
        geometry.denominator,
        geometry.coprime,
        geometry.increments,
        geometry.ballot_barrier,
    ) == (8, 3, 13, True, (0, 1, 0, 1, 1), ())
    assert [(spec.shape, spec.position, spec.support) for spec in sparse_specs(geometry)] == [
        ("singleton", 2, (2,)),
        ("singleton", 4, (4,)),
        ("adjacent_pair", 2, (2, 3)),
    ]


def test_adjacent_one_bottom_profile_has_exact_cylinder_and_charged_level() -> None:
    analysis = analyze_profile(5, "adjacent_pair", 2)
    record = analysis.record

    assert analysis.word == (1, 1, 1, 1, 0, 0, 1, 0)
    assert (record["rooted_numerator"], record["rooted_loss"]) == (259, 60)
    assert record["strict_first_positive_denominator"] is True
    assert record["parity_cylinder_realizable"] is True
    assert (
        record["least_positive_cylinder_start"],
        record["endpoint"],
        record["endpoint_rise"],
    ) == (79, 76, -3)
    assert record["bottom_phases"] == [2]
    assert record["one_bottom"] is True
    assert record["no_wrap"] is True
    assert (
        record["fixed_e_ground_start"],
        record["fixed_e_ground_loss"],
        record["G_e"],
        record["strict_fixed_e_charged_level"],
    ) == (83, 8, 2, 1)
    assert record["fixed_e_ladder_identity_pass"] is True
    assert record["ut_r19_gcd_identity_pass"] is True
    assert record["ut_r19_gcd_disjoint_pass"] is True
    assert record["ut_r18_endpoint_torsion_gcd_pass"] is True
    assert record["charged_atom"] is True
    assert record["charged_atom_mass_threshold_pass"] is False
    assert record["ut_r20_carry_lock_excludes_lower_nonzero"] is False
    assert record["ut_r20_one_bottom_carry_lock_excludes_lower_nonzero"] is True
    assert record["ut_r20_edges"] == []
    assert record["target_all_rows"] is False
    assert record["theorem_violations"] == []


def test_row_aggregates_distinguish_bottom_count_ballot_and_scope() -> None:
    row4 = analyze_row(4).row_record
    assert row4["candidate_count"] == 3
    assert (row4["singleton_count"], row4["adjacent_pair_count"]) == (2, 1)
    assert row4["one_bottom_count"] == 2
    assert row4["strict_ballot_count"] == 2
    assert row4["positive_rise_count"] == 0
    assert row4["theorem_domain_target_hits"] == 0
    assert row4["theorem_violation_count"] == 0

    noncoprime = analyze_row(6)
    assert noncoprime.geometry.coprime is False
    assert noncoprime.row_record["candidate_count"] == 5
    assert all(candidate.record["target_ut_r21_coprime_domain"] is False for candidate in noncoprime.candidates)


def test_streaming_partial_run_resumes_without_duplicates(tmp_path) -> None:
    prefix = tmp_path / "ut_sparse"
    partial = run_probe(
        min_u=3,
        max_u=5,
        output_prefix=prefix,
        stop_after_candidates=2,
        heartbeat_seconds=60.0,
        session_name="ut-sparse-test",
        log_path=tmp_path / "ut-sparse.log",
        command="focused test",
    )
    paths = output_paths(prefix)

    assert partial.complete is False
    assert partial.stop_reason == "candidate cap reached"
    assert (partial.rows_completed, partial.candidates_accepted) == (1, 2)
    assert len(_jsonl(paths.candidates)) == 2
    assert len(_jsonl(paths.rows)) == 1
    assert _jsonl(paths.witnesses) == []
    assert json.loads(paths.checkpoint.read_text())["state"]["current_stage"] == "stopped_partial"
    metadata = json.loads(paths.metadata.read_text())
    assert metadata["schema_version"] == SCHEMA_VERSION
    assert metadata["resume_binding"]["source_sha256"] == metadata["source_sha256"]
    assert metadata["detached_launch"]["session_name"] == "ut-sparse-test"
    assert "screen -dmS NAME" in metadata["detached_launch"]["required_pattern"]
    assert "Falsification question" in paths.status.read_text()

    complete = run_probe(
        min_u=3,
        max_u=5,
        output_prefix=prefix,
        resume=True,
        heartbeat_seconds=60.0,
        session_name="ut-sparse-test",
        log_path=tmp_path / "ut-sparse.log",
        command="focused test --resume",
    )
    assert complete.complete is True
    assert (complete.rows_completed, complete.candidates_accepted) == (3, 7)
    assert len(_jsonl(paths.candidates)) == 7
    assert [row["u"] for row in _jsonl(paths.rows)] == [3, 4, 5]
    assert _jsonl(paths.events)[-1]["event"] == "complete"

    resumed_complete = run_probe(
        min_u=3,
        max_u=5,
        output_prefix=prefix,
        resume=True,
        heartbeat_seconds=60.0,
    )
    assert resumed_complete.complete is True
    assert len(_jsonl(paths.candidates)) == 7
    assert len(_jsonl(paths.rows)) == 3

    with pytest.raises(FileExistsError):
        run_probe(min_u=3, max_u=5, output_prefix=prefix)


def test_resume_is_bound_to_exact_domain_and_source_hash(tmp_path) -> None:
    prefix = tmp_path / "ut_sparse_bound"
    run_probe(
        min_u=3,
        max_u=3,
        output_prefix=prefix,
        heartbeat_seconds=60.0,
    )

    with pytest.raises(ValueError, match="source hash does not match"):
        run_probe(
            min_u=3,
            max_u=4,
            output_prefix=prefix,
            resume=True,
            heartbeat_seconds=60.0,
        )
