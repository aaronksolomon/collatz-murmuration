"""Tests for the frozen v5 assembly and canonical-manuscript guard."""

import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "tools" / "assemble_ia_v5_manuscript.py"


def load_assembler():
    """Load the standalone assembly tool as a module."""
    spec = importlib.util.spec_from_file_location("assemble_ia_v5_manuscript", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_review_assembly_uses_selected_manuscript_bodies() -> None:
    assembler = load_assembler()
    text = assembler.assembled_text()

    headings = [source.start_heading for source in assembler.SOURCES]
    positions = [text.index(heading) for heading in headings]
    assert positions == sorted(positions)
    assert "## Structural summary" not in text
    assert "## Draft text" not in text
    assert "\\Needspace{" not in text
    assert "\\label{" not in text


def test_review_assembly_preserves_renderer_safe_labels() -> None:
    assembler = load_assembler()
    text = assembler.assembled_text()

    assert "<!-- section-label: sec:intro-results -->" in text
    assert "<!-- equation-label: eq:bridge-conditions -->" in text
    assert "<!-- equation-label: eq:laurent-lower-bound -->" in text


def test_canonical_manuscript_passes_structural_guard() -> None:
    assembler = load_assembler()

    assembler.check_canonical()
