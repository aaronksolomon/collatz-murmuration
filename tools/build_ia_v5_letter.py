"""Build the redesigned US-Letter v5 manuscript as a parallel review PDF."""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

from build_ia_v5_manuscript import (
    BIBLIOGRAPHY,
    EQUATION_FILTER,
    EQUATION_HEADER,
    PROOF_FILTER,
    RESULT_FILTER,
    ROOT,
    SECTION_FILTER,
    SOURCE,
    production_source,
    run,
    validate_source,
)

TMP = ROOT / "tmp/pdfs/ia-v5-letter"
OUTPUT_DIR = ROOT / "output/pdf"
OUTPUT = OUTPUT_DIR / "ia-v5-letter-review.pdf"
PRODUCTION_MD = TMP / "manuscript-letter.md"
PRODUCTION_TEX = TMP / "manuscript-letter.tex"

ABSTRACT_FILTER = ROOT / "tools/pandoc_ia_v5_abstract.lua"
LAYOUT_HEADER = ROOT / "tools/pandoc_ia_v5_letter.tex"
CSL = ROOT / "tools/ia-v5-numeric.csl"


def letter_source(source: str) -> tuple[str, dict[str, str]]:
    """Generate production Markdown with footnote author and inset abstract."""
    production, labels = production_source(source)
    production = re.sub(
        r"author: \|\n  Aaron Kyle Solomon\n"
        r"  \\href\{mailto:aaron@deerparkmonastery\.org\}"
        r"\{\\texttt\{aaron@deerparkmonastery\.org\}\}",
        "author: 'Aaron Kyle Solomon\\\\thanks{Correspondence: "
        "\\\\href{mailto:<email redacted>}"
        "{\\\\texttt{<email redacted>}}}'",
        production,
        count=1,
    )

    abstract_heading = "# Abstract {.unnumbered}\n"
    introduction_heading = "# Introduction\n"
    if abstract_heading not in production or introduction_heading not in production:
        raise ValueError("could not locate abstract or introduction in production source")
    before, remainder = production.split(abstract_heading, 1)
    abstract, introduction = remainder.split(introduction_heading, 1)
    production = (
        before
        + "::: {.abstractblock}\n"
        + abstract.strip()
        + "\n:::\n\n"
        + introduction_heading
        + introduction
    )
    return production, labels


def main() -> None:
    """Build and validate the parallel US-Letter review manuscript."""
    source = SOURCE.read_text(encoding="utf-8")
    bibliography = BIBLIOGRAPHY.read_text(encoding="utf-8")
    validate_source(source, bibliography)
    production, result_labels = letter_source(source)

    TMP.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    PRODUCTION_MD.write_text(production, encoding="utf-8")
    log = TMP / "build.log"
    log.write_text("", encoding="utf-8")

    run(
        [
            "pandoc",
            str(PRODUCTION_MD),
            "--standalone",
            "--from=markdown+citations+tex_math_dollars+raw_tex+fenced_divs",
            "--to=latex",
            "--citeproc",
            f"--csl={CSL}",
            f"--bibliography={BIBLIOGRAPHY}",
            f"--resource-path={SOURCE.parent}",
            f"--lua-filter={ABSTRACT_FILTER}",
            f"--lua-filter={SECTION_FILTER}",
            f"--lua-filter={RESULT_FILTER}",
            f"--lua-filter={PROOF_FILTER}",
            f"--lua-filter={EQUATION_FILTER}",
            f"--include-in-header={EQUATION_HEADER}",
            f"--include-in-header={LAYOUT_HEADER}",
            "--number-sections",
            "--top-level-division=section",
            "-V",
            "papersize=letter",
            "-V",
            "fontsize=10pt",
            "-V",
            "colorlinks=true",
            "-V",
            "linkcolor=black",
            "-V",
            "citecolor=black",
            "-V",
            "urlcolor=black",
            "-M",
            "link-citations=true",
            "-M",
            "reference-section-title=References",
            "-o",
            str(PRODUCTION_TEX),
        ],
        log,
    )

    latex_command = [
        "xelatex",
        "-interaction=nonstopmode",
        "-halt-on-error",
        f"-output-directory={TMP}",
        str(PRODUCTION_TEX),
    ]
    run(latex_command, log, cwd=SOURCE.parent)
    run(latex_command, log, cwd=SOURCE.parent)
    run(latex_command, log, cwd=SOURCE.parent)

    generated_pdf = TMP / "manuscript-letter.pdf"
    shutil.copyfile(generated_pdf, OUTPUT)
    latex_log = (TMP / "manuscript-letter.log").read_text(
        encoding="utf-8", errors="replace"
    )
    fatal_patterns = {
        "undefined references": r"LaTeX Warning: There were undefined references",
        "undefined citations": r"Citation .+ undefined",
        "overfull boxes": r"Overfull \\hbox",
    }
    failures = [
        name for name, pattern in fatal_patterns.items() if re.search(pattern, latex_log)
    ]
    extracted = subprocess.run(
        ["pdftotext", str(generated_pdf), "-"],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    ).stdout
    if "??" in extracted:
        failures.append("literal ?? in extracted PDF text")
    if "Böhm and Sontacchi (1978)" in extracted:
        failures.append("author-date citations remain")

    info = subprocess.run(
        ["pdfinfo", str(generated_pdf)],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=True,
    ).stdout
    page_size = re.search(r"^Page size:\s+(.+)$", info, re.MULTILINE)
    if page_size is None or "612 x 792 pts" not in page_size.group(1):
        failures.append("PDF is not US Letter")
    if failures:
        raise ValueError(f"letter production validation failed: {failures}; see {log}")

    display_count = sum(
        1
        for line in source.splitlines()
        if line.lstrip().removeprefix("> ").strip() == "```math"
    )
    pages = re.search(r"^Pages:\s+(\d+)$", info, re.MULTILINE)
    print(f"production source: {PRODUCTION_MD}")
    print(f"named results: {len(result_labels)}")
    print(f"numbered displays: {display_count}")
    print(f"paper: US Letter")
    print(f"pages: {pages.group(1) if pages else 'unknown'}")
    print(f"pdf: {OUTPUT}")


if __name__ == "__main__":
    main()
