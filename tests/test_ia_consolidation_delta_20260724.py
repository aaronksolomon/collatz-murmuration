import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/"
    "archive/process-through-2026-07-27"
)
DATA = WORKSPACE / "delta-2026-07-24-dispositions.csv"
EXPECTED = {"CC-R7a", "CC-R7b", "CRF-R6a"}


def _anchors(markdown: str) -> set[str]:
    anchors = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        anchor = re.sub(r"[^\w\- ]", "", heading.strip().lower())
        anchors.add(re.sub(r"\s", "-", anchor))
    return anchors


def test_named_delta_has_exact_new_result_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    assert len(rows) == 3
    by_result = {row["source_result"]: row for row in rows}

    assert by_result["CC-R7a"]["canonical_disposition"] == "Corollary"
    assert by_result["CC-R7b"]["canonical_disposition"] == "Corollary"
    assert by_result["CRF-R6a"]["canonical_disposition"] == "Retained separate"
    assert by_result["CRF-R6a"]["canonical_target"] == "family:mechanical-root-bridge-geometry"

    for row in rows:
        source = resolve_path(ROOT / row["source_path"])
        assert row["source_anchor"] in _anchors(source.read_text(encoding="utf-8"))
