"""Render the notebook's fixed examples to local QA PNGs with fresh Chrome per scene.

Run with the project Python. Temporary HTML stays in a temporary directory;
the notebook is the reader-facing artifact. This runs no trajectory census.
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

import nbformat
from bokeh.embed import file_html
from bokeh.resources import INLINE

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "working_data/ia-closure-notebook")
    parser.add_argument("--only", action="append", help="Optional scene-name prefix, such as 04; repeatable")
    parser.add_argument("--chrome", default="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    notebook = nbformat.read(ROOT / "notebooks/nb explainers/ia-closure-geometry.ipynb", as_version=4)
    sys.path.insert(0, str(ROOT))
    namespace = {"__name__": "__notebook_qa__"}
    with patch("bokeh.io.show"), patch("bokeh.io.output_notebook"):
        for cell in notebook.cells:
            if cell.cell_type == "code":
                exec(compile(cell.source, "<closure-notebook>", "exec"), namespace)
    for name, layout in namespace["FIGURES"].items():
        if args.only and not name.startswith(tuple(args.only)):
            continue
        # A separate browser process/profile for every figure avoids stale sessions.
        with tempfile.TemporaryDirectory(prefix="closure-qa-") as scratch:
            scratch = Path(scratch)
            html = file_html(layout, INLINE, name).replace(
                "</head>", "<style>body{background:#111418;margin:12px;}</style></head>"
            )
            page = scratch / "scene.html"
            page.write_text(html)
            target = (args.output / f"{name}.png").resolve()
            result = subprocess.run(
                [
                    args.chrome,
                    "--headless",
                    "--disable-gpu",
                    "--no-first-run",
                    "--no-default-browser-check",
                    "--disable-background-networking",
                    f"--user-data-dir={scratch / 'profile'}",
                    "--window-size=940,900",
                    "--hide-scrollbars",
                    "--virtual-time-budget=4000",
                    f"--screenshot={target}",
                    page.as_uri(),
                ],
                capture_output=True,
                text=True,
                timeout=40,
                check=False,
            )
            (args.output / f"{name}.log").write_text(result.stdout + result.stderr)
            if result.returncode or not target.exists():
                raise RuntimeError(f"Chrome failed for {name}; inspect {args.output / (name + '.log')}")
            print(target, flush=True)


if __name__ == "__main__":
    main()
