from pathlib import Path

from tools.build_ia_canonical_provenance import load_workspace, render

ROOT = Path(__file__).resolve().parents[1]
WORKSPACE = ROOT / "docs/research/integer-admissibility/canonical-results-consolidation"


def test_unified_crosswalk_has_unique_coverage_and_promotion_queue() -> None:
    rows = load_workspace(WORKSPACE, ROOT)
    labels = [row.source_result for row in rows]
    assert len(labels) == len(set(labels)) == 309

    queue = [row for row in rows if row.promotion_class == "independent IA code required"]
    assert len(queue) == 117
    assert {row.source_result for row in queue} >= {
        "RE-R1",
        "CBR-R4",
        "RBN-R12d",
        "RT-R11",
        "RT-R15",
        "RBN-R8",
        "RBN-R9",
        "CRF-R36",
        "WFE-W5",
        "WFE-W8",
        "WFE-W9",
        "WFE-W10",
        "CC-R1",
        "CC-R3",
        "CC-R5",
        "CRF-F4",
        "CRF-R5",
        "CRF-R10",
        "CRF-R11",
        "CRF-R12",
        "CRF-R13",
        "CB-R1",
        "CB-R3",
        "CB-R5",
        "CB-R6",
        "CB-R7",
        "CB-R9",
        "CB-R10",
        "CB-R11",
        "RBN-R1",
        "RBN-R2",
        "RBN-R3",
        "RBN-R5",
        "RBN-R6",
        "RBN-R11",
        "RBN-R12a",
        "RBN-R12b",
        "RBN-R12c",
        "SP-R1",
        "SP-R5",
        "SP-R12",
        "CRF-F8",
        "SP-R13",
        "SP-R17",
        "SP-R20",
        "SP-R22",
        "CRF-R6a",
        "SP-R26",
        "SP-R27",
        "SP-R29",
        "SP-R36",
        "SP-R37",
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
        "CBR-R1",
        "WU-R1",
        "WU-R4",
        "WU-R5",
        "WU-R8",
        "WU-R10",
        "WU-R11",
        "WU-R15",
        "WU-R16",
        "WU-R17",
        "WU-R18",
        "WU-R19",
        "L1-R1",
        "L1-R3",
        "L1-R4",
        "L1-R7",
        "L1-R9",
        "L1-R10",
        "L1-R11",
        "L1-R12",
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


def test_generated_crosswalk_has_bidirectional_and_historical_views() -> None:
    rendered = render(load_workspace(WORKSPACE, ROOT))
    assert "## Source-To-Canonical View" in rendered
    assert "## Canonical-To-Source View" in rendered
    assert "## Independent IA-Code Promotion Queue" in rendered
    assert "## Historical-Reference Routing" in rendered
    assert "## Conjecture-Registry Routing" in rendered
    assert "conjecture:IA-CJ2" in rendered
    assert "conjecture:IA-CJ3" in rendered
    assert "CRF-F7.1" in rendered
    assert "assigned only after the complete theoretical" in rendered
    assert "CRF-C1" in rendered
    assert "CRF-C2" in rendered
    assert "CBR-C1" in rendered
    assert "CC-R9" in rendered
    assert "CC-R10" in rendered
    assert "ML-R7" in rendered
    assert "ML-R8" in rendered
