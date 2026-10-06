import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

from tools.build_ia_consolidation_crosswalk import ALLOWED_DISPOSITIONS

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-29-dispositions.csv"
)
EXPECTED = {f"L2-R{i}" for i in range(26, 34)}


def _anchors(markdown: str) -> set[str]:
    return {
        re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", heading.strip().lower()))
        for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE)
    }


def test_wave_29_has_exact_endpoint_root_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    assert all(row["canonical_disposition"] in ALLOWED_DISPOSITIONS for row in rows)
    by_result = {row["source_result"]: row for row in rows}
    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"] == "Retained separate"
    } == {"L2-R26", "L2-R29", "L2-R30", "L2-R31", "L2-R32", "L2-R33"}
    assert by_result["L2-R27"]["canonical_target"] == "conjecture:IA-CJ3"
    assert by_result["L2-R28"]["canonical_target"] == "conjecture:IA-CJ2"
    for row in rows:
        assert row["source_anchor"] in _anchors(
            (resolve_path(ROOT / row["source_path"])).read_text(encoding="utf-8")
        )
