#!/usr/bin/env python3
"""Build the exact IA canonical child order from the completed promotion audit."""

from __future__ import annotations

import argparse
import csv
import io
from dataclasses import asdict, dataclass
from pathlib import Path

FIELDS = (
    "global_child_order",
    "family_key",
    "family_child_order",
    "source_result",
    "dependency_tier",
    "source_map_order",
    "principal_prerequisites",
    "retention_rationale",
    "canonical_status",
    "role_target",
)


@dataclass(frozen=True)
class AuditRow:
    source_result: str
    dependency_tier: int
    source_map_order: int
    principal_prerequisites: str


@dataclass(frozen=True)
class ChildTopologyRow:
    global_child_order: int
    family_key: str
    family_child_order: int
    source_result: str
    dependency_tier: int
    source_map_order: int
    principal_prerequisites: str
    retention_rationale: str
    canonical_status: str
    role_target: str


def csv_rows(path: Path) -> list[dict[str, str]]:
    """Read a CSV as dictionaries."""
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def audit_rows(path: Path) -> list[AuditRow]:
    """Read the frozen Markdown promotion map in its displayed source order."""
    result: list[AuditRow] = []
    in_table = False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("| Source result | Provisional semantic family |"):
            in_table = True
            continue
        if not in_table:
            continue
        if not line.startswith("|"):
            break
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells[0] == "---" or cells[0].startswith("---"):
            continue
        if len(cells) != 5:
            raise ValueError(f"unexpected promotion-audit row: {line}")
        source_result, _, tier, prerequisites, _ = cells
        result.append(
            AuditRow(
                source_result=source_result,
                dependency_tier=int(tier),
                source_map_order=len(result) + 1,
                principal_prerequisites=prerequisites,
            )
        )
    if not result:
        raise ValueError(f"promotion-audit table not found in {path}")
    return result


def build_rows(
    *,
    audit: list[AuditRow],
    decisions: list[dict[str, str]],
    families: list[dict[str, str]],
) -> list[ChildTopologyRow]:
    """Return addressable children in family and within-family dependency order."""
    audit_by_result = {row.source_result: row for row in audit}
    if len(audit_by_result) != len(audit):
        raise ValueError("promotion audit contains duplicate source results")

    family_order = {row["family_key"]: int(row["topological_order"]) for row in families}
    family_status = {row["family_key"]: row["canonical_status"] for row in families}
    role_target = {row["family_key"]: row["role_target"] for row in families}
    invalid_statuses = sorted(set(family_status.values()) - {"live", "historical"})
    if invalid_statuses:
        raise ValueError(f"invalid canonical statuses: {invalid_statuses}")
    addressable = [row for row in decisions if row["independent_code_required"] == "yes"]
    decision_results = {row["source_result"] for row in decisions}
    if decision_results != set(audit_by_result):
        missing = sorted(set(audit_by_result) - decision_results)
        extra = sorted(decision_results - set(audit_by_result))
        raise ValueError(f"audit/decision mismatch: missing={missing}, extra={extra}")

    ordered = sorted(
        addressable,
        key=lambda row: (
            family_order[row["canonical_target"]],
            audit_by_result[row["source_result"]].dependency_tier,
            audit_by_result[row["source_result"]].source_map_order,
        ),
    )
    family_counts: dict[str, int] = {}
    result: list[ChildTopologyRow] = []
    for global_order, decision in enumerate(ordered, start=1):
        family_key = decision["canonical_target"]
        family_counts[family_key] = family_counts.get(family_key, 0) + 1
        source_result = decision["source_result"]
        audit_row = audit_by_result[source_result]
        result.append(
            ChildTopologyRow(
                global_child_order=global_order,
                family_key=family_key,
                family_child_order=family_counts[family_key],
                source_result=source_result,
                dependency_tier=audit_row.dependency_tier,
                source_map_order=audit_row.source_map_order,
                principal_prerequisites=audit_row.principal_prerequisites,
                retention_rationale=decision["reason"],
                canonical_status=family_status[family_key],
                role_target=role_target[family_key],
            )
        )
    return result


def render_csv(rows: list[ChildTopologyRow]) -> str:
    """Render rows as deterministic CSV text."""
    output = io.StringIO(newline="")
    writer = csv.DictWriter(output, fieldnames=FIELDS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(asdict(row) for row in rows)
    return output.getvalue()


def default_paths(repo_root: Path) -> dict[str, Path]:
    """Return repository-default input and output paths."""
    workspace = repo_root / "docs" / "research" / "integer-admissibility" / "canonical-results-consolidation"
    process_archive = workspace / "archive" / "process-through-2026-07-27"
    return {
        "audit": process_archive / "independent-result-promotion-audit.md",
        "decisions": process_archive / "independent-result-attachment-decisions.csv",
        "families": workspace / "reference/canonical-family-topology.csv",
        "output": workspace / "reference/canonical-child-topology.csv",
    }


def main() -> int:
    """Write or verify the canonical child-topology CSV."""
    repo_root = Path(__file__).resolve().parents[1]
    defaults = default_paths(repo_root)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--audit", type=Path, default=defaults["audit"])
    parser.add_argument("--decisions", type=Path, default=defaults["decisions"])
    parser.add_argument("--families", type=Path, default=defaults["families"])
    parser.add_argument("--output", type=Path, default=defaults["output"])
    parser.add_argument(
        "--check",
        action="store_true",
        help="fail if the tracked output differs from the generated table",
    )
    args = parser.parse_args()

    rows = build_rows(
        audit=audit_rows(args.audit),
        decisions=csv_rows(args.decisions),
        families=csv_rows(args.families),
    )
    rendered = render_csv(rows)
    if args.check:
        if not args.output.exists() or args.output.read_text(encoding="utf-8") != rendered:
            raise SystemExit(f"{args.output} is not up to date")
        print(f"verified {args.output} ({len(rows)} children)")
        return 0

    args.output.write_text(rendered, encoding="utf-8")
    print(f"wrote {args.output} ({len(rows)} children)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
