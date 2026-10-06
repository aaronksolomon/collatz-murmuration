from pathlib import Path

import pytest

from tools.build_ia_consolidation_crosswalk import (
    EXPECTED_PILOT_LABELS,
    load_dispositions,
    render_crosswalk,
)

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs/research/integer-admissibility/canonical-results-consolidation/archive/process-through-2026-07-27/pilot-dispositions.csv"


def test_real_pilot_dataset_has_exact_unique_coverage() -> None:
    rows = load_dispositions(DATA, repo_root=ROOT)
    assert {row.source_result for row in rows} == EXPECTED_PILOT_LABELS
    assert len(rows) == len(EXPECTED_PILOT_LABELS) == 37


def test_render_contains_bidirectional_views_and_every_label() -> None:
    rows = load_dispositions(DATA, repo_root=ROOT)
    rendered = render_crosswalk(rows)
    assert "## Source-To-Canonical View" in rendered
    assert "## Canonical-To-Source View" in rendered
    assert "`37` unique stable pilot labels" in rendered
    for label in EXPECTED_PILOT_LABELS:
        assert rendered.count(label) >= 2


def test_duplicate_source_label_is_rejected(tmp_path: Path) -> None:
    duplicate = tmp_path / "duplicate.csv"
    header = DATA.read_text(encoding="utf-8").splitlines()[0]
    row = DATA.read_text(encoding="utf-8").splitlines()[1]
    duplicate.write_text(f"{header}\n{row}\n{row}\n", encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate source labels"):
        load_dispositions(duplicate, repo_root=ROOT, require_pilot_coverage=False)
