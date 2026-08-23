from __future__ import annotations

import csv
import io
import json
from itertools import combinations
from pathlib import Path

import pytest

from tools.probe_eis_relaxed_fibers import (
    nearby_moduli,
    output_paths,
    run_probe,
    unrank_combination,
)


def test_nearby_moduli_match_the_preregistered_panel() -> None:
    expected_offsets = {
        (17, 10): (-6, -4, 0, 2, 6),
        (18, 11): (-6, -2, 0, 4, 6),
        (19, 11): (-6, -4, 0, 2, 6),
        (21, 13): (-6, -4, 0, 2, 6),
        (22, 13): (-6, -2, 0, 4, 6),
        (23, 13): (-6, -4, 0, 2, 6),
        (23, 14): (-6, -4, 0, 2, 6),
    }
    for (n, u), offsets in expected_offsets.items():
        determinant = 2**n - 3**u
        assert tuple(modulus - determinant for modulus in nearby_moduli(n, u)) == offsets


def test_combination_unranking_matches_itertools() -> None:
    expected = tuple(combinations(range(8), 5))
    assert tuple(unrank_combination(8, 5, rank) for rank in range(len(expected))) == expected
    with pytest.raises(ValueError, match="outside"):
        unrank_combination(8, 5, len(expected))


def test_small_probe_streams_exact_triple_witnesses(tmp_path: Path) -> None:
    prefix = tmp_path / "relaxed"
    output = io.StringIO()
    result = run_probe(
        rows=((17, 10),),
        output_prefix=prefix,
        checkpoint_evaluations=500,
        heartbeat_seconds=0.001,
        session_name="test-relaxed",
        command="test command",
        out=output,
    )
    paths = output_paths(prefix)
    moduli = tuple(csv.DictReader(paths.moduli.open(encoding="utf-8")))
    triples = tuple(csv.DictReader(paths.triples.open(encoding="utf-8")))
    checkpoint = json.loads(paths.checkpoint.read_text(encoding="utf-8"))
    assert result["status"] == "complete"
    assert result["completed_moduli"] == 5
    assert result["total_evaluations"] == 5 * 19_448
    assert len(moduli) == 5
    assert sum(int(row["processed_words"]) for row in moduli) == 5 * 19_448
    assert sum(int(row["triple_fibers"]) for row in moduli) == len(triples)
    assert all(len(row["witness_words"].split(";")) == 3 for row in triples)
    assert checkpoint["status"] == "complete"
    assert all(path.exists() for path in paths.all_paths())
    assert "[progress]" in output.getvalue()
    assert "[complete]" in output.getvalue()


def test_probe_refuses_overwrite(tmp_path: Path) -> None:
    prefix = tmp_path / "relaxed"
    output_paths(prefix).events.write_text("partial\n", encoding="utf-8")
    with pytest.raises(FileExistsError, match="refusing to overwrite"):
        run_probe(
            rows=((17, 10),),
            output_prefix=prefix,
            checkpoint_evaluations=100,
            heartbeat_seconds=1.0,
            session_name="test-relaxed",
            command="test command",
        )
