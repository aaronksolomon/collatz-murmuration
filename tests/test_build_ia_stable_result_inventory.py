import csv
from collections import Counter
from pathlib import Path

from tools.build_ia_stable_result_inventory import (
    DELTA_INVENTORY_COMMITS,
    FAMILY_CONTAINERS,
    disposition_map,
    extract_rows,
)

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs/research/integer-admissibility/canonical-results-consolidation"
BASELINE = "29a30c5"


def test_inventory_classifies_dispositions_containers_and_empirical_results() -> None:
    disposed = disposition_map(WORKSPACE)
    rows = extract_rows(
        repo_root=ROOT,
        baseline_commit=BASELINE,
        disposed=disposed,
    )
    by_label = {row.normalized_result: row for row in rows}

    assert by_label["RT-R8"].coverage_state == "disposed"
    assert by_label["RT-R10"].coverage_state == "disposed"
    assert by_label["RT-R15"].coverage_state == "disposed"
    assert by_label["RT-R15"].status_summary.startswith("Proved identity")
    assert by_label["RT-R9"].record_kind == "family_container"
    assert by_label["RT-E1"].record_kind == "empirical_result"
    assert by_label["L1-R0"].source_result == "R0"
    assert by_label["CG-R1"].source_result == "R1"
    assert by_label["CC-R7a"].coverage_state == "disposed"
    assert by_label["CC-R7b"].coverage_state == "disposed"
    assert by_label["CRF-R6a"].coverage_state == "disposed"
    assert by_label["CRF-F7.1"].coverage_state == "disposed"
    assert by_label["RBN-R8.6"].coverage_state == "disposed"
    assert by_label["RBN-R9.5"].coverage_state == "disposed"
    assert FAMILY_CONTAINERS <= {row.normalized_result for row in rows if row.record_kind == "family_container"}


def test_every_disposed_label_resolves_to_one_disposition_theorem() -> None:
    disposed = disposition_map(WORKSPACE)
    rows = extract_rows(
        repo_root=ROOT,
        baseline_commit=BASELINE,
        disposed=disposed,
    )
    resolved = [row.normalized_result for row in rows if row.coverage_state == "disposed"]
    assert set(resolved) == set(disposed)
    assert len(resolved) == len(set(resolved))


def test_frozen_inventory_matches_generator_and_has_unique_theorem_labels() -> None:
    disposed = disposition_map(WORKSPACE)
    generated = extract_rows(
        repo_root=ROOT,
        baseline_commit=BASELINE,
        disposed=disposed,
    )
    with (WORKSPACE / "reference/stable-result-inventory.csv").open(newline="", encoding="utf-8") as handle:
        frozen = list(csv.DictReader(handle))

    assert [row.inventory_key for row in generated] == [row["inventory_key"] for row in frozen]
    assert {row.baseline_commit for row in generated} == {
        BASELINE,
        *(commit for commit, _ in DELTA_INVENTORY_COMMITS),
    }

    kinds = Counter(row.record_kind for row in generated)
    states = Counter(row.coverage_state for row in generated)
    assert kinds == {
        "disposition_theorem": 311,
        "empirical_result": 22,
        "family_container": 7,
    }
    assert states == {
        "disposed": 311,
        "excluded_empirical": 22,
        "resolved_container": 7,
    }
    theorem_labels = [row.normalized_result for row in generated if row.record_kind == "disposition_theorem"]
    assert len(theorem_labels) == len(set(theorem_labels))
