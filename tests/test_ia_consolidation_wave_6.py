import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-6-dispositions.csv"
)
EXPECTED = {
    "CRF-R51",
    "CRF-R52",
    "CRF-R54",
    "RBN-R8",
    "RBN-R9",
    "RBN-R10",
}


def _anchors(markdown: str) -> set[str]:
    anchors = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        anchor = re.sub(r"[^\w\- ]", "", heading.strip().lower())
        anchors.add(re.sub(r"\s", "-", anchor))
    return anchors


def test_wave_6_has_exact_dependency_closed_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    assert len(rows) == len(EXPECTED)
    assert {row["canonical_target"] for row in rows} == {
        "family:sparse-cap-complexity-exclusion"
    }
    assert {
        row["source_result"]
        for row in rows
        if row["canonical_disposition"] == "Retained separate"
    } == {"RBN-R8", "RBN-R9"}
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
