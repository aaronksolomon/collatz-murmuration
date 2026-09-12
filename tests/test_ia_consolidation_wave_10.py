import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-10-dispositions.csv"
)
EXPECTED = {
    "CB-R1",
    "CB-R2",
    "CB-R3",
    "CB-R4",
    "CB-R5",
    "CB-R6",
    "CB-R7",
    "CB-R9",
    "CB-R10",
    "CB-R11",
}
INDEPENDENT = EXPECTED - {"CB-R2", "CB-R4"}


def _anchors(markdown: str) -> set[str]:
    anchors = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        anchor = re.sub(r"[^\w\- ]", "", heading.strip().lower())
        anchors.add(re.sub(r"\s", "-", anchor))
    return anchors


def test_wave_10_has_exact_row_arithmetic_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    assert len(rows) == 10
    by_result = {row["source_result"]: row for row in rows}

    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"] in {
            "Retained separate",
            "Negative boundary",
        }
    } == INDEPENDENT
    assert {
        by_result[result]["canonical_target"]
        for result in {"CB-R1", "CB-R3", "CB-R5", "CB-R6", "CB-R7", "CB-R9"}
    } == {"family:row-arithmetic-finite-bounds"}
    assert {
        by_result[result]["canonical_target"] for result in {"CB-R10", "CB-R11"}
    } == {"family:external-cycle-length-bounds"}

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
