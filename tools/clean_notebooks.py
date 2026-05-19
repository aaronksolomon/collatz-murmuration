"""Strip execution artifacts from notebooks without running them.

By default the CLI is a dry run. Pass ``--write`` to update targeted notebook
files in place.
"""

from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

import nbformat
from nbformat import NotebookNode

NOTEBOOK_TRANSIENT_METADATA_KEYS = ("signature", "widgets")
CELL_TRANSIENT_METADATA_KEYS = ("execution", "ExecuteTime", "trusted")


@dataclass(frozen=True)
class CleanResult:
    path: Path
    changed: bool
    written: bool


def clean_notebook_node(notebook: NotebookNode) -> tuple[NotebookNode, bool]:
    """Return a cleaned notebook copy and whether it differs from the input."""
    cleaned = deepcopy(notebook)

    metadata = cleaned.setdefault("metadata", {})
    for key in NOTEBOOK_TRANSIENT_METADATA_KEYS:
        metadata.pop(key, None)

    for cell in cleaned.get("cells", []):
        cell_metadata = cell.setdefault("metadata", {})
        for key in CELL_TRANSIENT_METADATA_KEYS:
            cell_metadata.pop(key, None)

        if cell.get("cell_type") == "code":
            cell["execution_count"] = None
            cell["outputs"] = []

    return cleaned, cleaned != notebook


def clean_notebook_path(path: Path, *, write: bool = False) -> CleanResult:
    """Clean one notebook path, writing only when explicitly requested."""
    notebook = nbformat.read(path, as_version=nbformat.NO_CONVERT)
    cleaned, changed = clean_notebook_node(notebook)

    if write and changed:
        nbformat.write(cleaned, path)

    return CleanResult(path=path, changed=changed, written=write and changed)


def clean_notebook_paths(paths: Iterable[Path], *, write: bool = False) -> list[CleanResult]:
    return [clean_notebook_path(path, write=write) for path in paths]


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Strip notebook outputs, execution counts, and transient metadata."
    )
    parser.add_argument(
        "--write",
        action="store_true",
        help="Write cleaned notebooks in place. Omit for a dry run.",
    )
    parser.add_argument(
        "notebooks",
        nargs="+",
        type=Path,
        help="One or more .ipynb files to clean.",
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    results = clean_notebook_paths(args.notebooks, write=args.write)
    for result in results:
        if result.written:
            status = "cleaned"
        elif result.changed:
            status = "would clean"
        else:
            status = "already clean"
        print(f"{status}: {result.path}")


if __name__ == "__main__":
    main()
