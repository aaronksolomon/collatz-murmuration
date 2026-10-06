from __future__ import annotations

import csv
import io
from pathlib import Path

from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_oac_variational_bottom_shapes import (
    lower_mechanical_increments,
    row_denominator,
)
from tools.probe_sza_residual_tower import (
    apply_transfer,
    canonical_tower,
    parse_row,
    real_first_hit_data,
    run_probe,
    suffix_code,
    suffix_data,
)


def _height_two_bridge() -> tuple[int, ...]:
    return next(bridge for bridge in iter_legal_bridges(5, 3) if max(bridge) == 2)


def test_parse_row_requires_strict_cycle_facing_domain() -> None:
    assert parse_row("8/5") == (8, 5)


def test_canonical_tower_satisfies_source_and_residual_recurrences() -> None:
    increments = lower_mechanical_increments(5, 3)
    denominator = row_denominator(5, 3)
    tower = canonical_tower(_height_two_bridge(), increments=increments, denominator=denominator)
    assert tower.height == 2
    for height in range(1, tower.height + 1):
        previous = tower.levels[height - 1]
        current = tower.levels[height]
        assert current.source == tuple(2 * previous.source[phase] - current.mask[phase] for phase in range(5))
        assert current.residual == tuple(
            current.mask[phase]
            + 2 * previous.residual[phase]
            - apply_transfer(tower.steps[height - 1], increments)[phase]
            for phase in range(5)
        )


def test_suffix_code_is_the_unique_transfer_solution_modulo_power_of_two() -> None:
    increments = lower_mechanical_increments(5, 3)
    denominator = row_denominator(5, 3)
    mask_sum = (1, 0, 3, 2, 1)
    code = suffix_code(mask_sum, increments, denominator, depth=3)
    assert tuple(value % 8 for value in apply_transfer(code, increments)) == tuple(value % 8 for value in mask_sum)


def test_suffix_survival_matches_terminal_residual_divisibility() -> None:
    increments = lower_mechanical_increments(5, 3)
    denominator = row_denominator(5, 3)
    tower = canonical_tower(_height_two_bridge(), increments=increments, denominator=denominator)
    depth, codes = suffix_data(tower, increments=increments, denominator=denominator)
    terminal = tower.levels[-1].residual
    expected = 0
    for candidate in range(1, tower.height + 1):
        if all(value % (1 << candidate) == 0 for value in terminal):
            expected = candidate
        else:
            break
    assert depth == expected
    assert len(codes) == expected


def test_real_first_hit_gate_accepts_height_one_vacuously() -> None:
    increments = lower_mechanical_increments(5, 3)
    denominator = row_denominator(5, 3)
    bridge = next(bridge for bridge in iter_legal_bridges(5, 3) if max(bridge) == 1)
    tower = canonical_tower(bridge, increments=increments, denominator=denominator)
    assert real_first_hit_data(tower, denominator) == (True, None)


def test_run_probe_streams_checked_artifacts(tmp_path: Path) -> None:
    prefix = tmp_path / "tower"
    output = io.StringIO()
    metadata = run_probe(
        rows=[(8, 5)],
        output_prefix=prefix,
        heartbeat_seconds=0.001,
        checkpoint_every=1,
        session_name="test_tower",
        log_path=tmp_path / "tower.log",
        command="test command",
        out=output,
    )
    assert metadata["status"] == "complete"
    assert metadata["completed_rows"] == 1
    assert prefix.with_name("tower_bridges.csv").exists()
    assert prefix.with_name("tower_depths.csv").exists()
    with prefix.with_name("tower_rows.csv").open(newline="", encoding="utf-8") as handle:
        row = next(csv.DictReader(handle))
    assert int(row["legal_bridges"]) == 7
    assert "Status: complete" in prefix.with_name("tower_summary.md").read_text()
    assert "[complete]" in output.getvalue()
