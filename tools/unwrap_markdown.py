#!/usr/bin/env python3
"""Unwrap Markdown prose while preserving structural and fenced content."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

FENCE_RE = re.compile(r"^\s*(```|~~~)")
HEADING_RE = re.compile(r"^#{1,6}\s")
LIST_RE = re.compile(r"^(?:[-+*]|\d+[.)])\s+")
THEMATIC_RE = re.compile(r"^\s*(?:-{3,}|_{3,}|\*{3,})\s*$")
LINK_DEFINITION_RE = re.compile(r"^\[[^\]]+\]:\s*")
METADATA_RE = re.compile(r"^(?:Status|Current through|Named-result boundary|Scope):\s+")


def _is_standalone(line: str) -> bool:
    """Return whether a non-fenced Markdown line must remain standalone."""
    return bool(
        HEADING_RE.match(line)
        or line.startswith("|")
        or line.startswith(">")
        or line.startswith("<")
        or line.startswith("    ")
        or line.startswith("\t")
        or THEMATIC_RE.match(line)
        or LINK_DEFINITION_RE.match(line)
    )


def unwrap_markdown(text: str) -> str:  # noqa: C901
    """Join wrapped prose lines without changing fences, tables, or list items."""
    output: list[str] = []
    paragraph: list[str] = []
    fence: str | None = None

    def flush_paragraph() -> None:
        if paragraph:
            hard_break = paragraph[-1].endswith("  ")
            first = paragraph[0]
            indentation = first[: len(first) - len(first.lstrip())]
            joined = " ".join(part.strip() for part in paragraph)
            output.append(indentation + joined + ("  " if hard_break else ""))
            paragraph.clear()

    def append_blank() -> None:
        if output and output[-1] != "":
            output.append("")

    for raw_line in text.splitlines():
        fence_match = FENCE_RE.match(raw_line)
        if fence is not None:
            output.append(raw_line)
            if fence_match and fence_match.group(1) == fence:
                fence = None
            continue

        if fence_match:
            flush_paragraph()
            output.append(raw_line)
            fence = fence_match.group(1)
            continue

        if not raw_line.strip():
            flush_paragraph()
            append_blank()
            continue

        if _is_standalone(raw_line):
            flush_paragraph()
            output.append(raw_line)
            continue

        if METADATA_RE.match(raw_line):
            flush_paragraph()
            paragraph.append(raw_line)
            continue

        if LIST_RE.match(raw_line):
            flush_paragraph()
            paragraph.append(raw_line)
            continue

        if paragraph and paragraph[-1].endswith("  "):
            flush_paragraph()
        paragraph.append(raw_line)

    flush_paragraph()
    while output and output[-1] == "":
        output.pop()
    return "\n".join(output) + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("paths", nargs="+", type=Path)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    changed = False
    for path in args.paths:
        original = path.read_text(encoding="utf-8")
        unwrapped = unwrap_markdown(original)
        if unwrapped == original:
            print(f"ok: {path}")
            continue
        changed = True
        if args.check:
            print(f"would unwrap: {path}")
        else:
            path.write_text(unwrapped, encoding="utf-8")
            print(f"unwrapped: {path}")
    if args.check and changed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
