import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-23-dispositions.csv"
)
EXPECTED = {f"L0.{i}" for i in range(1, 5)}


def _anchors(markdown: str) -> set[str]:
    return {
        re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", heading.strip().lower()))
        for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE)
    }


def test_wave_23_has_exact_layer_zero_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    by_result = {row["source_result"]: row for row in rows}
    assert all(
        by_result[f"L0.{i}"]["canonical_disposition"] == "Corollary"
        for i in range(1, 4)
    )
    assert by_result["L0.4"]["canonical_disposition"] == "Historical or diagnostic only"
    assert by_result["L0.4"]["canonical_target"] == "historical:L0.4"
    for row in rows:
        assert row["source_anchor"] in _anchors(
            (resolve_path(ROOT / row["source_path"])).read_text(encoding="utf-8")
        )
