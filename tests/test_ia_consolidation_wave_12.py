import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-12-dispositions.csv"
)
EXPECTED = {f"SP-R{i}" for i in range(1, 13)} | {"CRF-F8"}
INDEPENDENT = {"SP-R1", "SP-R5", "SP-R12", "CRF-F8"}


def _anchors(markdown: str) -> set[str]:
    anchors = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        anchor = re.sub(r"[^\w\- ]", "", heading.strip().lower())
        anchors.add(re.sub(r"\s", "-", anchor))
    return anchors


def test_wave_12_has_exact_selector_core_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    assert len(rows) == 13
    by_result = {row["source_result"]: row for row in rows}

    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"]
        in {"Retained separate", "Negative boundary"}
    } == INDEPENDENT
    assert by_result["SP-R10"]["canonical_disposition"] == "Historical or diagnostic only"
    assert {
        by_result[result]["canonical_target"]
        for result in {"SP-R1", "SP-R2", "SP-R3", "SP-R4", "SP-R5"}
    } == {"family:parity-cylinder-shadow"}
    assert {
        by_result[result]["canonical_target"]
        for result in {"SP-R6", "SP-R7", "SP-R8", "SP-R12"}
    } == {"family:centered-damage-localization"}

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
