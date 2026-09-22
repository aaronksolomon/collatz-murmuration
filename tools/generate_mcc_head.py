"""Visualize audited pinned-root prefixes and finite head caps; no new search."""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import math
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from tools.generate_mcc_barrier import records, style

REPO = Path(__file__).resolve().parents[1]
BACKGROUND = "#111418"
TEXT = "#E6E6E6"
BLUE = "#56B4E9"
GOLD = "#E69F00"
ARTIFACTS = (
    "head-certificates.html",
    "head-summary.json",
    *(f"head-{number:02d}.{suffix}" for number in range(1, 4) for suffix in ("png", "driver.log")),
)


@dataclass(frozen=True)
class HeadData:
    roots: list[dict[str, Any]]
    transitions: list[dict[str, Any]]
    classes: list[dict[str, Any]]
    row: dict[str, Any]
    support_floor: int


def verify_saved_hashes(folder: Path, names: tuple[str, ...], expected: dict[str, str], *, full_paths: bool) -> None:
    for name in names:
        path = folder / name
        key = str(path.resolve().relative_to(REPO)) if full_paths else name
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected[key]:
            raise ValueError(f"Saved data changed after independent validation: {path}")


def load_pinned(folder: Path) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    audit = json.loads((folder / "validation.json").read_text())
    summary = json.loads((folder / "summary.json").read_text())
    if audit["status"] != "pass" or summary["status"] != "complete":
        raise ValueError("Pinned-root data must have a completed independent validation")
    verify_saved_hashes(
        folder,
        ("roots.jsonl", "transitions.jsonl", "summary.json"),
        audit["input_sha256"],
        full_paths=True,
    )
    roots, transitions = records(folder / "roots.jsonl"), records(folder / "transitions.jsonl")
    if [root["root_index"] for root in roots] != list(range(16)) or len(transitions) != 1328:
        raise ValueError("Expected all sixteen pinned roots and 1,328 saved transitions")
    if any(root["reason"] != "density_witness" or root["density"] >= 0 for root in roots):
        raise ValueError("Expected the independently certified negative-density witnesses")
    return roots, transitions


def load_entropy(folder: Path) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    audit = json.loads((folder / "validation.json").read_text())
    summary = json.loads((folder / "summary.json").read_text())
    if audit["status"] != "pass" or summary["status"] != "complete" or not audit["simple_gate_verified"]:
        raise ValueError("Finite head caps require the completed independently verified row gate")
    verify_saved_hashes(
        folder,
        ("config.json", "classes.jsonl", "summary.json"),
        audit["input_hashes"],
        full_paths=False,
    )
    classes = records(folder / "classes.jsonl")
    row = json.loads((folder / "config.json").read_text())
    if len(classes) != 25 or [item["s"] for item in classes] != row["departures"]:
        raise ValueError("Expected the full saved twenty-five-class departure panel")
    if any(item["status"] != "excluded" for item in classes):
        raise ValueError("Saved class outcomes disagree with the reviewed panel")
    return classes, row


def load(pinned: Path, entropy: Path) -> HeadData:
    roots, transitions = load_pinned(pinned)
    classes, row = load_entropy(entropy)
    support_floor = (row["u"] + 48) // 49 - 1
    if any(item["support_cap"] >= support_floor for item in classes):
        raise ValueError("The displayed clean-window comparison does not exclude every saved cap")
    return HeadData(roots, transitions, classes, row, support_floor)


def summary(data: HeadData) -> dict[str, Any]:
    return dict(
        saved_roots=len(data.roots),
        saved_transitions=len(data.transitions),
        saved_departure_classes=len(data.classes),
        first_witness_lengths=[root["N"] for root in data.roots],
        distinct_rejecting_prefixes=len({root["prefix"] for root in data.roots}),
        support_floor=data.support_floor,
        largest_cheap_support_cap=max(item["support_cap"] for item in data.classes),
        row={key: data.row[key] for key in ("n", "u", "z")},
        new_research_cases=0,
        exact_root_strings=[str(root["initial_root"]) for root in data.roots],
    )


def density_plot(data: HeadData) -> Any:
    from bokeh.models import ColumnDataSource, HoverTool, Span
    from bokeh.palettes import Viridis256
    from bokeh.plotting import figure

    focused = [row for row in data.transitions if row["N"] >= 60]
    plot = figure(
        width=1280,
        height=630,
        x_range=(59.5, 110),
        y_range=(-44, max(row["density"] for row in focused) + 15),
        title="Pinned TRA-HC head class: all sixteen density paths reach a contradiction",
        x_axis_label="Physical prefix length N · initial view focuses on N ≥ 60",
        y_axis_label="Signed density 65 Aₙ − 41 N · a canonical zero must stay strictly above 0",
        tools="pan,wheel_zoom,box_zoom,reset,save",
        toolbar_location="above",
    )
    dashes = ("solid", "dashed", "dotted", "dotdash")
    for root in data.roots:
        index = root["root_index"]
        subset = [row for row in data.transitions if row["root_index"] == index]
        plot.line(
            [row["N"] for row in subset],
            [row["density"] for row in subset],
            color=Viridis256[16 + index * 15],
            line_dash=dashes[index % len(dashes)],
            line_width=2,
            alpha=0.8,
            legend_label=f"Root i = {index}",
        )
    source = ColumnDataSource(
        dict(
            N=[row["N"] for row in data.transitions],
            density=[row["density"] for row in data.transitions],
            A=[row["A"] for row in data.transitions],
            index=[row["root_index"] for row in data.transitions],
            root=[str(row["initial_root"]) for row in data.transitions],
            parity=[row["parity"] for row in data.transitions],
        )
    )
    points = plot.scatter("N", "density", source=source, size=5, color=TEXT, alpha=0.16)
    terminals = ColumnDataSource(
        dict(
            N=[root["N"] for root in data.roots],
            density=[root["density"] for root in data.roots],
            A=[root["A"] for root in data.roots],
            index=[root["root_index"] for root in data.roots],
            root=[str(root["initial_root"]) for root in data.roots],
        )
    )
    first = plot.scatter(
        "N",
        "density",
        source=terminals,
        marker="diamond",
        size=13,
        fill_color=GOLD,
        line_color=TEXT,
        legend_label="First density witness",
    )
    plot.add_layout(Span(location=0, dimension="width", line_color=TEXT, line_dash="dashed", line_width=2))
    tooltips = [
        ("root index", "@index"),
        ("exact root", "@root"),
        ("N", "@N"),
        ("odd departures Aₙ", "@A"),
        ("65 Aₙ − 41 N", "@density"),
    ]
    plot.add_tools(HoverTool(renderers=[points, first], tooltips=tooltips))
    style(plot)
    plot.legend.label_text_font_size = "10px"
    plot.legend.spacing = 0
    return plot


def prefix_tree_data(roots: list[dict[str, Any]]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    membership: dict[str, list[int]] = defaultdict(list)
    children: dict[str, set[str]] = defaultdict(set)
    leaves: dict[str, list[int]] = defaultdict(list)
    for root in roots:
        word, index = root["prefix"], root["root_index"]
        leaves[word].append(index)
        for length in range(60, len(word) + 1):
            prefix = word[:length]
            membership[prefix].append(index)
            if length > 60:
                children[prefix[:-1]].add(prefix)
    keep = {prefix for prefix in membership if len(prefix) == 60 or prefix in leaves or len(children[prefix]) > 1}
    lanes = {prefix: lane for lane, prefix in enumerate(sorted(leaves))}
    nodes = []
    for prefix in sorted(keep, key=lambda value: (len(value), value)):
        relevant = [lane for leaf, lane in lanes.items() if leaf.startswith(prefix)]
        nodes.append(
            dict(
                prefix=prefix,
                N=len(prefix),
                y=sum(relevant) / len(relevant),
                A=prefix.count("1"),
                density=65 * prefix.count("1") - 41 * len(prefix),
                roots=", ".join(map(str, membership[prefix])),
                count=len(membership[prefix]),
                leaf=prefix in leaves,
                size=8 + 2 * math.sqrt(len(membership[prefix])),
            )
        )
    by_prefix = {node["prefix"]: node for node in nodes}
    edges = []
    for node in nodes[1:]:
        parent = node["prefix"][:-1]
        while parent not in keep:
            parent = parent[:-1]
        prior = by_prefix[parent]
        edges.append(dict(x0=prior["N"], y0=prior["y"], x1=node["N"], y1=node["y"]))
    return nodes, edges


def prefix_tree_plot(data: HeadData) -> Any:
    from bokeh.models import ColumnDataSource, HoverTool, LabelSet
    from bokeh.plotting import figure

    nodes, edges = prefix_tree_data(data.roots)
    source = ColumnDataSource({key: [edge[key] for edge in edges] for key in ("x0", "y0", "x1", "y1")})
    plot = figure(
        width=1280,
        height=510,
        x_range=(58.5, 119),
        y_range=(-1, sum(node["leaf"] for node in nodes)),
        title="Pinned TRA-HC roots: the actual shared-prefix tree · no merging after a split",
        x_axis_label="Physical prefix length N · unary paths compressed",
        tools="pan,wheel_zoom,box_zoom,reset,save",
        toolbar_location="above",
    )
    plot.segment("x0", "y0", "x1", "y1", source=source, color="#7F8FA3", line_width=2)
    glyphs = []
    for is_leaf, color, marker, label in (
        (False, BLUE, "circle", "Shared-prefix branch"),
        (True, GOLD, "diamond", "First density witness"),
    ):
        selected = [node for node in nodes if node["leaf"] == is_leaf]
        fields = ("N", "y", "A", "density", "roots", "count", "size")
        group = ColumnDataSource({key: [node[key] for node in selected] for key in fields})
        glyphs.append(plot.scatter("N", "y", source=group, size="size", marker=marker, color=color, legend_label=label))
        if is_leaf:
            plot.add_layout(
                LabelSet(
                    x="N",
                    y="y",
                    text="roots",
                    source=group,
                    x_offset=9,
                    text_color=TEXT,
                    text_font_size="10px",
                    text_baseline="middle",
                )
            )
    plot.add_tools(
        HoverTool(
            renderers=glyphs,
            tooltips=[
                ("root indices", "@roots"),
                ("root count", "@count"),
                ("N", "@N"),
                ("odd departures Aₙ", "@A"),
                ("density", "@density"),
            ],
        )
    )
    style(plot)
    plot.yaxis.visible = False
    plot.ygrid.visible = False
    return plot


def support_plot(data: HeadData) -> Any:
    from bokeh.models import ColumnDataSource, FixedTicker, HoverTool
    from bokeh.plotting import figure

    source = ColumnDataSource(
        dict(
            s=[item["s"] for item in data.classes],
            r=[item["r"] for item in data.classes],
            cap=[item["support_cap"] for item in data.classes],
            rise=[item["rise_cap"] for item in data.classes],
            N=[item["N"] for item in data.classes],
            floor=[data.support_floor] * len(data.classes),
            empty=[
                "already empty (1 ≤ m_max < 1)" if item["empty_class"] else "exposed cheap class"
                for item in data.classes
            ],
        )
    )
    plot = figure(
        width=1280,
        height=600,
        x_range=(0, 70),
        y_range=(0.6, data.support_floor * 3),
        y_axis_type="log",
        title="Frontier row: the cheap support cap is below the zero-parent floor at every departure",
        x_axis_label="First changed physical position s · all 25 retained departure classes",
        y_axis_label="Supported odd phases σ · logarithmic scale",
        tools="pan,wheel_zoom,box_zoom,reset,save",
        toolbar_location="above",
    )
    lower = plot.line(
        "s",
        "floor",
        source=source,
        color=BLUE,
        line_width=3,
        line_dash="dashed",
        legend_label="Full-zero support floor (S124)",
    )
    plot.line("s", "cap", source=source, color=GOLD, line_width=2, legend_label="Conservative cheap upper cap")
    upper = plot.scatter(
        "s", "cap", source=source, color=GOLD, marker="circle", size=8, legend_label="Conservative cheap upper cap"
    )
    plot.scatter(
        [2],
        [data.classes[0]["support_cap"]],
        marker="x",
        size=18,
        color=TEXT,
        line_width=2,
        legend_label="s = 2: already empty",
    )
    plot.add_tools(
        HoverTool(
            renderers=[lower, upper],
            tooltips=[
                ("first shift s", "@s"),
                ("first support r", "@r"),
                ("zero support floor", "@floor{0,0}"),
                ("cheap support upper cap", "@cap{0,0}"),
                ("cheap rise upper cap", "@rise{0,0}"),
                ("required zero-height starts", "@N{0,0}"),
                ("class", "@empty"),
            ],
        )
    )
    plot.xaxis.ticker = FixedTicker(ticks=source.data["s"])
    style(plot)
    return plot


def html_table(headings: tuple[str, ...], rows: list[tuple[Any, ...]]) -> str:
    header = "".join(f"<th>{html.escape(heading)}</th>" for heading in headings)
    body = "".join("<tr>" + "".join(f"<td>{html.escape(str(value))}</td>" for value in row) + "</tr>" for row in rows)
    return f"<div class='table-wrap'><table><thead><tr>{header}</tr></thead><tbody>{body}</tbody></table></div>"


def root_table(data: HeadData) -> str:
    rows = [
        (root["root_index"], str(root["initial_root"]), root["N"], root["A"], root["density"], root["prefix"])
        for root in data.roots
    ]
    return html_table(("i", "Exact integer root", "First N", "Aₙ", "Density", "Complete recorded parity prefix"), rows)


def cap_table(data: HeadData) -> str:
    rows = [
        (
            item["s"],
            item["r"],
            item["support_cap"],
            item["rise_cap"],
            item["N"],
            "already empty" if item["empty_class"] else "excluded",
        )
        for item in data.classes
    ]
    return html_table(("s", "r", "Support cap Cₛ", "Rise cap Rₛ", "Nₛ = u − Cₛ", "Cheap-class scope"), rows)


def export_figures(figures: list[Any], output: Path, driver_path: Path, allow_mismatch: bool) -> None:
    from bokeh.io import export_png
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service

    for number, plot in enumerate(figures, 1):
        print(f"[render] figure={number} fresh Chrome session", flush=True)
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
            log_output=str(output / f"head-{number:02d}.driver.log"),
        )
        with webdriver.Chrome(options=options, service=service) as driver:
            driver.execute_cdp_cmd("Network.enable", {})
            driver.execute_cdp_cmd("Network.setBlockedURLs", {"urls": ["http://*", "https://*"]})
            path = output / f"head-{number:02d}.png"
            export_png(plot, filename=str(path), webdriver=driver, timeout=30)
            print(path, flush=True)
        print(output / f"head-{number:02d}.driver.log", flush=True)


def render(data: HeadData, args: argparse.Namespace) -> None:
    from bokeh.embed import file_html
    from bokeh.layouts import column
    from bokeh.models import Div
    from bokeh.resources import INLINE

    figures = [density_plot(data), prefix_tree_plot(data), support_plot(data)]
    intro = Div(
        text=(
            "<h2>Two finite exclusions, shown from their saved certificates</h2>"
            "<p><strong>Pinned head.</strong> The sixteen roots forced by PrefDown₂₅ all reach "
            "65 Aₙ − 41 N &lt; 0 by N = 108. A canonical full zero on TRA-HC must keep this "
            "quantity positive at every positive length, even beyond one word period. "
            "TRA-S127 therefore excludes this entire head downset.</p>"
            "<p>The density view starts at N = 60; pan or zoom to inspect the full saved prefixes. "
            "Lines may cross or overlap without sharing a prefix. The tree below preserves "
            "the actual prefix branches; vertical position has no numerical meaning. "
            "Four roots share the same complete rejecting prefix. Hover for exact counts and roots.</p>"
        ),
        width=1230,
    )
    root_details = Div(text="<h3>All sixteen exact witnesses</h3>" + root_table(data), width=1230)
    comparison = Div(
        text=(
            "<h3>The remaining head classes also fail the cheap-parent test</h3>"
            f"<p>Frontier row (n, u, z) = ({data.row['n']:,}, {data.row['u']:,}, {data.row['z']:,}). "
            f"The existing clean-window theorem requires σ ≥ ⌈u / 49⌉ − 1 = <strong>{data.support_floor:,}</strong>. "
            "Each saved conservative cheap-parent cap lies strictly below that floor. "
            "The class s = 2 was already empty because its exposed cheap interval would be 1 ≤ m_max &lt; 1.</p>"
            "<p>RR-R33 extends the exclusion to common rows with u ≥ 2³⁷, "
            "0 &lt; Λ − 1 ≤ 2⁻⁴⁰ and m_mech &lt; 2⁷⁵. Every hypothetical zero there is exposed, "
            "has m_max ≥ 2⁶⁵ and root loss &gt; 2⁶⁷, while its first shift is at most 67. "
            "The plotted caps are the saved frontier calibration; they are not universal row data.</p>"
        ),
        width=1230,
    )
    cap_details = Div(
        text=(
            "<h3>All twenty-five recorded departure classes</h3>"
            + cap_table(data)
            + "<p><strong>Scope.</strong> TRA-HC requires n = u + z, 0 &lt; z &lt; u, gcd(u,z) = 1, "
            "D &gt; 1, u ≥ 64, 19/12 &lt; n/u &lt; 65/41 and m_mech &lt; 2⁷⁵. "
            "These displays prove neither full-row exclusion nor MCC. "
            "They contain only audited saved prefixes and class caps; no new trajectories or parents were generated. "
            "Large roots are retained as decimal strings, never JavaScript numbers.</p>"
        ),
        width=1230,
    )
    for block in (intro, root_details, comparison, cap_details):
        block.styles = {"color": TEXT, "background-color": BACKGROUND}
    template = """{% block preamble %}<style>
    body { background:#111418; color:#E6E6E6; font-family:system-ui,sans-serif; margin:24px; }
    p { line-height:1.5; max-width:1180px; }
    .table-wrap { overflow-x:auto; } table { border-collapse:collapse; font-size:12px; width:100%; }
    th,td { padding:7px 9px; text-align:right; border-bottom:1px solid #343A40; }
    th { color:#B8C1CB; } td:last-child { text-align:left; overflow-wrap:anywhere; }
    td:nth-child(2),td:last-child { font-family:ui-monospace,monospace; }
    </style>{% endblock %}"""
    args.output.mkdir(parents=True, exist_ok=True)
    path = args.output / "head-certificates.html"
    layout = column(intro, figures[0], figures[1], root_details, comparison, figures[2], cap_details)
    path.write_text(file_html(layout, INLINE, "MCC finite head certificates", template=template))
    print(path, flush=True)
    metadata = args.output / "head-summary.json"
    metadata.write_text(json.dumps(summary(data), indent=2) + "\n")
    print(metadata, flush=True)
    if args.chromedriver:
        export_figures(figures, args.output, args.chromedriver, args.allow_driver_version_mismatch)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pinned", type=Path, required=True)
    parser.add_argument("--entropy", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--chromedriver", type=Path)
    parser.add_argument("--allow-driver-version-mismatch", action="store_true")
    parser.add_argument("--check-only", action="store_true")
    args = parser.parse_args()
    # Saved exact interval numerators can exceed Python's default conversion limit.
    sys.set_int_max_str_digits(20000)
    data = load(args.pinned, args.entropy)
    print(json.dumps(summary(data), sort_keys=True), flush=True)
    if args.check_only:
        return
    if args.allow_driver_version_mismatch and not args.chromedriver:
        parser.error("A version-mismatch opt-in requires an explicit local driver")
    if any((args.output / name).exists() for name in ARTIFACTS):
        raise FileExistsError("Refusing to overwrite head display artifacts")
    render(data, args)


if __name__ == "__main__":
    main()
