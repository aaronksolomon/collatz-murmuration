"""Plot uncontracted MCC prefix trees from the recorded rational-control probe."""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
from typing import Any

from tools.generate_mcc_barrier import style


def tree_figure(rows: list[dict[str, Any]], summary: dict[str, Any]) -> Any:
    from bokeh.models import Arrow, ColumnDataSource, FixedTicker, HoverTool, VeeHead
    from bokeh.plotting import figure

    parent_id = summary["parent_id"]
    nodes = {r["prefix"]: r for r in rows if r["event"] == "node" and r["parent_id"] == parent_id}
    leaves = {r["prefix"]: r for r in rows if r["event"] == "leaf" and r["parent_id"] == parent_id}
    edges = [r for r in rows if r["event"] == "edge" and r["parent_id"] == parent_id]
    positions = {prefix: float(i) for i, prefix in enumerate(sorted(leaves))}
    children: dict[str, list[str]] = {}
    for edge in edges:
        children.setdefault(edge["source"], []).append(edge["target"])
    for prefix in sorted(nodes, key=len, reverse=True):
        positions[prefix] = sum(positions[p] for p in children[prefix]) / len(children[prefix])
    plot = figure(
        width=1080,
        height=max(380, 26 * summary["d"]),
        title=f"{summary['label']}: {summary['C']} queries, {summary['R']} rejecting leaves, "
        f"{summary['accepted']} accepted trials",
        y_axis_label="Physical prefix length (known initial 11 at depth 2)",
        tools="pan,wheel_zoom,box_zoom,reset,save",
    )
    for edge in edges:
        plot.add_layout(
            Arrow(
                x_start=positions[edge["source"]],
                y_start=-len(edge["source"]),
                x_end=positions[edge["target"]],
                y_end=-len(edge["target"]),
                end=VeeHead(size=6, fill_color="#7B8A99", line_color="#7B8A99"),
                line_color="#7B8A99",
                line_alpha=0.75,
                line_dash="solid" if edge["bit"] else "dashed",
            )
        )
    renderers = []
    for label, subset, color, marker in (
        ("Parity query", nodes, "#56B4E9", "circle"),
        ("First rejection", {p: r for p, r in leaves.items() if not r["accepted"]}, "#E69F00", "triangle"),
        ("Accepted neutral trial", {p: r for p, r in leaves.items() if r["accepted"]}, "#F0E442", "diamond"),
    ):
        source = ColumnDataSource(
            dict(
                x=[positions[p] for p in subset],
                y=[-len(p) for p in subset],
                prefix=list(subset),
                multipliers=[str(r["multipliers"]) for r in subset.values()],
            )
        )
        renderers.append(plot.scatter("x", "y", source=source, size=10, color=color, marker=marker, legend_label=label))
    ticks = list(range(2, summary["d"] + 1, 1 if summary["d"] < 15 else 2))
    plot.yaxis.ticker = FixedTicker(ticks=[-d for d in ticks])
    plot.yaxis.major_label_overrides = {-d: str(d) for d in ticks}
    plot.xaxis.visible = False
    plot.xgrid.visible = False
    plot.add_tools(
        HoverTool(
            renderers=renderers, tooltips=[("observed prefix", "@prefix"), ("candidate multipliers", "@multipliers")]
        )
    )
    style(plot)
    return plot


def build(probe: Path) -> tuple[list[Any], str]:
    rows = [json.loads(line) for line in (probe / "trees.jsonl").read_text().splitlines()]
    summaries = [r for r in rows if r["event"] == "summary"]
    labels = ("certified-cap-2", "growth-01-15", "carry5-parent")
    chosen = [next(r for r in summaries if r["label"] == label) for label in labels]
    figures = [tree_figure(rows, summary) for summary in chosen]
    fields = ("label", "trials", "C", "R", "d", "accepted", "r", "sum_N_b", "rejecting_cover")
    table = "<table><tr>" + "".join(f"<th>{html.escape(key)}</th>" for key in fields) + "</tr>"
    for row in summaries:
        table += "<tr>" + "".join(f"<td>{html.escape(str(row[key]))}</td>" for key in fields) + "</tr>"
    table += "</table>"
    return figures, table


def export_figures(figures: list[Any], output: Path, driver_path: Path, allow_mismatch: bool) -> None:
    from bokeh.io import export_png
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service

    for number, plot in enumerate(figures, start=1):
        options = webdriver.ChromeOptions()
        for option in (
            "--headless=new",
            "--disable-gpu",
            "--disable-background-networking",
            "--disable-component-update",
            "--no-first-run",
            "--disable-sync",
            "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE localhost",
        ):
            options.add_argument(option)
        service = Service(
            executable_path=str(driver_path),
            service_args=["--disable-build-check"] if allow_mismatch else [],
            log_output=str(output / f"prefix-{number:02d}.driver.log"),
        )
        with webdriver.Chrome(options=options, service=service) as driver:
            driver.execute_cdp_cmd("Network.enable", {})
            driver.execute_cdp_cmd("Network.setBlockedURLs", {"urls": ["http://*", "https://*"]})
            path = output / f"prefix-{number:02d}.png"
            export_png(plot, filename=str(path), webdriver=driver, timeout=30)
            print(path, flush=True)


def main() -> None:
    from bokeh.embed import file_html
    from bokeh.layouts import column
    from bokeh.models import Div
    from bokeh.resources import INLINE

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--probe", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--chromedriver", type=Path, help="Export PNGs with this existing local driver")
    parser.add_argument("--allow-driver-version-mismatch", action="store_true")
    args = parser.parse_args()
    if args.allow_driver_version_mismatch and not args.chromedriver:
        parser.error("A version-mismatch opt-in requires an explicit local driver")
    args.output.mkdir(parents=True, exist_ok=True)
    figures, table = build(args.probe)
    note = Div(
        text="<h2>Common-parent prefix rejection trees</h2><p>Rational nonzero-phase controls. "
        "Every occupied unary query node is shown. Arrows follow time downward; "
        "solid edges observe 1 and dashed edges observe 0. Hover for the full prefix and candidates. "
        "These are trial-observation trees, not the ideal-containment graph.</p>" + table,
        width=1040,
        styles={"color": "#E6E6E6", "background-color": "#111418"},
    )
    path = args.output / "prefix-trees.html"
    path.write_text(file_html(column(note, *figures), INLINE, "MCC prefix covers"))
    print(path, flush=True)
    if args.chromedriver:
        export_figures(figures, args.output, args.chromedriver, args.allow_driver_version_mismatch)


if __name__ == "__main__":
    main()
