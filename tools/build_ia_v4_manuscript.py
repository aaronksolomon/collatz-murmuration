"""Assemble and render the Integer Admissibility v4 manuscript."""

import re
import subprocess
from collections import Counter
from pathlib import Path

from assemble_ia_v4_manuscript import write_draft

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs/research/integer-admissibility/archive/manuscripts/manuscript-v4"
DRAFT = WORKSPACE / "manuscript-draft.md"
BIBLIOGRAPHY = WORKSPACE / "references.bib"
EQUATION_FILTER = ROOT / "tools" / "pandoc_equation_numbering.lua"
EQUATION_HEADER = ROOT / "tools" / "pandoc_equation_numbering.tex"
LAYOUT_HEADER = ROOT / "tools" / "pandoc_manuscript_layout.tex"
QED_FILTER = ROOT / "tools" / "pandoc_qed_filter.lua"
OUTPUT = WORKSPACE / "manuscript-draft.pdf"

CITATION_PATTERN = re.compile(r"(?<![\w@])@([A-Za-z][\w:-]*(?:\.[\w:-]+)*)")
BIBLIOGRAPHY_KEY_PATTERN = re.compile(r"@\w+\s*{\s*([^,\s]+)", re.MULTILINE)
LABEL_PATTERN = re.compile(r"\\label{([^}]+)}")
REFERENCE_PATTERN = re.compile(r"\\(?:eqref|ref){([^}]+)}")


def validate_references() -> None:
    """Fail on missing citation keys or unresolved LaTeX references."""
    source = DRAFT.read_text(encoding="utf-8")
    bibliography = BIBLIOGRAPHY.read_text(encoding="utf-8")

    citation_keys = set(CITATION_PATTERN.findall(source))
    bibliography_keys = set(BIBLIOGRAPHY_KEY_PATTERN.findall(bibliography))
    missing_citations = sorted(citation_keys - bibliography_keys)
    if missing_citations:
        raise ValueError(f"missing bibliography keys: {missing_citations}")

    labels = LABEL_PATTERN.findall(source)
    label_counts = Counter(labels)
    references = REFERENCE_PATTERN.findall(source)

    duplicate_labels = sorted(label for label, count in label_counts.items() if count > 1)
    if duplicate_labels:
        raise ValueError(f"duplicate labels: {duplicate_labels}")

    missing_labels = sorted(set(references) - set(labels))
    if missing_labels:
        raise ValueError(f"missing cross-reference labels: {missing_labels}")

    unused_labels = sorted(set(labels) - set(references))
    if unused_labels:
        raise ValueError(f"unused cross-reference labels: {unused_labels}")


def main() -> None:
    """Assemble the Markdown, validate references, and build its cited PDF."""
    write_draft()
    validate_references()
    subprocess.run(
        [
            "pandoc",
            str(DRAFT),
            "--from=markdown+citations+tex_math_dollars+raw_tex",
            "--citeproc",
            f"--bibliography={BIBLIOGRAPHY}",
            f"--lua-filter={EQUATION_FILTER}",
            f"--lua-filter={QED_FILTER}",
            f"--include-in-header={EQUATION_HEADER}",
            f"--include-in-header={LAYOUT_HEADER}",
            "--pdf-engine=xelatex",
            "-V",
            "geometry:margin=1in",
            "-V",
            "fontsize=10pt",
            "-V",
            "colorlinks=true",
            "-M",
            "link-citations=true",
            "-M",
            "reference-section-title=References",
            "-o",
            str(OUTPUT),
        ],
        check=True,
        cwd=ROOT,
    )
    print(OUTPUT)


if __name__ == "__main__":
    main()
