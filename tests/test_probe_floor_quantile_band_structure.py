from __future__ import annotations

import csv
import json

from tools.probe_floor_quantile_band_structure import _rank_window, parse_args, run_probe
from tools.probe_random_word_floor_distribution import parse_args as parse_baseline_args
from tools.probe_random_word_floor_distribution import run_probe as run_baseline_probe


def test_default_rank_windows_match_declared_ten_thousand_sample_bands() -> None:
    assert _rank_window(10_000, 300, 0.10) == (850, 1150)
    assert _rank_window(10_000, 300, 0.50) == (4850, 5150)
    assert _rank_window(10_000, 300, 0.90) == (8850, 9150)
    assert _rank_window(10_000, 300, 0.985) == (9700, 10_000)


def test_probe_streams_equal_matched_bands(tmp_path) -> None:
    baseline_records = tmp_path / "baseline.csv"
    baseline_args = parse_baseline_args(
        [
            "--length",
            "12",
            "--samples",
            "200",
            "--flush-every",
            "20",
            "--output-records",
            str(baseline_records),
            "--output-summary",
            str(tmp_path / "baseline_summary.csv"),
            "--progress",
            str(tmp_path / "baseline_progress.json"),
        ]
    )
    run_baseline_probe(baseline_args)

    paths = {name: tmp_path / f"{name}.csv" for name in ("features", "profiles", "summary", "levels")}
    progress = tmp_path / "progress.json"
    args = parse_args(
        [
            "--input-records",
            str(baseline_records),
            "--row",
            "12",
            "--band-size",
            "10",
            "--plot-words",
            "4",
            "--flush-every",
            "5",
            "--output-features",
            str(paths["features"]),
            "--output-profiles",
            str(paths["profiles"]),
            "--output-summary",
            str(paths["summary"]),
            "--output-level-summary",
            str(paths["levels"]),
            "--progress",
            str(progress),
        ]
    )
    run_probe(args)

    with paths["features"].open(newline="") as handle:
        feature_rows = list(csv.DictReader(handle))
    with paths["profiles"].open(newline="") as handle:
        profile_rows = list(csv.DictReader(handle))
    with paths["summary"].open(newline="") as handle:
        summary_rows = list(csv.DictReader(handle))
    with paths["levels"].open(newline="") as handle:
        level_rows = list(csv.DictReader(handle))

    assert len(feature_rows) == 40
    assert len(profile_rows) == 4 * 4 * 12
    assert len(summary_rows) == 4
    assert len(level_rows) == 4 * 15
    assert {row["band"] for row in feature_rows} == {"low", "median", "upper", "tail"}
    assert {int(row["band_samples"]) for row in summary_rows} == {10}
    assert json.loads(progress.read_text())["status"] == "complete"
    assert json.loads(progress.read_text())["accepted"] == 40
