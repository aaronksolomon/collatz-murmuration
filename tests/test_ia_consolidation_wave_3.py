import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/"
    "wave-3-dispositions.csv"
)

EXPECTED_LABELS = {
    *(f"RT-R9.{index}" for index in range(1, 5)),
    "RT-R10",
    "RT-R11",
    "RT-R12",
    *(f"RT-R13.{index}" for index in range(1, 5)),
    "RT-R14",
    "RT-R15",
}
COMPATIBILITY_FIELDS = {
    "generic_exclusion",
    "exception_class",
    "locality_scale",
    "lost_information",
}


def _anchors(markdown: str) -> set[str]:
    anchors = set()
    for heading in re.findall(r"^#{1,6}\s+(.+?)\s*$", markdown, flags=re.MULTILINE):
        anchor = heading.strip().lower()
        anchor = re.sub(r"[^\w\- ]", "", anchor)
        anchor = re.sub(r"\s", "-", anchor)
        anchors.add(anchor)
    return anchors


def test_wave_3_has_exact_coverage_compatibility_metadata_and_sources() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        assert COMPATIBILITY_FIELDS <= set(reader.fieldnames or ())
        rows = list(reader)

    labels = [row["source_result"] for row in rows]
    assert set(labels) == EXPECTED_LABELS
    assert len(labels) == len(set(labels)) == 13

    for row in rows:
        assert row["canonical_target"] == "IA-R7"
        assert all(row[field] for field in COMPATIBILITY_FIELDS)
        source = ROOT / row["source_path"]
        assert source.is_file()
        text = source.read_text(encoding="utf-8")
        assert row["source_result"] in text
        assert row["source_anchor"] in _anchors(text)


def test_rt_r15_disposition_admits_only_the_proved_core() -> None:
    with DATA.open(newline="", encoding="utf-8") as handle:
        rows = {row["source_result"]: row for row in csv.DictReader(handle)}

    relation = rows["RT-R15"]["relation_proof"]
    assert "RT-R15.1--RT-R15.5" in relation
    assert "conjectural absorption is excluded" in relation

    conjectures = ROOT / "docs/research/integer-admissibility/ia-canonical-conjectures.md"
    text = conjectures.read_text(encoding="utf-8")
    assert "IA-CJ1" in text
    assert "not available as a lemma or theorem premise" in text


def test_canonical_results_have_verified_statuses_and_conjectures_are_not_indexed() -> None:
    canonical = (
        ROOT / "docs/research/integer-admissibility/ia-canonical-results.md"
    ).read_text(encoding="utf-8")
    sections = re.findall(
        r"^## \d+\. IA-R\d+.*?(?=^## |\Z)",
        canonical,
        flags=re.MULTILINE | re.DOTALL,
    )
    statuses = [
        " ".join(re.search(r"\*\*Status:\s*(.+?)\*\*", section, flags=re.DOTALL).group(1).split())
        for section in sections
    ]
    assert len(statuses) == 6
    assert all(
        status.startswith(("Proved", "Imported proved", "Computer-assisted proved"))
        for status in statuses
    )

    index = (ROOT / "docs/research/theory-result-index.md").read_text(encoding="utf-8")
    assert "IA-CJ1" not in index
