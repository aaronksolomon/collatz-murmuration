from __future__ import annotations

import csv
import io
from pathlib import Path

from tools.probe_ia14_hc0_reference import (
    DEFAULT_ROWS,
    output_paths,
    parse_rows,
    prefix_suffix_rows,
    rho_by_definition,
    run_probe,
    word_key,
)


def test_default_panel_is_exact_and_bounded() -> None:
    rows = parse_rows(DEFAULT_ROWS)
    assert len(rows) == 16
    assert sum(row.expected_profiles for row in rows) == 23_091
    assert sum((row.n - 1) * row.expected_profiles for row in rows) == 410_770
    assert rows[-1].n == 20
    assert rows[-1].u == 11
    assert rows[-1].expected_profiles == 8_398


def test_affine_rows_recover_the_direct_numerator() -> None:
    word = (1, 0, 1, 0, 1)
    denominator = (1 << len(word)) - 3 ** sum(word)
    direct = rho_by_definition(word)
    assert word_key(word) == 21
    rows = tuple(prefix_suffix_rows(word, u=sum(word), denominator=denominator))
    assert len(rows) == len(word) - 1
    assert all((row["anchor_mod_D"] + row["suffix_term_mod_D"]) % denominator == direct % denominator for row in rows)


def test_tiny_probe_streams_a_complete_lossless_oracle(tmp_path: Path) -> None:
    prefix = tmp_path / "hc0"
    output = io.StringIO()
    state = run_probe(
        rows=parse_rows("5:3,7:4"),
        output_prefix=prefix,
        checkpoint_every=1,
        heartbeat_seconds=0.001,
        wall_seconds=30,
        session_name="test-hc0",
        log_path=tmp_path / "hc0.log",
        command="test command",
        out=output,
    )
    assert state["status"] == "complete"
    assert state["rows_completed"] == 2
    assert state["profiles"] == 7
    assert state["incidences"] == 38
    assert state["rho_checks"] == 7
    assert state["affine_checks"] == 38
    for path in output_paths(prefix).all_paths():
        assert path.exists()
    with output_paths(prefix).cuts.open(newline="") as handle:
        cuts = list(csv.DictReader(handle))
    assert len(cuts) == 10
    assert all(int(row["empty_prefix_rows"]) == 0 for row in cuts)
    assert all(int(row["empty_suffix_columns"]) == 0 for row in cuts)
    assert "[complete]" in output.getvalue()


def test_probe_refuses_to_overwrite_outputs(tmp_path: Path) -> None:
    prefix = tmp_path / "hc0"
    output_paths(prefix).words.touch()
    try:
        run_probe(
            rows=parse_rows("5:3"),
            output_prefix=prefix,
            checkpoint_every=1,
            heartbeat_seconds=1,
            wall_seconds=30,
            session_name="test-hc0",
            log_path=tmp_path / "hc0.log",
            command="test command",
        )
    except FileExistsError:
        pass
    else:
        raise AssertionError("probe overwrote an existing artifact")
