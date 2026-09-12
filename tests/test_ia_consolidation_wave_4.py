import csv
import re
from pathlib import Path

from tools.ia_layout import resolve_path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / (
    "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/"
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
        source = resolve_path(ROOT / row["source_path"])
        text = source.read_text(encoding="utf-8")
        assert row["source_anchor"] in _anchors(text)
        assert row["relation_proof"]
        assert row["generic_exclusion"]
        assert row["exception_class"]
        assert row["locality_scale"]
        assert row["lost_information"]


def test_wave_4_is_absorbed_into_ia_r3_and_resolves_crf_r49() -> None:
    canonical = (
        ROOT / "docs/research/integer-admissibility/results/ia-canonical-results.md"
    ).read_text(encoding="utf-8")
    tags = set(re.findall(r"\\tag\{(IA-R3\.[^}]+)\}", canonical))
    assert {f"IA-R3.{index}" for index in range(29, 34)} <= tags
    assert "## IA-R3 — Integral Repayment And Noncoprime Sheets" in canonical
    assert "necessary gates" in canonical

    pilot = DATA.with_name("pilot-dispositions.csv")
    with pilot.open(newline="", encoding="utf-8") as handle:
        rows = {row["source_result"]: row for row in csv.DictReader(handle)}
    assert rows["CRF-R49"]["canonical_disposition"] == "Corollary"
    assert rows["CRF-R49"]["canonical_target"] == "IA-R3"
    assert "IA-R3.31" in rows["CRF-R49"]["relation_proof"]
