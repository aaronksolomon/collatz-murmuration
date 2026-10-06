#!/usr/bin/env python3
"""Build the integrated nine-family IA canonical results file."""

from __future__ import annotations

import argparse
import csv
import os
import re
from pathlib import Path

try:
    from tools.unwrap_markdown import unwrap_markdown
except ModuleNotFoundError:  # Direct execution from tools/.
    from unwrap_markdown import unwrap_markdown

FAMILY_FILES = (
    "ia-r1-cyclic-transfer-and-obstruction-results.md",
    "ia-r2-legal-transfer-boundary-and-green-results.md",
    "ia-r3-integral-repayment-and-sheets-results.md",
    "ia-r4-positive-circuits-and-pin-descent-results.md",
    "ia-r5-low-height-span-and-localization-results.md",
    "ia-r6-chord-resonance-and-prime-depth-results.md",
    "ia-r7-direct-row-floor-bounds-results.md",
    "ia-r8-boundary-complexity-and-exclusion-results.md",
    "ia-r9-external-cycle-length-bound-results.md",
)

LINK_PATTERN = re.compile(r"\]\(([^)]+)\)")
RESULT_HEADING_PATTERN = re.compile(r"^### (IA-R[1-9]\.\d+[a-z]?)\b", re.MULTILINE)

HEADER = """# Integer Admissibility Canonical Results

Date: 2026-07-27

Status: complete proved nine-family canonical consolidation through the
frozen 311-result survey and named 2026-07-24 low-rank delta

This file follows
[`results-file-standard.md`](../../results-file-standard.md). It contains the
dependency-ordered `IA-R1`--`IA-R9` theorem families with exact hypotheses,
derivations, and mathematical boundaries. Only proved, imported-proved, and
computer-assisted-proved statements are admitted. Unproved positive claims
are not theorem premises.

## Canonical Scope

The nine families consolidate the reviewed 62-result live set. Each family
defines its own domain and notation before use; no coordinate-order change,
cyclic reversal, root change, legality implication, or positivity implication
is implicit across family boundaries.

The source theorem files remain authoritative for their original statements.
The integration baseline predates `RE-R4a`, `RT-R14a`, and the post-Packet-06
`CTF-R1`--`CTF-R4` family and refinements. Those results remain proved in
their source files and repository theorem index, but are not silently added
to this frozen nine-family consolidation.

Direction-shaping negative, closed, and reusable historical statements are
canonicalized separately in
[`ia-canonical-historical-results.md`](ia-canonical-historical-results.md).
Historical origin is provenance metadata rather than a theorem-admission
decision.
"""


def csv_rows(path: Path) -> list[dict[str, str]]:
    """Read a CSV file as dictionaries."""
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def rewrite_link_target(target: str, source: Path, output: Path) -> str:
    """Rewrite one local Markdown target for the integrated file location."""
    wrapped = target.startswith("<") and target.endswith(">")
    bare = target[1:-1] if wrapped else target
    if not bare or bare.startswith(("#", "mailto:")) or "://" in bare:
        return target
    path_part, separator, fragment = bare.partition("#")
    resolved = (source.parent / path_part).resolve()
    relative = Path(os.path.relpath(resolved, output.parent.resolve())).as_posix()
    rewritten = relative + (separator + fragment if separator else "")
    return f"<{rewritten}>" if wrapped else rewritten


def rewrite_links(text: str, source: Path, output: Path) -> str:
    """Rewrite all local Markdown links from a family draft to the monolith."""

    def replacement(match: re.Match[str]) -> str:
        target = rewrite_link_target(match.group(1), source, output)
        return f"]({target})"

    return LINK_PATTERN.sub(replacement, text)


def family_body(source: Path, output: Path) -> tuple[str, str]:
    """Extract and relocate one family draft's theorem-facing body."""
    text = source.read_text(encoding="utf-8")
    title = text.splitlines()[0].removeprefix("# ").strip()
    start = re.search(r"^## ", text, flags=re.MULTILINE)
    if start is None:
        raise ValueError(f"{source} has no theorem body")
    body = text[start.start() :]
    source_map = re.search(r"^## Source(?: And Dependency)? Map\s*$", body, flags=re.MULTILINE)
    if source_map is not None:
        body = body[: source_map.start()]
    body = re.sub(
        r"^(#{2,5})(?=\s)",
        lambda match: "#" + match.group(1),
        body,
        flags=re.MULTILINE,
    )
    body = rewrite_links(body.rstrip(), source, output)
    return title, body


def build_text(family_dir: Path, output: Path) -> str:
    """Assemble the integrated canonical results text."""
    sections = [HEADER.rstrip()]
    for filename in FAMILY_FILES:
        source = family_dir / filename
        title, body = family_body(source, output)
        sections.extend((f"## {title}", body))
    return unwrap_markdown("\n\n".join(sections) + "\n")


def validate_text(text: str, numbering_rows: list[dict[str, str]]) -> None:
    """Validate family order, code coverage, and conjecture separation."""
    top_headings = re.findall(r"^## (.+)$", text, flags=re.MULTILINE)
    expected_families = [
        "Canonical Scope",
        "IA-R1 — Cyclic Transfer And Obstruction",
        "IA-R2 — Legal Transfer, Boundary, And Green Geometry",
        "IA-R3 — Integral Repayment And Noncoprime Sheets",
        "IA-R4 — Positive Circuits And Finite Pin Descent",
        "IA-R5 — Low-Height Span Circuits And Closest-Row Localization",
        "IA-R6 — Chord Resonance And Prime-Depth Arithmetic",
        "IA-R7 — Direct Row-Floor Bounds",
        "IA-R8 — Boundary Complexity And Exclusion",
        "IA-R9 — External Positive-Cycle Length Bound",
    ]
    if top_headings != expected_families:
        raise ValueError(f"unexpected top-level family order: {top_headings}")

    headings = RESULT_HEADING_PATTERN.findall(text)
    duplicates = sorted(code for code in set(headings) if headings.count(code) > 1)
    if duplicates:
        raise ValueError(f"duplicate canonical result headings: {duplicates}")
    required = {row["canonical_code"] for row in numbering_rows}
    missing = sorted(required - set(headings))
    if missing:
        raise ValueError(f"numbered canonical results missing from integration: {missing}")
    cores = {f"IA-R{family}.0" for family in range(1, 10)}
    missing_cores = sorted(cores - set(headings))
    if missing_cores:
        raise ValueError(f"canonical family cores missing from integration: {missing_cores}")
    unexpected = sorted(set(headings) - required - cores)
    if unexpected:
        raise ValueError(f"unexpected canonical result headings: {unexpected}")
    if "IA-CJ" in text or re.search(r"\*\*Status:\s*Conject", text, flags=re.IGNORECASE):
        raise ValueError("conjectural claim leaked into canonical results")
    if re.search(r"^### Source(?: And Dependency)? Map\s*$", text, flags=re.MULTILINE):
        raise ValueError("family source map leaked into theorem-facing integration")


def default_paths(repo_root: Path) -> dict[str, Path]:
    """Return repository-default integration paths."""
    ia_root = repo_root / "docs" / "research" / "integer-admissibility"
    workspace = ia_root / "canonical-results-consolidation"
    return {
        "family_dir": workspace / "family-drafts",
        "numbering": workspace / "reference/canonical-live-numbering.csv",
        "output": ia_root / "results/ia-canonical-results.md",
    }


def main() -> int:
    """Write or verify the integrated canonical results file."""
    repo_root = Path(__file__).resolve().parents[1]
    defaults = default_paths(repo_root)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--family-dir", type=Path, default=defaults["family_dir"])
    parser.add_argument("--numbering", type=Path, default=defaults["numbering"])
    parser.add_argument("--output", type=Path, default=defaults["output"])
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if the tracked output differs from the generated integration",
    )
    args = parser.parse_args()

    text = build_text(args.family_dir, args.output)
    validate_text(text, csv_rows(args.numbering))
    if args.check:
        if not args.output.exists() or args.output.read_text(encoding="utf-8") != text:
            raise SystemExit(f"{args.output} is not up to date")
        print(f"verified {args.output} (nine canonical families)")
        return 0

    args.output.write_text(text, encoding="utf-8")
    print(f"wrote {args.output} (nine canonical families)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
