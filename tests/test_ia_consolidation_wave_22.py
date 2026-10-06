import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
    "wave-22-dispositions.csv"
)
EXPECTED = {f"WU-R{i}" for i in range(13, 21)}
INDEPENDENT = {f"WU-R{i}" for i in range(15, 20)}


def _anchors(markdown: str) -> set[str]:
    return {
        re.sub(r"\s", "-", re.sub(r"[^\w\- ]", "", heading.strip().lower()))
        for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE)
    }


def test_wave_22_has_exact_first_loss_contact_population() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {row["source_result"] for row in rows} == EXPECTED
    by_result = {row["source_result"]: row for row in rows}
    assert {
        result
        for result in EXPECTED
        if by_result[result]["canonical_disposition"] == "Retained separate"
    } == INDEPENDENT
    assert all(
        by_result[result]["canonical_disposition"] == "Corollary"
        for result in {"WU-R13", "WU-R14", "WU-R20"}
    )
    assert {
        by_result[result]["canonical_target"]
        for result in {"WU-R13", "WU-R14", "WU-R16", "WU-R17"}
    } == {"family:first-loss-cylinder-localization"}
    for row in rows:
        assert row["source_anchor"] in _anchors(
            (resolve_path(ROOT / row["source_path"])).read_text(encoding="utf-8")
        )
