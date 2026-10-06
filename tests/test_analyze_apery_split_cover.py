"""Tests for Apéry split-cover signature analysis."""

from __future__ import annotations

import json
from pathlib import Path

from tools.analyze_apery_split_cover import analyze, markdown_report, prime_state, signature


def _local(prime: int, state: str) -> dict[str, object]:
    return {
        "prime": prime,
        "exponent": 1,
        "binary_gcd_degree": int(state in {"D", "O", "B"}),
        "ternary_gcd_degree": int(state in {"D", "O", "T"}),
        "endpoint_zero": state == "D",
    }


def _write_jsonl(path: Path, records: list[dict[str, object]]) -> None:
    path.write_text("".join(json.dumps(record) + "\n" for record in records), encoding="utf-8")


def test_prime_state_and_signature() -> None:
    assert [prime_state(_local(5, state)) for state in ("D", "O", "B", "T", "0")] == [
        "D",
        "O",
        "B",
        "T",
        "0",
    ]
    assert signature({"local": [_local(5, "O"), _local(7, "D"), _local(11, "0")]}) == "5:O|7:D|11:0"


def test_analysis_deduplicates_and_obeys_checkpoint_cutoff(tmp_path: Path) -> None:
    rows = tmp_path / "rows.jsonl"
    saturations = tmp_path / "sat.jsonl"
    checkpoint = tmp_path / "checkpoint.json"
    _write_jsonl(
        rows,
        [
            {
                "u": 10,
                "denominator": 385,
                "factors": [[5, 1], [7, 1], [11, 1]],
                "profiles_checked_this_process": 100,
            }
        ],
    )
    candidate = {
        "u": 10,
        "profile_index": 8,
        "bridge": [0, 1],
        "apery_exponents": [0, 3],
        "pair_factor": 35,
        "diagonal_factor": 7,
        "off_factor": 5,
        "local": [_local(5, "O"), _local(7, "D"), _local(11, "0")],
    }
    _write_jsonl(
        saturations,
        [
            candidate | {"saturated_prime": 5},
            candidate | {"saturated_prime": 7},
            {"u": 11, "profile_index": 4, "local": [_local(13, "O")]},
            {"u": 11, "profile_index": 6, "local": [_local(13, "O")]},
        ],
    )
    checkpoint.write_text(
        json.dumps(
            {
                "current_u": 11,
                "current_profile_index": 5,
                "profiles_checked": 104,
                "rows_completed": 1,
                "global_hits": 0,
            }
        ),
        encoding="utf-8",
    )

    report = analyze(rows_path=rows, saturations_path=saturations, checkpoint_path=checkpoint)
    row10, row11 = report["rows"]

    assert report["accepted_saturation_records"] == 3
    assert report["unique_saturation_candidates"] == 2
    assert report["duplicate_saturation_records"] == 1
    assert row10["near_complete_candidates"] == 1
    assert row10["near_complete_profiles"][0]["profile_index"] == 8
    assert row10["signature_counts"] == {"5:O|7:D|11:0": 1}
    assert row11["global_candidates"] == 1
    assert row11["processed_nonzero_profiles"] == 4


def test_completed_checkpoint_omits_next_partial_row(tmp_path: Path) -> None:
    rows = tmp_path / "rows.jsonl"
    saturations = tmp_path / "sat.jsonl"
    checkpoint = tmp_path / "checkpoint.json"
    _write_jsonl(
        rows,
        [
            {
                "u": 3,
                "denominator": 5,
                "factors": [[5, 1]],
                "profiles_checked_this_process": 1,
            }
        ],
    )
    _write_jsonl(saturations, [])
    checkpoint.write_text(
        json.dumps(
            {
                "status": "complete / no global split-cover hit",
                "current_u": 4,
                "current_profile_index": 0,
                "profiles_checked": 1,
                "rows_completed": 1,
                "global_hits": 0,
            }
        ),
        encoding="utf-8",
    )

    report = analyze(rows_path=rows, saturations_path=saturations, checkpoint_path=checkpoint)

    assert report["probe_complete"] is True
    assert [row["u"] for row in report["rows"]] == [3]
    rendered = markdown_report(report)
    assert "completed exact probe" in rendered
    assert "partial" not in rendered
