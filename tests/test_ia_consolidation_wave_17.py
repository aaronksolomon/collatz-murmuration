import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-17-dispositions.csv"
)
EXPECTED = {f"CRF-R{i}" for i in range(20, 27)}
INDEPENDENT = {"CRF-R20", "CRF-R22", "CRF-R23", "CRF-R24", "CRF-R26"}


def _anchors(markdown: str) -> set[str]:
    return {
        re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", heading.strip().lower()))
        for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE)
    }


def test_wave_17_has_exact_dual_mixed_radix_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    by_result = {row["source_result"]: row for row in rows}
    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"]
        in {"Retained separate", "Negative boundary"}
    } == INDEPENDENT
    assert {
        by_result[result]["canonical_target"] for result in {f"CRF-R{i}" for i in range(20, 24)}
    } == {"family:dual-rho-cylinder-address"}
    assert {
        by_result[result]["canonical_target"] for result in {f"CRF-R{i}" for i in range(24, 27)}
    } == {"family:mixed-radix-rho-cylinder-composition"}
    for row in rows:
        assert row["source_anchor"] in _anchors(
            (resolve_path(ROOT / row["source_path"])).read_text(encoding="utf-8")
        )
