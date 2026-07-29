from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IA = ROOT / "docs" / "research" / "integer-admissibility"
WORKSPACE = IA / "canonical-results-consolidation"
PROCESS_ARCHIVE = WORKSPACE / "archive" / "process-through-2026-07-27"
GLOSSARY = IA / "ia-canonical-symbol-glossary.md"
RESULTS = IA / "ia-canonical-results.md"


def test_glossary_covers_live_symbol_architecture() -> None:
    text = GLOSSARY.read_text(encoding="utf-8")
    required_sections = (
        "## Coordinate Indices, Indeterminates, And Residues",
        "## Row Arithmetic",
        "## Word, Cylinder, Gap, Lift, And Carry Data",
        "## Bridge And Coordinate Realizations",
        "## Twisted Knight And Sheet Ambient Algebra",
        "## Transfer Operators And Green Inverses",
        "## Boundary Complexes And Source Polynomials",
        "## Repayment Rings And Representatives",
        "## Contracted Spans And Pin-Lift Data",
        "## Prime-Local And Chord Data",
        "## Mechanical Bounds And Complexity Statistics",
        "## Historical Companion Symbol Boundary",
        "## Family-Local Resolution Items",
        "## Explicit No-Symbol Decisions",
        "## Use And Migration Rules",
    )

    assert all(section in text for section in required_sections)
    assert "canonical-live-symbol-coverage.md" in text
    assert "exact 62-result live classification" in text


def test_collision_candidates_are_synchronized_project_wide() -> None:
    canonical = GLOSSARY.read_text(encoding="utf-8")
    audit = (PROCESS_ARCHIVE / "canonical-symbol-collision-audit.md").read_text(
        encoding="utf-8"
    )
    required_canonical = (
        r"\lambda_3",
        r"\Lambda_{n,u}",
        r"\mathcal L_{n,u}",
        r"\varepsilon_{n,u}",
        r"\bar\varepsilon_{n,u}",
        r"\boldsymbol\gamma",
    )
    historical_only = (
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

    assert all(symbol in canonical for symbol in required_canonical)
    assert all(symbol in audit for symbol in required_canonical)
    assert all(symbol not in canonical for symbol in historical_only)
    assert all(symbol in audit for symbol in historical_only)
    assert all(symbol in audit for symbol in distinct_base_candidates)


def test_canonical_results_have_no_known_malformed_symbol_commands() -> None:
    text = RESULTS.read_text(encoding="utf-8")

    assert "$gamma$" not in text
    assert "$gcd(" not in text
    assert "$mathcal " not in text
    assert "$overline" not in text
