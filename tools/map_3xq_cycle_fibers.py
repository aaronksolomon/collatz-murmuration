"""Map primitive binary words to exact 3x+q cycle fibers."""
# ruff: noqa: E402

from __future__ import annotations

import argparse
import csv
import os
import shutil
import subprocess
from dataclasses import dataclass
from fractions import Fraction
from math import copysign, gcd, log2
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.cycles import boundary_run_pairs, cycle_denominator, cyclic_numerator


@dataclass(frozen=True)
class CycleFiberRow:
    """Exact fiber coordinate for one binary word."""

    length: int
    word_index: int
    word: str
    primitive_period: int
    odd_steps: int
    denominator: int
    rho: int
    absorbed: int
    q0_abs: int
    q_for_positive_cycle: int | None
    x_at_min_positive_q: int | None
    q1_fixed_num: int
    q1_fixed_den: int
    local_minima: int
    max_one_run: int
    max_zero_run: int


def word_from_index(index: int, length: int) -> tuple[int, ...]:
    """Return the fixed-width binary word for an index."""
    return tuple((index >> shift) & 1 for shift in range(length - 1, -1, -1))


def word_text(word: tuple[int, ...]) -> str:
    """Return compact binary text."""
    return "".join(str(bit) for bit in word)


def word_index(word: tuple[int, ...]) -> int:
    """Return the integer index for a binary word."""
    result = 0
    for bit in word:
        result = 2 * result + bit
    return result


def cyclic_rotations(word: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    """Return all cyclic rotations of a word."""
    return tuple(word[shift:] + word[:shift] for shift in range(len(word)))


def canonical_root(word: tuple[int, ...]) -> tuple[int, ...]:
    """Return the lexicographically least cyclic representative."""
    return min(cyclic_rotations(word))


def primitive_period(word: tuple[int, ...]) -> int:
    """Return the least cyclic repetition period of a word."""
    length = len(word)
    for period in range(1, length + 1):
        if length % period == 0 and all(
            word[index] == word[index % period] for index in range(length)
        ):
            return period
    raise RuntimeError("word always has full period")


def max_run(word: tuple[int, ...], bit: int) -> int:
    """Return maximum cyclic run length for one bit."""
    best = 0
    current = 0
    for value in word + word:
        if value == bit:
            current += 1
            best = max(best, min(current, len(word)))
        else:
            current = 0
    return best


def row_for_word(index: int, word: tuple[int, ...]) -> CycleFiberRow:
    """Return the exact 3x+q fiber row for a word."""
    denominator = cycle_denominator(word)
    rho = cyclic_numerator(word)
    absorbed = gcd(abs(denominator), rho)
    q0_abs = abs(denominator) // absorbed
    q1_value = Fraction(rho, denominator)

    q_for_positive_cycle: int | None
    x_at_min_positive_q: int | None
    if rho == 0:
        q_for_positive_cycle = None
        x_at_min_positive_q = None
    else:
        q_for_positive_cycle = q0_abs if denominator > 0 else -q0_abs
        x_value = Fraction(q_for_positive_cycle * rho, denominator)
        if x_value.denominator != 1 or x_value <= 0:
            raise RuntimeError("minimal signed q should produce a positive integer cycle")
        x_at_min_positive_q = x_value.numerator

    return CycleFiberRow(
        length=len(word),
        word_index=index,
        word=word_text(word),
        primitive_period=primitive_period(word),
        odd_steps=sum(word),
        denominator=denominator,
        rho=rho,
        absorbed=absorbed,
        q0_abs=q0_abs,
        q_for_positive_cycle=q_for_positive_cycle,
        x_at_min_positive_q=x_at_min_positive_q,
        q1_fixed_num=q1_value.numerator,
        q1_fixed_den=q1_value.denominator,
        local_minima=len(boundary_run_pairs(word)),
        max_one_run=max_run(word, 1),
        max_zero_run=max_run(word, 0),
    )


def generate_rows(max_length: int, *, primitive_only: bool = True) -> list[CycleFiberRow]:
    """Return binary words up to max length."""
    if max_length <= 0:
        raise ValueError("max_length must be positive")
    rows: list[CycleFiberRow] = []
    for length in range(1, max_length + 1):
        for index in range(2**length):
            row = row_for_word(index, word_from_index(index, length))
            if primitive_only and row.primitive_period != row.length:
                continue
            rows.append(row)
    return rows


def generate_rooted_primitive_rows(max_length: int) -> list[CycleFiberRow]:
    """Return one canonical representative per primitive cyclic word."""
    if max_length <= 0:
        raise ValueError("max_length must be positive")
    rows: list[CycleFiberRow] = []
    seen: set[tuple[int, tuple[int, ...]]] = set()
    for length in range(1, max_length + 1):
        for index in range(2**length):
            word = word_from_index(index, length)
            if primitive_period(word) != length:
                continue
            root = canonical_root(word)
            key = (length, root)
            if key in seen:
                continue
            seen.add(key)
            rows.append(row_for_word(word_index(root), root))
    return sorted(rows, key=lambda row: (row.length, row.odd_steps, row.word_index))


def write_csv(rows: list[CycleFiberRow], path: Path) -> None:
    """Write rows as CSV."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=[
                "length",
                "word_index",
                "word",
                "primitive_period",
                "odd_steps",
                "denominator",
                "rho",
                "absorbed",
                "q0_abs",
                "q_for_positive_cycle",
                "x_at_min_positive_q",
                "q1_fixed_num",
                "q1_fixed_den",
                "local_minima",
                "max_one_run",
                "max_zero_run",
            ],
        )
        writer.writeheader()
        for row in rows:
            writer.writerow(row.__dict__)


def format_int(value: int) -> str:
    """Format an integer for compact markdown."""
    return f"{value:,}"


def write_summary(
    rows: list[CycleFiberRow],
    path: Path,
    *,
    html_path: Path,
    png_path: Path | None,
) -> None:
    """Write a compact markdown summary."""
    path.parent.mkdir(parents=True, exist_ok=True)
    lengths = sorted({row.length for row in rows})
    plot_lines = [
        f"Interactive plot: [{html_path.name}]({os.path.relpath(html_path, path.parent)})",
    ]
    if png_path is not None and png_path.exists():
        plot_lines.extend(
            [
                "",
                f"![log2 q0 map]({os.path.relpath(png_path, path.parent)})",
            ]
        )
    lines = [
        "# Small 3x+q Cycle Fiber Map",
        "",
        "For a binary word $b$ of length $n$ with $u$ odd steps,",
        "",
        "```math",
        "T_{3,q}^b(x)=\\frac{3^u x+q\\rho(b)}{2^n},",
        "\\qquad",
        "x=\\frac{q\\rho(b)}{2^n-3^u}.",
        "```",
        "",
        "The least absolute offset admitting an integer cycle for the word is",
        "",
        "```math",
        "q_0(b)=\\frac{|2^n-3^u|}{\\gcd(|2^n-3^u|,\\rho(b))}.",
        "```",
        "",
        "The signed field `q_for_positive_cycle` is $q_0$ when",
        "$2^n-3^u>0$ and $-q_0$ when $2^n-3^u<0$.",
        "The all-zero word has only the zero fixed point and no positive entry.",
        "",
        "This table excludes imprimitive repetitions such as `1010=(10)^2`",
        "and `111=(1)^3`, which only repeat shorter cycle traversals.",
        "",
        *plot_lines,
        "",
        "## Length Summary",
        "",
        "| n | words | distinct $q_0$ | positive $q_0=1$ | positive-q words | "
        "negative-q words | max $q_0$ | median log2 $q_0$ |",
        "|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for length in lengths:
        group = [row for row in rows if row.length == length]
        q0_values = sorted(row.q0_abs for row in group)
        midpoint = len(q0_values) // 2
        median_log = log2(q0_values[midpoint])
        positive_q = sum(
            1
            for row in group
            if row.q_for_positive_cycle is not None and row.q_for_positive_cycle > 0
        )
        negative_q = sum(
            1
            for row in group
            if row.q_for_positive_cycle is not None and row.q_for_positive_cycle < 0
        )
        positive_q0_one = sum(
            1
            for row in group
            if row.q0_abs == 1 and row.x_at_min_positive_q is not None
        )
        lines.append(
            f"| {length} | {format_int(len(group))} | "
            f"{format_int(len(set(q0_values)))} | "
            f"{format_int(positive_q0_one)} | "
            f"{format_int(positive_q)} | {format_int(negative_q)} | "
            f"{format_int(max(q0_values))} | {median_log:.2f} |"
        )

    lines.extend(
        [
            "",
            "## Lowest Nontrivial Fibers By Length",
            "",
            "Rows below exclude the all-zero word and show the smallest",
            "`q0_abs` values for each length.",
            "",
            "| n | rank | word | u | D | rho | q0 | signed q | x | period |",
            "|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|",
        ]
    )
    for length in lengths:
        group = [
            row
            for row in rows
            if row.length == length and row.x_at_min_positive_q is not None
        ]
        group.sort(key=lambda item: (item.q0_abs, item.primitive_period, item.word))
        for rank, row in enumerate(group[:8], start=1):
            lines.append(
                f"| {length} | {rank} | `{row.word}` | {row.odd_steps} | "
                f"{row.denominator} | {row.rho} | {row.q0_abs} | "
                f"{row.q_for_positive_cycle} | {row.x_at_min_positive_q} | "
                f"{row.primitive_period} |"
            )

    lines.extend(
        [
            "",
            "## First Read",
            "",
            "The primitive filter removes the misleading repeated-cycle bands.  "
            "For example, `111` is `1^3`, not a new length-3 structure; it is "
            "the same `q=-1`, `x=1` cycle traversed three times.  Similarly, "
            "`1010=(10)^2` repeats the ordinary `q=1`, `x=1` cycle.",
            "",
            "The notebook `notebooks/nb cycles/primitive_3xq_cycle_fiber_map.ipynb` "
            "adds the next quotient: one rooted representative per primitive "
            "cyclic word, chosen as the lexicographically least rotation.  For "
            "`n <= 12`, this reduces the `8032` primitive word rotations to "
            "`747` rooted primitive cycle representatives.  The notebook orders "
            "those representatives by concrete row `(n,u)` and word, then plots "
            "only the signed offset `q` for the positive cycle.",
            "",
            "After this filter, positive $q_0=1$ hits up to length `12` occur "
            "only in the expected places:",
            "",
            "- `n=1`: the one-point `3x-1` cycle at `x=1`;",
            "- `n=2`: the ordinary `3x+1` cycle, with the two rotations "
            "`10` and `01`;",
            "- `n=3`: the small `3x-1` cycle with rotations `110`, `101`, "
            "`011`;",
            "- `n=11`: the known nontrivial `3x-1` cycle, with eleven "
            "rotations.",
            "",
            "This is a useful sanity check for the fiber coordinate system.  "
            "It also clarifies why the reverse problem is hard: the map from "
            "words to their least offset $q_0$ is explicit, but fixing a "
            "small offset such as `q=1` or `q=-1` selects a very sparse "
            "residue layer inside the primitive word space.",
            "",
            "## Hercher-Generalization Reading",
            "",
            "Hercher-style arguments use integer-local structure: local "
            "minima, rise/fall blocks, positivity, reciprocal estimates, and "
            "congruence conditions.  The formula above is a rational normal "
            "form; it tells us where every primitive word lives as a `3x+q` "
            "cycle, but it does not preserve the integer constraints that "
            "make Hercher's method powerful.",
            "",
            "The block method should generalize formally to `3x+q`: the same "
            "rise/fall block composition gives affine maps between local "
            "minima, with every additive block term scaled by `q`.  What "
            "changes is the admissibility layer.  For fixed small `q`, a "
            "candidate word must satisfy $q_0(b)\\mid |q|$, and the "
            "local-minimum coordinates must be positive integers with the "
            "right block inequalities.  The primitive fiber map gives exact "
            "controls for that first filter.",
            "",
            "The current $\\rho$ diffusion work may become useful only if it "
            "enters through those integer-local variables.  A plausible bridge "
            "is:",
            "",
            "```text",
            "large or frontier rho structure",
            "  -> diffuse rise/fall block contributions",
            "  -> sharper Hercher reciprocal/load inequalities",
            "  -> fewer fixed-q integer-admissible block profiles.",
            "```",
            "",
            "The missing link is still the first arrow into fixed small `q`.  "
            "Our probes so far say word diffusion and $\\rho$ height do not "
            "reliably predict $q_0(b)\\mid |q|$.  So the next Hercher-facing "
            "target should not be another broad rational plot; it should be a "
            "block-profile table over primitive words with small $q_0$, asking "
            "whether fixed-q survivors have distinctive local-minimum loads "
            "once repetitions are removed.",
        ]
    )

    path.write_text("\n".join(lines) + "\n")


def bokeh_fiber_plot(rows: list[CycleFiberRow]):
    """Return a Bokeh layout for the cycle-fiber map."""
    from bokeh.layouts import column
    from bokeh.models import (
        ColorBar,
        ColumnDataSource,
        HoverTool,
        LinearColorMapper,
        Range1d,
    )
    from bokeh.palettes import Viridis256
    from bokeh.plotting import figure

    source = ColumnDataSource(
        {
            "x": [
                row.word_index / max(1, 2**row.length - 1)
                for row in rows
            ],
            "n": [row.length for row in rows],
            "word": [row.word for row in rows],
            "u": [row.odd_steps for row in rows],
            "D": [row.denominator for row in rows],
            "rho": [row.rho for row in rows],
            "q0": [row.q0_abs for row in rows],
            "log_q0": [log2(row.q0_abs) for row in rows],
            "signed_q": [row.q_for_positive_cycle for row in rows],
            "x_cycle": [row.x_at_min_positive_q for row in rows],
            "period": [row.primitive_period for row in rows],
        }
    )
    log_values = source.data["log_q0"]
    mapper = LinearColorMapper(
        palette=Viridis256,
        low=min(log_values),
        high=max(log_values),
    )
    lengths = sorted({row.length for row in rows})
    plot = figure(
        title="Primitive 3x+q cycle fibers by binary word",
        width=1250,
        height=610,
        x_axis_label="word index / (2^n - 1)",
        y_axis_label="word length n",
        tools="pan,wheel_zoom,box_zoom,reset,save",
        active_scroll="wheel_zoom",
        y_range=Range1d(min(lengths) - 0.75, max(lengths) + 0.75),
        output_backend="canvas",
    )
    renderer = plot.scatter(
        "x",
        "n",
        source=source,
        size=7,
        marker="square",
        color={"field": "log_q0", "transform": mapper},
        alpha=0.9,
        line_alpha=0,
    )
    q0_one = [row for row in rows if row.q0_abs == 1 and row.x_at_min_positive_q is not None]
    plot.scatter(
        [row.word_index / max(1, 2**row.length - 1) for row in q0_one],
        [row.length for row in q0_one],
        size=11,
        marker="circle",
        fill_alpha=0,
        line_color="#ffffff",
        line_width=1.2,
    )
    plot.add_layout(ColorBar(color_mapper=mapper, title="log2 q0"), "right")
    plot.yaxis.ticker = lengths
    plot.add_tools(
        HoverTool(
            renderers=[renderer],
            tooltips=[
                ("word", "@word"),
                ("n,u", "(@n, @u)"),
                ("D", "@D"),
                ("rho", "@rho"),
                ("q0", "@q0"),
                ("signed q", "@signed_q"),
                ("x", "@x_cycle"),
            ],
        )
    )

    summary_rows = []
    for length in lengths:
        group = [row for row in rows if row.length == length]
        q0_logs = sorted(log2(row.q0_abs) for row in group)
        summary_rows.append(
            {
                "n": length,
                "median": q0_logs[len(q0_logs) // 2],
                "max_log": q0_logs[-1],
                "q0_one": sum(
                    1
                    for row in group
                    if row.q0_abs == 1 and row.x_at_min_positive_q is not None
                ),
            }
        )
    summary_source = ColumnDataSource(
        {
            "n": [row["n"] for row in summary_rows],
            "median": [row["median"] for row in summary_rows],
            "max_log": [row["max_log"] for row in summary_rows],
            "q0_one": [row["q0_one"] for row in summary_rows],
        }
    )
    summary = figure(
        width=1250,
        height=260,
        x_axis_label="word length n",
        y_axis_label="log2 q0",
        tools="pan,wheel_zoom,box_zoom,reset,save",
        x_range=Range1d(min(lengths) - 0.5, max(lengths) + 0.5),
        output_backend="canvas",
    )
    summary.line("n", "median", source=summary_source, color="#0072B2", line_width=3)
    summary.scatter("n", "median", source=summary_source, color="#0072B2", size=8)
    summary.line("n", "max_log", source=summary_source, color="#D55E00", line_width=3)
    summary.scatter("n", "max_log", source=summary_source, color="#D55E00", size=8)
    summary.extra_y_ranges = {
        "count": Range1d(
            0,
            max(1, max(row["q0_one"] for row in summary_rows)),
        )
    }
    summary.vbar(
        x="n",
        top="q0_one",
        width=0.55,
        source=summary_source,
        color="#009E73",
        alpha=0.22,
        y_range_name="count",
    )
    summary.grid.grid_line_alpha = 0.25

    return column(plot, summary)


def bokeh_signed_q_plot(rows: list[CycleFiberRow]):
    """Return a Bokeh plot of rooted primitive cycles ordered by signed log q."""
    from bokeh.models import ColumnDataSource, HoverTool, Span
    from bokeh.plotting import figure

    ordered = [
        row
        for row in sorted(rows, key=lambda item: (item.length, item.odd_steps, item.word_index))
        if row.q_for_positive_cycle is not None
    ]
    source = ColumnDataSource(
        {
            "order": list(range(1, len(ordered) + 1)),
            "signed_q": [row.q_for_positive_cycle for row in ordered],
            "signed_log_q": [
                copysign(log2(abs(row.q_for_positive_cycle)), row.q_for_positive_cycle)
                for row in ordered
            ],
            "word": [row.word for row in ordered],
            "n": [row.length for row in ordered],
            "u": [row.odd_steps for row in ordered],
            "row": [f"({row.length},{row.odd_steps})" for row in ordered],
        }
    )
    plot = figure(
        title="Rooted primitive 3x+q cycle representatives by signed log2 |q|",
        width=1250,
        height=560,
        x_axis_label="rooted primitive representative order by (n,u,word)",
        y_axis_label="sign(q) * log2 |q|",
        tools="pan,wheel_zoom,box_zoom,reset,save",
        active_scroll="wheel_zoom",
        output_backend="canvas",
    )
    renderer = plot.scatter(
        "order",
        "signed_log_q",
        source=source,
        size=7,
        color="#0072B2",
        alpha=0.75,
        line_alpha=0,
    )
    plot.add_layout(Span(location=0, dimension="width", line_color="#555555", line_dash="dashed"))
    plot.add_tools(
        HoverTool(
            renderers=[renderer],
            tooltips=[
                ("order", "@order"),
                ("word", "@word"),
                ("row", "@row"),
                ("signed q", "@signed_q"),
                ("signed log2 |q|", "@signed_log_q{0.000}"),
            ],
        )
    )
    plot.grid.grid_line_alpha = 0.25
    return plot


def signed_q_for_word(word: tuple[int, ...], *, multiplier: int) -> int | None:
    """Return the least signed q yielding a positive mx+q cycle for a word."""
    denominator = cycle_denominator(word, multiplier=multiplier)
    rho = cyclic_numerator(word, multiplier=multiplier)
    if rho == 0:
        return None
    absorbed = gcd(abs(denominator), rho)
    q0_abs = abs(denominator) // absorbed
    return q0_abs if denominator > 0 else -q0_abs


def bokeh_multiplier_overlay_signed_q_plot(
    rows: list[CycleFiberRow],
    *,
    multipliers: tuple[int, ...] = (3, 5, 7, 9, 11, 13, 15, 17, 19, 21),
):
    """Return an overlay of rooted primitive signed log-q plots for odd multipliers."""
    from bokeh.models import ColumnDataSource, HoverTool, Span
    from bokeh.plotting import figure

    ordered = sorted(rows, key=lambda item: (item.length, item.odd_steps, item.word_index))
    plot = figure(
        title="Rooted primitive mx+q cycle representatives by signed log2 |q|",
        width=1250,
        height=680,
        x_axis_label="rooted primitive representative order by (n,u,word)",
        y_axis_label="sign(q) * log2 |q|",
        tools="pan,wheel_zoom,box_zoom,reset,save",
        active_scroll="wheel_zoom",
        output_backend="canvas",
    )
    renderers = []
    for multiplier in multipliers:
        data = {
            "order": [],
            "signed_q": [],
            "signed_log_q": [],
            "word": [],
            "n": [],
            "u": [],
            "row": [],
            "m": [],
        }
        for order, row in enumerate(ordered, start=1):
            word = tuple(int(bit) for bit in row.word)
            signed_q = signed_q_for_word(word, multiplier=multiplier)
            if signed_q is None:
                continue
            data["order"].append(order)
            data["signed_q"].append(str(signed_q))
            data["signed_log_q"].append(copysign(log2(abs(signed_q)), signed_q))
            data["word"].append(row.word)
            data["n"].append(row.length)
            data["u"].append(row.odd_steps)
            data["row"].append(f"({row.length},{row.odd_steps})")
            data["m"].append(multiplier)

        source = ColumnDataSource(data)
        renderer = plot.scatter(
            "order",
            "signed_log_q",
            source=source,
            size=5,
            marker="circle",
            fill_alpha=0,
            line_color="#000000",
            line_alpha=0.48,
            line_width=1,
            legend_label=f"m = {multiplier}",
        )
        renderers.append(renderer)

    plot.add_layout(Span(location=0, dimension="width", line_color="#555555", line_dash="dashed"))
    plot.add_tools(
        HoverTool(
            renderers=renderers,
            tooltips=[
                ("m", "@m"),
                ("order", "@order"),
                ("word", "@word"),
                ("row", "@row"),
                ("signed q", "@signed_q"),
                ("signed log2 |q|", "@signed_log_q{0.000}"),
            ],
        )
    )
    plot.add_layout(plot.legend[0], "right")
    plot.legend.location = "center"
    plot.legend.click_policy = "hide"
    plot.grid.grid_line_alpha = 0.25
    return plot


def write_plot(rows: list[CycleFiberRow], *, html_path: Path, png_path: Path | None) -> bool:
    """Write Bokeh HTML and optionally attempt a PNG export."""
    from bokeh.io import export_png, save
    from bokeh.resources import INLINE

    html_path.parent.mkdir(parents=True, exist_ok=True)
    layout = bokeh_fiber_plot(rows)
    save(
        layout,
        filename=html_path,
        resources=INLINE,
        title="Primitive 3x+q Cycle Fiber Map",
    )
    if png_path is None:
        return False
    png_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        export_png(layout, filename=png_path)
    except RuntimeError as error:
        print(f"warning: Bokeh PNG export failed: {error}")
        return write_plot_with_wkhtmltoimage(html_path=html_path, png_path=png_path)
    return True


def write_plot_with_wkhtmltoimage(*, html_path: Path, png_path: Path) -> bool:
    """Fallback PNG export through wkhtmltoimage when Bokeh export is unavailable."""
    executable = shutil.which("wkhtmltoimage")
    if executable is None:
        return False
    result = subprocess.run(
        [
            executable,
            "--width",
            "1350",
            "--height",
            "960",
            "--javascript-delay",
            "1500",
            str(html_path),
            str(png_path),
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    if result.returncode:
        print(f"warning: wkhtmltoimage failed: {result.stderr.strip()}")
        return False
    return True


def main() -> None:
    """Generate the small 3x+q cycle fiber map."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=12)
    parser.add_argument(
        "--csv",
        type=Path,
        default=Path("data/3xq_cycle_fiber_map_primitive_n_le_12.csv"),
    )
    parser.add_argument(
        "--summary",
        type=Path,
        default=Path("docs/research/3xq-cycle-fiber-map-primitive-small.md"),
    )
    parser.add_argument(
        "--html",
        type=Path,
        default=Path("data/3xq_cycle_fiber_map_primitive_n_le_12.html"),
    )
    parser.add_argument(
        "--png",
        type=Path,
        default=None,
        help="Optional PNG export path; requires Selenium or a compatible fallback.",
    )
    parser.add_argument("--include-imprimitive", action="store_true")
    args = parser.parse_args()

    rows = generate_rows(args.max_n, primitive_only=not args.include_imprimitive)
    write_csv(rows, args.csv)
    exported_png = write_plot(rows, html_path=args.html, png_path=args.png)
    write_summary(
        rows,
        args.summary,
        html_path=args.html,
        png_path=args.png if exported_png else None,
    )
    print(f"wrote {len(rows)} rows to {args.csv}")
    print(f"wrote Bokeh HTML to {args.html}")
    if exported_png:
        print(f"wrote Bokeh PNG to {args.png}")
    print(f"wrote summary to {args.summary}")


if __name__ == "__main__":
    main()
