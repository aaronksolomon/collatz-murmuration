from __future__ import annotations

import csv
from collections import Counter, defaultdict
from pathlib import Path

from tools.build_ia_canonical_child_topology import (
    audit_rows,
    build_rows,
    csv_rows,
    render_csv,
)

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs" / "research" / "integer-admissibility" / "canonical-results-consolidation"
AUDIT = WORKSPACE / "independent-result-promotion-audit.md"
DECISIONS = WORKSPACE / "independent-result-attachment-decisions.csv"
FAMILIES = WORKSPACE / "canonical-family-topology.csv"
CHILDREN = WORKSPACE / "canonical-child-topology.csv"


def _tracked_rows() -> list[dict[str, str]]:
    with CHILDREN.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_generated_child_topology_matches_tracked_csv() -> None:
    generated = build_rows(
        audit=audit_rows(AUDIT),
        decisions=csv_rows(DECISIONS),
        families=csv_rows(FAMILIES),
    )

    assert render_csv(generated) == CHILDREN.read_text(encoding="utf-8")


def test_child_topology_exactly_covers_addressable_results() -> None:
    rows = _tracked_rows()
    decisions = csv_rows(DECISIONS)
    addressable = {row["source_result"] for row in decisions if row["independent_code_required"] == "yes"}
    no_code = {row["source_result"] for row in decisions if row["independent_code_required"] == "no"}
    actual = [row["source_result"] for row in rows]

    assert len(rows) == 109
    assert len(set(actual)) == 109
    assert set(actual) == addressable
    assert set(actual).isdisjoint(no_code)
    assert [int(row["global_child_order"]) for row in rows] == list(range(1, 110))


def test_child_order_respects_family_order_tiers_and_counts() -> None:
    rows = _tracked_rows()
    families = csv_rows(FAMILIES)
    family_order = {row["family_key"]: int(row["topological_order"]) for row in families}
    expected_counts = {row["family_key"]: int(row["addressable_children"]) for row in families}
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    for row in rows:
        grouped[row["family_key"]].append(row)

    assert [family_order[row["family_key"]] for row in rows] == sorted(family_order[row["family_key"]] for row in rows)
    assert Counter(row["family_key"] for row in rows) == Counter(expected_counts)

    for family_key, children in grouped.items():
        assert [int(row["family_child_order"]) for row in children] == list(range(1, len(children) + 1))
        ordering_keys = [(int(row["dependency_tier"]), int(row["source_map_order"])) for row in children]
        assert ordering_keys == sorted(ordering_keys), family_key
