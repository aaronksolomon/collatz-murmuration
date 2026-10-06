import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-16-dispositions.csv"
)
EXPECTED = {f"CRF-R{i}" for i in range(14, 20)}
INDEPENDENT = {f"CRF-R{i}" for i in range(16, 20)}


def _anchors(markdown: str) -> set[str]:
    return {
        re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", heading.strip().lower()))
        for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE)
    }


def test_wave_16_has_exact_first_loss_contact_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    by_result = {row["source_result"]: row for row in rows}
    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"] == "Retained separate"
    } == INDEPENDENT
    assert {
        by_result[result]["canonical_target"] for result in {"CRF-R16", "CRF-R17"}
    } == {"family:first-loss-cylinder"}
    assert {
        by_result[result]["canonical_target"] for result in {"CRF-R18", "CRF-R19"}
    } == {"family:contact-cut-completion"}
    for row in rows:
        assert row["source_anchor"] in _anchors(
            (resolve_path(ROOT / row["source_path"])).read_text(encoding="utf-8")
        )
