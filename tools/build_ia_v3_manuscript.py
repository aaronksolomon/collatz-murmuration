"""Assemble and render the Integer Admissibility v3 manuscript."""

import subprocess
from pathlib import Path

from assemble_ia_v3_manuscript import main as assemble

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs/research/integer-admissibility/archive/manuscripts/manuscript-v3"
DRAFT = WORKSPACE / "manuscript-draft.md"
BIBLIOGRAPHY = WORKSPACE / "references.bib"
QED_FILTER = ROOT / "tools" / "pandoc_qed_filter.lua"
OUTPUT = ROOT / "output" / "pdf" / "ia-manuscript-v3.pdf"


def main() -> None:
    """Assemble the Markdown and build its cited PDF."""
    assemble()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        [
            "pandoc",
            str(DRAFT),
            "--from=markdown+citations+tex_math_dollars",
            "--citeproc",
            f"--bibliography={BIBLIOGRAPHY}",
            f"--lua-filter={QED_FILTER}",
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
