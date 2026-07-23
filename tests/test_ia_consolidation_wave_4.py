import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/"
    "wave-4-dispositions.csv"
)
EXPECTED = {"CRF-R42", "CRF-R46", "CRF-R53"}


def _anchors(markdown: str) -> set[str]:
    anchors = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        anchor = re.sub(r"[^\w\- ]", "", heading.strip().lower())
        anchors.add(re.sub(r"\s", "-", anchor))
    return anchors


def test_wave_4_has_exact_non_coprime_crf_coverage() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    assert {row["source_result"] for row in rows} == EXPECTED
    assert len(rows) == len(EXPECTED)
    assert {row["canonical_target"] for row in rows} == {"IA-R3"}

    for row in rows:
        source = ROOT / row["source_path"]
        text = source.read_text(encoding="utf-8")
        assert row["source_anchor"] in _anchors(text)
        assert row["relation_proof"]
        assert row["generic_exclusion"]
        assert row["exception_class"]
        assert row["locality_scale"]
        assert row["lost_information"]
