import csv
import json
import sqlite3
from pathlib import Path

from tools.probe_ctf_scale_orbits import (
    MAX_PROJECTED_OUTPUT_BYTES,
    MAX_PROJECTED_RUNTIME_SECONDS,
    StateGraph,
    _initialize_database,
    apply_bridge,
    canonical_cycle,
    class_order,
    cycle_digest,
    debt_step,
    evaluate_profile_warning_gates,
    multiplicative_order_two,
    reconstruct_source,
    run_probe,
    verify_cycle_certificate,
)


def test_preregistered_profile_warning_gate_boundaries() -> None:
    at_bounds = evaluate_profile_warning_gates(
        period=8,
        shadow_period=4,
        transient=13,
        u=3,
        height=1,
        certificate_bytes=99,
        explicit_orbit_bytes=100,
    )
    assert at_bounds == {
        "period_shadow_warning": 0,
        "transient_bound": 13,
        "transient_bound_warning": 0,
        "certificate_size_warning": 0,
    }

    crossed = evaluate_profile_warning_gates(
        period=9,
        shadow_period=4,
        transient=14,
        u=3,
        height=1,
        certificate_bytes=100,
        explicit_orbit_bytes=100,
    )
    assert crossed == {
        "period_shadow_warning": 1,
        "transient_bound": 13,
        "transient_bound_warning": 1,
        "certificate_size_warning": 1,
    }
    assert (
        evaluate_profile_warning_gates(
            period=1,
            shadow_period=1,
            transient=0,
            u=3,
            height=None,
            certificate_bytes=1,
            explicit_orbit_bytes=2,
        )["transient_bound_warning"]
        is None
    )


def test_debt_step_reconstructs_source_and_rotates_class() -> None:
    increments = (0, 1, 1)
    source = (2, 2, 1)
    bits = []
    state = source
    for _ in range(6):
        bit, state = debt_step(increments, state)
        bits.append(bit)
    assert reconstruct_source(increments, bits, state) == source
    assert apply_bridge(increments, (1, 0, 1)) == (-3, 4, 1)


def test_algebraic_orders_and_cycle_certificate() -> None:
    assert class_order(47, 0) == 1
    assert class_order(47, 5) == 47
    assert multiplicative_order_two(5) == 4
    assert multiplicative_order_two(47) == 23

    increments = (0, 1, 1)
    state = (2, 2, 1)
    seen = {}
    orbit = []
    while state not in seen:
        seen[state] = len(orbit)
        orbit.append(state)
        _, state = debt_step(increments, state)
    cycle = canonical_cycle(orbit[seen[state] :])
    digest = cycle_digest(increments, cycle)
    assert len(cycle) == 4
    assert verify_cycle_certificate(increments, cycle[0], len(cycle), digest)
    assert not verify_cycle_certificate(increments, cycle[0], len(cycle) + 1, digest)


def test_state_graph_shares_a_cycle_between_starts() -> None:
    connection = sqlite3.connect(":memory:")
    _initialize_database(connection)
    row_id = int(
        connection.execute(
            """
            INSERT INTO rows (n, u, denominator, increments, weights)
            VALUES (5, 3, 5, '[0,1,1]', '[9,6,8]')
            """
        ).lastrowid
    )
    certificates = []

    class Writer:
        def write(self, value):
            certificates.append(value)

        def flush(self):
            return None

    graph = StateGraph(
        connection=connection,
        row_id=row_id,
        n=5,
        u=3,
        increments=(0, 1, 1),
        weights=(9, 6, 8),
        denominator=5,
        cycle_writer=Writer(),
        progress=lambda _label: None,
        max_states_per_trace=100,
    )
    _, first = graph.trace((2, 2, 1))
    states_after_first = graph.new_states
    _, shared_tail = debt_step((0, 1, 1), (2, 2, 1))
    _, second = graph.trace(shared_tail)
    assert first.period == second.period == 4
    assert first.cycle_id == second.cycle_id
    assert graph.new_states < states_after_first + second.transient + second.period
    assert len(certificates) == 1


def test_small_probe_writes_shared_pilot_and_frozen_controls(tmp_path) -> None:
    input_path = tmp_path / "ctf.csv"
    with input_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=(
                "ordinal",
                "n",
                "u",
                "height",
                "bridge",
                "cap_residues",
                "proper_zero_depths",
                "cap_primitive",
                "full_zero",
            ),
        )
        writer.writeheader()
        writer.writerow(
            {
                "ordinal": 1,
                "n": 5,
                "u": 3,
                "height": 1,
                "bridge": "[0,0,1,0]",
                "cap_residues": "[3,3]",
                "proper_zero_depths": "[]",
                "cap_primitive": 1,
                "full_zero": 0,
            }
        )

    output_prefix = tmp_path / "pilot"
    metadata = run_probe(
        input_path=input_path,
        rows=((5, 3),),
        output_prefix=output_prefix,
        include_controls=True,
        checkpoint_every=10,
        progress_seconds=60,
        max_materialized_shadow_period=100,
        max_states_per_trace=1_000,
        threshold_max_states_per_profile=1_000,
        baseline_full_response_seconds=0,
        session_name="test",
        log_path=tmp_path / "pilot.log",
        command="test",
    )
    assert metadata["status"] == "complete"
    assert metadata["selected_legal_profiles"] == 1
    assert metadata["maximum_period"] == 4
    assert metadata["deferred_profiles"] == 0
    assert set(metadata["resource_estimates"]["scenarios"]) == {
        "stable_observed_sharing",
        "no_cross_profile_sharing",
        "threshold_envelope",
    }

    connection = sqlite3.connect(tmp_path / "pilot_states.sqlite")
    legal = connection.execute(
        """
        SELECT status, class_order, shadow_period, vector_period,
               reconstruction_ok, synchronization_zero,
               period_shadow_warning, transient_bound,
               transient_bound_warning, profile_certificate_bytes,
               explicit_orbit_bytes, certificate_size_warning
        FROM profiles WHERE input_ordinal = 1
        """
    ).fetchone()
    assert legal[:9] == ("complete", 5, 4, 4, 1, 0, 0, 13, 0)
    assert legal[9] > 0
    assert legal[10] > 0
    assert legal[11] == int(legal[9] >= legal[10])

    legal_memberships = {
        row[0]
        for row in connection.execute(
            """
            SELECT universe FROM profile_memberships
            WHERE profile_id = (
                SELECT profile_id FROM profiles WHERE input_ordinal = 1
            )
            """
        )
    }
    assert {"U0", "U3", "U4", "U5"} <= legal_memberships
    guaranteed_memberships = {
        row[0]
        for row in connection.execute(
            """
            SELECT m.universe FROM profile_memberships m
            JOIN profiles p ON p.profile_id = m.profile_id
            WHERE p.source = '[5,5,5]'
            """
        )
    }
    assert {"U0", "U1"} <= guaranteed_memberships
    ray_memberships = {
        row[0]
        for row in connection.execute(
            """
            SELECT m.universe FROM profile_memberships m
            JOIN profiles p ON p.profile_id = m.profile_id
            WHERE p.source = '[10,10,5]'
            """
        )
    }
    assert {"U0", "U1", "U2"} <= ray_memberships
    assert connection.execute("SELECT COUNT(*) FROM states").fetchone()[0] > 10
    assert connection.execute("SELECT COUNT(*) FROM paired_states").fetchone()[0] > 0
    assert connection.execute("SELECT COUNT(*) FROM cycles").fetchone()[0] > 0
    connection.close()

    universe_rows = list(csv.DictReader((tmp_path / "pilot_universes.csv").open(encoding="utf-8")))
    universes = {row["universe"] for row in universe_rows}
    assert {"U0", "U1", "U2", "U3", "U4", "U5"} <= universes
    persisted = json.loads((tmp_path / "pilot_metadata.json").read_text(encoding="utf-8"))
    assert persisted["status"] == "complete"
    assert persisted["period_shadow_warning_profiles"] == 0
    assert persisted["transient_bound_warning_profiles"] == 0
    assert persisted["certificate_size_warning_profiles"] == connection_warning_count(tmp_path / "pilot_states.sqlite")
    assert persisted["thresholds"]["max_projected_runtime_seconds"] == MAX_PROJECTED_RUNTIME_SECONDS
    assert persisted["thresholds"]["max_projected_output_bytes"] == MAX_PROJECTED_OUTPUT_BYTES
    assert persisted["input_preflight_elapsed_seconds"] >= 0
    assert persisted["control_build_elapsed_seconds"] >= 0
    assert persisted["orbit_analysis_elapsed_seconds"] > 0
    estimates = persisted["resource_estimates"]
    assert estimates["primary_scenario"] == "stable_observed_sharing"
    for scenario in estimates["scenarios"].values():
        assert scenario["runtime_gate_crossed"] == (
            scenario["projected_runtime_seconds"] > MAX_PROJECTED_RUNTIME_SECONDS
        )
        assert scenario["output_gate_crossed"] == (scenario["projected_output_bytes"] > MAX_PROJECTED_OUTPUT_BYTES)
    assert persisted["sqlite_wal_checkpoint"]["completed_before_artifact_measurement"]
    artifact_names = (
        "pilot_states.sqlite",
        "pilot_cycles.jsonl",
        "pilot_rows.csv",
        "pilot_universes.csv",
    )
    assert persisted["output_bytes"] == sum((tmp_path / name).stat().st_size for name in artifact_names)


def connection_warning_count(database_path: Path) -> int:
    connection = sqlite3.connect(database_path)
    count = int(connection.execute("SELECT COALESCE(SUM(certificate_size_warning), 0) FROM profiles").fetchone()[0])
    connection.close()
    return count
