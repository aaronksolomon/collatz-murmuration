import json

import pytest

from tools.probe_ut_charged_bridge import (
    analyze_row,
    charged_child_cylinder_wrap,
    legal_bridges,
    output_paths,
    profile_facts,
    run_probe,
    top_row,
    verify_child_translation,
)


def test_small_top_row_bridge_numerators_and_cylinders_are_exact() -> None:
    geometry = top_row(3)
    assert (geometry.n, geometry.z, geometry.denominator, geometry.increments) == (5, 2, 5, (0, 1, 1))
    assert list(legal_bridges(3, 2)) == [
        (0, 0, 0, 0),
        (0, 0, 1, 0),
    ]

    mechanical = profile_facts(3, (0, 0, 0, 0))
    assert mechanical.word == (1, 1, 0, 1, 0)
    assert (mechanical.numerator, mechanical.loss, mechanical.charge) == (23, 0, 3)
    assert (mechanical.cylinder_residue, mechanical.cylinder_start) == (11, 11)
    assert (mechanical.endpoint, mechanical.endpoint_rise) == (10, -1)
    assert mechanical.strict_first_crossing_ballot
    assert mechanical.ut_r13_slack_u_minus_3e is None

    raised = profile_facts(3, (0, 0, 1, 0))
    assert raised.word == (1, 1, 1, 0, 0)
    assert (raised.numerator, raised.loss, raised.charge) == (19, 4, 4)
    assert (raised.cylinder_residue, raised.endpoint_rise) == (23, -3)
    assert raised.ut_r13_slack_u_minus_3e is None


def test_u10_finds_the_exact_lower_charged_ballot_child() -> None:
    analysis = analyze_row(10)
    row = analysis.row_record
    assert row["profiles_enumerated"] == 525
    assert row["nonzero_profiles_scored"] == 524
    assert row["gcd_n_u"] == 2
    assert row["row_stratum"] == "noncoprime"
    assert row["nontrivial_charge_fibers"] == 4
    assert row["profiles_with_strict_nonzero_comparable_child"] == 1
    assert row["strict_nonzero_comparable_child_edges"] == 1
    assert row["child_translation_checks"] == 1
    assert (row["h1_eligible"], row["h1_counterexamples"]) == (0, 0)
    assert (row["h2_eligible"], row["h2_passes"], row["h2_counterexamples"]) == (1, 1, 0)

    parent_bridge = (0, 0, 1, 1, 2, 2, 2, 3, 2, 1, 0)
    child_bridge = (0, 0, 1, 0, 1, 1, 1, 0, 0, 0, 0)
    by_bridge = {profile.facts.bridge: profile for profile in analysis.profiles}
    parent = by_bridge[parent_bridge]
    child = by_bridge[child_bridge]
    assert (parent.charged_level, child.charged_level) == (3, 1)
    assert parent.comparable_children == (child_bridge,)
    assert parent.ballot_safe_children == (child_bridge,)

    translation = verify_child_translation(parent, child, analysis.geometry)
    assert (translation.root_jump, translation.cylinder_wraps) == (8, 0)
    assert child.facts.cylinder_residue == parent.facts.cylinder_residue + 8
    assert child.facts.endpoint_rise == parent.facts.endpoint_rise == -2802
    assert translation.translated_physical_start == parent.facts.cylinder_start + 8
    assert translation.translated_physical_endpoint == parent.facts.endpoint + 8
    assert translation.translated_physical_endpoint_rise == parent.facts.endpoint_rise
    assert analysis.witness_records[0]["hypothesis"] == "H2"
    assert analysis.witness_records[0]["outcome"] == "witness"


def test_wrapped_child_canonical_arithmetic_is_explicit() -> None:
    wraps, child_residue = charged_child_cylinder_wrap(
        parent_residue=60,
        root_jump=8,
        modulus=64,
    )
    assert (wraps, child_residue) == (1, 4)


def test_mechanical_child_is_separate_virtual_rung_not_a_strict_child() -> None:
    analysis = analyze_row(10)
    zero_bridge = (0,) * (analysis.geometry.u + 1)
    assert all(profile.facts.bridge != zero_bridge for profile in analysis.profiles)
    assert all(zero_bridge not in profile.comparable_children for profile in analysis.profiles)
    assert analysis.row_record["mechanical_zero_profile_separately_typed"] is True
    assert analysis.row_record["profiles_enumerated"] == (analysis.row_record["nonzero_profiles_scored"] + 1)


def test_probe_streams_rows_partials_witnesses_and_resumes_with_bound_metadata(
    tmp_path,
    monkeypatch,
) -> None:
    prefix = tmp_path / "charged_bridge"
    state = run_probe(
        max_u=10,
        output_prefix=prefix,
        progress_every=100,
        heartbeat_seconds=60.0,
    )
    assert state.complete
    assert state.rows_completed == 8
    assert state.profiles_enumerated == 1104
    assert state.coprime_rows_completed + state.noncoprime_rows_completed == 8
    assert state.h2_eligible == state.h2_passes == 1

    paths = output_paths(prefix)
    rows = [json.loads(line) for line in paths.rows.read_text().splitlines()]
    witnesses = [json.loads(line) for line in paths.witnesses.read_text().splitlines()]
    partials = [json.loads(line) for line in paths.partials.read_text().splitlines()]
    events = [json.loads(line) for line in paths.events.read_text().splitlines()]
    assert [row["u"] for row in rows] == list(range(3, 11))
    assert any((item["u"], item["hypothesis"], item["outcome"]) == (10, "H2", "witness") for item in witnesses)
    assert all(item["hypothesis"] != "UT-R19.5-virtual-mechanical-rung" for item in witnesses)
    assert {item["stage"] for item in partials if item["record_type"] == "partial_stage_chunk"} >= {
        "enumerating_profiles",
        "grouping_charge_fibers",
        "scoring_charged_children",
        "digesting_profiles",
    }
    assert all("attempt_id" in item for item in partials)
    assert events[-1]["event"] == "complete"
    checkpoint = json.loads(paths.checkpoint.read_text())
    metadata = json.loads(paths.metadata.read_text())
    assert checkpoint["complete"] is True
    assert metadata["last_state"]["complete"] is True
    assert "strictly below" in metadata["charged_ground_definition"]
    assert len(metadata["source_sha256"]) == len(metadata["mechanics_sha256"]) == 64
    original_command = metadata["original_launch_command"]
    status = paths.status.read_text()
    assert "virtual rung `-1`" in status
    assert "one full row in memory" in status

    monkeypatch.setattr("sys.argv", ["probe_ut_charged_bridge.py", "--resume-test"])
    resumed = run_probe(
        max_u=10,
        output_prefix=prefix,
        progress_every=100,
        heartbeat_seconds=60.0,
        resume=True,
    )
    assert resumed.complete
    assert len(paths.rows.read_text().splitlines()) == 8
    resumed_metadata = json.loads(paths.metadata.read_text())
    assert resumed_metadata["original_launch_command"] == original_command
    assert resumed_metadata["last_command"] != original_command

    resumed_metadata["mechanics_sha256"] = "0" * 64
    paths.metadata.write_text(json.dumps(resumed_metadata))
    with pytest.raises(ValueError, match="source/mechanics fingerprint"):
        run_probe(
            max_u=10,
            output_prefix=prefix,
            progress_every=100,
            heartbeat_seconds=60.0,
            resume=True,
        )

    with pytest.raises(FileExistsError):
        run_probe(max_u=10, output_prefix=prefix)


def test_exact_profile_guard_leaves_durable_interpretable_partial_row(tmp_path) -> None:
    prefix = tmp_path / "guarded"
    with pytest.raises(RuntimeError, match="max-profiles-per-row=1"):
        run_probe(
            max_u=3,
            output_prefix=prefix,
            progress_every=10,
            heartbeat_seconds=60.0,
            max_profiles_per_row=1,
        )

    paths = output_paths(prefix)
    assert paths.rows.read_text() == ""
    partials = [json.loads(line) for line in paths.partials.read_text().splitlines()]
    assert partials[0]["record_type"] == "row_attempt_start"
    chunk = next(item for item in partials if item["record_type"] == "partial_stage_chunk")
    assert (chunk["stage"], chunk["start_ordinal"], chunk["end_ordinal"]) == (
        "enumerating_profiles",
        1,
        1,
    )
    checkpoint = json.loads(paths.checkpoint.read_text())
    assert "max-profiles-per-row=1" in checkpoint["failure"]
