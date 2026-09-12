from __future__ import annotations

import csv
from collections import Counter
from pathlib import Path

from tools.build_ia_canonical_provenance import load_workspace, render

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs/research/integer-admissibility/canonical-results-consolidation"
CHILDREN = WORKSPACE / "reference/canonical-child-topology.csv"
CROSSWALK = WORKSPACE / "reference/canonical-provenance-crosswalk.md"


def _child_rows() -> list[dict[str, str]]:
    with CHILDREN.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def test_unified_crosswalk_applies_attachment_and_role_overlays() -> None:
    rows = load_workspace(WORKSPACE, ROOT)
    labels = [row.source_result for row in rows]
    assert len(labels) == len(set(labels)) == 311

    classes = Counter(row.promotion_class for row in rows)
    assert classes == Counter(
        {
            "absorbed": 8,
            "Direction 05 conjecture disposition": 3,
            "corollary": 154,
            "historical reference": 13,
            "imported dependency": 16,
            "independent IA code required": 62,
            "IAH historical family": 47,
            "subsumed after attachment audit": 8,
        }
    )

    children = _child_rows()
    expected_live = {row["source_result"] for row in children if row["canonical_status"] == "live"}
    expected_historical = {row["source_result"] for row in children if row["canonical_status"] == "historical"}
    actual_live = {row.source_result for row in rows if row.promotion_class == "independent IA code required"}
    actual_historical = {row.source_result for row in rows if row.promotion_class == "IAH historical family"}

    assert actual_live == expected_live
    assert actual_historical == expected_historical
    assert {row.source_result for row in rows if row.promotion_class == "subsumed after attachment audit"} == {
        "CC-R1",
        "CC-R3",
        "CC-R5",
        "RE-R2",
        "RE-R6",
        "CRF-F4",
        "CB-R6",
        "CB-R10",
    }


def test_generated_crosswalk_matches_tracked_file_and_has_all_views() -> None:
    rendered = render(load_workspace(WORKSPACE, ROOT))
    assert rendered == CROSSWALK.read_text(encoding="utf-8")
    assert "## Source-To-Canonical View" in rendered
    assert "## Canonical-To-Source View" in rendered
    assert "## Independent IA-Code Promotion Queue" in rendered
    assert "## Post-Attachment Subsumption" in rendered
    assert "## Frozen IAH Historical-Family Routing" in rendered
    assert "## Historical-Reference Routing" in rendered
    assert "## Direction-05 Conjecture Routing" in rendered
    assert "frozen 62-live/47-IAH construction overlay" in rendered
    assert "canonical-historical-classification.csv" in rendered
    assert "`IAH:rho-cylinder-christoffel` (18)" in rendered
    assert "`IAH:selector-terminal-arithmetic` (7)" in rendered
    assert "`new-family:boundary-complexity-exclusion`" in rendered
    assert "`IA-05/CJ2-discarded`" in rendered
    assert "`IA-05/CJ3-discarded`" in rendered
    assert "conjecture:IA-CJ2" not in rendered
    assert "conjecture:IA-CJ3" not in rendered
    assert "CRF-C1" in rendered
    assert "CRF-C2" in rendered
    assert "CBR-C1" in rendered
    assert "CC-R9" in rendered
    assert "CC-R10" in rendered
    assert "ML-R7" in rendered
    assert "ML-R8" in rendered
