"""Repair inline math expressions in research markdown files.

The script rewrites only the files passed on the command line.  If no files are
passed, it scans ``docs/research/*.md``.  Use ``--check`` to report files that
would change without writing them.
"""

from __future__ import annotations

import argparse
import re
from collections.abc import Callable
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RESEARCH_DIR = PROJECT_ROOT / "docs" / "research"

Replacement = str | Callable[[re.Match[str]], str]


# Patterns to convert back to backticks.  These are code references, not math.
TO_BACKTICK: tuple[tuple[re.Pattern[str], Replacement], ...] = (
    (re.compile(r"\$cycles\.md\$"), "`cycles.md`"),
    (
        re.compile(r"\$notebooks/nb rho functions/r_func2\.ipynb\$"),
        "`notebooks/nb rho functions/r_func2.ipynb`",
    ),
    (
        re.compile(r"\$collatz\.cycles\.cyclic_numerator\$"),
        "`collatz.cycles.cyclic_numerator`",
    ),
    (
        re.compile(r"\$cycle_coordinate_vector\(([^$]*?)\)\$"),
        lambda match: f"`cycle_coordinate_vector({match.group(1)})`",
    ),
    (
        re.compile(r"\$cyclic_numerator_terms\(([^$]*?)\)\$"),
        lambda match: f"`cyclic_numerator_terms({match.group(1)})`",
    ),
    (re.compile(r"\$cyclic_numerator\$"), "`cyclic_numerator`"),
    (
        re.compile(r"\$rho_vector\(([^$]*?)\)\$"),
        lambda match: f"`rho_vector({match.group(1)})`",
    ),
    (
        re.compile(r"\$r_sum\(([^$]*?)\)\$"),
        lambda match: f"`r_sum({match.group(1)})`",
    ),
    (
        re.compile(r"\$calc_ab_count\(([^$]*?)\)\$"),
        lambda match: f"`calc_ab_count({match.group(1)})`",
    ),
    (
        re.compile(r"\$uniform_cyclic_distribution\(([^$]*?)\)\$"),
        lambda match: f"`uniform_cyclic_distribution({match.group(1)})`",
    ),
    (
        re.compile(r"\$generate_min_sequence\(([^$]*?)\)\$"),
        lambda match: f"`generate_min_sequence({match.group(1)})`",
    ),
    (re.compile(r"\$delta_min_rho\$"), "`delta_min_rho`"),
    (re.compile(r"\$argmin_rho\$"), "`argmin_rho`"),
    (re.compile(r"\$argmin_x\$"), "`argmin_x`"),
    (re.compile(r"\$rho_vector\$"), "`rho_vector`"),
)


def fix_math(expression: str) -> str:
    """Return repaired text for the content inside one inline math span."""
    expression = expression.replace("**", "^")
    expression = re.sub(r"\bQ_odd\b", r"Q_{\\text{odd}}", expression)
    expression = re.sub(r"(?<!\\)\bmin_rho_AB\b", r"\\rho_{\\min,\\text{AB}}", expression)
    expression = re.sub(r"(?<!\\)\bmin_x_AB\b", r"x_{\\min,\\text{AB}}", expression)
    expression = re.sub(r"(?<!\\)\bmin_k\b", r"\\min_k", expression)
    expression = re.sub(r"(?<!\\)\bmin_i\b", r"\\min_i", expression)
    expression = re.sub(r"(?<!\\)\bmax_b\b", r"\\max_b", expression)
    expression = re.sub(r"(?<!\\)\bmax_k\b", r"\\max_k", expression)
    expression = re.sub(r"(?<!\\)\bsum_i\b", r"\\sum_i", expression)
    expression = re.sub(r"(?<!\\)\bsum_j\b", r"\\sum_j", expression)
    expression = re.sub(r"(?<!\\)\bmin_rho\b", r"\\rho_{\\min}", expression)
    expression = re.sub(r"(?<!\\)\bmin_x\b", r"x_{\\min}", expression)
    expression = re.sub(r"(?<![{])_AB\b", r"_{\\text{AB}}", expression)
    expression = re.sub(r"(?<![\\a-zA-Z])rho", r"\\rho", expression)
    return re.sub(r"\bsum\(b\)", r"\\sum_i b_i", expression)


def repair_line(line: str) -> str:
    """Repair one non-fenced markdown line."""
    for pattern, replacement in TO_BACKTICK:
        line = pattern.sub(replacement, line)
    return re.sub(
        r"\$([^$\n]+)\$",
        lambda match: f"${fix_math(match.group(1))}$",
        line,
    )


def repair_text(text: str, *, start_line: int = 0) -> str:
    """Return repaired markdown text."""
    lines = text.split("\n")
    in_fence = False
    result: list[str] = []

    for line_number, line in enumerate(lines):
        if line_number < start_line:
            result.append(line)
            continue
        if line.strip().startswith("```"):
            in_fence = not in_fence
            result.append(line)
            continue
        if in_fence:
            result.append(line)
            continue
        result.append(repair_line(line))

    return "\n".join(result)


def default_start_line(path: Path) -> int:
    """Return historical default start line for files with known front matter."""
    return 40 if path.name == "cycles.md" else 0


def resolve_paths(paths: tuple[Path, ...]) -> tuple[Path, ...]:
    """Return explicit paths or the default research markdown file set."""
    if paths:
        return tuple(path.resolve() for path in paths)
    return tuple(sorted(RESEARCH_DIR.glob("*.md")))


def process_file(path: Path, *, check: bool, start_line: int | None) -> bool:
    """Repair one file and return whether it changed."""
    if not path.exists():
        raise FileNotFoundError(path)
    if not path.is_file():
        raise IsADirectoryError(path)

    original = path.read_text()
    repaired = repair_text(
        original,
        start_line=default_start_line(path) if start_line is None else start_line,
    )
    changed = repaired != original
    if check:
        print(("would change: " if changed else "ok: ") + str(path))
    elif changed:
        path.write_text(repaired)
        print(f"updated: {path}")
    else:
        print(f"ok: {path}")
    return changed


def parse_args() -> argparse.Namespace:
    """Parse CLI arguments."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path)
    parser.add_argument(
        "--check",
        action="store_true",
        help="report whether files would change without writing them",
    )
    parser.add_argument(
        "--start-line",
        type=int,
        help="zero-based line offset to begin repairs; default is file-specific",
    )
    return parser.parse_args()


def main() -> None:
    """Run the repair tool."""
    args = parse_args()
    if args.start_line is not None and args.start_line < 0:
        raise SystemExit("--start-line must be nonnegative")

    try:
        changed = [
            process_file(path, check=args.check, start_line=args.start_line)
            for path in resolve_paths(tuple(args.paths))
        ]
    except OSError as error:
        raise SystemExit(str(error)) from error

    if args.check and any(changed):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
