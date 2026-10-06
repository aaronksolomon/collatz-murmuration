from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

from tools.build_ia_canonical_numbering import (
    audit_existing_labels,
    build_rows,
    csv_rows,
    render_csv,
)

ROOT = Path(__file__).resolve().parents[1]
IA_ROOT = ROOT / "docs" / "research" / "integer-admissibility"
WORKSPACE = IA_ROOT / "canonical-results-consolidation"
CHILDREN = WORKSPACE / "reference/canonical-child-topology.csv"
CANONICAL_RESULTS = IA_ROOT / "results/ia-canonical-results.md"
NUMBERING = WORKSPACE / "reference/canonical-live-numbering.csv"


def _tracked_rows() -> list[dict[str, str]]:
    with NUMBERING.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_existing_result_component_labels_are_exact_and_resolved() -> None:
    tags = audit_existing_labels(CANONICAL_RESULTS.read_text(encoding="utf-8"))

    assert len(tags) == 127
    assert len(set(tags)) == 127


def test_generated_numbering_matches_tracked_csv() -> None:
    generated = build_rows(csv_rows(CHILDREN))

    assert render_csv(generated) == NUMBERING.read_text(encoding="utf-8")


def test_numbering_exactly_covers_live_children() -> None:
    rows = _tracked_rows()
    live_children = {row["source_result"] for row in csv_rows(CHILDREN) if row["canonical_status"] == "live"}

    assert len(rows) == 62
    assert len({row["canonical_code"] for row in rows}) == 62
    assert {row["source_result"] for row in rows} == live_children
    assert [int(row["global_live_order"]) for row in rows] == list(range(1, 63))


def test_numbering_uses_accepted_family_ranges() -> None:
    rows = _tracked_rows()
    by_family: dict[str, list[str]] = {}
    for row in rows:
        by_family.setdefault(row["canonical_family"], []).append(row["canonical_code"])

    assert by_family == {
        "IA-R1": ["IA-R1.7", "IA-R1.8"],
        "IA-R2": [f"IA-R2.{suffix}" for suffix in range(12, 44)],
        "IA-R3": [f"IA-R3.{suffix}" for suffix in range(34, 43)],
        "IA-R5": [f"IA-R5.{suffix}" for suffix in range(13, 18)],
        "IA-R6": [f"IA-R6.{suffix}" for suffix in range(20, 23)],
        "IA-R7": [f"IA-R7.{suffix}" for suffix in range(5)],
        "IA-R8": [f"IA-R8.{suffix}" for suffix in range(5)],
        "IA-R9": ["IA-R9.0"],
    }
    assert Counter(row["canonical_family"] for row in rows) == Counter(
        {
            "IA-R1": 2,
            "IA-R2": 32,
            "IA-R3": 9,
            "IA-R5": 5,
            "IA-R6": 3,
            "IA-R7": 5,
            "IA-R8": 5,
            "IA-R9": 1,
        }
    )


def test_new_family_sources_have_exact_accepted_codes() -> None:
    codes = {row["source_result"]: row["canonical_code"] for row in _tracked_rows()}

    assert codes["CB-R1"] == "IA-R7.0"
    assert codes["CB-R9"] == "IA-R7.4"
    assert codes["CBR-R8"] == "IA-R8.0"
    assert codes["RBN-R12c"] == "IA-R8.4"
    assert codes["CB-R11"] == "IA-R9.0"
