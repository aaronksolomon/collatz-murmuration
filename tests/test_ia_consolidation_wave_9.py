import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-9-dispositions.csv"
)
EXPECTED = {
    "AB-R1",
    "AB-R2",
    "AB-R3",
    "AB-R4",
    "CRF-F4",
    "CRF-R1",
    "CRF-R2",
    "CRF-R3",
    "CRF-R4",
    "CRF-R5",
    "CRF-R7",
    "CRF-R9",
    "CRF-R10",
    "CRF-R11",
    "CRF-R12",
    "CRF-R13",
}
INDEPENDENT = {"CRF-F4", "CRF-R5", "CRF-R10", "CRF-R11", "CRF-R12", "CRF-R13"}


def _anchors(markdown: str) -> set[str]:
    anchors = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        anchor = re.sub(r"[^\w\- ]", "", heading.strip().lower())
        anchors.add(re.sub(r"\s", "-", anchor))
    return anchors


def test_wave_9_has_exact_mechanical_coordinate_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    assert len(rows) == 16
    by_result = {row["source_result"]: row for row in rows}

    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"] == "Retained separate"
    } == INDEPENDENT
    assert {
        by_result[result]["canonical_target"]
        for result in {"CRF-F4", "CRF-R5", "CRF-R10", "CRF-R11"}
    } == {"family:mechanical-root-bridge-geometry"}
    assert {
        by_result[result]["canonical_target"] for result in {"CRF-R12", "CRF-R13"}
    } == {"family:rank-zero-singleton-exclusion"}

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
