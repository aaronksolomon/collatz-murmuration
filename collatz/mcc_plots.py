"""Bokeh views of exact MCC laboratory objects; imports are optional and lazy."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from collatz.mcc import Ideal, classify_row, removals

BACKGROUND = "#111418"
FOREGROUND = "#E6E6E6"
MUTED = "#A7ADB5"
GRID = "#343A40"
RETAINED = "#56B4E9"
REMOVED = "#E69F00"


def _figure(title: str, *, width: int = 450, height: int = 300) -> Any:
    from bokeh.plotting import figure

    plot = figure(title=title, width=width, height=height, tools="pan,wheel_zoom,tap,reset,save")
    plot.background_fill_color = plot.border_fill_color = BACKGROUND
    plot.outline_line_color = GRID
    plot.title.text_color = FOREGROUND
    plot.title.text_font_style = "normal"
    plot.axis.axis_label_text_color = FOREGROUND
    plot.axis.major_label_text_color = MUTED
    plot.axis.axis_line_color = GRID
    plot.grid.grid_line_color = GRID
    plot.grid.grid_line_alpha = 0.3
    plot.toolbar.logo = None
    return plot


def _source(parent: Ideal, child: Ideal | None, label: str) -> Any:
    from bokeh.models import ColumnDataSource

    retained = child.gaps if child is not None else parent.gaps
    cells = parent.row.cells
    status = [
        "retained" if c.gap in retained else "removed" if c.gap in parent.gaps else "outside parent" for c in cells
    ]
    return ColumnDataSource(
        dict(
            gap=[str(c.gap) for c in cells],
            t=[c.t for c in cells],
            r=[c.r for c in cells],
            h=[c.h for c in cells],
            a=[c.a for c in cells],
            b=[c.b for c in cells],
            mass=[str(c.mass) for c in cells],
            status=status,
            label=[str(c.gap if label == "gap" else c.mass) for c in cells],
            color=[RETAINED if s == "retained" else REMOVED if s == "removed" else GRID for s in status],
            hatch=["/" if s == "removed" else "blank" for s in status],
        )
    )


def _cell_board(source: Any, column: str, title: str, u: int) -> Any:
    from bokeh.models import FixedTicker, HoverTool, Range1d

    plot = _figure(title)
    plot.x_range = Range1d(-0.7, u - 0.3)
    plot.y_range = Range1d(0.3, max(source.data["h"], default=1) + 0.8)
    plot.rect(
        column,
        "h",
        width=0.88,
        height=0.88,
        fill_color="color",
        line_color=MUTED,
        hatch_pattern="hatch",
        hatch_color=FOREGROUND,
        source=source,
    )
    plot.text(
        column,
        "h",
        text="label",
        source=source,
        text_color=FOREGROUND,
        text_align="center",
        text_baseline="middle",
        text_font_size="10px",
    )
    plot.add_tools(
        HoverTool(tooltips=[("gap", "@gap"), ("mass", "@mass"), ("t / r / h", "@t / @r / @h"), ("status", "@status")])
    )
    plot.xaxis.axis_label = "Odd phase t" if column == "t" else "Residue r = tz mod u"
    plot.yaxis.axis_label = "Cell level h"
    plot.xaxis.ticker = FixedTicker(ticks=list(range(u)))
    plot.yaxis.ticker = FixedTicker(ticks=list(range(1, max(source.data["h"], default=1) + 1)))
    return plot


def _poset(parent: Ideal, source: Any) -> Any:
    from bokeh.models import Arrow, FixedTicker, HoverTool, Range1d, VeeHead

    plot = _figure("Gap poset: arrows point toward dependent cells")
    positions = {c.gap: (c.a, c.b) for c in parent.row.cells}
    plot.x_range = Range1d(0.5, max(c.a for c in parent.row.cells) + 0.5)
    plot.y_range = Range1d(0.5, max(c.b for c in parent.row.cells) + 0.5)
    plot.xaxis.ticker = FixedTicker(ticks=sorted({c.a for c in parent.row.cells}))
    plot.yaxis.ticker = FixedTicker(ticks=sorted({c.b for c in parent.row.cells}))
    for p, q in parent.row.edges:
        x0, y0 = positions[p]
        x1, y1 = positions[q]
        # Shorten at the head so the arrow stays visible outside the cell mark.
        plot.add_layout(
            Arrow(
                x_start=x0,
                y_start=y0,
                x_end=x1 + 0.25 * (x0 - x1),
                y_end=y1 + 0.25 * (y0 - y1),
                line_color=MUTED,
                end=VeeHead(size=8, fill_color=MUTED, line_color=MUTED),
            )
        )
    plot.scatter("a", "b", source=source, marker="square", size=28, fill_color="color", line_color=MUTED)
    plot.text(
        "a",
        "b",
        text="gap",
        source=source,
        text_color=FOREGROUND,
        text_align="center",
        text_baseline="middle",
        text_font_size="10px",
    )
    plot.add_tools(HoverTool(tooltips=[("gap", "@gap"), ("mass", "@mass"), ("status", "@status")]))
    plot.xaxis.axis_label = "Frobenius coordinate a"
    plot.yaxis.axis_label = "Frobenius coordinate b"
    return plot


def _words(parent: Ideal, child: Ideal | None) -> Any:
    from bokeh.models import ColumnDataSource, FixedTicker

    reference = Ideal(parent.row, (0,) * (parent.row.u + 1))
    words = [("mechanical", reference.word), ("parent", parent.word)]
    if child is not None:
        words.append(("child", child.word))
    plot = _figure("Word in physical time (bits are not in residue order)")
    source = ColumnDataSource(
        dict(
            x=[j for _, w in words for j in range(len(w))],
            y=[len(words) - i for i, (_, w) in enumerate(words) for _ in w],
            bit=[bit for _, w in words for bit in w],
            alpha=[0.75 if bit == "1" else 0.05 for _, w in words for bit in w],
        )
    )
    plot.rect(
        "x", "y", width=0.85, height=0.65, source=source, fill_color=RETAINED, fill_alpha="alpha", line_color=MUTED
    )
    plot.text("x", "y", text="bit", source=source, text_color=FOREGROUND, text_align="center", text_baseline="middle")
    plot.yaxis.ticker = FixedTicker(ticks=list(range(1, len(words) + 1)))
    plot.yaxis.major_label_overrides = {len(words) - i: name for i, (name, _) in enumerate(words)}
    plot.xaxis.axis_label = "Physical bit position"
    return plot


def _spectrum(parent: Ideal, ideals: Sequence[Ideal], child: Ideal | None) -> Any:
    from bokeh.models import ColumnDataSource, FixedTicker, HoverTool, Span

    moves = removals(parent, ideals)
    ids = {ideal.L: i for i, ideal in enumerate(ideals)}
    source = ColumnDataSource(
        dict(
            ratio=[F.mass / parent.row.D for F in moves],
            corners=[F.corners for F in moves],
            mass=[str(F.mass) for F in moves],
            residue=[str(F.mass % parent.row.D) for F in moves],
            gaps=[str(sorted(F.gaps)) for F in moves],
            child=[F.child.word for F in moves],
            child_id=[ids[F.child.L] for F in moves],
            neutral=[str(F.neutral) for F in moves],
            marker=["diamond" if F.neutral else "circle" for F in moves],
            color=[REMOVED if F.neutral else RETAINED for F in moves],
            size=[17 if F.child == child else 9 for F in moves],
        )
    )
    plot = _figure(
        "Exact legal removal spectrum • diamond = neutral; large marker = selected child", width=920, height=360
    )
    plot.scatter("ratio", "corners", source=source, marker="marker", color="color", size="size", alpha=0.85)
    for carry in range(1, min(parent.exposure // parent.row.D, 30) + 1):
        plot.add_layout(Span(location=carry, dimension="height", line_color=MUTED, line_dash="dashed"))
    plot.add_tools(
        HoverTool(
            tooltips=[
                ("mass (exact)", "@mass"),
                ("mass mod D", "@residue"),
                ("removed gaps", "@gaps"),
                ("child ID", "@child_id"),
                ("child word", "@child"),
                ("neutral", "@neutral"),
            ]
        )
    )
    plot.xaxis.axis_label = "Removed mass / D (axis approximate; hover and tables exact)"
    plot.yaxis.axis_label = "Minimal generators of the removed filter"
    plot.yaxis.ticker = FixedTicker(ticks=list(range(1, max((F.corners for F in moves), default=1) + 1)))
    return plot


def _population(ideals: Sequence[Ideal]) -> Any:
    from bokeh.models import ColumnDataSource, HoverTool

    records = classify_row(ideals)
    source = ColumnDataSource(
        dict(
            phase=[r["phase"] for r in records],
            mass=[r["mass"] for r in records],
            id=[r["id"] for r in records],
            word=[r["word"] for r in records],
            neutral=[r["neutral children"] for r in records],
            minimal=[str(r["phase minimal"]) for r in records],
            exposed=[str(r["exposed"]) for r in records],
            marker=["square" if r["phase minimal"] else "circle" for r in records],
            color=[REMOVED if r["exposed"] else RETAINED for r in records],
        )
    )
    plot = _figure("Row population • square = phase minimal; orange = exposed; blue = no-wrap", width=920, height=380)
    plot.scatter("phase", "mass", source=source, marker="marker", color="color", size=9)
    plot.add_tools(
        HoverTool(
            tooltips=[
                ("ID", "@id"),
                ("word", "@word"),
                ("rho mod D", "@phase"),
                ("mass", "@mass"),
                ("exposed", "@exposed"),
                ("phase minimal", "@minimal"),
                ("neutral children", "@neutral"),
            ]
        )
    )
    plot.xaxis.axis_label = "Full determinant phase: rho mod D (zero is the MCC target)"
    plot.yaxis.axis_label = "Ideal mass S(I)"
    return plot


def build_mcc_view(
    parent: Ideal,
    ideals: Sequence[Ideal],
    *,
    child: Ideal | None = None,
    label: str = "gap",
    path: Sequence[Ideal] | None = None,
) -> Any:
    """Return independent Bokeh tabs; cell selections link the coordinate panels."""
    from bokeh.layouts import gridplot
    from bokeh.models import TabPanel, Tabs

    source = _source(parent, child, label)
    geometry = gridplot(
        [
            [_words(parent, child), _poset(parent, source)],
            [
                _cell_board(source, "t", "Temporal cells", parent.row.u),
                _cell_board(source, "r", "Residue occupancy • hatched cells are removed", parent.row.u),
            ],
        ]
    )
    return Tabs(
        tabs=[
            TabPanel(title="Nested legal removals", child=nested_view(parent, ideals, path or (parent,))),
            TabPanel(title="Word, cells, and poset", child=geometry),
            TabPanel(title="Removal spectrum", child=_spectrum(parent, ideals, child)),
            TabPanel(title="Phase population", child=_population(ideals)),
        ]
    )


def nested_view(parent: Ideal, ideals: Sequence[Ideal], path: Sequence[Ideal]) -> Any:
    """Complete legal cover graph plus the chosen exact carry/defect walk."""
    from collections import defaultdict

    from bokeh.layouts import column
    from bokeh.models import ColumnDataSource, HoverTool

    from collatz.mcc import contained
    from collatz.mcc_paths import walk_records

    nodes = [i for i in ideals if i == parent or (i.cells and contained(i, parent))]
    ranks: dict[int, list[Ideal]] = defaultdict(list)
    for ideal in nodes:
        ranks[len(parent.cells) - len(ideal.cells)].append(ideal)
    positions = {i.L: (rank, j - (len(group) - 1) / 2) for rank, group in ranks.items() for j, i in enumerate(group)}
    lookup = {i.gaps: i for i in nodes}
    edges = [(i, lookup[i.gaps - {g}]) for i in nodes for g in i.gaps if i.gaps - {g} in lookup]
    plot = _figure(
        f"Nested legal removals • all {len(nodes)} retained ideals; {len(edges)} single-cell edges",
        width=920,
        height=440,
    )
    plot.segment(
        x0=[positions[a.L][0] for a, _ in edges],
        y0=[positions[a.L][1] for a, _ in edges],
        x1=[positions[b.L][0] for _, b in edges],
        y1=[positions[b.L][1] for _, b in edges],
        line_color=MUTED,
        line_alpha=0.25,
    )
    data = ColumnDataSource(
        dict(
            x=[positions[i.L][0] for i in nodes],
            y=[positions[i.L][1] for i in nodes],
            word=[i.word for i in nodes],
            gaps=[str(sorted(i.gaps)) for i in nodes],
            mass=[str(parent.mass - i.mass) for i in nodes],
            carry=[str((parent.mass - i.mass) // parent.row.D) for i in nodes],
            defect=[str((parent.mass - i.mass) % parent.row.D) for i in nodes],
            phase=[str(i.phase) for i in nodes],
            color=[REMOVED if i in path else RETAINED for i in nodes],
            marker=["diamond" if i != parent and i.phase == parent.phase else "circle" for i in nodes],
        )
    )
    renderer = plot.scatter("x", "y", source=data, color="color", marker="marker", size=9)
    plot.add_tools(
        HoverTool(
            renderers=[renderer],
            tooltips=[
                ("retained word", "@word"),
                ("retained gaps", "@gaps"),
                ("removed mass", "@mass"),
                ("carry m / defect e", "@carry / @defect"),
                ("rho phase", "@phase"),
            ],
        )
    )
    plot.line([positions[i.L][0] for i in path], [positions[i.L][1] for i in path], line_color=REMOVED, line_width=3)
    plot.xaxis.axis_label = "Number of removed cells →"
    plot.yaxis.visible = False
    plot.grid.visible = False
    records = walk_records(path)
    defect = _figure("Chosen walk • orange diamonds are nontrivial zero-defect endpoints", width=920, height=280)
    source = ColumnDataSource(
        dict(
            step=[r["step"] for r in records],
            y=[r["defect"] / parent.row.D for r in records],
            carry=[str(r["carry"]) for r in records],
            defect=[str(r["defect"]) for r in records],
            mass=[str(r["removed_mass"]) for r in records],
            word=[r["word"] for r in records],
            marker=["diamond" if r["neutral_endpoint"] else "circle" for r in records],
        )
    )
    defect.line("step", "y", source=source, line_color=REMOVED)
    points = defect.scatter("step", "y", source=source, marker="marker", size=11, color=REMOVED)
    defect.add_tools(
        HoverTool(
            renderers=[points],
            tooltips=[
                ("word", "@word"),
                ("carry m", "@carry"),
                ("defect e (exact)", "@defect"),
                ("removed mass", "@mass"),
            ],
        )
    )
    defect.xaxis.axis_label = "Step along the selected nested walk"
    defect.yaxis.axis_label = "e / D (display only; arithmetic is exact)"
    return column(plot, defect)
