from __future__ import annotations

import csv
import io
import json
from pathlib import Path

from tools.probe_oac_variational_bottom_shapes import (
    lower_mechanical_increments,
    row_denominator,
)
from tools.probe_sza_parity_seam import (
    binary_boundary_word,
    classify_record,
    interval_theta,
    maximal_zero_corridors,
    proper_zero_subsums,
    run_probe,
)
from tools.probe_sza_residual_tower import canonical_tower

BRIDGE = (0, 0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0)


def _survivor_record(depth: int = 1) -> dict[str, str]:
    increments = lower_mechanical_increments(11, 7)
    denominator = row_denominator(11, 7)
    terminal = canonical_tower(BRIDGE, increments=increments, denominator=denominator).levels[-1].residual
    return {
        "ordinal": "124",
        "n": "18",
        "u": "11",
        "z": "7",
        "denominator": str(denominator),
        "bridge": json.dumps(BRIDGE),
        "terminal_residual": json.dumps(terminal),
        "dyadic_survival_depth": str(depth),
    }


def test_interval_theta_matches_two_step_contraction() -> None:
    values = (2, -1, 0)
    increments = (1, 0, 1)
    theta, terms = interval_theta(values, increments, start=0, length=2)
    assert theta == 3 * 2 + 4 * -1
    assert terms == ((0, 6), (1, -4))


def test_maximal_zero_corridors_are_cyclic_and_nonempty() -> None:
    assert maximal_zero_corridors((1, 0, 0, -1, 0)) == ((1, 3, 2), (4, 0, 1))


def test_proper_zero_subsums_are_exact() -> None:
    count, minimum = proper_zero_subsums(((0, 3), (1, -3), (2, 5)))
    assert count == 1
    assert minimum == 2


def test_binary_boundary_word_recovers_rooted_three_component_mask() -> None:
    boundary = (-1, 0, 1, -1, 1, -1, 1)
    word = binary_boundary_word(boundary)
    assert word == (0, 1, 1, 0, 1, 0, 1)


def test_classify_record_verifies_coupled_parent_and_corridors() -> None:
    classified, corridors = classify_record(_survivor_record())
    assert classified["aps_mismatch_centered"] == 1
    assert classified["rooted_loss_target_hit"] == 0
    assert int(classified["boundary_components"]) == 3
    assert all(record["aps_r24_binary_bound"] for record in corridors)
    assert all(record["aps_r24_ternary_bound"] for record in corridors)


def test_run_probe_streams_only_the_frozen_survivors(tmp_path: Path) -> None:
    input_path = tmp_path / "tower.csv"
    fields = tuple(_survivor_record())
    with input_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerow(_survivor_record())
        writer.writerow(_survivor_record(depth=0))
    prefix = tmp_path / "seam"
    output = io.StringIO()
    metadata = run_probe(
        input_path=input_path,
        output_prefix=prefix,
        expected_count=1,
        heartbeat_seconds=0.001,
        session_name="test_seam",
        log_path=tmp_path / "seam.log",
        command="test command",
        out=output,
    )
    assert metadata["status"] == "complete"
    assert metadata["input_records"] == 2
    assert metadata["classified_survivors"] == 1
    assert prefix.with_name("seam_objects.csv").exists()
    assert prefix.with_name("seam_corridors.csv").exists()
    assert "[complete]" in output.getvalue()
