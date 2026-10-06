from __future__ import annotations

import csv
import io
import json
from itertools import combinations
from pathlib import Path

import pytest

from collatz.cycles import cyclic_numerator
from tools.probe_eis_critical_types import (
    DEFAULT_ROWS,
    canonical_rotation,
    critical_type,
    numerator_from_positions,
    output_paths,
    row_parameters,
    run_probe,
    satisfies_probe_hypotheses,
    word_from_positions,
)


def test_default_panel_is_exactly_the_eligible_panel_through_23() -> None:
    eligible = tuple((n, u) for n in range(1, 24) for u in range(1, n) if satisfies_probe_hypotheses(n, u))
    assert eligible == DEFAULT_ROWS
    assert sum(__import__("math").comb(n, u) for n, u in DEFAULT_ROWS) == 2_789_020


def test_numerator_and_critical_type_match_direct_definitions() -> None:
    n, u = 8, 5
    _, _, threshold = row_parameters(n, u)
    for positions in combinations(range(n), u):
        word = word_from_positions(positions, n)
        assert numerator_from_positions(positions, u) == cyclic_numerator(tuple(map(int, word)))
        sigma, k, prefix_weight = critical_type(positions, n, threshold)
        prefix_depths = [index + sum(map(int, word[:index])) for index in range(1, n + 1)]
        assert k == next(index for index, depth in enumerate(prefix_depths, start=1) if depth >= threshold)
        assert prefix_weight == word[:k].count("1")
        assert sigma == k + prefix_weight


def test_canonical_rotation() -> None:
    word = "10110000"
    expected = min(word[shift:] + word[:shift] for shift in range(len(word)))
    assert canonical_rotation(word) == expected
    assert canonical_rotation(word[3:] + word[:3]) == expected


def test_small_probe_streams_and_counts_exactly(tmp_path: Path) -> None:
    prefix = tmp_path / "critical"
    output = io.StringIO()
    result = run_probe(
        rows=((8, 5),),
        output_prefix=prefix,
        checkpoint_words=7,
        heartbeat_seconds=0.001,
        session_name="test-critical",
        command="test command",
        out=output,
        enforce_hypotheses=False,
    )
    paths = output_paths(prefix)
    row = next(csv.DictReader(paths.rows.open(encoding="utf-8")))
    types = tuple(csv.DictReader(paths.types.open(encoding="utf-8")))
    zeros = tuple(csv.DictReader(paths.zero.open(encoding="utf-8")))
    assert result["status"] == "complete"
    assert result["total_processed"] == 56
    assert int(row["processed_words"]) == 56
    assert sum(int(record["language_count"]) for record in types) == 56
    assert sum(int(record["H_crit"]) for record in types) == len(zeros)
    assert json.loads(paths.checkpoint.read_text(encoding="utf-8"))["status"] == "complete"
    assert all(path.exists() for path in paths.all_paths())
    assert "[progress]" in output.getvalue()
    assert "[complete]" in output.getvalue()


def test_probe_refuses_overwrite_and_rejects_ineligible_row(tmp_path: Path) -> None:
    prefix = tmp_path / "critical"
    output_paths(prefix).events.write_text("partial\n", encoding="utf-8")
    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            rows=(DEFAULT_ROWS[0],),
            output_prefix=prefix,
            checkpoint_words=10,
            heartbeat_seconds=1.0,
            session_name="test-critical",
            command="test command",
        )
    with pytest.raises(ValueError, match="fail the exact probe hypotheses"):
        run_probe(
            rows=((8, 5),),
            output_prefix=tmp_path / "ineligible",
            checkpoint_words=10,
            heartbeat_seconds=1.0,
            session_name="test-critical",
            command="test command",
        )
