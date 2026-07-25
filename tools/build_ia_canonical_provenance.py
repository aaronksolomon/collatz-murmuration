#!/usr/bin/env python3
"""Render the unified IA canonical provenance crosswalk from all disposition waves."""

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

PROMOTION_CLASS = {
    "Equivalent realization": "absorbed",
    "Corollary": "corollary",
    "Imported unchanged": "imported dependency",
    "Retained separate": "independent IA code required",
    "Negative boundary": "independent IA code required",
    "Historical or diagnostic only": "historical reference",
    "Conjectural only": "conjecture registry",
}


@dataclass(frozen=True)
class Row:
    wave: str
    source_result: str
    source_path: str
    source_anchor: str
    exact_status: str
    source_scope: str
    disposition: str
    current_target: str
    relation_proof: str
    dependency_role: str
    notes: str

    @property
    def promotion_class(self) -> str:
        return PROMOTION_CLASS[self.disposition]

    @property
    def source_link(self) -> str:
        return f"../../../../{self.source_path}#{self.source_anchor}"


def load_workspace(workspace: Path, repo_root: Path) -> tuple[Row, ...]:
    """Load all authoritative disposition CSVs and reject duplicate labels."""
    rows: list[Row] = []
    for path in sorted(workspace.glob("*dispositions.csv")):
        wave = path.stem.removesuffix("-dispositions")
        with path.open(newline="", encoding="utf-8") as handle:
            for source in csv.DictReader(handle):
                disposition = source["canonical_disposition"]
                if disposition not in PROMOTION_CLASS:
                    raise ValueError(
                        f"invalid disposition for {source['source_result']}: {disposition}"
                    )
                source_path = repo_root / source["source_path"]
                if not source_path.is_file():
                    raise FileNotFoundError(source_path)
                rows.append(
                    Row(
                        wave=wave,
                        source_result=source["source_result"],
                        source_path=source["source_path"],
                        source_anchor=source["source_anchor"],
                        exact_status=source["exact_status"],
                        source_scope=source["source_scope"],
                        disposition=disposition,
                        current_target=source["canonical_target"],
                        relation_proof=source["relation_proof"],
                        dependency_role=source["dependency_role"],
                        notes=source["notes"],
                    )
                )

    labels = [row.source_result for row in rows]
    duplicates = sorted(label for label, count in Counter(labels).items() if count > 1)
    if duplicates:
        raise ValueError(f"duplicate source labels across disposition waves: {duplicates}")
    return tuple(sorted(rows, key=lambda row: row.source_result))


def _cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def _append_conjecture_routing(lines: list[str], rows: list[Row]) -> None:
    lines.extend(["", "## Conjecture-Registry Routing", ""])
    if not rows:
        lines.append("No reviewed source heading is routed only to the conjecture registry.")
        return
    for row in rows:
        lines.append(f"- `{row.source_result}` → `{row.current_target}` — {_cell(row.notes)}")


def _append_historical_routing(lines: list[str], rows: list[Row]) -> None:
    lines.extend(["", "## Historical-Reference Routing", ""])
    if not rows:
        lines.append("No reviewed result is classified historical-only.")
        return
    for row in rows:
        lines.append(f"- `{row.source_result}` — {_cell(row.notes)}")


def render(rows: tuple[Row, ...]) -> str:
    """Render unified source, target, promotion-queue, and historical views."""
    classes = Counter(row.promotion_class for row in rows)
    lines = [
        "# IA Canonical Provenance And Crosswalk",
        "",
        "Date: 2026-07-24",
        "",
        "Status: generated crosswalk through Wave 29 plus the 2026-07-24 source delta; frozen-baseline survey complete",
        "",
        "This file is generated from every authoritative `*dispositions.csv` file in",
        "`canonical-results-consolidation/`. It owns promotion history, source-to-IA",
        "relations, retained-result coding decisions, and historical-reference routing.",
        "The canonical results file contains mathematical statements and proofs, not",
        "this provenance narrative.",
        "",
        "## Promotion Rule",
        "",
        "A verified result retained for live mathematical use receives a stable",
        "`IA-R*` code unless its complete statement is an absorbed equivalent or a",
        "proved corollary of another canonical IA result. Imported foundations remain",
        "named proof dependencies. A result deliberately removed from the live",
        "canonical set is listed in `../ia-historical-result-reference.md` under its",
        "historical source code.",
        "",
        "Codes not already admitted are assigned only after the complete theoretical",
        "map is clustered by semantic family and ordered by dependency. Until then,",
        "`current_target` may contain an unnumbered `family:*` association rather than",
        "a reserved result number.",
        "",
        "## Coverage Summary",
        "",
        "| Promotion class | Count |",
        "|---|---:|",
    ]
    for name in sorted(classes):
        lines.append(f"| {name} | {classes[name]} |")

    lines.extend(
        [
            "",
            "## Source-To-Canonical View",
            "",
            "| Source | Wave | Exact status | Scope | Disposition | Promotion class | "
            "Current target | Relation proof |",
            "|---|---|---|---|---|---|---|---|",
        ]
    )
    for row in rows:
        lines.append(
            "| "
            + " | ".join(
                (
                    f"[{row.source_result}]({row.source_link})",
                    row.wave,
                    _cell(row.exact_status),
                    _cell(row.source_scope),
                    row.disposition,
                    row.promotion_class,
                    f"`{row.current_target}`" if row.current_target != "none" else "none",
                    _cell(row.relation_proof),
                )
            )
            + " |"
        )

    grouped: dict[str, list[Row]] = defaultdict(list)
    for row in rows:
        grouped[row.current_target].append(row)
    lines.extend(["", "## Canonical-To-Source View", ""])
    for target in sorted(grouped, key=lambda value: (value == "none", value)):
        lines.extend(
            [
                f"### {f'`{target}`' if target != 'none' else 'No current target'}",
                "",
                "| Source | Disposition | Promotion class | Role |",
                "|---|---|---|---|",
            ]
        )
        for row in grouped[target]:
            lines.append(
                f"| {row.source_result} | {row.disposition} | "
                f"{row.promotion_class} | {_cell(row.dependency_role)} |"
            )
        lines.append("")

    queue = [row for row in rows if row.promotion_class == "independent IA code required"]
    lines.extend(
        [
            "## Independent IA-Code Promotion Queue",
            "",
            "These reviewed live results are not yet wholly absorbed or proved",
            "corollaries. Each requires independently citable canonical coverage before",
            "the provenance blocks can be removed from the canonical results file.",
            "The final result family and decimal code are assigned only after full",
            "theoretical coverage and dependency ordering.",
            "",
            "| Source | Current association | Role | Retained content/debt |",
            "|---|---|---|---|",
        ]
    )
    for row in queue:
        lines.append(
            f"| {row.source_result} | `{row.current_target}` | "
            f"{_cell(row.dependency_role)} | {_cell(row.relation_proof)} |"
        )

    historical = [row for row in rows if row.promotion_class == "historical reference"]
    conjectural = [row for row in rows if row.promotion_class == "conjecture registry"]
    _append_conjecture_routing(lines, conjectural)
    _append_historical_routing(lines, historical)
    lines.append("")
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workspace", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    repo_root = Path(__file__).resolve().parents[1]
    rows = load_workspace(args.workspace, repo_root)
    args.output.write_text(render(rows), encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()
