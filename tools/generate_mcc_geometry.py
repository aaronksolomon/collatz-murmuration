"""Export the fixed MCC geometry examples as an offline interactive document."""

from __future__ import annotations

import argparse
from pathlib import Path

from bokeh.embed import file_html
from bokeh.resources import INLINE

from collatz.mcc_geometry_display import geometry_explorer


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("working_data/mcc-geometry.html"))
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(file_html(geometry_explorer(), INLINE, "Cells, bridges and filters"), encoding="utf-8")
    print(args.output.resolve())


if __name__ == "__main__":
    main()
