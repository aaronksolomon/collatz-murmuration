"""Render saved SR alignment witnesses with a fresh Chrome process per figure."""

from __future__ import annotations

import argparse
from pathlib import Path

from collatz.word_alignment_plots import displacement_view, saved_views
from tools.generate_sr03_trajectory_maps import render


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--packet", type=Path, default=Path("data/sr-word-alignment/witnesses.json"))
    parser.add_argument("--run", type=Path, default=Path("working_data/sr-word-alignment/run-01"))
    parser.add_argument("--chrome", default="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    args = parser.parse_args()
    output = args.run / "plots"
    output.mkdir(exist_ok=True)
    views = saved_views(args.packet)
    views["displacements"] = displacement_view(args.run / "attempts.jsonl")
    for name, view in views.items():
        render(view, name, output, args.chrome)


if __name__ == "__main__":
    main()
