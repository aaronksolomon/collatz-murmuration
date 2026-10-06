import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-26-dispositions.csv"
)
EXPECTED = {f"L2-R{i}" for i in range(1, 12)} | {"L2-R4A"}
INDEPENDENT = {"L2-R4", "L2-R4A", "L2-R6"}


def _anchors(markdown: str) -> set[str]:
    return {
        re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", heading.strip().lower()))
        for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE)
    }


def test_wave_26_has_exact_layer_two_profile_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    by_result = {row["source_result"]: row for row in rows}
    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"] == "Retained separate"
    } == INDEPENDENT
    assert by_result["L2-R5"]["canonical_disposition"] == "Historical or diagnostic only"
    assert {
        by_result[result]["canonical_target"]
        for result in {"L2-R6", "L2-R7", "L2-R8", "L2-R10", "L2-R11"}
    } == {"family:profile-clearance-obstruction"}
    for row in rows:
        assert row["source_anchor"] in _anchors(
            (resolve_path(ROOT / row["source_path"])).read_text(encoding="utf-8")
        )
