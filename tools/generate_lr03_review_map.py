"""Render the three pinned LR03 wave-three native controls in one trajectory map."""

from argparse import ArgumentParser
from math import log2
from pathlib import Path
from tempfile import TemporaryDirectory

from bokeh.layouts import column
from PIL import Image, ImageChops

from collatz.closure_geometry import address, native_path, precision
from collatz.closure_geometry_plots import BLUE, GOLD, ORANGE, legend, note, panel
from collatz.cycles import cycle_value
from tools.generate_sr03_trajectory_maps import render


def lr03_review_map():
    top = panel("One shared suffix, two correction allowances", "step from the common state 11", "log₂ state")
    bottom = panel("A complete first arrival at 31 and recovery to 242", "step from the entrance 391", "log₂ state")
    bottom.y_range.range_padding = 0.3
    upper_legend = []
    for start, length, endpoint, color in ((19, 11, 8, BLUE), (37, 12, 8, ORANGE), (391, 15, 242, BLUE)):
        path = native_path(start, length)
        values = path.values
        if len(values) != length + 1 or values[-1] != endpoint or address(path.word)[0] != start:
            raise ValueError(f"Control at {start} failed native least-address replay")
        root_share = cycle_value(tuple(map(int, path.word))) / start
        raw = -log2(abs(1 - root_share))
        p_end, q_end = precision(start, abs(endpoint - start))
        label = f"x={start} · raw {raw:.3f} bits · P_end {p_end:.3f} · Q_end {q_end:.3f}"
        if start in (19, 37):
            offset = values.index(11)
            steps = [i - offset for i in range(length + 1)]
            curve = top.line(
                steps,
                [log2(v) for v in values],
                color=color,
                line_width=3 if start == 19 else 2,
                line_dash="solid" if start == 19 else "dashed",
            )
            upper_legend.append((label, curve))
        else:
            curve = bottom.line(list(range(length + 1)), [log2(v) for v in values], color=color, line_width=2)
            bottom.scatter([0, 3, 10, 15], [log2(values[i]) for i in (0, 3, 10, 15)], color=GOLD, size=7)
            for step in (3, 10, 15):
                note(bottom, step - 0.35, log2(values[step]) + 0.2, str(values[step]), GOLD)
            legend(bottom, [(label, curve)])
    top.scatter([0, 2, 3], [log2(v) for v in (11, 26, 13)], color=GOLD, size=7)
    for step, value in ((0, 11), (2, 26), (3, 13)):
        note(top, step, log2(value) + 0.18, str(value), GOLD)
    legend(top, upper_legend)
    return column(top, bottom, spacing=10)


def main() -> None:
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--chrome", default="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    args = parser.parse_args()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as tmp:
        scratch = Path(tmp)
        render(lr03_review_map(), "lr03-first-hit", scratch, args.chrome)
        with Image.open(scratch / "lr03-first-hit.png") as screenshot:
            rgb = screenshot.convert("RGB")
            bounds = ImageChops.difference(rgb, Image.new("RGB", rgb.size, "#111418")).getbbox()
            if bounds is None:
                raise ValueError("Empty LR03 trajectory map")
            margin = 12
            rgb.crop((0, 0, min(rgb.width, bounds[2] + margin), min(rgb.height, bounds[3] + margin))).save(args.output)
    print(args.output.resolve())


if __name__ == "__main__":
    main()
