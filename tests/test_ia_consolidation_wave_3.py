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
EXPECTED_TARGETS = {
    **{f"RT-R9.{index}": "IA-R3" for index in range(1, 5)},
    "RT-R10": "IA-R4",
    "RT-R11": "IA-R3",
    "RT-R12": "IA-R3",
    **{f"RT-R13.{index}": "IA-R3" for index in range(1, 5)},
    "RT-R14": "IA-R3",
    "RT-R15": "IA-R3",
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
        assert row["canonical_target"] == EXPECTED_TARGETS[row["source_result"]]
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


def test_wave_3_minimality_audit_rejects_a_duplicate_ia_r7() -> None:
    audit = ROOT / (
        "docs/research/integer-admissibility/canonical-results-consolidation/"
        "wave-3-minimality-audit.md"
    )
    text = audit.read_text(encoding="utf-8")
    compact = " ".join(text.split())

    assert "Do not create IA-R7 for this wave." in text
    assert "The IA-R7 number remains unused." in text
    assert "arbitrary positive integral coefficients" in compact

    with DATA.open(newline="", encoding="utf-8") as handle:
        targets = {row["canonical_target"] for row in csv.DictReader(handle)}
    assert targets == {"IA-R3", "IA-R4"}


def test_wave_3_is_absorbed_into_existing_canonical_families() -> None:
    canonical = (
        ROOT / "docs/research/integer-admissibility/ia-canonical-results.md"
    ).read_text(encoding="utf-8")
    tags = re.findall(r"\\tag\{(IA-R[34]\.[^}]+)\}", canonical)

    assert len(tags) == len(set(tags))
    assert {f"IA-R3.{index}" for index in range(8, 29)} <= set(tags)
    assert {f"IA-R4.{index}" for index in range(13, 18)} <= set(tags)
    assert "## 9. Canonical Source Map Through Wave 3" in canonical
    assert "## 9. IA-R7" not in canonical
    assert "For IA-R3.20--IA-R3.23 assume additionally that $z_0<u_0$" in canonical
    assert "RT-R11 — Computer-assisted proved" in canonical
    assert "RT-R15 — Imported proved identity" in canonical
