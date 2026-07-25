import re
from pathlib import Path

from tools.unwrap_markdown import unwrap_markdown

ROOT = Path(__file__).resolve().parents[1]
CANONICAL = (
    ROOT / "docs/research/integer-admissibility/ia-canonical-results.md"
)
PROVENANCE = (
    ROOT / "docs/research/integer-admissibility/ia-canonical-results-provenance.md"
)


def test_canonical_results_contains_only_scope_and_result_sections() -> None:
    text = CANONICAL.read_text(encoding="utf-8")
    headings = re.findall(r"^## (.+)$", text, flags=re.MULTILINE)
    assert headings == [
        "Definitions And Scope",
        "IA-R1 — Cyclic Transfer And Obstruction",
        "IA-R2 — Legal Transfer, Boundary, And Green Geometry",
        "IA-R3 — Integral Repayment And Noncoprime Sheets",
        "IA-R4 — Positive Circuits And Finite Pin Descent",
        "IA-R5 — Low-Height Span Circuits And Closest-Row Localization",
        "IA-R6 — Chord Resonance And Prime-Depth Span Obstruction",
    ]
    assert "retained" not in text.lower()
    assert "provenance" not in text.lower()
    assert "crosswalk" not in text.lower()
    assert not re.search(r"\b(?:RE|RT|CRF|RBN|CBR|WU|WFE|CC|CB|AB|SP)-", text)
    assert unwrap_markdown(text) == text


def test_provenance_companion_owns_removed_navigation() -> None:
    text = PROVENANCE.read_text(encoding="utf-8")
    assert "canonical-provenance-crosswalk.md" in text
    assert "## 2. Imported Proved Foundations" in text
    assert "## 4. Retained Companion Registers" in text
    assert "## 5. Historical Canonical Source Map Through Wave 4" in text
    assert "## 6. Open Boundary At The Initial Draft" in text
    assert unwrap_markdown(text) == text
