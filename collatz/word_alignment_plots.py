"""Saved-data views for the controlled SR word edits; no research execution."""

from __future__ import annotations

import json
from pathlib import Path

from bokeh.layouts import column
from bokeh.models import ColumnDataSource, HoverTool, Legend, LegendItem
from bokeh.plotting import figure

from collatz.word_alignment import placement, replay

COLORS = ("#69b9ff", "#ffb86c", "#c49aff", "#88d8c0")
BG, FG = "#111418", "#d8dee9"


def panel(title: str, x_label: str, y_label: str):
    p = figure(
        width=880,
        height=340,
        title=title,
        x_axis_label=x_label,
        y_axis_label=y_label,
        tools="pan,wheel_zoom,box_zoom,reset,save",
        background_fill_color=BG,
        border_fill_color=BG,
    )
    p.title.text_color = FG
    p.axis.axis_label_text_color = FG
    p.axis.major_label_text_color = FG
    p.grid.grid_line_alpha = 0.18
    return p


def legend(p, entries) -> None:
    p.add_layout(
        Legend(
            items=[LegendItem(label=s, renderers=[g]) for s, g in entries],
            background_fill_color=BG,
            label_text_color=FG,
            click_policy="hide",
        ),
        "below",
    )


def pair_view(parent: dict, child: dict, title: str):
    """Actual and rational trajectories, paired with endpoint precision."""
    from math import log2

    p = panel(title, "shortcut step", "log₂ state (absolute height)")
    q = panel("Same native paths: precision relative to their own original starts", "shortcut step", "Q(k)")
    entries, qualities = [], []
    for index, row in enumerate((parent, child)):
        result = placement(row["word"])
        values, _ = replay(result)
        rational = result.numerator
        roots = [log2(rational) - log2(result.determinant)]
        for ch in result.word:
            rational = (3 * rational + result.determinant) // 2 if ch == "1" else rational // 2
            roots.append(log2(rational) - log2(result.determinant))
        indices = sorted(set(range(0, len(values), 8)) | {len(values) - 1, values.index(min(values))})
        color = COLORS[index]
        name = "before" if index == 0 else "after"
        source = ColumnDataSource(
            dict(step=indices, native=[log2(values[j]) for j in indices], rational=[roots[j] for j in indices])
        )
        a = p.line("step", "native", source=source, color=color, line_width=2)
        b = p.line("step", "rational", source=source, color=color, line_width=2, line_dash="dashed")
        entries.extend(
            [
                (f"{name}: native; start {log2(result.start):.2f} bits", a),
                (f"{name}: rational closed profile; root {roots[0]:.2f} bits", b),
            ]
        )
        height = log2(result.start)
        qi = [j for j in indices if j and values[j] != result.start]
        qs = [(height - log2(abs(values[j] - result.start))) / height for j in qi]
        c = q.line(qi, qs, color=color, line_width=2, line_dash="solid" if index == 0 else "dashed")
        metrics = result.metrics()
        q.scatter([len(result.word)], [metrics["q_end"]], color=color, marker="square", size=9)
        qualities.append((f"{name}: Q_end={metrics['q_end']:.7f}; no near-return", c))
        p.add_tools(
            HoverTool(
                renderers=[a],
                tooltips=[("step", "@step"), ("native bits", "@native{0.00}"), ("rational bits", "@rational{0.00}")],
            )
        )
    legend(p, entries)
    legend(q, qualities)
    return column(p, q)


def saved_views(path: Path) -> dict:
    packet = json.loads(path.read_text())
    rows = {r["id"]: r for r in packet["witnesses"]}
    views = {}
    for name, title in (
        ("ordering-gain", "Beyond a phase rotation: the root gains 1,117 bits, but the gap stays enormous"),
        ("root-gain", "A phase change raises the root by 2,673 bits; admission remains far above it"),
        ("local-damage", "One adjacent exchange: nearly unchanged root, much larger native entrance"),
    ):
        parent, child = packet["pairs"][name]
        views[name] = pair_view(rows[parent], rows[child], title)
    return views


def displacement_view(attempts: Path):
    """Optional local-only cloud of all recorded nontrivial edits."""
    rows = [json.loads(line) for line in attempts.read_text().splitlines()]
    p = panel(
        "Paired edits: root movement and entrance movement",
        "change in root height (bits)",
        "change in native entrance height (bits)",
    )
    entries = []
    markers = ("circle", "triangle", "square", "diamond")
    for index, op in enumerate(("adjacent", "distant", "reverse", "rotate")):
        group = [r for r in rows if r["operator"] == op and "delta_gap_bits" in r]
        source = ColumnDataSource(
            dict(
                x=[r["delta_root_bits"] for r in group],
                y=[r["delta_start_bits"] for r in group],
                identity=[r["id"] for r in group],
                first=[r["first_changed"] for r in group],
            )
        )
        g = p.scatter("x", "y", source=source, color=COLORS[index], marker=markers[index], size=5, alpha=0.45)
        entries.append((op, g))
        p.add_tools(
            HoverTool(
                renderers=[g],
                tooltips=[
                    ("id", "@identity"),
                    ("first changed bit", "@first"),
                    ("root change", "@x{0.00}"),
                    ("entrance change", "@y{0.00}"),
                ],
            )
        )
    g = p.line([-4000, 8000], [-4000, 8000], color=FG, line_dash="dashed", alpha=0.4)
    entries.append(("equal changes; below this line improves root/entrance gap", g))
    legend(p, entries)
    return p
