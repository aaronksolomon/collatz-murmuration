"""Validate and typeset the canonical Integer Admissibility v5 manuscript."""

from __future__ import annotations

import json
import re
import shutil
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs/research/integer-admissibility/manuscript-v5"
SOURCE = WORKSPACE / "source/manuscript-review.md"
BIBLIOGRAPHY = WORKSPACE / "source/references.bib"
RELEASE_METADATA = WORKSPACE / "release/release.json"
TMP = ROOT / "tmp/pdfs/ia-v5"
OUTPUT_DIR = ROOT / "output/pdf"
OUTPUT = OUTPUT_DIR / "ia-v5-review.pdf"
PRODUCTION_MD = TMP / "manuscript-production.md"
PRODUCTION_TEX = TMP / "manuscript-production.tex"

EQUATION_FILTER = ROOT / "tools/pandoc_equation_numbering.lua"
SECTION_FILTER = ROOT / "tools/pandoc_ia_v5_sections.lua"
RESULT_FILTER = ROOT / "tools/pandoc_ia_v5_results.lua"
PROOF_FILTER = ROOT / "tools/pandoc_ia_v5_proofs.lua"
EQUATION_HEADER = ROOT / "tools/pandoc_equation_numbering.tex"
LAYOUT_HEADER = ROOT / "tools/pandoc_ia_v5_layout.tex"

CITATION_PATTERN = re.compile(r"(?<![\w@])@([A-Za-z][\w:-]*(?:\.[\w:-]+)*)")
BIBLIOGRAPHY_KEY_PATTERN = re.compile(r"@\w+\s*{\s*([^,\s]+)", re.MULTILINE)
EQUATION_LABEL_PATTERN = re.compile(
    r"<!--\s*equation-label:\s*([\w:._-]+)\s*-->"
)
SECTION_LABEL_PATTERN = re.compile(r"<!--\s*section-label:\s*([\w:._-]+)\s*-->")
FIGURE_LABEL_PATTERN = re.compile(r"\]\([^)]+\)\{#([\w:._-]+)(?:\s|})")
REFERENCE_PATTERN = re.compile(r"\\(?:eqref|ref){([^}]+)}")
RESULT_PATTERN = re.compile(
    r"^\*\*(Theorem|Proposition|Lemma|Corollary) "
    r"([A-Z0-9]+\.[0-9]+)(?: \((.+)\))?\.\*\*(.*)$"
)
MAIN_RESULT_PATTERN = re.compile(
    r"^> \[\*\*(Theorem|Proposition|Lemma|Corollary) "
    r"([A-Z0-9]+\.[0-9]+)(?: \((.+)\))?\.\*\*\]"
    r"\{#([\w:._-]+)\}(.*)$"
)


def manuscript_release() -> tuple[str, str, str]:
    """Return the canonical manuscript version, display date, and DOI."""
    metadata = json.loads(RELEASE_METADATA.read_text(encoding="utf-8"))
    version = metadata.get("version")
    release_date = metadata.get("date")
    display_date = metadata.get("date_display")
    doi = metadata.get("doi")
    if not isinstance(version, str) or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("release.json has an invalid manuscript version")
    if not isinstance(release_date, str) or not re.fullmatch(
        r"\d{4}-\d{2}-\d{2}", release_date
    ):
        raise ValueError("release.json has an invalid ISO release date")
    if not isinstance(display_date, str) or not display_date.strip():
        raise ValueError("release.json has an invalid display date")
    if not isinstance(doi, str) or not re.fullmatch(
        r"10\.\d{4,9}/[-._;()/:A-Z0-9]+", doi, re.IGNORECASE
    ):
        raise ValueError("release.json has an invalid DOI")
    return version, display_date, doi


def slugify(text: str) -> str:
    """Return a stable ASCII label component for a result title."""
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "unnamed"


def validate_source(source: str, bibliography: str) -> None:
    """Fail on unresolved source-level citations and semantic labels."""
    citation_keys = set(CITATION_PATTERN.findall(source))
    bibliography_keys = set(BIBLIOGRAPHY_KEY_PATTERN.findall(bibliography))
    missing_citations = sorted(citation_keys - bibliography_keys)
    if missing_citations:
        raise ValueError(f"missing bibliography keys: {missing_citations}")

    equation_labels = EQUATION_LABEL_PATTERN.findall(source)
    section_labels = SECTION_LABEL_PATTERN.findall(source)
    figure_labels = FIGURE_LABEL_PATTERN.findall(source)
    labels = equation_labels + section_labels + figure_labels
    duplicates = sorted(label for label, count in Counter(labels).items() if count > 1)
    if duplicates:
        raise ValueError(f"duplicate semantic labels: {duplicates}")

    references = REFERENCE_PATTERN.findall(source)
    missing_labels = sorted(set(references) - set(labels))
    if missing_labels:
        raise ValueError(f"unresolved source references: {missing_labels}")

    unused_equation_labels = sorted(set(equation_labels) - set(references))
    if unused_equation_labels:
        raise ValueError(f"unused equation labels: {unused_equation_labels}")


def result_label(result_type: str, title: str, printed: str) -> str:
    """Construct the stable label used by generated result cross-references."""
    prefixes = {
        "Theorem": "thm",
        "Proposition": "prop",
        "Lemma": "lem",
        "Corollary": "cor",
    }
    if printed == "A.2" and not title:
        title = "normalized denominator consequence"
    return f"{prefixes[result_type]}:{slugify(title or printed)}"


def replace_result_references(text: str, labels: dict[str, str]) -> str:
    """Replace printed result references by generated LaTeX references."""
    linked = re.compile(
        r"(Theorem|Proposition|Lemma|Corollary) "
        r"\[([A-Z0-9]+\.[0-9]+)\]\(#([\w:._-]+)\)"
    )

    def linked_replacement(match: re.Match[str]) -> str:
        printed = match.group(2)
        label = labels.get(printed, match.group(3))
        return f"{match.group(1)} \\ref{{{label}}}"

    text = linked.sub(linked_replacement, text)

    plural_range = re.compile(
        r"(Theorems|Propositions|Lemmas|Corollaries) "
        r"([A-Z0-9]+\.[0-9]+)--([A-Z0-9]+\.[0-9]+)"
    )

    def range_replacement(match: re.Match[str]) -> str:
        left, right = match.group(2), match.group(3)
        if left not in labels or right not in labels:
            return match.group(0)
        return (
            f"{match.group(1)} \\ref{{{labels[left]}}}--"
            f"\\ref{{{labels[right]}}}"
        )

    text = plural_range.sub(range_replacement, text)

    singular = re.compile(
        r"(Theorem|Proposition|Lemma|Corollary) ([A-Z0-9]+\.[0-9]+)"
    )

    def singular_replacement(match: re.Match[str]) -> str:
        printed = match.group(2)
        if printed not in labels:
            return match.group(0)
        return f"{match.group(1)} \\ref{{{labels[printed]}}}"

    return singular.sub(singular_replacement, text)


def production_source(source: str) -> tuple[str, dict[str, str]]:
    """Generate number-free production Markdown and validate editorial numbers."""
    lines = source.splitlines()
    if not lines or not lines[0].startswith("# "):
        raise ValueError("canonical manuscript must begin with an H1 title")
    title = lines[0][2:].strip()

    author_line = next((line for line in lines if line.startswith("**Author:**")), None)
    if author_line is None:
        raise ValueError("author/contact line not found")
    author_match = re.match(
        r"\*\*Author:\*\* (.+?) · \*\*Contact:\*\* "
        r"\[([^]]+)\]\(mailto:([^)]+)\)",
        author_line,
    )
    if author_match is None:
        raise ValueError("author/contact line has an unexpected form")
    author, contact_text, contact_address = author_match.groups()
    if contact_text != contact_address:
        raise ValueError("displayed and linked contact addresses differ")

    version, display_date, doi = manuscript_release()

    output = [
        "---",
        f'title: "{title}"',
        f"author: '{author}\\thanks{{Contact: "
        f"\\href{{mailto:{contact_address}}}{{\\texttt{{{contact_address}}}}}}}'",
        f"date: 'Version {version} · {display_date} · DOI: {doi}'",
        "---",
        "",
    ]
    labels: dict[str, str] = {}
    counters: dict[str, int] = {}
    section = ""
    major_expected = 1
    subsection_expected: dict[str, int] = {}
    in_main_result = False
    in_body_result = False

    for index, line in enumerate(lines[1:], start=2):
        if line == author_line:
            continue

        if in_main_result:
            if line.strip() == "> * * *":
                output.extend([":::", ""])
                in_main_result = False
            elif line.startswith("> "):
                output.append(line[2:])
            elif line == ">":
                output.append("")
            else:
                raise ValueError(f"line {index}: malformed main-result block")
            continue

        if in_body_result and line.startswith("**Proof.**"):
            output.extend([":::", ""])
            in_body_result = False
        elif in_body_result and line.strip() == "<!-- result-end -->":
            output.extend([":::", ""])
            in_body_result = False
            continue

        main_match = MAIN_RESULT_PATTERN.match(line)
        if main_match:
            result_type, printed, title_text, identifier, remainder = main_match.groups()
            if section != "1":
                raise ValueError(f"line {index}: main result outside Section 1")
            expected = f"1.{counters.get('1', 0) + 1}"
            if printed != expected:
                raise ValueError(
                    f"line {index}: {result_type} {printed} should be {expected}"
                )
            counters["1"] = counters.get("1", 0) + 1
            labels[printed] = identifier
            output.append(
                f'::: {{.mainresult #{identifier} result-type="{result_type}" '
                f'title="{title_text or ""}"}}'
            )
            if remainder.strip():
                output.append(remainder.strip())
            in_main_result = True
            continue

        major_match = re.match(r"^## ([1-7])\. (.+)$", line)
        if major_match:
            number, heading = major_match.groups()
            if int(number) != major_expected:
                raise ValueError(
                    f"line {index}: section {number} should be {major_expected}"
                )
            major_expected += 1
            section = number
            counters.setdefault(section, 0)
            subsection_expected[section] = 1
            output.append(f"# {heading}")
            continue

        subsection_match = re.match(r"^### ([1-7])\.(\d+)\. (.+)$", line)
        if subsection_match:
            parent, number, heading = subsection_match.groups()
            expected = subsection_expected.get(parent, 1)
            if parent != section or int(number) != expected:
                raise ValueError(
                    f"line {index}: subsection {parent}.{number} should be "
                    f"{section}.{expected}"
                )
            subsection_expected[parent] = expected + 1
            output.append(f"## {heading}")
            continue

        appendix_match = re.match(r"^## Appendix ([A-Z])\. (.+)$", line)
        if appendix_match:
            appendix_letter, appendix_heading = appendix_match.groups()
            if appendix_letter == "A":
                output.extend(["\\appendix", ""])
            elif len(section) != 1 or ord(appendix_letter) != ord(section) + 1:
                raise ValueError(
                    f"line {index}: Appendix {appendix_letter} should follow "
                    f"Appendix {section}"
                )
            section = appendix_letter
            counters.setdefault(section, 0)
            subsection_expected[section] = 1
            output.append(f"# {appendix_heading}")
            continue

        appendix_subsection_match = re.match(r"^### ([A-Z])\.(\d+)\. (.+)$", line)
        if appendix_subsection_match:
            appendix_letter, number, heading = appendix_subsection_match.groups()
            expected = subsection_expected.get(appendix_letter, 1)
            if section != appendix_letter or int(number) != expected:
                raise ValueError(
                    f"line {index}: Appendix subsection {appendix_letter}.{number} "
                    f"should be {appendix_letter}.{expected}"
                )
            subsection_expected[appendix_letter] = expected + 1
            output.append(f"## {heading}")
            continue

        if line == "## Abstract":
            output.append("# Abstract {.unnumbered}")
            continue
        if line == "## Statement on AI assistance":
            output.append("# Statement on AI assistance {.unnumbered}")
            continue

        result_match = RESULT_PATTERN.match(line)
        if result_match:
            if in_body_result:
                raise ValueError(f"line {index}: nested or unterminated body result")
            if not section:
                raise ValueError(f"line {index}: result appears before a numbered section")
            result_type, printed, title_text, remainder = result_match.groups()
            counters[section] = counters.get(section, 0) + 1
            expected = f"{section}.{counters[section]}"
            if printed != expected:
                raise ValueError(
                    f"line {index}: {result_type} {printed} should be {expected}"
                )
            label = result_label(result_type, title_text or "", printed)
            if label in labels.values():
                raise ValueError(f"line {index}: duplicate generated result label {label}")
            labels[printed] = label
            output.append(
                f'::: {{.bodyresult #{label} result-type="{result_type}" '
                f'title="{title_text or ""}"}}'
            )
            if remainder.strip():
                output.extend([remainder.strip(), ""])
            in_body_result = True
            continue

        output.append(line)

    if in_main_result:
        raise ValueError("unterminated main-result block")
    if in_body_result:
        raise ValueError("unterminated body-result block")
    if major_expected != 8:
        raise ValueError("Sections 1--7 were not all found")

    production = "\n".join(output).rstrip() + "\n"
    production = replace_result_references(production, labels)
    production = production.replace(
        "<!-- figure-placement-barrier -->", r"\FloatBarrier"
    )
    return production, labels


def run(command: list[str], log: Path, *, cwd: Path = ROOT) -> None:
    """Run a build command and append its complete output to the build log."""
    completed = subprocess.run(
        command,
        cwd=cwd,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    with log.open("a", encoding="utf-8") as stream:
        stream.write("$ " + " ".join(command) + "\n")
        stream.write(completed.stdout)
        stream.write("\n")
    if completed.returncode:
        raise subprocess.CalledProcessError(completed.returncode, command)


def main() -> None:
    """Generate production source, validate it, and build the PDF twice."""
    source = SOURCE.read_text(encoding="utf-8")
    bibliography = BIBLIOGRAPHY.read_text(encoding="utf-8")
    validate_source(source, bibliography)
    production, result_labels = production_source(source)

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
            f"--bibliography={BIBLIOGRAPHY}",
            f"--resource-path={SOURCE.parent}",
            f"--lua-filter={SECTION_FILTER}",
            f"--lua-filter={RESULT_FILTER}",
            f"--lua-filter={PROOF_FILTER}",
            f"--lua-filter={EQUATION_FILTER}",
            f"--include-in-header={EQUATION_HEADER}",
            f"--include-in-header={LAYOUT_HEADER}",
            "--number-sections",
            "--top-level-division=section",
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

    generated_pdf = TMP / "manuscript-production.pdf"
    shutil.copyfile(generated_pdf, OUTPUT)

    latex_log = (TMP / "manuscript-production.log").read_text(
        encoding="utf-8", errors="replace"
    )
    fatal_patterns = {
        "undefined references": r"LaTeX Warning: There were undefined references",
        "undefined citations": r"Citation .+ undefined",
        "overfull boxes": r"Overfull \\hbox",
    }
    failures = [name for name, pattern in fatal_patterns.items() if re.search(pattern, latex_log)]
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
    if failures:
        raise ValueError(f"production validation failed: {failures}; see {log}")

    display_count = sum(
        1
        for line in source.splitlines()
        if line.lstrip().removeprefix("> ").strip() == "```math"
    )
    print(f"production source: {PRODUCTION_MD}")
    print(f"named results: {len(result_labels)}")
    print(f"numbered displays: {display_count}")
    print(f"pdf: {OUTPUT}")


if __name__ == "__main__":
    main()
