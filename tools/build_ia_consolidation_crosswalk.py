#!/usr/bin/env python3
"""Validate and render the IA consolidation pilot crosswalk."""

from __future__ import annotations

import argparse
import csv
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

try:
    from tools.ia_layout import resolve_path
except ModuleNotFoundError:  # Direct execution from tools/.
    from ia_layout import resolve_path

REQUIRED_FIELDS = (
    "source_result",
    "source_path",
    "source_anchor",
    "exact_status",
    "source_scope",
    "canonical_disposition",
    "canonical_target",
    "relation_proof",
    "dependency_role",
    "notes",
)

ALLOWED_DISPOSITIONS = {
    "Imported unchanged",
    "Equivalent realization",
    "Corollary",
    "Retained separate",
    "Historical or diagnostic only",
    "Negative boundary",
    "Conjectural only",
}

TARGETS = {
    "IA-R1": (
        "Cyclic transfer and obstruction",
        "Determinant-$D$ transfer, obstruction/carry, monodromy splitting, and scalar quotients.",
    ),
    "IA-R2": (
        "Legal source, boundary, and Green geometry",
        "Legal bridge gauge, lifted height, canonical/sheet boundaries, nested layers, and Green pairing.",
    ),
    "IA-R3": (
        "Integral repayment and noncoprime sheets",
        "Green inversion, integral quotient, positive coprime representatives, and augmentation/cofactor structure.",
    ),
    "IA-R4": (
        "Positive circuits and finite pin descent",
        "CRT normal forms, correction circuits, positive budgets, defect blocks, and bounded descent.",
    ),
}

EXPECTED_PILOT_LABELS = {
    *(f"RE-R{index}" for index in range(1, 7)),
    *(f"RT-R{index}" for index in range(1, 9)),
    "RT-R7.7",
    "RT-R7.8",
    "RT-R7.9",
    "CRF-R35",
    "CRF-R47",
    "CRF-R48",
    "CRF-R49",
    "CRF-R50",
    "RBN-R7",
    "RBN-R12d",
    "CBR-R2",
    "CBR-R3",
    "CBR-R4",
    *(f"CBR-R16.{index}" for index in range(1, 5)),
    *(f"CBR-R17.{index}" for index in range(1, 7)),
}


@dataclass(frozen=True)
class Disposition:
    """One authoritative source-result disposition."""

    source_result: str
    source_path: str
    source_anchor: str
    exact_status: str
    source_scope: str
    canonical_disposition: str
    canonical_target: str
    relation_proof: str
    dependency_role: str
    notes: str

    @property
    def source_link(self) -> str:
        """Return the repository-relative Markdown link target."""
        return f"../../../../{self.source_path}#{self.source_anchor}"


def load_dispositions(path: Path, *, repo_root: Path, require_pilot_coverage: bool = True) -> tuple[Disposition, ...]:
    """Load and validate the authoritative disposition CSV."""
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if tuple(reader.fieldnames or ()) != REQUIRED_FIELDS:
            raise ValueError(f"unexpected CSV fields: {reader.fieldnames}")
        rows = tuple(Disposition(**row) for row in reader)

    labels = [row.source_result for row in rows]
    if len(labels) != len(set(labels)):
        duplicates = sorted(label for label in set(labels) if labels.count(label) > 1)
        raise ValueError(f"duplicate source labels: {duplicates}")

    if require_pilot_coverage and set(labels) != EXPECTED_PILOT_LABELS:
        missing = sorted(EXPECTED_PILOT_LABELS - set(labels))
        extra = sorted(set(labels) - EXPECTED_PILOT_LABELS)
        raise ValueError(f"pilot coverage mismatch: missing={missing}, extra={extra}")

    for row in rows:
        if row.canonical_disposition not in ALLOWED_DISPOSITIONS:
            raise ValueError(f"invalid disposition for {row.source_result}: {row.canonical_disposition}")
        if row.canonical_target not in {*TARGETS, "none"}:
            raise ValueError(f"invalid canonical target for {row.source_result}: {row.canonical_target}")
        source = resolve_path(repo_root / row.source_path, repo_root)
        if not source.is_file():
            raise FileNotFoundError(f"missing source path for {row.source_result}: {source}")
        if row.source_result not in source.read_text(encoding="utf-8"):
            raise ValueError(f"source label not found in {source}: {row.source_result}")
    return rows


def _cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def render_crosswalk(rows: tuple[Disposition, ...]) -> str:
    """Render source-to-target and target-to-source views from one dataset."""
    lines = [
        "# IA Canonical Results Consolidation — Pilot Crosswalk",
        "",
        "Date: 2026-07-22",
        "",
        "Status: active Phase A audit; proposed targets are not canonical theorems",
        "",
        "This file is generated from the archived "
        "[`pilot-dispositions.csv`](./archive/process-through-2026-07-27/pilot-dispositions.csv).",
        "Existing results files remain the permanent theorem foundation. A proposed",
        "target groups dependencies for audit; it does not prove equivalence or implication.",
        "",
        "## Proposed Four-Family Spine",
        "",
        "| Proposed target | Working title | Statement boundary |",
        "|---|---|---|",
    ]
    for target, (title, boundary) in TARGETS.items():
        lines.append(f"| `{target}` | {_cell(title)} | {_cell(boundary)} |")

    lines.extend(
        [
            "",
            "## Source-To-Canonical View",
            "",
            "| Source result | Source | Exact status | Source scope | Disposition | "
            "Target | Relation proof/debt | Role | Notes |",
            "|---|---|---|---|---|---|---|---|---|",
        ]
    )
    for row in rows:
        target = f"`{row.canonical_target}`" if row.canonical_target != "none" else "none"
        lines.append(
            "| "
            + " | ".join(
                (
                    row.source_result,
                    f"[source]({row.source_link})",
                    _cell(row.exact_status),
                    _cell(row.source_scope),
                    _cell(row.canonical_disposition),
                    target,
                    _cell(row.relation_proof),
                    _cell(row.dependency_role),
                    _cell(row.notes),
                )
            )
            + " |"
        )

    grouped: dict[str, list[Disposition]] = defaultdict(list)
    for row in rows:
        grouped[row.canonical_target].append(row)
    lines.extend(["", "## Canonical-To-Source View", ""])
    for target in (*TARGETS, "none"):
        target_rows = grouped.get(target, [])
        if not target_rows:
            continue
        heading = f"`{target}`" if target != "none" else "No proposed target"
        lines.extend(
            [
                f"### {heading}",
                "",
                "| Source result | Disposition | Dependency role | Relation proof/debt |",
                "|---|---|---|---|",
            ]
        )
        for row in target_rows:
            lines.append(
                f"| {row.source_result} | {_cell(row.canonical_disposition)} | "
                f"{_cell(row.dependency_role)} | {_cell(row.relation_proof)} |"
            )
        lines.append("")

    lines.extend(
        [
            "## Coverage",
            "",
            f"The authoritative dataset contains `{len(rows)}` unique stable pilot labels.",
            "The generator validates exact pilot coverage, source-path existence, source-label",
            "resolution, disposition vocabulary, and target vocabulary before writing this file.",
            "",
        ]
    )
    return "\n".join(lines)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    repo_root = Path(__file__).resolve().parents[1]
    rows = load_dispositions(args.input, repo_root=repo_root)
    args.output.write_text(render_crosswalk(rows), encoding="utf-8")
    print(args.output)


if __name__ == "__main__":
    main()
