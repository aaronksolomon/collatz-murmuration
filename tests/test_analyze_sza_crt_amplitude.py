from __future__ import annotations

import csv
from pathlib import Path

from tools.analyze_sza_crt_amplitude import summarize, write_summary


def test_summarize_separates_rank_and_integrality(tmp_path: Path) -> None:
    source = tmp_path / "bridges.csv"
    fields = (
        "n",
        "u",
        "top_rank",
        "gate_survivor",
        "terminal_hit",
        "height",
        "crt_a1_candidate_count",
        "crt_a2_candidate_count",
        "low_rank_amplitudes",
        "cap_floor",
    )
    with source.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerow(
            {
                "n": 13,
                "u": 8,
                "top_rank": 1,
                "gate_survivor": 0,
                "terminal_hit": 0,
                "height": 2,
                "crt_a1_candidate_count": 0,
                "crt_a2_candidate_count": 0,
                "low_rank_amplitudes": '["7/3"]',
                "cap_floor": 100,
            }
        )
        writer.writerow(
            {
                "n": 13,
                "u": 8,
                "top_rank": 3,
                "gate_survivor": 1,
                "terminal_hit": 0,
                "height": 2,
                "crt_a1_candidate_count": 2,
                "crt_a2_candidate_count": 1,
                "low_rank_amplitudes": "[]",
                "cap_floor": 100,
            }
        )
    summaries = summarize([source])
    summary = summaries[(13, 8)]
    assert summary["positive"] == 2
    assert summary["survivors"] == 1
    assert summary["rank_survivors"][3] == 1
    assert summary["low_rank_failures"]["nonintegral"] == 1

    output = tmp_path / "summary.md"
    write_summary(output, summaries, [source])
    text = output.read_text(encoding="utf-8")
    assert "supporting evidence only" in text
    assert "Rank three" in text
