import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

from tools.build_ia_consolidation_crosswalk import ALLOWED_DISPOSITIONS, REQUIRED_FIELDS

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / ("docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/wave-2-dispositions.csv")

EXPECTED_LABELS = {"CBR-R10", "CBR-R11", "CBR-R12", "CBR-R15"}


def _anchors(markdown: str) -> set[str]:
    anchors = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        anchor = heading.strip().lower()
        anchor = re.sub(r"[^\w\- ]", "", anchor)
        anchor = re.sub(r"\s", "-", anchor)
        anchors.add(anchor)
    return anchors


def test_wave_2_dataset_has_exact_unique_coverage_and_resolved_sources() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        assert tuple(reader.fieldnames or ()) == REQUIRED_FIELDS
        rows = list(reader)

    labels = [row["source_result"] for row in rows]
    assert set(labels) == EXPECTED_LABELS
    assert len(labels) == len(set(labels)) == 4

    for row in rows:
        assert row["canonical_disposition"] in ALLOWED_DISPOSITIONS
        assert row["canonical_target"] == "IA-R6"
        source = resolve_path(ROOT / row["source_path"])
        assert source.is_file()
        text = source.read_text(encoding="utf-8")
        assert row["source_result"] in text
        assert row["source_anchor"] in _anchors(text)
