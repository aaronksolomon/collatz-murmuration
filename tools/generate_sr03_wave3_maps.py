"""Render two fixed reviewed SR03 controls; no sampling or research search."""

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from collatz.sr03_example_plots import family_view  # noqa: E402
from collatz.sr03_wave3_examples import reuse_sharpness, signed_floor_pair  # noqa: E402
from tools.generate_sr03_trajectory_maps import render  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    chrome = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    scenes = {
        "sr03-w3-reuse": family_view(
            tuple(reuse_sharpness(e) for e in (8, 20, 50)), "Unrestricted reuse sharpness pays a central descent"
        ),
        "sr03-w3-merger": family_view(
            signed_floor_pair(20), "Factor-four floor: actual pair, shared endpoint, poor return"
        ),
    }
    for name, scene in scenes.items():
        render(scene, name, args.output, chrome)


if __name__ == "__main__":
    main()
