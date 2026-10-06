import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-7-dispositions.csv"
)
SYMBOLIC = {"CRF-R36", *(f"WFE-W{i}" for i in range(1, 11))}
HISTORICAL = {"CRF-C1", "CRF-C2", "CBR-C1"}
INDEPENDENT = {"CRF-R36", "WFE-W5", "WFE-W8", "WFE-W9", "WFE-W10"}


def _anchors(markdown: str) -> set[str]:
    anchors = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        anchor = re.sub(r"[^\w\- ]", "", heading.strip().lower())
        anchors.add(re.sub(r"\s", "-", anchor))
    return anchors


def test_wave_7_has_exact_green_and_diagnostic_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == SYMBOLIC | HISTORICAL
    assert len(rows) == 14

    by_result = {row["source_result"]: row for row in rows}
    assert {
        result
        for result in SYMBOLIC
        if by_result[result]["canonical_disposition"] == "Retained separate"
    } == INDEPENDENT
    assert {
        result
        for result in HISTORICAL
        if by_result[result]["canonical_disposition"] == "Historical or diagnostic only"
    } == HISTORICAL
    assert {by_result[result]["canonical_target"] for result in SYMBOLIC} == {
        "family:green-floor-geometry"
    }
    assert {by_result[result]["canonical_target"] for result in HISTORICAL} == {"none"}

    for row in rows:
        source = resolve_path(ROOT / row["source_path"])
        assert row["source_anchor"] in _anchors(source.read_text(encoding="utf-8"))
        assert all(
            row[field]
            for field in (
                "relation_proof",
                "generic_exclusion",
                "exception_class",
                "locality_scale",
                "lost_information",
            )
        )
