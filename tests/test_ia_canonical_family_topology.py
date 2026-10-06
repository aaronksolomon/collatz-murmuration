from __future__ import annotations

import csv
from collections import Counter, defaultdict, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs" / "research" / "integer-admissibility" / "canonical-results-consolidation"
TOPOLOGY = WORKSPACE / "reference/canonical-family-topology.csv"
DEPENDENCIES = WORKSPACE / "reference/canonical-family-dependencies.csv"
DECISIONS = (
    WORKSPACE
    / "archive"
    / "process-through-2026-07-27"
    / "independent-result-attachment-decisions.csv"
)


def _rows(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_topology_covers_every_final_canonical_target() -> None:
    topology_rows = _rows(TOPOLOGY)
    decision_rows = _rows(DECISIONS)
    family_keys = [row["family_key"] for row in topology_rows]
    expected_counts = Counter(
        row["canonical_target"] for row in decision_rows if row["independent_code_required"] == "yes"
    )

    assert len(topology_rows) == 16
    assert len(set(family_keys)) == 16
    assert set(expected_counts) | {"IA-R4"} == set(family_keys)
    assert {row["family_key"]: int(row["addressable_children"]) for row in topology_rows} == {
        key: expected_counts[key] for key in family_keys
    }
    assert sum(expected_counts.values()) == 109
    assert all(
        row["canonical_target"] in family_keys for row in decision_rows if row["independent_code_required"] == "no"
    )


def test_family_dependencies_are_acyclic_and_ordered() -> None:
    topology_rows = _rows(TOPOLOGY)
    dependency_rows = _rows(DEPENDENCIES)
    family_keys = {row["family_key"] for row in topology_rows}
    order = {row["family_key"]: int(row["topological_order"]) for row in topology_rows}
    indegree = {key: 0 for key in family_keys}
    successors: dict[str, list[str]] = defaultdict(list)

    assert sorted(order.values()) == list(range(1, 17))
    assert len(dependency_rows) == len({(row["predecessor"], row["successor"]) for row in dependency_rows})

    for row in dependency_rows:
        predecessor = row["predecessor"]
        successor = row["successor"]
        assert predecessor in family_keys
        assert successor in family_keys
        assert predecessor != successor
        assert order[predecessor] < order[successor]
        assert row["dependency_basis"]
        successors[predecessor].append(successor)
        indegree[successor] += 1

    queue = deque(key for key, degree in indegree.items() if degree == 0)
    visited = 0
    while queue:
        key = queue.popleft()
        visited += 1
        for successor in successors[key]:
            indegree[successor] -= 1
            if indegree[successor] == 0:
                queue.append(successor)

    assert visited == len(family_keys)


def test_dependency_depths_match_the_dag() -> None:
    topology_rows = sorted(_rows(TOPOLOGY), key=lambda row: int(row["topological_order"]))
    dependency_rows = _rows(DEPENDENCIES)
    predecessors: dict[str, list[str]] = defaultdict(list)
    for row in dependency_rows:
        predecessors[row["successor"]].append(row["predecessor"])

    calculated_depth: dict[str, int] = {}
    for row in topology_rows:
        key = row["family_key"]
        calculated_depth[key] = (
            max(calculated_depth[parent] for parent in predecessors[key]) + 1 if predecessors[key] else 0
        )
        assert calculated_depth[key] == int(row["dependency_depth"])


def test_stable_core_and_open_interfaces_remain_explicit() -> None:
    topology_rows = _rows(TOPOLOGY)
    dependency_rows = _rows(DEPENDENCIES)
    ordered_keys = [row["family_key"] for row in sorted(topology_rows, key=lambda row: int(row["topological_order"]))]
    edges = {(row["predecessor"], row["successor"]) for row in dependency_rows}

    assert ordered_keys[:6] == [f"IA-R{index}" for index in range(1, 7)]
    assert (
        "new-family:sturmian-determinant",
        "new-family:run-skeleton-endpoint-clearance",
    ) not in edges
    assert (
        "new-family:centered-damage-reset",
        "new-family:selector-terminal-arithmetic",
    ) not in edges
    assert (
        "new-family:direct-row-floor-bounds",
        "new-standalone:external-cycle-length-bound",
    ) not in edges
