import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/"
    "archive/process-through-2026-07-27"
)
DATA = WORKSPACE / "delta-2026-07-24-low-rank-dispositions.csv"
EXPECTED = {"CRF-F7.1", "RBN-R8.6", "RBN-R9.5"}


def _anchors(markdown: str) -> set[str]:
    return {
        re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", heading.strip().lower()))
        for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE)
    }


def test_low_rank_delta_uses_existing_canonical_families() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    assert {row["source_result"] for row in rows} == EXPECTED
    assert all(row["canonical_disposition"] == "Corollary" for row in rows)
    by_result = {row["source_result"]: row for row in rows}
    assert (
        by_result["CRF-F7.1"]["canonical_target"]
        == "family:rank-zero-singleton-exclusion"
    )
    assert {
        by_result["RBN-R8.6"]["canonical_target"],
        by_result["RBN-R9.5"]["canonical_target"],
    } == {"family:sparse-cap-complexity-exclusion"}
    for row in rows:
        assert row["source_anchor"] in _anchors(
            (resolve_path(ROOT / row["source_path"])).read_text(encoding="utf-8")
        )
