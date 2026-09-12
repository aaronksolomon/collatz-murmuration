import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-8-dispositions.csv"
)
EXPECTED = {
    *(f"CC-R{i}" for i in range(1, 11)),
    *(f"ML-R{i}" for i in range(1, 9)),
    "CRF-F1",
    "CRF-F2",
    "CRF-F3",
}
INDEPENDENT = {"CC-R1", "CC-R3", "CC-R5"}
HISTORICAL = {"CC-R9", "CC-R10", "ML-R7", "ML-R8"}
ABSORBED = {"ML-R4", "ML-R6", "CRF-F3"}


def _anchors(markdown: str) -> set[str]:
    anchors = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        anchor = re.sub(r"[^\w\- ]", "", heading.strip().lower())
        anchors.add(re.sub(r"\s", "-", anchor))
    return anchors


def test_wave_8_has_exact_affine_and_lattice_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    assert len(rows) == 21
    by_result = {row["source_result"]: row for row in rows}

    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"] == "Retained separate"
    } == INDEPENDENT
    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"] == "Historical or diagnostic only"
    } == HISTORICAL
    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"] == "Equivalent realization"
    } == ABSORBED
    assert {by_result[result]["canonical_target"] for result in INDEPENDENT} == {
        "family:affine-cycle-foundations"
    }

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
