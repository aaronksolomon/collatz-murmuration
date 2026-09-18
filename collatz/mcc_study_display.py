"""Tables and Bokeh projections of saved focused MCC studies. No widgets."""

from __future__ import annotations

from collections import defaultdict
from typing import Any

from collatz.mcc_experiments import ParentData, StudyData
from collatz.mcc_plots import BACKGROUND, FOREGROUND, MUTED, REMOVED, RETAINED, _figure


def study_tables(study: StudyData) -> dict[str, Any]:
    import pandas as pd

    return {
        "parents": pd.DataFrame([p.summary for p in study.parents]).drop(columns=["L"]),
        "targets": pd.DataFrame([t for p in study.parents for t in p.targets]),
        "nodes": pd.DataFrame([n for p in study.parents for n in p.nodes]),
        "edges": pd.DataFrame([e for p in study.parents for e in p.edges]),
        "subsets": pd.DataFrame([s for p in study.parents for s in p.subsets]),
    }


def parent_view(data: ParentData) -> Any:
    """Linked node selections: containment on the left; exact carry/defect on the right."""
    from bokeh.layouts import column, row
    from bokeh.models import ColumnDataSource, Div, FixedTicker, HoverTool, Legend, LegendItem, Span

    ranks = defaultdict(list)
    for node in data.nodes:
        ranks[node["removed_cells"]].append(node["id"])
    positions = {
        index: (rank, j - (len(group) - 1) / 2) for rank, group in ranks.items() for j, index in enumerate(group)
    }
    nodes = {n["id"]: n for n in data.nodes}
    source = ColumnDataSource(
        dict(
            x=[positions[n["id"]][0] for n in data.nodes],
            y=[positions[n["id"]][1] for n in data.nodes],
            m=[n["m"] for n in data.nodes],
            e=[n["e"] for n in data.nodes],
            exact_e=[str(n["e"]) for n in data.nodes],
            mass=[str(n["mass"]) for n in data.nodes],
            mask=[str(n["id"]) for n in data.nodes],
            word=[n["word"] for n in data.nodes],
            gaps=[str(n["retained_gaps"]) for n in data.nodes],
            color=[
                FOREGROUND if n["id"] == 0 else REMOVED if n["threshold_reachable"] else RETAINED for n in data.nodes
            ],
            marker=["square" if n["id"] == 0 else "diamond" if n["neutral"] else "circle" for n in data.nodes],
            reachable=[str(n["threshold_reachable"]) for n in data.nodes],
        )
    )
    graph = _figure(f"Legal containment • {len(data.nodes)} nodes", width=470, height=340)
    covers = [e for e in data.edges if e["cover"]]
    graph.segment(
        x0=[positions[e["source"]][0] for e in covers],
        y0=[positions[e["source"]][1] for e in covers],
        x1=[positions[e["target"]][0] for e in covers],
        y1=[positions[e["target"]][1] for e in covers],
        line_color=MUTED,
        line_alpha=0.3,
    )
    graph.xaxis.axis_label = "Removed cells → (one cell per edge)"
    graph.xaxis.ticker = FixedTicker(ticks=list(range(len(data.parent.cells))))
    graph.yaxis.visible = False
    graph.grid.visible = False
    arithmetic = _figure("Carry / defect • threshold moves →", width=470, height=340)
    crossings = [e for e in data.edges if e["threshold"]]
    arithmetic.segment(
        x0=[nodes[e["source"]]["m"] for e in crossings],
        y0=[nodes[e["source"]]["e"] for e in crossings],
        x1=[nodes[e["target"]]["m"] for e in crossings],
        y1=[nodes[e["target"]]["e"] for e in crossings],
        line_color=MUTED,
        line_alpha=0.25,
    )
    illegal = [s for s in data.subsets if s["proper"] and not s["legal"]]
    crosses = arithmetic.scatter(
        [s["m"] for s in illegal], [s["e"] for s in illegal], marker="x", size=7, color=MUTED, alpha=0.35
    )
    arithmetic.add_layout(
        Legend(
            items=[LegendItem(label="Illegal removed subsets", renderers=[crosses])],
            label_text_color=FOREGROUND,
            background_fill_alpha=0,
        ),
        "below",
    )
    arithmetic.add_layout(Span(location=0, dimension="width", line_color=REMOVED, line_dash="dashed"))
    arithmetic.xaxis.axis_label = "m = floor(removed mass / D)"
    arithmetic.yaxis.axis_label = "e = removed mass mod D (exact integer)"
    arithmetic.xaxis.ticker = FixedTicker(ticks=list(range(data.parent.mass // data.parent.row.D + 1)))
    for plot, x, y in ((graph, "x", "y"), (arithmetic, "m", "e")):
        renderer = plot.scatter(x, y, source=source, marker="marker", color="color", size=8)
        plot.add_tools(
            HoverTool(
                renderers=[renderer],
                tooltips=[
                    ("removed mask", "@mask"),
                    ("m / e", "@m / @exact_e"),
                    ("removed mass", "@mass"),
                    ("retained gaps", "@gaps"),
                    ("word", "@word"),
                    ("threshold reachable", "@reachable"),
                ],
            )
        )
    heading = Div(
        text=f"<b>{data.label}</b> · phase {data.parent.phase} · E/D = "
        f"{data.parent.exposure}/{data.parent.row.D} · "
        f"{data.summary.get('live_targets', data.summary['admitted_targets'])} live carry targets · "
        f"{data.summary['neutral_children']} neutral children",
        width=940,
        styles={"color": FOREGROUND, "background-color": BACKGROUND, "padding": "6px"},
    )
    return column(heading, row(graph, arithmetic))


def study_gallery(study: StudyData) -> Any:
    from bokeh.layouts import column
    from bokeh.models import Div

    legend = Div(
        text="<b>Same legal ideals in both plots.</b> Square: origin. Circle: nonneutral descendant. "
        "Diamond: neutral descendant. Orange: reachable by minimal threshold crossings; blue: other legal ideals. "
        "The origin (0,0) is not a return. Tap nodes to link selections; hover for exact values.",
        width=940,
        styles={"color": FOREGROUND, "background-color": BACKGROUND, "padding": "6px"},
    )
    return column(legend, *(parent_view(parent) for parent in study.parents))


def most_order_sensitive_target(study: StudyData) -> dict[str, Any] | None:
    """Choose a live target with the largest increase in nearest error due to legality."""
    targets = [target for parent in study.parents for target in parent.targets if target.get("live_target", False)]
    return max(
        targets,
        key=lambda t: (abs(t["legal_signed_error"]) - abs(t["subset_signed_error"]), -abs(t["legal_signed_error"])),
        default=None,
    )
