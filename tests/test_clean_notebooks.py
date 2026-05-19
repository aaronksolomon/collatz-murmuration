import subprocess
import sys

import nbformat

from tools.clean_notebooks import clean_notebook_node, clean_notebook_path


def dirty_notebook() -> nbformat.NotebookNode:
    notebook = nbformat.v4.new_notebook(
        metadata={
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "signature": "transient",
            "widgets": {"application/vnd.jupyter.widget-state+json": {}},
        }
    )
    code_cell = nbformat.v4.new_code_cell(
        "print('hello')",
        execution_count=7,
        outputs=[
            nbformat.v4.new_output(
                "stream",
                name="stdout",
                text="hello\n",
            )
        ],
        metadata={
            "execution": {"iopub.status.busy": "2026-05-19T00:00:00Z"},
            "trusted": True,
            "keep": "value",
        },
    )
    markdown_cell = nbformat.v4.new_markdown_cell("notes", metadata={"keep": "value"})
    notebook.cells = [code_cell, markdown_cell]
    return notebook


def test_clean_notebook_node_strips_execution_artifacts() -> None:
    notebook = dirty_notebook()

    cleaned, changed = clean_notebook_node(notebook)

    assert changed is True
    assert cleaned.cells[0].execution_count is None
    assert cleaned.cells[0].outputs == []
    assert "execution" not in cleaned.cells[0].metadata
    assert "trusted" not in cleaned.cells[0].metadata
    assert cleaned.cells[0].metadata["keep"] == "value"
    assert cleaned.cells[1].source == "notes"
    assert "signature" not in cleaned.metadata
    assert "widgets" not in cleaned.metadata
    assert cleaned.metadata["kernelspec"] == {
        "display_name": "Python 3",
        "language": "python",
        "name": "python3",
    }

    assert notebook.cells[0].execution_count == 7
    assert notebook.cells[0].outputs


def test_clean_notebook_path_is_dry_run_by_default(tmp_path) -> None:
    path = tmp_path / "dirty.ipynb"
    nbformat.write(dirty_notebook(), path)
    before = path.read_text(encoding="utf-8")

    result = clean_notebook_path(path)

    assert result.changed is True
    assert result.written is False
    assert path.read_text(encoding="utf-8") == before


def test_clean_notebook_path_writes_when_requested(tmp_path) -> None:
    path = tmp_path / "dirty.ipynb"
    nbformat.write(dirty_notebook(), path)

    result = clean_notebook_path(path, write=True)
    cleaned = nbformat.read(path, as_version=nbformat.NO_CONVERT)

    assert result.changed is True
    assert result.written is True
    assert cleaned.cells[0].execution_count is None
    assert cleaned.cells[0].outputs == []
    assert "signature" not in cleaned.metadata


def test_cli_dry_run_accepts_multiple_notebook_paths(tmp_path) -> None:
    first = tmp_path / "first.ipynb"
    second = tmp_path / "second.ipynb"
    nbformat.write(dirty_notebook(), first)
    nbformat.write(dirty_notebook(), second)
    first_before = first.read_text(encoding="utf-8")
    second_before = second.read_text(encoding="utf-8")

    completed = subprocess.run(
        [
            sys.executable,
            "tools/clean_notebooks.py",
            str(first),
            str(second),
        ],
        check=True,
        capture_output=True,
        text=True,
    )

    assert f"would clean: {first}" in completed.stdout
    assert f"would clean: {second}" in completed.stdout
    assert first.read_text(encoding="utf-8") == first_before
    assert second.read_text(encoding="utf-8") == second_before
