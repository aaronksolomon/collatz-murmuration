from __future__ import annotations

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IA = ROOT / "docs" / "research" / "integer-admissibility"
WORKSPACE = IA / "canonical-results-consolidation"
GLOSSARY = IA / "ia-canonical-symbol-glossary.md"
RESULTS = IA / "ia-canonical-results.md"
TOPOLOGY = WORKSPACE / "canonical-family-topology.csv"


def test_glossary_covers_every_top_level_family() -> None:
    text = GLOSSARY.read_text(encoding="utf-8")
    with TOPOLOGY.open(newline="", encoding="utf-8") as handle:
        family_keys = [row["family_key"] for row in csv.DictReader(handle)]

    assert all(family_key in text for family_key in family_keys)


def test_collision_candidates_are_synchronized_project_wide() -> None:
    canonical = GLOSSARY.read_text(encoding="utf-8")
    audit = (WORKSPACE / "canonical-symbol-collision-audit.md").read_text(encoding="utf-8")
    required = (
        r"\lambda_3",
        r"\Lambda_{n,u}",
        r"\mathcal L_{n,u}",
        r"\varepsilon_{n,u}",
        r"\bar\varepsilon_{n,u}",
        r"\boldsymbol\gamma",
        r"\operatorname{wall}(j)",
        r"\operatorname{val}(i)",
        r"\operatorname{tquo}(j)",
    )
    distinct_base_candidates = (
        r"\operatorname{kht}_L(r)",
        r"\operatorname{SpanMat}(L)",
        r"\operatorname{cdet}(k)",
        r"\operatorname{xdet}(U,V)",
    )

    assert all(symbol in canonical for symbol in required)
    assert all(symbol in audit for symbol in required)
    assert all(symbol in audit for symbol in distinct_base_candidates)


def test_canonical_results_have_no_known_malformed_symbol_commands() -> None:
    text = RESULTS.read_text(encoding="utf-8")

    assert "$gamma$" not in text
    assert "$gcd(" not in text
    assert "$mathcal " not in text
    assert "$overline" not in text
