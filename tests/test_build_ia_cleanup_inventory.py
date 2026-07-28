from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

from tools.build_ia_cleanup_inventory import (
    ARTIFACT_FIELDS,
    RESULT_FIELDS,
    build_artifact_rows,
    build_result_rows,
    manifest_markdown,
    render_csv,
)

ROOT = Path(__file__).resolve().parents[1]
IA_ROOT = ROOT / "docs" / "research" / "integer-admissibility"


def test_artifact_inventory_has_unique_paths_and_required_fields() -> None:
    rows = build_artifact_rows(ROOT, IA_ROOT)

    assert rows
    assert len({row.path for row in rows}) == len(rows)
    assert all(set(row.__dataclass_fields__) == set(ARTIFACT_FIELDS) for row in rows)
    assert any(row.path == "directions/ia-directions-05.md" for row in rows)
    assert any(row.path == "state-packets/ia-state-packet-06.md" for row in rows)


def test_artifact_dispositions_preserve_current_and_source_surfaces() -> None:
    rows = {row.path: row for row in build_artifact_rows(ROOT, IA_ROOT)}

    assert rows["directions/ia-directions-05.md"].proposed_disposition == "keep-live"
    assert rows["state-packets/ia-state-packet-06.md"].proposed_disposition == "keep-live"
    assert rows["constrained-rho-families/constrained-rho-families-results.md"].proposed_disposition == "keep-source"
    assert (
        rows["canonical-results-consolidation/canonical-historical-symbol-translation.csv"].proposed_disposition
        == "keep-source"
    )
    assert (
        rows["canonical-results-consolidation/canonical-historical-symbol-translation.md"].proposed_disposition
        == "keep-source"
    )
    archived_packet = (
        "state-packets/archive/pre-06-and-packet-06-process/ia-state-packet-05.md"
    )
    assert rows[archived_packet].proposed_disposition == "keep-archive"
    assert rows[archived_packet].approval_required == "no"
    assert (
        rows["canonical-results-consolidation/family-drafts/ia-r1-cyclic-transfer-and-obstruction-results.md"]
        .proposed_disposition
        == "keep-source"
    )
    assert (
        rows["archive/phase-e/completed-process/terminology-cleanup.md"].proposed_disposition
        == "keep-archive"
    )
    assert (
        rows["archive/phase-e/root-prompts-pre-direction-05/ia-pin-theory-prompt-2026-07-21.txt"]
        .proposed_disposition
        == "keep-archive"
    )
    assert rows["result-namespace-normalization-todo.md"].proposed_disposition == "review"
    assert {row.path for row in rows.values() if row.proposed_disposition == "review"} == {
        "manuscript/manuscript-draft.pdf",
        "result-namespace-normalization-todo.md",
    }


def test_result_delta_exactly_recovers_canonical_and_source_delta_populations() -> None:
    rows = build_result_rows(ROOT, IA_ROOT, "test-baseline")
    counts = Counter(row.inventory_population for row in rows)

    assert counts["62-live-numbered"] == 62
    assert counts["47-IAH"] == 47
    assert counts["13-source-historical"] == 13
    assert counts["post-baseline-source-delta"] == 15
    assert {row.source_result for row in rows if row.inventory_population == "post-baseline-source-delta"} == {
        "RE-R4a",
        "RT-R14a",
        "CTF-R1",
        "CTF-R1a",
        "CTF-R1b",
        "CTF-R1c",
        "CTF-R1d",
        "CTF-R2",
        "CTF-R2a",
        "CTF-R3",
        "CTF-R3a",
        "CTF-R3b",
        "CTF-R3c",
        "CTF-R4",
        "CTF-R5",
    }
    assert {row.source_result for row in rows if row.packet06_priority == "yes"} >= {
        "CBR-R1",
        "CBR-C2",
        "CRF-R23",
        "CRF-R30",
        "SP-R13",
        "CTF-R1",
        "CTF-R2",
        "CTF-R3",
        "CTF-R4",
    }
    topology_rows = [row for row in rows if row.inventory_population in {"62-live-numbered", "47-IAH"}]
    assert len(topology_rows) == 109
    assert len({row.source_result for row in topology_rows}) == 109


def test_phase_c_d_historical_overlay_records_treatment_formalism_and_exposure() -> None:
    rows = {row.source_result: row for row in build_result_rows(ROOT, IA_ROOT, "test-baseline")}

    for code in {"CBR-R1", "CBR-C2", "CRF-R23", "CRF-R30", "SP-R13"}:
        assert rows[code].canonical_target == code
        assert rows[code].canonical_file_exposure == "yes"
        assert rows[code].proposed_reaudit == "complete"
    assert rows["L2-R26"].canonical_status.startswith("Mixed")
    assert "no lossless translation" in rows["L2-R26"].notes
    assert "retained source-form companion" in rows["SP-R13"].notes
    assert rows["L0.4"].canonical_status.startswith("Provenance only")
    assert rows["L0.4"].canonical_file_exposure == "no"


def test_machine_readable_rendering_is_deterministic_and_parseable() -> None:
    artifacts = build_artifact_rows(ROOT, IA_ROOT)
    results = build_result_rows(ROOT, IA_ROOT, "test-baseline")

    artifact_csv = render_csv(artifacts, ARTIFACT_FIELDS)
    result_csv = render_csv(results, RESULT_FIELDS)
    assert list(csv.DictReader(artifact_csv.splitlines()))
    assert list(csv.DictReader(result_csv.splitlines()))
    assert artifact_csv == render_csv(artifacts, ARTIFACT_FIELDS)
    assert result_csv == render_csv(results, RESULT_FIELDS)


def test_manifest_is_proposal_only_and_lists_approval_gate() -> None:
    manifest = manifest_markdown(build_artifact_rows(ROOT, IA_ROOT))

    assert "no move or deletion authorized" in manifest
    assert "obtain explicit user approval" in manifest
