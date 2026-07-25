from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = (
    ROOT
    / "docs"
    / "research"
    / "integer-admissibility"
    / "canonical-results-consolidation"
)
AUDIT = WORKSPACE / "independent-result-promotion-audit.md"
PLAN = WORKSPACE / "independent-result-family-plan.csv"


def _audit_rows() -> list[tuple[str, str]]:
    rows: list[tuple[str, str]] = []
    pattern = re.compile(r"^\| ([^|]+?) \| ([^|]+?) \| [1-4] \|")
    for line in AUDIT.read_text(encoding="utf-8").splitlines():
        match = pattern.match(line)
        if match:
            rows.append((match.group(1).strip(), match.group(2).strip()))
    return rows


def _plan_rows() -> list[dict[str, str]]:
    with PLAN.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_family_plan_covers_the_independent_queue_exactly_once() -> None:
    audit_rows = _audit_rows()
    plan_rows = _plan_rows()
    audit_families = Counter(family for _, family in audit_rows)
    planned_families = Counter(row["provisional_family"] for row in plan_rows)

    assert len(audit_rows) == 117
    assert len(audit_families) == 58
    assert planned_families == Counter({family: 1 for family in audit_families})


def test_family_plan_is_unnumbered_and_dependency_ordered() -> None:
    plan_rows = _plan_rows()
    bands = {int(row["order_band"]) for row in plan_rows}
    clusters = {row["organization_cluster"] for row in plan_rows}
    family_counts = Counter(family for _, family in _audit_rows())
    cluster_counts = Counter(
        {
            cluster: sum(
                family_counts[row["provisional_family"]]
                for row in plan_rows
                if row["organization_cluster"] == cluster
            )
            for cluster in clusters
        }
    )

    assert bands == set(range(1, 10))
    assert len(clusters) == 13
    assert all(not cluster.startswith("IA-R") for cluster in clusters)
    assert all(row["organization_role"] for row in plan_rows)
    assert cluster_counts == Counter(
        {
            "affine-cycle-foundation": 3,
            "obstruction-carry-and-representatives": 5,
            "legal-boundary-repayment-and-sheets": 10,
            "mechanical-root-and-green-geometry": 13,
            "low-height-span-and-pin-geometry": 5,
            "complexity-and-exclusion-arithmetic": 9,
            "cylinder-address-and-christoffel-geometry": 15,
            "sturmian-determinant-geometry": 8,
            "selector-and-terminal-arithmetic": 12,
            "closure-carry-and-overflow": 13,
            "profile-run-and-endpoint-geometry": 14,
            "row-and-cycle-bounds": 8,
            "architectural-boundary-register": 2,
        }
    )
