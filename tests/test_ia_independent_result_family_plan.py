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
PROCESS_ARCHIVE = WORKSPACE / "archive" / "process-through-2026-07-27"
AUDIT = PROCESS_ARCHIVE / "independent-result-promotion-audit.md"
PLAN = PROCESS_ARCHIVE / "independent-result-family-plan.csv"
PASSES = PROCESS_ARCHIVE / "independent-result-attachment-passes.csv"
DECISIONS = PROCESS_ARCHIVE / "independent-result-attachment-decisions.csv"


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


def _pass_rows() -> list[dict[str, str]]:
    with PASSES.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _decision_rows() -> list[dict[str, str]]:
    with DECISIONS.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_family_plan_covers_the_independent_queue_exactly_once() -> None:
    audit_rows = _audit_rows()
    plan_rows = _plan_rows()
    audit_families = Counter(family for _, family in audit_rows)
    planned_families = Counter(row["provisional_family"] for row in plan_rows)

    assert len(audit_rows) == 117
    assert len(audit_families) == 59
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
    assert len(clusters) == 16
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
            "representative-carry-and-lift": 3,
            "cycle-facing-low-entry-and-overflow": 5,
            "rt-closure-companions": 2,
            "cycle-facing-cylinder-localization": 3,
            "profile-run-and-endpoint-geometry": 14,
            "row-and-cycle-bounds": 8,
            "architectural-boundary-register": 2,
        }
    )


def test_every_cluster_has_one_of_the_ten_attachment_passes() -> None:
    clusters = {row["organization_cluster"] for row in _plan_rows()}
    pass_rows = _pass_rows()

    assert Counter(row["organization_cluster"] for row in pass_rows) == Counter(
        {cluster: 1 for cluster in clusters}
    )
    assert {row["audit_pass"] for row in pass_rows} == {
        "1",
        "2",
        "3",
        "4",
        "5",
        "6",
        "7A",
        "7B",
        "8",
        "9",
    }
    assert all(row["review_scope"] for row in pass_rows)


def test_band_1_sources_are_subsumed_without_new_codes() -> None:
    rows = [row for row in _decision_rows() if row["audit_pass"] == "1"]

    assert {row["source_result"] for row in rows} == {"CC-R1", "CC-R3", "CC-R5"}
    assert all(row["outcome"] == "subsumed" for row in rows)
    assert all(row["canonical_target"] == "IA-R1" for row in rows)
    assert all(row["independent_code_required"] == "no" for row in rows)
    assert all(row["reason"] for row in rows)


def test_band_2_distinguishes_reduction_from_family_attachment() -> None:
    rows = [row for row in _decision_rows() if row["audit_pass"] == "2"]

    assert {row["source_result"] for row in rows} == {
        "RE-R1",
        "RE-R2",
        "RE-R4",
        "RE-R6",
        "RT-R5",
    }
    assert {row["canonical_target"] for row in rows} == {"IA-R1", "IA-R2"}
    outcomes = {row["source_result"]: row["outcome"] for row in rows}
    assert outcomes == {
        "RE-R1": "retained-attached",
        "RE-R2": "subsumed",
        "RE-R4": "retained-attached",
        "RE-R6": "subsumed",
        "RT-R5": "retained-attached",
    }
    code_requirements = {
        row["source_result"]: row["independent_code_required"] for row in rows
    }
    assert code_requirements == {
        "RE-R1": "yes",
        "RE-R2": "no",
        "RE-R4": "yes",
        "RE-R6": "no",
        "RT-R5": "yes",
    }
    assert all(row["reason"] for row in rows)


def test_band_3_preserves_addressable_repayment_results() -> None:
    rows = [row for row in _decision_rows() if row["audit_pass"] == "3"]

    assert len(rows) == 13
    assert {row["source_result"] for row in rows} == {
        "WU-R1",
        "WU-R4",
        "WU-R10",
        "CBR-R2",
        "CBR-R3",
        "CRF-R48",
        "CBR-R4",
        "CBR-R5",
        "CBR-R6",
        "RBN-R12a",
        "RBN-R12b",
        "RBN-R12c",
        "RBN-R12d",
    }
    assert all(row["independent_code_required"] == "yes" for row in rows)
    assert Counter(row["canonical_target"] for row in rows) == Counter(
        {
            "IA-R2": 5,
            "IA-R3": 7,
            "new-family:boundary-complexity-exclusion": 1,
        }
    )
    assert Counter(row["outcome"] for row in rows) == Counter(
        {"retained-attached": 12, "rerouted-addressable": 1}
    )
    assert all(row["reason"] for row in rows)


def test_band_5_splits_refinements_without_artificial_subsumption() -> None:
    rows = [row for row in _decision_rows() if row["audit_pass"] == "5"]

    assert len(rows) == 37
    assert {row["source_result"] for row in rows} == {
        "CBR-R9",
        "CBR-R13",
        "CBR-R14",
        "CBR-R18.3",
        "CBR-R18.4",
        "RBN-R3",
        "RBN-R5",
        "RBN-R6",
        "CBR-R8",
        "RBN-R8",
        "RBN-R9",
        "RBN-R11",
        "CRF-R12",
        "CRF-R13",
        "CRF-R16",
        "CRF-R17",
        "CRF-R18",
        "CRF-R19",
        "CRF-R20",
        "CRF-R22",
        "CRF-R23",
        "CRF-R24",
        "CRF-R26",
        "CRF-R28",
        "CRF-R29",
        "CRF-R30",
        "CRF-R31",
        "CRF-R32",
        "CRF-R33",
        "L1-R1",
        "L1-R3",
        "L1-R4",
        "L1-R7",
        "L1-R9",
        "L1-R10",
        "L1-R11",
        "L1-R12",
    }
    assert Counter(row["canonical_target"] for row in rows) == Counter(
        {
            "IA-R2": 5,
            "IA-R5": 5,
            "IA-R6": 3,
            "new-family:boundary-complexity-exclusion": 4,
            "new-family:rho-cylinder-christoffel": 12,
            "new-family:sturmian-determinant": 8,
        }
    )
    assert Counter(row["outcome"] for row in rows) == Counter(
        {"retained-attached": 13, "retained-new-family": 24}
    )
    assert all(row["independent_code_required"] == "yes" for row in rows)
    assert all(row["reason"] for row in rows)

    deferred = next(
        row for row in _decision_rows() if row["source_result"] == "RBN-R12c"
    )
    assert deferred["canonical_target"] == (
        "new-family:boundary-complexity-exclusion"
    )


def test_band_6_separates_selector_arithmetic_from_reset_geometry() -> None:
    rows = [row for row in _decision_rows() if row["audit_pass"] == "6"]

    assert len(rows) == 12
    assert {row["source_result"] for row in rows} == {
        "SP-R1",
        "SP-R5",
        "SP-R12",
        "SP-R13",
        "SP-R17",
        "SP-R20",
        "SP-R22",
        "SP-R26",
        "SP-R27",
        "SP-R29",
        "SP-R36",
        "SP-R37",
    }
    assert Counter(row["canonical_target"] for row in rows) == Counter(
        {
            "new-family:rho-cylinder-christoffel": 2,
            "new-family:selector-terminal-arithmetic": 7,
            "new-family:centered-damage-reset": 3,
        }
    )
    assert Counter(row["outcome"] for row in rows) == Counter(
        {"retained-attached": 2, "retained-new-family": 10}
    )
    assert all(row["independent_code_required"] == "yes" for row in rows)
    assert all(row["reason"] for row in rows)


def test_band_7b_keeps_profile_and_endpoint_scope_exact() -> None:
    rows = [row for row in _decision_rows() if row["audit_pass"] == "7B"]

    assert len(rows) == 14
    assert {row["source_result"] for row in rows} == {
        "L2-R4",
        "L2-R4A",
        "L2-R6",
        "L2-R12",
        "L2-R13",
        "L2-R19",
        "L2-R22",
        "L2-R24",
        "L2-R26",
        "L2-R29",
        "L2-R30",
        "L2-R31",
        "L2-R32",
        "L2-R33",
    }
    assert Counter(row["canonical_target"] for row in rows) == Counter(
        {
            "IA-R2": 5,
            "new-family:sturmian-determinant": 1,
            "new-family:run-skeleton-endpoint-clearance": 8,
        }
    )
    assert Counter(row["outcome"] for row in rows) == Counter(
        {
            "retained-attached": 5,
            "retained-new-family": 8,
            "retained-proved-scope": 1,
        }
    )
    assert all(row["independent_code_required"] == "yes" for row in rows)
    assert all(row["reason"] for row in rows)


def test_band_8_subsumes_only_strictly_weaker_bounds() -> None:
    rows = [row for row in _decision_rows() if row["audit_pass"] == "8"]

    assert len(rows) == 11
    assert {row["source_result"] for row in rows} == {
        "WU-R16",
        "WU-R17",
        "WU-R18",
        "CB-R1",
        "CB-R3",
        "CB-R5",
        "CB-R6",
        "CB-R7",
        "CB-R9",
        "CB-R10",
        "CB-R11",
    }
    assert Counter(row["canonical_target"] for row in rows) == Counter(
        {
            "new-family:rho-cylinder-christoffel": 3,
            "new-family:direct-row-floor-bounds": 6,
            "new-standalone:external-cycle-length-bound": 2,
        }
    )
    assert Counter(row["outcome"] for row in rows) == Counter(
        {
            "retained-attached": 3,
            "retained-new-family": 5,
            "retained-standalone": 1,
            "subsumed": 2,
        }
    )
    code_requirements = {
        row["source_result"]: row["independent_code_required"] for row in rows
    }
    assert code_requirements["CB-R6"] == "no"
    assert code_requirements["CB-R10"] == "no"
    assert all(
        requirement == "yes"
        for result, requirement in code_requirements.items()
        if result not in {"CB-R6", "CB-R10"}
    )
    assert all(row["reason"] for row in rows)


def test_band_7a_final_cross_band_placement_needs_no_bridge_family() -> None:
    rows = [row for row in _decision_rows() if row["audit_pass"] == "7A"]

    assert len(rows) == 7
    assert {row["source_result"] for row in rows} == {
        "CRF-F8",
        "WU-R5",
        "WU-R11",
        "WU-R15",
        "WU-R19",
        "RT-R11",
        "RT-R15",
    }
    assert Counter(row["canonical_target"] for row in rows) == Counter(
        {
            "new-family:rho-cylinder-christoffel": 1,
            "IA-R2": 4,
            "IA-R3": 2,
        }
    )
    assert all(row["outcome"] == "retained-attached" for row in rows)
    assert all(row["independent_code_required"] == "yes" for row in rows)
    assert all(row["reason"] for row in rows)


def test_band_9_keeps_architectural_boundaries_standalone() -> None:
    rows = [row for row in _decision_rows() if row["audit_pass"] == "9"]

    assert len(rows) == 2
    assert {row["source_result"] for row in rows} == {"CBR-R1", "CBR-C2"}
    assert {row["canonical_target"] for row in rows} == {
        "new-standalone:universal-loss-bound-counterfamily",
        "new-standalone:span-pin-counterexample-certificate",
    }
    assert all(row["outcome"] == "retained-standalone" for row in rows)
    assert all(row["independent_code_required"] == "yes" for row in rows)
    assert all(row["reason"] for row in rows)


def test_completed_attachment_map_covers_the_queue_exactly_once() -> None:
    audit_results = [result for result, _ in _audit_rows()]
    decision_rows = _decision_rows()

    assert len(decision_rows) == 117
    assert Counter(row["source_result"] for row in decision_rows) == Counter(
        {result: 1 for result in audit_results}
    )
    assert Counter(
        row["independent_code_required"] for row in decision_rows
    ) == Counter({"yes": 109, "no": 8})
    assert all(row["canonical_target"] for row in decision_rows)
    assert all(row["reason"] for row in decision_rows)


def test_band_4_keeps_clean_mechanical_and_green_addresses() -> None:
    rows = [row for row in _decision_rows() if row["audit_pass"] == "4"]

    assert len(rows) == 13
    assert {row["source_result"] for row in rows} == {
        "RBN-R1",
        "RBN-R2",
        "CRF-F4",
        "CRF-R6a",
        "CRF-R5",
        "WU-R8",
        "CRF-R36",
        "CRF-R10",
        "CRF-R11",
        "WFE-W5",
        "WFE-W8",
        "WFE-W9",
        "WFE-W10",
    }
    assert all(row["canonical_target"] == "IA-R2" for row in rows)
    outcomes = Counter(row["outcome"] for row in rows)
    assert outcomes == Counter(
        {"retained-attached": 12, "subsumed-definitional": 1}
    )
    assert Counter(row["independent_code_required"] for row in rows) == Counter(
        {"yes": 12, "no": 1}
    )
    assert all(row["reason"] for row in rows)
