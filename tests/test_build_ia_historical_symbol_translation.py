from __future__ import annotations

import csv
import re
from collections import Counter
from pathlib import Path

from tools.build_ia_historical_symbol_translation import (
    ADMITTED_OUTCOMES,
    ARCHIVE_OUTCOME,
    build_rows,
    csv_rows,
    render_csv,
    render_markdown,
)

ROOT = Path(__file__).resolve().parents[1]
IA_ROOT = ROOT / "docs" / "research" / "integer-admissibility"
WORKSPACE = IA_ROOT / "canonical-results-consolidation"
CLASSIFICATION = WORKSPACE / "reference/canonical-historical-classification.csv"
CSV_OUTPUT = WORKSPACE / "reference/canonical-historical-symbol-translation.csv"
MARKDOWN_OUTPUT = WORKSPACE / "reference/canonical-historical-symbol-translation.md"
GLOSSARY = IA_ROOT / "reference/ia-canonical-symbol-glossary.md"


def _rows():
    return build_rows(csv_rows(CLASSIFICATION))


def test_audit_covers_all_phase_c_rows_and_exact_admission_boundary() -> None:
    rows = _rows()
    admitted = [row for row in rows if row.admitted == "yes"]
    archive_only = [row for row in rows if row.admitted == "no"]

    assert len(rows) == 60
    assert len({row.source_result for row in rows}) == 60
    assert len(admitted) == 56
    assert len(archive_only) == 4
    assert {row.source_result for row in archive_only} == {
        "L0.4",
        "L2-R5",
        "L2-R16",
        "L2-R18",
    }
    assert all(row.rt_re_outcome == ARCHIVE_OUTCOME for row in archive_only)


def test_every_admitted_statement_has_complete_typed_symbol_fields() -> None:
    admitted = [row for row in _rows() if row.admitted == "yes"]
    typed_fields = (
        "source_lexical_core",
        "rooting_and_order",
        "ambient_type",
        "orientation_and_endpoints",
        "legality_and_positivity",
        "finite_population",
        "exact_scope",
        "rt_re_connector",
        "translation_proof",
        "projection_loss",
        "glossary_action",
    )

    assert all(all(getattr(row, field).strip() for field in typed_fields) for row in admitted)
    assert all(row.rt_re_outcome in ADMITTED_OUTCOMES for row in admitted)


def test_phase_d_makes_no_unproved_equivalence_or_corollary_claim() -> None:
    admitted = [row for row in _rows() if row.admitted == "yes"]
    outcomes = Counter(row.rt_re_outcome for row in admitted)

    assert outcomes == {
        "retained source-form companion": 34,
        "no lossless translation": 22,
    }
    assert outcomes["exact equivalent realization"] == 0
    assert outcomes["proved corollary"] == 0
    assert all("No equivalence or corollary is claimed" in row.translation_proof for row in admitted)


def test_finite_claims_retain_explicit_population_fields() -> None:
    rows = {row.source_result: row for row in _rows()}

    for code in ("CBR-C2", "CRF-C1", "CRF-C2", "CBR-C1", "SP-R29"):
        assert "Not a finite-population claim" not in rows[code].finite_population
    assert "5,874" in rows["CBR-C2"].finite_population
    assert "2<=n<=12" in rows["CRF-C1"].finite_population
    assert "2<=n<=18" in rows["CRF-C2"].finite_population
    assert "3<=n<=22" in rows["CBR-C1"].finite_population
    assert "19 declared" in rows["SP-R29"].finite_population


def test_generated_phase_d_outputs_match_tracked_files() -> None:
    rows = _rows()

    assert render_csv(rows) == CSV_OUTPUT.read_text(encoding="utf-8")
    assert render_markdown(rows) == MARKDOWN_OUTPUT.read_text(encoding="utf-8")
    assert len(list(csv.DictReader(render_csv(rows).splitlines()))) == 60


def test_phase_c_formalism_axis_matches_phase_d_outcomes() -> None:
    classification = {row["source_result"]: row for row in csv_rows(CLASSIFICATION)}

    for row in _rows():
        phase_c_relation = classification[row.source_result]["formalism_relation"]
        expected = row.rt_re_outcome if row.admitted == "yes" else "not applicable"
        assert phase_c_relation == expected


def test_completed_glossary_links_phase_d_audit_and_companion_symbols() -> None:
    text = GLOSSARY.read_text(encoding="utf-8")

    assert "canonical-historical-symbol-translation.md" in text
    assert "## Historical Companion Symbol Boundary" in text
    for symbol in (
        r"\operatorname{Cyl}(W)",
        r"\Xi(U,V)",
        r"\Omega(U,V)",
        r"\Pi_p",
        r"\tau_p",
        r"\eta_m^{\pm}",
    ):
        assert symbol in text
    assert "full historical-family symbol audit remains Phase D" not in text


def test_phase_d_markdown_local_links_resolve() -> None:
    text = MARKDOWN_OUTPUT.read_text(encoding="utf-8")
    broken: list[str] = []
    for raw_target in re.findall(r"\]\(([^)]+)\)", text):
        target = raw_target.strip().strip("<>")
        if not target or target.startswith(("#", "mailto:")) or "://" in target:
            continue
        path_part = target.split("#", 1)[0]
        if not (MARKDOWN_OUTPUT.parent / path_part).exists():
            broken.append(target)

    assert broken == []
