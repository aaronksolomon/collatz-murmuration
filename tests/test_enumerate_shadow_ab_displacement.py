from fractions import Fraction
from io import StringIO

import pytest

from tools.enumerate_shadow_ab_displacement import (
    AuditRow,
    Panel,
    audit_panel,
    exact_shadow_positions,
    max_arc_sigma,
    parse_panel,
    summary_row,
)


def test_exact_shadow_positions_uses_multiplier_not_fractional_log_phase() -> None:
    bits = (1, 0, 0, 1)

    assert exact_shadow_positions(bits, offset=7) == (10,)


def test_max_arc_sigma_matches_direct_single_arc_value() -> None:
    value = max_arc_sigma((1, 0), density=Fraction(1, 2), min_length=2)

    assert value == 0.0


def test_parse_panel_and_summary_preserve_domain() -> None:
    panel = parse_panel("10,6,3,2,2")
    records = (
        AuditRow(1, (7,), (3,), 0.7, 0.3, 0.4, 0.9),
        AuditRow(2, (4,), (3,), 0.4, 0.3, 0.1, 1.3),
    )

    row = summary_row(panel, records, cohort="low", sigma_gate=1.2)

    assert isinstance(panel, Panel)
    assert panel.reference_csv is None
    assert row["records"] == 1
    assert float(row["theta_shadow_median"]) == pytest.approx(0.7)
    assert row["F_0_15_numerator"] == 0


def test_direct_census_does_not_require_historical_reference() -> None:
    panel = Panel(4, 2, 2, 1, 1)

    records = audit_panel(panel, checkpoint_handle=StringIO(), progress_every=0)

    assert {row.start for row in records} == {1, 2, 3}
