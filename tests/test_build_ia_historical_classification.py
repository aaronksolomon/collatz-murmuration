from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from tools.build_ia_historical_classification import (
    PRIORITY_CODES,
    build_rows,
    csv_rows,
    parse_crosswalk,
    render_csv,
    render_markdown,
    source_historical_codes,
)
from tools.unwrap_markdown import unwrap_markdown

ROOT = Path(__file__).resolve().parents[1]
IA_ROOT = ROOT / "docs" / "research" / "integer-admissibility"
WORKSPACE = IA_ROOT / "canonical-results-consolidation"
CSV_OUTPUT = WORKSPACE / "reference/canonical-historical-classification.csv"
MARKDOWN_OUTPUT = WORKSPACE / "reference/canonical-historical-classification.md"
CANONICAL_RESULTS = IA_ROOT / "results/ia-canonical-historical-results.md"


def _rows():
    return build_rows(
        csv_rows(WORKSPACE / "reference/stable-result-inventory.csv"),
        csv_rows(WORKSPACE / "reference/canonical-child-topology.csv"),
        parse_crosswalk(WORKSPACE / "reference/canonical-provenance-crosswalk.md"),
        source_historical_codes(WORKSPACE / "reference/canonical-source-historical-codes.csv"),
    )


def test_classification_exactly_covers_47_plus_13_results() -> None:
    rows = _rows()
    counts = Counter(row.inventory_population for row in rows)

    assert len(rows) == 60
    assert len({row.source_result for row in rows}) == 60
    assert counts == {"47-IAH": 47, "13-source-historical": 13}
    assert all(row.canonical_code == row.source_result for row in rows)


def test_priority_results_are_the_only_full_canonical_statements() -> None:
    rows = _rows()
    promoted = {row.source_result for row in rows if row.canonical_treatment == "full canonical statement"}

    assert promoted == PRIORITY_CODES
    text = CANONICAL_RESULTS.read_text(encoding="utf-8")
    for code in PRIORITY_CODES:
        assert f"## {code} —" in text


def test_negative_boundaries_state_the_weakest_refuted_implication() -> None:
    rows = _rows()
    negatives = [row for row in rows if row.current_role == "negative boundary"]

    assert {row.source_result for row in negatives} == {
        "CBR-R1",
        "CBR-C2",
        "CRF-R30",
    }
    assert all(not row.weakest_refuted_implication.startswith("None;") for row in negatives)


def test_generated_outputs_match_tracked_files() -> None:
    rows = _rows()

    assert render_csv(rows) == CSV_OUTPUT.read_text(encoding="utf-8")
    assert render_markdown(rows) == MARKDOWN_OUTPUT.read_text(encoding="utf-8")
    assert len(list(csv.DictReader(render_csv(rows).splitlines()))) == 60


def test_classification_records_completed_phase_d_rt_re_dispositions() -> None:
    rows = _rows()

    assert not any(row.formalism_relation == "exact equivalent realization" for row in rows)
    assert all(
        row.formalism_relation
        in {
            "retained source-form companion",
            "no lossless translation",
            "not applicable",
        }
        for row in rows
    )
    assert not any("pending Phase D" in row.formalism_relation for row in rows)


def test_canonical_historical_results_are_bounded_and_theorem_facing() -> None:
    text = CANONICAL_RESULTS.read_text(encoding="utf-8")
    headings = re.findall(r"^## (.+)$", text, flags=re.MULTILINE)

    assert headings == [
        "CBR-R1 — Universal All-Legal Loss Bounds Are False",
        "CBR-C2 — The Universal Strict Span–Pin Target Is False",
        "CRF-R23 — Direct Backward Evaluation Has Linear Precision Cost",
        "CRF-R30 — The Standard-Pair Favorable-Node Route Has No Coverage",
        "SP-R13 — One-Residue Selector Alignment",
        "Source Map",
    ]
    assert "Conjectural" not in text
    assert "next priority" not in text.lower()
    assert "should pursue" not in text.lower()
    assert r"\boldsymbol\gamma" not in text
    assert r"\mathbf g_u" in text
    assert unwrap_markdown(text) == text


def test_canonical_historical_local_links_resolve() -> None:
    text = CANONICAL_RESULTS.read_text(encoding="utf-8")
    broken: list[str] = []
    for raw_target in re.findall(r"\]\(([^)]+)\)", text):
        target = raw_target.strip().strip("<>")
        if not target or target.startswith(("#", "mailto:")) or "://" in target:
            continue
        path_part = target.split("#", 1)[0]
        if not (CANONICAL_RESULTS.parent / path_part).exists():
            broken.append(target)

    assert broken == []
