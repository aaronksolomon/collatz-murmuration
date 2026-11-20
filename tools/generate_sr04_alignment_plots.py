"""Render the three fixed SR04 notebook illustrations; no search or HTML deliverable."""

from __future__ import annotations

import argparse
from pathlib import Path

from collatz.sr04_alignment_plots import sr04_views
from tools.generate_sr03_trajectory_maps import render


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("working_data/ia-closure-notebook/sr04-wave3"))
    parser.add_argument("--chrome", default="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    for name, view in sr04_views().items():
        render(view, name, args.output, args.chrome)
        # Remove only unused screenshot canvas, preserving every rendered glyph.
        from PIL import Image, ImageChops

        image_path = args.output / f"{name}.png"
        with Image.open(image_path) as image:
            rgb = image.convert("RGB")
            bbox = ImageChops.difference(rgb, Image.new("RGB", rgb.size, "#111418")).getbbox()
            if bbox:
                rgb.crop((0, 0, rgb.width, min(rgb.height, bbox[3] + 20))).save(image_path)


if __name__ == "__main__":
    main()
