import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-18-dispositions.csv"
)
EXPECTED = {f"CRF-R{i}" for i in range(28, 34)}


def _anchors(markdown: str) -> set[str]:
    return {
        re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", heading.strip().lower()))
        for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE)
    }


def test_wave_18_has_exact_christoffel_residual_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    assert all(
        row["canonical_disposition"] in {"Retained separate", "Negative boundary"}
        for row in rows
    )
    by_result = {row["source_result"]: row for row in rows}
    assert {
        by_result[result]["canonical_target"]
        for result in EXPECTED - {"CRF-R32"}
    } == {"family:christoffel-rho-cylinder-residual"}
    assert (
        by_result["CRF-R32"]["canonical_target"]
        == "family:cycle-facing-support-budget"
    )
    assert by_result["CRF-R30"]["canonical_disposition"] == "Negative boundary"
    for row in rows:
        assert row["source_anchor"] in _anchors(
            (resolve_path(ROOT / row["source_path"])).read_text(encoding="utf-8")
        )
