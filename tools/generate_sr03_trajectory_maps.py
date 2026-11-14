"""Render only the SR03 fixed examples in the existing closure notebook.

No sampling, missing-data probe, previous notebook-cell rerun or persistent
HTML export. Each PNG uses a fresh local Chrome process/profile.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def render(layout, name: str, output: Path, chrome: str) -> None:
    from bokeh.embed import file_html
    from bokeh.resources import INLINE

    with tempfile.TemporaryDirectory(prefix="sr03-map-") as temporary:
        scratch = Path(temporary)
        page = scratch / "scene.html"
        page.write_text(
            file_html(layout, INLINE, name).replace(
                "</head>", "<style>body{background:#111418;margin:12px;}</style></head>"
            )
        )
        target = (output / f"{name}.png").resolve()
        result = subprocess.run(
            [
                chrome,
                "--headless",
                "--disable-gpu",
                "--no-first-run",
                "--no-default-browser-check",
                "--disable-background-networking",
                f"--user-data-dir={scratch / 'profile'}",
                "--window-size=940,1160",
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
        (output / f"{name}.log").write_text(result.stdout + result.stderr)
        if result.returncode or not target.exists():
            raise RuntimeError(f"Chrome failed for {name}; inspect its saved log.")
        print(target, flush=True)


def render_with_budget(layout, name: str, output: Path, chrome: str, started: float) -> None:
    if time.monotonic() - started > 260:
        raise TimeoutError("Five-minute illustration budget reached before the next figure.")
    render(layout, name, output, chrome)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "working_data/ia-closure-notebook/sr03-wave2")
    parser.add_argument("--chrome", default="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    parser.add_argument("--data-only", action="store_true", help="Replay fixed examples without rendering Chrome.")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    manifest_path = args.output / "manifest.json"
    if manifest_path.exists():
        raise FileExistsError("Preserve the previous manifest; choose a new --output directory.")
    started = time.monotonic()
    manifest = {
        "status": "running",
        "source_commit": "9e822206196c2e87bf8872ee62d14cf8d2bbc6a8",
        "operation": "fixed construction verification and rendering; no search",
        "command": sys.argv,
        "python": sys.version,
        "source_hashes": {},
        "examples": [],
        "figures": [],
    }
    files = ("collatz/sr03_examples.py", "collatz/sr03_example_plots.py", "tools/generate_sr03_trajectory_maps.py")
    for relative in files:
        manifest["source_hashes"][relative] = hashlib.sha256((ROOT / relative).read_bytes()).hexdigest()

    def checkpoint() -> None:
        manifest["elapsed_seconds"] = time.monotonic() - started
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

    figures = {}
    namespace = {
        "__name__": "__sr03_illustrations__",
        "display": lambda *args: None,
        "display_scene": lambda name, layout: figures.update({name: layout}),
    }
    checkpoint()
    try:
        notebook = json.loads((ROOT / "notebooks/nb explainers/ia-closure-geometry.ipynb").read_text())
        cells = [c for c in notebook["cells"] if c.get("metadata", {}).get("sr03_wave2")]
        manifest["notebook_section_sha256"] = hashlib.sha256(
            json.dumps([c["source"] for c in cells], ensure_ascii=False).encode()
        ).hexdigest()
        for cell in cells:
            if cell["cell_type"] == "code":
                exec(compile("".join(cell["source"]), f"<notebook:{cell['id']}>", "exec"), namespace)
                print(f"Verified fixed cell {cell['id']}", flush=True)
                checkpoint()
        from collatz.sr03_examples import example_summary

        examples = (
            *namespace["sr03_overlaps"],
            *namespace["sr03_returns"],
            namespace["sr03_merger_a"],
            namespace["sr03_merger_b"],
            *namespace["sr03_growing"],
        )
        for example in examples:
            manifest["examples"].append(example_summary(example))
            checkpoint()
        if not args.data_only:
            for name, layout in figures.items():
                render_with_budget(layout, name, args.output, args.chrome, started)
                manifest["figures"].append(str(args.output / f"{name}.png"))
                checkpoint()
        manifest["status"] = "complete"
        checkpoint()
        print(f"Completed {len(examples)} verified trajectories; manifest: {manifest_path}", flush=True)
    except BaseException as error:
        manifest["status"] = "failed"
        manifest["error"] = repr(error)
        checkpoint()
        raise


if __name__ == "__main__":
    main()
