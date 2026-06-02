"""Render large mx+q signed-log cycle-fiber rasters."""

from __future__ import annotations

import argparse
import csv
import gzip
from dataclasses import dataclass
from math import copysign, log2
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.map_3xq_cycle_fibers import (  # noqa: E402
    generate_rooted_primitive_rows,
    signed_q_for_word,
)


@dataclass(frozen=True)
class RootedWordRecord:
    """One rooted primitive binary word."""

    length: int
    word_index: int
    word: str
    odd_steps: int


def load_rooted_word_records(path: Path) -> list[RootedWordRecord]:
    """Load rooted primitive word records from CSV."""
    if not path.exists():
        return []
    with path.open(newline="") as handle:
        return [
            RootedWordRecord(
                length=int(row["length"]),
                word_index=int(row["word_index"]),
                word=row["word"],
                odd_steps=int(row["odd_steps"]),
            )
            for row in csv.DictReader(handle)
        ]


def write_rooted_word_records(path: Path, records: list[RootedWordRecord]) -> None:
    """Write rooted primitive word records to CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    ordered = sorted(records, key=lambda row: (row.length, row.odd_steps, row.word_index))
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["length", "word_index", "word", "odd_steps"],
        )
        writer.writeheader()
        for row in ordered:
            writer.writerow(
                {
                    "length": row.length,
                    "word_index": row.word_index,
                    "word": row.word,
                    "odd_steps": row.odd_steps,
                }
            )


def append_missing_rooted_words(path: Path, max_n: int) -> list[RootedWordRecord]:
    """Ensure the rooted-word table includes every length through max_n."""
    records = load_rooted_word_records(path)
    present_lengths = {row.length for row in records}
    missing_lengths = [length for length in range(1, max_n + 1) if length not in present_lengths]
    if missing_lengths:
        generated = generate_rooted_primitive_rows(max(missing_lengths))
        records.extend(
            RootedWordRecord(
                length=row.length,
                word_index=row.word_index,
                word=row.word,
                odd_steps=row.odd_steps,
            )
            for row in generated
            if row.length in missing_lengths
        )
        write_rooted_word_records(path, records)
    return sorted(
        (row for row in records if row.length <= max_n),
        key=lambda row: (row.length, row.odd_steps, row.word_index),
    )


def odd_multipliers(max_m: int) -> tuple[int, ...]:
    """Return odd multipliers from 3 through max_m."""
    if max_m < 3:
        raise ValueError("max_m must be at least 3")
    return tuple(range(3, max_m + 1, 2))


def write_point_table(
    path: Path,
    records: list[RootedWordRecord],
    *,
    max_m: int,
) -> tuple[float, float, int]:
    """Write the exact point data used for the raster."""
    path.parent.mkdir(parents=True, exist_ok=True)
    y_min = float("inf")
    y_max = float("-inf")
    count = 0
    multipliers = odd_multipliers(max_m)
    with gzip.open(path, "wt", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "order",
                "m",
                "length",
                "odd_steps",
                "word",
                "signed_q",
                "signed_log_q",
            ],
        )
        writer.writeheader()
        for order, record in enumerate(records, start=1):
            word = tuple(int(bit) for bit in record.word)
            for multiplier in multipliers:
                signed_q = signed_q_for_word(word, multiplier=multiplier)
                if signed_q is None:
                    continue
                signed_log_q = copysign(log2(abs(signed_q)), signed_q)
                y_min = min(y_min, signed_log_q)
                y_max = max(y_max, signed_log_q)
                count += 1
                writer.writerow(
                    {
                        "order": order,
                        "m": multiplier,
                        "length": record.length,
                        "odd_steps": record.odd_steps,
                        "word": record.word,
                        "signed_q": signed_q,
                        "signed_log_q": f"{signed_log_q:.12f}",
                    }
                )
    return y_min, y_max, count


def validate_render_options(
    *,
    width: int,
    height: int,
    dot_size: int,
    scale: int,
    point_style: str,
    y_pad_fraction: float,
    x_count: int,
    y_min: float,
    y_max: float,
) -> None:
    """Validate raster rendering options."""
    if width <= 0 or height <= 0:
        raise ValueError("width and height must be positive")
    if dot_size <= 0:
        raise ValueError("dot_size must be positive")
    if scale <= 0:
        raise ValueError("scale must be positive")
    if point_style not in {"filled", "open"}:
        raise ValueError("point_style must be 'filled' or 'open'")
    if y_pad_fraction < 0:
        raise ValueError("y_pad_fraction must be nonnegative")
    if x_count <= 0:
        raise ValueError("x_count must be positive")
    if y_min >= y_max:
        raise ValueError("y_min must be less than y_max")


def draw_point(
    draw: ImageDraw.ImageDraw,
    *,
    x: int,
    y: int,
    radius: int,
    scale: int,
    point_style: str,
) -> None:
    """Draw one raster point."""
    bounds = (x - radius, y - radius, x + radius - 1, y + radius - 1)
    if point_style == "filled":
        draw.ellipse(bounds, fill=0)
    else:
        draw.ellipse(bounds, outline=0, width=max(1, scale))


def render_point_table(
    point_path: Path,
    png_path: Path,
    *,
    width: int,
    height: int,
    dot_size: int,
    scale: int,
    point_style: str,
    y_pad_fraction: float,
    x_count: int,
    y_min: float,
    y_max: float,
) -> None:
    """Render a point table to a black-on-white PNG with no axes."""
    validate_render_options(
        width=width,
        height=height,
        dot_size=dot_size,
        scale=scale,
        point_style=point_style,
        y_pad_fraction=y_pad_fraction,
        x_count=x_count,
        y_min=y_min,
        y_max=y_max,
    )

    png_path.parent.mkdir(parents=True, exist_ok=True)
    render_width = width * scale
    render_height = height * scale
    y_pad = (y_max - y_min) * y_pad_fraction
    y_min -= y_pad
    y_max += y_pad

    canvas = np.full((render_height, render_width), 255, dtype=np.uint8)
    image = Image.fromarray(canvas, mode="L")
    draw = ImageDraw.Draw(image)
    render_dot_size = dot_size * scale
    radius = max(0, render_dot_size // 2)
    x_scale = (render_width - 1) / max(1, x_count - 1)
    y_scale = (render_height - 1) / (y_max - y_min)

    with gzip.open(point_path, "rt", newline="") as handle:
        for row in csv.DictReader(handle):
            x = round((int(row["order"]) - 1) * x_scale)
            y = render_height - 1 - round((float(row["signed_log_q"]) - y_min) * y_scale)
            draw_point(
                draw,
                x=x,
                y=y,
                radius=radius,
                scale=scale,
                point_style=point_style,
            )

    if scale > 1:
        image = image.resize((width, height), Image.Resampling.LANCZOS)
    image.save(png_path)


def main() -> None:
    """Generate rooted word cache, point data, and raster image."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=18)
    parser.add_argument("--max-m", type=int, default=50)
    parser.add_argument("--width", type=int, default=31_042)
    parser.add_argument("--height", type=int, default=3_200)
    parser.add_argument("--dot-size", type=int, default=4)
    parser.add_argument("--scale", type=int, default=1)
    parser.add_argument("--point-style", choices=("filled", "open"), default="filled")
    parser.add_argument("--y-pad-fraction", type=float, default=0.0)
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path("working_data/mxq_signed_log_raster"),
    )
    args = parser.parse_args()

    out_dir = args.out_dir
    word_path = out_dir / "rooted_primitive_words.csv"
    point_path = out_dir / f"mxq_signed_log_points_n_le_{args.max_n}_m_le_{args.max_m}.csv.gz"
    png_path = out_dir / f"mxq_signed_log_raster_n_le_{args.max_n}_m_le_{args.max_m}.png"
    if (
        args.width != 31_042
        or args.height != 3_200
        or args.scale != 1
        or args.point_style != "filled"
        or args.y_pad_fraction
    ):
        png_path = out_dir / (
            f"mxq_signed_log_raster_n_le_{args.max_n}_m_le_{args.max_m}"
            f"_w{args.width}_h{args.height}_{args.point_style}.png"
        )

    records = append_missing_rooted_words(word_path, args.max_n)
    y_min, y_max, point_count = write_point_table(point_path, records, max_m=args.max_m)
    render_point_table(
        point_path,
        png_path,
        width=args.width,
        height=args.height,
        dot_size=args.dot_size,
        scale=args.scale,
        point_style=args.point_style,
        y_pad_fraction=args.y_pad_fraction,
        x_count=len(records),
        y_min=y_min,
        y_max=y_max,
    )

    print(f"rooted words: {len(records)}")
    print(f"points: {point_count}")
    print(f"y range: [{y_min:.6f}, {y_max:.6f}]")
    print(f"wrote rooted words to {word_path}")
    print(f"wrote points to {point_path}")
    print(f"wrote raster to {png_path}")


if __name__ == "__main__":
    main()
