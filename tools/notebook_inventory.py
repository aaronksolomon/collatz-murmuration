"""Summarize notebooks for migration planning.

The tool intentionally reads notebooks as JSON instead of executing them. It is
safe to run during cleanup because it does not modify notebooks.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

IMPORT_PATTERN = re.compile(r"^\s*(?:import|from)\s+([A-Za-z_][\w.]*)", re.MULTILINE)
STALE_IMPORTS = ("collatz.output", "collatz.plot")
TEST_HINTS = ("assert ", "pytest", "unittest", "# Test", "# test")


@dataclass(frozen=True)
class NotebookSummary:
    path: Path
    cells: int
    code_cells: int
    markdown_cells: int
    cells_with_outputs: int
    code_lines: int
    imports: tuple[str, ...]
    stale_imports: tuple[str, ...]
    has_test_hints: bool
    suggested_status: str


def notebook_paths(root: Path) -> Iterable[Path]:
    yield from sorted(
        path for path in root.rglob("*.ipynb") if ".ipynb_checkpoints" not in path.parts
    )


def summarize_notebook(path: Path) -> NotebookSummary:
    notebook = json.loads(path.read_text(encoding="utf-8"))
    cells = notebook.get("cells", [])
    code_sources = [
        "".join(cell.get("source", [])) for cell in cells if cell.get("cell_type") == "code"
    ]
    code_text = "\n".join(code_sources)
    imports = tuple(sorted({match.group(1) for match in IMPORT_PATTERN.finditer(code_text)}))
    stale_imports = tuple(import_name for import_name in imports if import_name in STALE_IMPORTS)
    has_test_hints = any(hint in code_text for hint in TEST_HINTS)
    cells_with_outputs = sum(1 for cell in cells if cell.get("outputs"))
    code_lines = len(code_text.splitlines())
    markdown_cells = sum(1 for cell in cells if cell.get("cell_type") == "markdown")
    code_cells = sum(1 for cell in cells if cell.get("cell_type") == "code")

    return NotebookSummary(
        path=path,
        cells=len(cells),
        code_cells=code_cells,
        markdown_cells=markdown_cells,
        cells_with_outputs=cells_with_outputs,
        code_lines=code_lines,
        imports=imports,
        stale_imports=stale_imports,
        has_test_hints=has_test_hints,
        suggested_status=suggest_status(path, code_lines, cells_with_outputs, has_test_hints),
    )


def suggest_status(
    path: Path,
    code_lines: int,
    cells_with_outputs: int,
    has_test_hints: bool,
) -> str:
    parts = set(path.parts)
    if "archive" in parts or ".ipynb_checkpoints" in parts:
        return "archive"
    if "Miscellaneous unrelated" in str(path):
        return "review-remove-or-archive"
    if has_test_hints:
        return "extract-tests"
    if code_lines > 250 or cells_with_outputs > 25:
        return "review-for-extraction"
    return "active-review"


def write_markdown(summaries: list[NotebookSummary]) -> None:
    import_counts = Counter(
        import_name.split(".")[0] for summary in summaries for import_name in summary.imports
    )
    status_counts = Counter(summary.suggested_status for summary in summaries)

    print("# Notebook Inventory")
    print()
    print(f"Notebook count: {len(summaries)}")
    print()
    print("## Suggested Status Counts")
    print()
    for status, count in sorted(status_counts.items()):
        print(f"- {status}: {count}")
    print()
    print("## Top Imports")
    print()
    for import_name, count in import_counts.most_common(25):
        print(f"- {import_name}: {count}")
    print()
    print("## Largest Notebooks")
    print()
    print("| Path | Code lines | Cells | Outputs | Suggested status |")
    print("| --- | ---: | ---: | ---: | --- |")
    for summary in sorted(summaries, key=lambda item: item.code_lines, reverse=True)[:30]:
        print(
            f"| `{summary.path}` | {summary.code_lines} | {summary.cells} | "
            f"{summary.cells_with_outputs} | {summary.suggested_status} |"
        )
    print()
    print("## Stale Imports")
    print()
    stale = [summary for summary in summaries if summary.stale_imports]
    if not stale:
        print("No stale imports detected.")
    for summary in stale:
        imports = ", ".join(summary.stale_imports)
        print(f"- `{summary.path}`: {imports}")


def write_csv(summaries: list[NotebookSummary]) -> None:
    writer = csv.writer(__import__("sys").stdout)
    writer.writerow(
        [
            "path",
            "cells",
            "code_cells",
            "markdown_cells",
            "cells_with_outputs",
            "code_lines",
            "imports",
            "stale_imports",
            "has_test_hints",
            "suggested_status",
        ]
    )
    for summary in summaries:
        writer.writerow(
            [
                summary.path,
                summary.cells,
                summary.code_cells,
                summary.markdown_cells,
                summary.cells_with_outputs,
                summary.code_lines,
                ";".join(summary.imports),
                ";".join(summary.stale_imports),
                summary.has_test_hints,
                summary.suggested_status,
            ]
        )


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize notebook migration metadata.")
    parser.add_argument("--root", type=Path, default=Path("notebooks"))
    parser.add_argument("--format", choices=("markdown", "csv"), default="markdown")
    args = parser.parse_args()

    summaries = [summarize_notebook(path) for path in notebook_paths(args.root)]
    if args.format == "csv":
        write_csv(summaries)
    else:
        write_markdown(summaries)


if __name__ == "__main__":
    main()
