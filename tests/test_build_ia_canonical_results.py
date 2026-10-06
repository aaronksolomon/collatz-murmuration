from __future__ import annotations

import csv
import re
from pathlib import Path

from tools.build_ia_canonical_results import (
    FAMILY_FILES,
    build_text,
    validate_text,
)

ROOT = Path(__file__).resolve().parents[1]
IA_ROOT = ROOT / "docs" / "research" / "integer-admissibility"
WORKSPACE = IA_ROOT / "canonical-results-consolidation"
FAMILY_DIR = WORKSPACE / "family-drafts"
NUMBERING = WORKSPACE / "reference/canonical-live-numbering.csv"
RESULTS = IA_ROOT / "results/ia-canonical-results.md"
LINK_PATTERN = re.compile(r"\]\(([^)]+)\)")


def _numbering_rows() -> list[dict[str, str]]:
    with NUMBERING.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_integrated_results_match_family_drafts() -> None:
    generated = build_text(FAMILY_DIR, RESULTS)

    validate_text(generated, _numbering_rows())
    assert generated == RESULTS.read_text(encoding="utf-8")
    assert len(FAMILY_FILES) == 9


def test_integrated_results_cover_all_numbered_codes_and_family_cores() -> None:
    text = RESULTS.read_text(encoding="utf-8")
    headings = set(re.findall(r"^### (IA-R[1-9]\.\d+[a-z]?)\b", text, flags=re.MULTILINE))
    numbered = {row["canonical_code"] for row in _numbering_rows()}
    cores = {f"IA-R{family}.0" for family in range(1, 10)}

    assert len(numbered) == 62
    assert headings == numbered | cores


def test_integrated_results_have_no_conjecture_or_family_source_map() -> None:
    text = RESULTS.read_text(encoding="utf-8")

    assert "IA-CJ" not in text
    assert not re.search(r"\*\*Status:\s*Conject", text, flags=re.IGNORECASE)
    assert not re.search(r"^### Source(?: And Dependency)? Map\s*$", text, flags=re.MULTILINE)


def test_integrated_local_links_resolve() -> None:
    text = RESULTS.read_text(encoding="utf-8")
    broken: list[str] = []
    for raw_target in LINK_PATTERN.findall(text):
        target = raw_target.strip().strip("<>")
        if not target or target.startswith(("#", "mailto:")) or "://" in target:
            continue
        path_part = target.split("#", 1)[0]
        if not (RESULTS.parent / path_part).exists():
            broken.append(target)

    assert broken == []
