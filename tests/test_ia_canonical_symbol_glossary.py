from __future__ import annotations

from hashlib import sha256
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IA = ROOT / "docs" / "research" / "integer-admissibility"
WORKSPACE = IA / "canonical-results-consolidation"
PROCESS_ARCHIVE = WORKSPACE / "archive" / "process-through-2026-07-27"
GLOSSARY = IA / "reference/ia-canonical-symbol-glossary.md"
HISTORICAL_GLOSSARY = ROOT / "docs" / "research" / "symbol-glossary.md"
RESULTS = IA / "results/ia-canonical-results.md"
PACKET_10 = IA / "state-packets/archive/packet-10/ia-state-packet-10.md"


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
    audit = (PROCESS_ARCHIVE / "canonical-symbol-collision-audit.md").read_text(encoding="utf-8")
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


def test_ia_glossary_is_the_only_maintained_symbol_registry() -> None:
    canonical = GLOSSARY.read_text(encoding="utf-8")
    historical = HISTORICAL_GLOSSARY.read_text(encoding="utf-8")

    assert "sole maintained canonical symbol registry" in canonical
    assert "frozen historical glossary" in historical
    assert "is no longer maintained" in historical
    assert "ia-canonical-symbol-glossary.md" in historical


def test_post_integration_shared_symbols_are_registered() -> None:
    text = GLOSSARY.read_text(encoding="utf-8")
    required = (
        r"G_0^{\mathrm{red}}",
        r"G_0^{\mathrm{full}}",
        r"\sigma(L)",
        r"s_{+}(x)",
        r"S_{+}(A)",
        r"\operatorname{exc}_{\mathrm{gen}}(L)",
    )

    assert all(symbol in text for symbol in required)


def test_post_integration_results_avoid_retired_shared_aliases() -> None:
    current_files = (
        IA / "shared-research/negative-determinant-cycles/results/negative-determinant-cycles-results.md",
        IA / "descent-completion/cap-tower-first-return/results/cap-tower-first-return-results.md",
        IA / "descent-completion/signed-descent-polygon/results/signed-descent-polygon-results.md",
        IA / "shared-research/signed-descent-noncoprime/results/signed-descent-noncoprime-results.md",
        IA / "descent-completion/order-apery-carry/results/order-apery-carry-results.md",
        IA / "descent-completion/green-envelope-shadowing/results/green-envelope-shadowing-results.md",
        IA / "shared-research/adversarial-pseudocycle/results/adversarial-pseudocycle-results.md",
    )
    retired = (
        r"D_0",
        r"S_d",
        r"\kappa(L)",
        r"\kappa(x)",
        r"\kappa_{+}",
        r"\kappa_{\min}",
        r"\kappa_h",
        r"M(L)",
        r"K(L)",
    )

    for path in current_files:
        text = path.read_text(encoding="utf-8")
        assert all(symbol not in text for symbol in retired), path


def test_used_packet_10_remains_immutable() -> None:
    digest = sha256(PACKET_10.read_bytes()).hexdigest()

    assert digest == "702a48ee1ac8e84d8d9d20481f71bee55ab4ff497ddcbcba696b6690c8bab6a1"


def test_canonical_results_have_no_known_malformed_symbol_commands() -> None:
    text = RESULTS.read_text(encoding="utf-8")

    assert "$gamma$" not in text
    assert "$gcd(" not in text
    assert "$mathcal " not in text
    assert "$overline" not in text
