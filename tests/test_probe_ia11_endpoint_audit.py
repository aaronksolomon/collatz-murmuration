from __future__ import annotations

import csv
import io
import json
from pathlib import Path

from tools.probe_ia11_endpoint_audit import (
    Profile,
    RowState,
    collision_record,
    factor_prime_powers,
    flat_endpoint,
    ideal_from_bridge,
    inverse_knight_unit,
    output_paths,
    run_probe,
)


def test_legacy_first_pair_is_separated_by_flat_normalization() -> None:
    u, z, denominator = 5, 3, 13
    left_bridge = (0, 0, 1, 1, 1, 0)
    right_bridge = (0, 0, 1, 1, 2, 0)
    alpha = inverse_knight_unit(u, z, denominator)
    left_ideal = ideal_from_bridge(u, z, left_bridge)
    right_ideal = ideal_from_bridge(u, z, right_bridge)
    assert left_ideal == frozenset({1, 2, 4})
    assert right_ideal == frozenset({1, 2, 4, 7})
    left_flat = flat_endpoint(left_ideal, alpha=alpha, modulus=denominator)
    right_flat = flat_endpoint(right_ideal, alpha=alpha, modulus=denominator)
    assert (left_flat, right_flat) == (12, 6)

    left = Profile(1, left_bridge, 1, 12, left_flat, False, left_ideal, 0)
    right = Profile(2, right_bridge, 2, 12, right_flat, False, right_ideal, 0)
    state = RowState(
        u=u,
        z=z,
        denominator=denominator,
        alpha=alpha,
        prime_powers=(13,),
        divisors=(13,),
    )
    record = collision_record(left, right, state=state, pair_kind="legacy_ssr")
    assert record["is_flat_collision"] == 0
    assert record["nested"] == 1
    assert record["component_count"] == 1
    assert record["component_cells"] == "[[7]]"
    assert record["signed_weight_sum_mod_d"] != 0


def test_run_probe_streams_normalization_and_coverage_outputs(tmp_path: Path) -> None:
    input_path = tmp_path / "bridges.csv"
    u, z, denominator = 3, 2, 5
    bridge = (0, 0, 1, 0)
    alpha = inverse_knight_unit(u, z, denominator)
    ideal = ideal_from_bridge(u, z, bridge)
    endpoint = flat_endpoint(ideal, alpha=alpha, modulus=denominator)
    with input_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=(
                "n",
                "u",
                "z",
                "denominator",
                "ordinal",
                "bridge",
                "height",
                "endpoint_class",
                "terminal_hit",
            ),
        )
        writer.writeheader()
        writer.writerow(
            {
                "n": u + z,
                "u": u,
                "z": z,
                "denominator": denominator,
                "ordinal": 2,
                "bridge": json.dumps(bridge),
                "height": 1,
                "endpoint_class": endpoint,
                "terminal_hit": int(endpoint == 0),
            }
        )

    prefix = tmp_path / "audit"
    output = io.StringIO()
    metadata = run_probe(
        input_path=input_path,
        output_prefix=prefix,
        heartbeat_seconds=0.001,
        checkpoint_every=1,
        session_name="test-audit",
        log_path=tmp_path / "audit.log",
        command="test command",
        out=output,
    )
    assert metadata["status"] == "complete"
    assert metadata["profiles_processed"] == 1
    assert metadata["rows_completed"] == 1
    assert metadata["linear_range_failures"] == 0
    for path in output_paths(prefix).all_paths():
        assert path.exists()
    assert "[complete]" in output.getvalue()
    assert factor_prime_powers(5) == ((5, 1, 5),)
