#!/usr/bin/env python3
"""Render the unified IA canonical provenance crosswalk from all disposition waves."""

from __future__ import annotations

import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from pathlib import Path

try:
    from tools.ia_layout import ROOT as LAYOUT_ROOT
    from tools.ia_layout import relocate_markdown, resolve_path
except ModuleNotFoundError:  # Direct execution from tools/.
    from ia_layout import ROOT as LAYOUT_ROOT
    from ia_layout import relocate_markdown, resolve_path

PROMOTION_CLASS = {
    "Equivalent realization": "absorbed",
    "Corollary": "corollary",
    "Imported unchanged": "imported dependency",
    "Retained separate": "independent IA code required",
    "Negative boundary": "independent IA code required",
    "Historical or diagnostic only": "historical reference",
    "Conjectural only": "Direction 05 conjecture disposition",
}

DIRECTION_TARGETS = {
    "conjecture:IA-CJ2": (
        "IA-05/CJ2-discarded",
        "../directions/ia-directions-05.md#ia-cj2--noncircular-reflected-ab-boundary-minimizer",
    ),
    "conjecture:IA-CJ3": (
        "IA-05/CJ3-discarded",
        "../directions/ia-directions-05.md#ia-cj3--rooted-christoffel-run-skeleton-bridge",
    ),
}

PROCESS_ARCHIVE = Path("archive/process-through-2026-07-27")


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
    attachment_outcome: str = ""
    canonical_status: str = "not-applicable"

    @property
    def promotion_class(self) -> str:
        if self.attachment_outcome:
            if self.canonical_status == "no-code":
                return "subsumed after attachment audit"
            if self.canonical_status == "historical":
                return "IAH historical family"
            if self.canonical_status != "live":
                raise ValueError(f"invalid role overlay for {self.source_result}: {self.canonical_status}")
        return PROMOTION_CLASS[self.disposition]

    @property
    def source_link(self) -> str:
        return f"../../../../{self.source_path}#{self.source_anchor}"


def _csv_rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _load_dispositions(workspace: Path, repo_root: Path) -> list[Row]:
    rows: list[Row] = []
    for path in sorted((workspace / PROCESS_ARCHIVE).glob("*dispositions.csv")):
        wave = path.stem.removesuffix("-dispositions")
        with path.open(newline="", encoding="utf-8") as handle:
            for source in csv.DictReader(handle):
                disposition = source["canonical_disposition"]
                if disposition not in PROMOTION_CLASS:
                    raise ValueError(f"invalid disposition for {source['source_result']}: {disposition}")
                source_path = resolve_path(repo_root / source["source_path"], repo_root)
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
    return rows


def _validate_unique_labels(rows: list[Row]) -> None:
    labels = [row.source_result for row in rows]
    duplicates = sorted(label for label, count in Counter(labels).items() if count > 1)
    if duplicates:
        raise ValueError(f"duplicate source labels across disposition waves: {duplicates}")


def load_workspace(workspace: Path, repo_root: Path) -> tuple[Row, ...]:
    """Load disposition waves and apply the final attachment/role overlays."""
    rows = _load_dispositions(workspace, repo_root)
    _validate_unique_labels(rows)
    process_archive = workspace / PROCESS_ARCHIVE
    decisions = {
        row["source_result"]: row
        for row in _csv_rows(process_archive / "independent-result-attachment-decisions.csv")
    }
    children = {row["source_result"]: row for row in _csv_rows(workspace / "reference/canonical-child-topology.csv")}
    independent = {
        row.source_result for row in rows if PROMOTION_CLASS[row.disposition] == "independent IA code required"
    }
    if set(decisions) != independent:
        missing = sorted(independent - set(decisions))
        extra = sorted(set(decisions) - independent)
        raise ValueError(f"independent/attachment mismatch: missing={missing}, extra={extra}")

    required = {
        source_result for source_result, decision in decisions.items() if decision["independent_code_required"] == "yes"
    }
    if set(children) != required:
        missing = sorted(required - set(children))
        extra = sorted(set(children) - required)
        raise ValueError(f"attachment/child mismatch: missing={missing}, extra={extra}")

    overlaid: list[Row] = []
    for row in rows:
        decision = decisions.get(row.source_result)
        if decision is None:
            overlaid.append(row)
            continue
        if decision["independent_code_required"] == "no":
            overlaid.append(
                replace(
                    row,
                    current_target=decision["canonical_target"],
                    attachment_outcome=decision["outcome"],
                    canonical_status="no-code",
                )
            )
            continue
        child = children[row.source_result]
        overlaid.append(
            replace(
                row,
                current_target=child["role_target"],
                attachment_outcome=decision["outcome"],
                canonical_status=child["canonical_status"],
            )
        )

    current = [
        replace(row, current_target=DIRECTION_TARGETS[row.current_target][0])
        if row.current_target in DIRECTION_TARGETS
        else row
        for row in overlaid
    ]
    return tuple(sorted(current, key=lambda row: row.source_result))


def _cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def _target_cell(target: str) -> str:
    for current_target, link in DIRECTION_TARGETS.values():
        if target == current_target:
            return f"[`{target}`]({link})"
    return f"`{target}`" if target != "none" else "none"


def _append_conjecture_routing(lines: list[str], rows: list[Row]) -> None:
    lines.extend(["", "## Direction-05 Conjecture Routing", ""])
    if not rows:
        lines.append("No reviewed source heading is routed to a Direction 05 conjecture disposition.")
        return
    lines.extend(
        [
            "These construction-era conjectural rows now point to their explicit",
            "Direction 05 dispositions. The legacy `conjecture:IA-CJ*` tokens remain",
            "only in the frozen disposition CSVs.",
            "",
        ]
    )
    for row in rows:
        lines.append(f"- `{row.source_result}` → {_target_cell(row.current_target)} — {_cell(row.notes)}")


def _append_historical_routing(lines: list[str], rows: list[Row]) -> None:
    lines.extend(["", "## Historical-Reference Routing", ""])
    if not rows:
        lines.append("No reviewed result is classified historical-only.")
        return
    for row in rows:
        lines.append(f"- `{row.source_result}` — {_cell(row.notes)}")


def _append_iah_routing(lines: list[str], rows: list[Row]) -> None:
    lines.extend(["", "## Frozen IAH Historical-Family Routing", ""])
    lines.extend(
        [
            "These addressable source results were routed into semantic `IAH`",
            "families during construction of the frozen live spine. The Phase C",
            "multi-axis classification now governs their current canonical treatment;",
            "this section preserves the original family routing and numbering boundary.",
            "",
        ]
    )
    grouped: dict[str, list[Row]] = defaultdict(list)
    for row in rows:
        grouped[row.current_target].append(row)
    for target in sorted(grouped):
        labels = ", ".join(f"`{row.source_result}`" for row in grouped[target])
        lines.append(f"- `{target}` ({len(grouped[target])}): {labels}")


def _append_attachment_subsumption(lines: list[str], rows: list[Row]) -> None:
    lines.extend(["", "## Post-Attachment Subsumption", ""])
    lines.extend(
        [
            "These results entered the original 117-item independent queue but require",
            "no independent code after full-statement attachment and minimality review:",
            "",
        ]
    )
    for row in rows:
        lines.append(f"- `{row.source_result}` → `{row.current_target}` ({row.attachment_outcome})")


def render(rows: tuple[Row, ...]) -> str:
    """Render unified source, target, promotion-queue, and historical views."""
    classes = Counter(row.promotion_class for row in rows)
    lines = [
        "# IA Canonical Provenance And Crosswalk",
        "",
        "Date: 2026-07-27",
        "",
        "Status: generated crosswalk through Wave 29 and the completed attachment "
        "audit; frozen 62-live/47-IAH construction overlay and 8 post-audit subsumptions",
        "",
        "This file is generated from every frozen `*dispositions.csv` file in the",
        "`canonical-results-consolidation/archive/process-through-2026-07-27/`",
        "process archive. It owns promotion history, source-to-IA",
        "relations, retained-result coding decisions, the frozen binary family roles,",
        "and historical-reference routing. Current treatment of the 47 IAH and 13",
        "source-historical rows is governed by",
        "`canonical-historical-classification.csv`.",
        "The canonical results file contains mathematical statements and proofs, not",
        "this provenance narrative.",
        "",
        "## Promotion Rule",
        "",
        "For construction of the frozen live spine, a verified result retained for",
        "live mathematical use received a stable",
        "`IA-R*` code unless its complete statement is an absorbed equivalent or a",
        "proved corollary of another canonical IA result. Imported foundations remain",
        "named proof dependencies. Results omitted from that numbered spine were routed",
        "either to the source-level historical reference or to a semantic `IAH` family",
        "under their historical source codes. Phase C no longer treats that routing as",
        "a canonical-admission decision.",
        "",
        "The completed attachment audit reduces the original 117-item independent",
        "queue to 109 addressable results. The frozen binary overlay retains 62 in the",
        "live queue and routes 47 to `IAH`; eight require no independent code. The",
        "separate Phase C overlay classifies 60 historical-origin rows across status,",
        "role, treatment, and formalism axes.",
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
            "Role overlay | Current target | Relation proof |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
    )
    for row in rows:
        role_overlay = "—" if row.canonical_status == "not-applicable" else row.canonical_status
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
                    role_overlay,
                    _target_cell(row.current_target),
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
                f"### {_target_cell(target) if target != 'none' else 'No current target'}",
                "",
                "| Source | Disposition | Promotion class | Role |",
                "|---|---|---|---|",
            ]
        )
        for row in grouped[target]:
            lines.append(
                f"| {row.source_result} | {row.disposition} | {row.promotion_class} | {_cell(row.dependency_role)} |"
            )
        lines.append("")

    queue = [row for row in rows if row.promotion_class == "independent IA code required"]
    lines.extend(
        [
            "## Independent IA-Code Promotion Queue",
            "",
            "These 62 reviewed results required independent canonical coverage.",
            "Their accepted family and decimal codes are recorded in",
            "`canonical-live-numbering.csv` and exposed in the integrated",
            "`ia-canonical-results.md`. This table preserves the source association",
            "and construction-era promotion reason.",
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

    iah = [row for row in rows if row.promotion_class == "IAH historical family"]
    subsumed = [row for row in rows if row.promotion_class == "subsumed after attachment audit"]
    historical = [row for row in rows if row.promotion_class == "historical reference"]
    conjectural = [
        row for row in rows if row.promotion_class == "Direction 05 conjecture disposition"
    ]
    _append_attachment_subsumption(lines, subsumed)
    _append_iah_routing(lines, iah)
    _append_conjecture_routing(lines, conjectural)
    _append_historical_routing(lines, historical)
    lines.append("")
    original = (
        LAYOUT_ROOT
        / "docs/research/integer-admissibility/canonical-results-consolidation"
        / "canonical-provenance-crosswalk.md"
    )
    return relocate_markdown("\n".join(lines), original, resolve_path(original))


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
