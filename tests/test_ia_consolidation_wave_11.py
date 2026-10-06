import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / ("docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/wave-11-dispositions.csv")
EXPECTED = {
    "RBN-R1",
    "RBN-R2",
    "RBN-R3",
    "RBN-R4",
    "RBN-R5",
    "RBN-R6",
    "RBN-R11",
    "RBN-R12a",
    "RBN-R12b",
    "RBN-R12c",
}
INDEPENDENT = EXPECTED - {"RBN-R4"}


def _anchors(markdown: str) -> set[str]:
    anchors = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        anchor = re.sub(r"[^\w\- ]", "", heading.strip().lower())
        anchors.add(re.sub(r"\s", "-", anchor))
    return anchors


def test_wave_11_has_exact_reciprocal_band_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    assert len(rows) == 10
    by_result = {row["source_result"]: row for row in rows}

    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"] in {"Retained separate", "Negative boundary"}
    } == INDEPENDENT
    assert by_result["RBN-R4"]["canonical_disposition"] == "Corollary"
    assert {by_result[result]["canonical_target"] for result in {"RBN-R3", "RBN-R4", "RBN-R5", "RBN-R6"}} == {
        "family:prime-local-norm-arithmetic"
    }
    assert {by_result[result]["canonical_target"] for result in {"RBN-R12b", "RBN-R12c"}} == {
        "family:reciprocal-repayment-representatives"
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
