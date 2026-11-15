"""Render only saved locked-row certificate witnesses; never starts a search."""

from __future__ import annotations

import argparse
from pathlib import Path

from collatz.locked_row_plots import saved_views
from tools.generate_sr03_trajectory_maps import render


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--receipt", type=Path, default=Path("data/sr-locked-rows/verification.json"))
    parser.add_argument("--output", type=Path, default=Path("working_data/sr-locked-rows/run-02/plots"))
    parser.add_argument("--chrome", default="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for name, view in saved_views(args.receipt).items():
        render(view, name, args.output, args.chrome)


if __name__ == "__main__":
    main()
