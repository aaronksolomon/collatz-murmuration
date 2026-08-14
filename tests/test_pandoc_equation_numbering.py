"""Tests for renderer-safe display-equation labels."""

import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
FILTER = ROOT / "tools" / "pandoc_equation_numbering.lua"
PANDOC = shutil.which("pandoc")


def render_latex(markdown: str) -> subprocess.CompletedProcess[str]:
    """Render a Markdown fragment through the equation-numbering filter."""
    if PANDOC is None:
        pytest.skip("pandoc is not installed")
    return subprocess.run(
        [
            PANDOC,
            "--from=markdown+raw_html",
            "--to=latex",
            f"--lua-filter={FILTER}",
        ],
        input=markdown,
        capture_output=True,
        check=False,
        text=True,
    )


def test_comment_label_is_attached_to_preceding_math_block() -> None:
    result = render_latex(
        """```math
x=y.
```
<!-- equation-label: eq:test -->
"""
    )

    assert result.returncode == 0, result.stderr
    assert "\\begin{equation}" in result.stdout
    assert "x=y." in result.stdout
    assert "\\label{eq:test}" in result.stdout
    assert "equation-label" not in result.stdout


def test_internal_label_remains_supported() -> None:
    result = render_latex(
        """```math
\\label{eq:legacy}
x=y.
```
"""
    )

    assert result.returncode == 0, result.stderr
    assert "\\label{eq:legacy}" in result.stdout


def test_orphan_comment_label_fails() -> None:
    result = render_latex("<!-- equation-label: eq:orphan -->\n")

    assert result.returncode != 0
    assert "must immediately follow a math block" in result.stderr


def test_unnumbered_math_cannot_have_comment_label() -> None:
    result = render_latex(
        """```{.math .unnumbered}
x=y.
```
<!-- equation-label: eq:invalid -->
"""
    )

    assert result.returncode != 0
    assert "unnumbered math block cannot have an equation label" in result.stderr
