import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs/research/integer-admissibility/canonical-results-consolidation"
DATA = WORKSPACE / "delta-2026-07-24-lrx1-dispositions.csv"


def _anchors(markdown: str) -> set[str]:
    return {
        re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", heading.strip().lower()))
        for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE)
    }


def test_lrx1_delta_promotes_only_crf_f71_as_rank_zero_corollary() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    assert len(rows) == 1
    row = rows[0]
    assert row["source_result"] == "CRF-F7.1"
    assert row["canonical_disposition"] == "Corollary"
    assert row["canonical_target"] == "family:rank-zero-singleton-exclusion"
    assert row["source_anchor"] in _anchors(
        (ROOT / row["source_path"]).read_text(encoding="utf-8")
    )
