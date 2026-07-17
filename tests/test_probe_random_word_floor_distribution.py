from __future__ import annotations

import csv
import random

from tools.probe_random_word_floor_distribution import (
    bridge_metrics,
    parse_args,
    positive_denominator_odd_steps,
    run_probe,
    uniform_fixed_weight_word,
)


def test_uniform_word_and_bridge_metrics() -> None:
    word = uniform_fixed_weight_word(65, 41, random.Random(7))

    assert len(word) == 65
    assert sum(word) == 41
    metrics = bridge_metrics(word)
    assert 1 <= metrics.max_walk_roots <= 41
    assert 0 < metrics.q_min <= metrics.q_max <= 41
    assert metrics.max_height >= 0


def test_default_rows_have_positive_denominator() -> None:
    for n in (65, 149, 233, 317, 401, 485, 1024):
        u = positive_denominator_odd_steps(n)
        assert 2**n > 3**u


def test_probe_streams_records_and_summary(tmp_path) -> None:
    records = tmp_path / "records.csv"
    summary = tmp_path / "summary.csv"
    progress = tmp_path / "progress.json"
    args = parse_args(
        [
            "--length",
            "12",
            "--samples",
            "8",
            "--flush-every",
            "2",
            "--output-records",
            str(records),
            "--output-summary",
            str(summary),
            "--progress",
            str(progress),
        ]
    )

    run_probe(args)

    with records.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    with summary.open(newline="") as handle:
        summaries = list(csv.DictReader(handle))
    assert len(rows) == 8
    assert len(summaries) == 1
    assert summaries[0]["n"] == "12"
    assert 0 < float(summaries[0]["floor_bridge_q_correlation"]) <= 1
    assert progress.read_text().find('"status": "complete"') >= 0
