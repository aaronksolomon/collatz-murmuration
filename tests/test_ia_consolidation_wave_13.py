import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-13-dispositions.csv"
)
EXPECTED = {f"SP-R{i}" for i in range(13, 24)} | {"SP-N1"}
INDEPENDENT = {"SP-R13", "SP-R17", "SP-R20", "SP-R22"}


def _anchors(markdown: str) -> set[str]:
    anchors = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        anchor = re.sub(r"[^\w\- ]", "", heading.strip().lower())
        anchors.add(re.sub(r"\s", "-", anchor))
    return anchors


def test_wave_13_has_exact_selector_arithmetic_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    assert len(rows) == 12
    by_result = {row["source_result"]: row for row in rows}

    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"]
        in {"Retained separate", "Negative boundary"}
    } == INDEPENDENT
    assert by_result["SP-R23"]["canonical_disposition"] == "Historical or diagnostic only"
    assert {
        by_result[result]["canonical_target"]
        for result in {"SP-R13", "SP-R14", "SP-R15", "SP-R16", "SP-R17", "SP-R18", "SP-R19", "SP-N1"}
    } == {"family:selector-alignment-arithmetic"}
    assert {
        by_result[result]["canonical_target"] for result in {"SP-R20", "SP-R21", "SP-R22"}
    } == {"family:dyadic-deficit-arithmetic"}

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
