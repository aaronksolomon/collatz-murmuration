"""Tests for barrier-coordinate local ladder probe."""

import io

from tools.probe_local_ladder_barrier_coords import (
    audit_necklace,
    probe_row,
)


def test_barrier_identity_matches_exact_g() -> None:
    audit = audit_necklace((0, 1, 1, 2, 1, 1))

    assert audit.exact_g == 1612
    assert abs(audit.barrier_sum - audit.normalized_exact) < 1e-12
    assert abs(audit.margin - audit.normalized_exact) < 1e-12


def test_negative_normalized_block_can_have_positive_global_margin() -> None:
    audit = audit_necklace((0, 1, 1, 2, 1, 1))

    assert audit.is_aperiodic
    assert audit.zero_returns == (0, 1, 2, 6)
    assert audit.n_negative_blocks == 1
    assert [round(block.normalized_c, 12) for block in audit.blocks] == [
        0.0,
        -1.0,
        round(8.74485596707819, 12),
    ]
    assert audit.margin > 0
    assert audit.active_z > 1.5 * audit.debt_w
    assert audit.geo_margin > 0
    assert audit.geo_poly_at_1 == -1
    assert audit.geo_poly_derivative_at_1 == 6
    assert audit.neutral_z == 0
    assert audit.kappa_eff == 2 / 3


def test_pure_geometric_dominance_can_fail_while_barrier_repayment_holds() -> None:
    audit = audit_necklace((0, 2, 0, 2, 0, 2, 0, 2))

    assert not audit.is_aperiodic
    assert audit.zero_returns == (0, 2, 4, 6, 8)
    assert audit.geo_margin < 0
    assert audit.geo_poly_at_1 == -2
    assert audit.geo_poly_derivative_at_1 == -8
    assert audit.active_theta < 2 * audit.debt_w
    assert audit.crude_active_margin > 0
    assert audit.active_z > 1.5 * audit.debt_w
    assert audit.margin > 0
    assert audit.kappa_eff is not None
    assert abs(audit.kappa_eff - 2 / 3) < 1e-12


def test_aperiodic_geometric_dominance_can_need_exponential_weighting() -> None:
    audit = audit_necklace((0, 1, 2, 0, 2, 1, 0, 2))

    assert audit.is_aperiodic
    assert audit.geo_poly_at_1 == -2
    assert audit.geo_poly_derivative_at_1 == -2
    assert audit.geo_margin > 0
    assert audit.crude_active_margin > 0


def test_transport_inequality_holds_on_negative_block_witness() -> None:
    audit = audit_necklace((0, 1, 1, 2, 1, 1))

    assert audit.transport_failures == 0
    assert audit.min_transport_margin is not None
    assert audit.min_transport_margin > 0
    assert audit.sigma_failures == 0
    assert audit.min_sigma is not None
    assert audit.min_sigma > 0
    assert [round(value, 12) for value in audit.c_values] == [
        round(0.07217107217107216, 12),
        round(0.16839916839916838, 12),
    ]
    assert [round(value, 12) for value in audit.sigma_values] == [
        round(1.0549450549450547, 12),
        round(2.4615384615384612, 12),
    ]


def test_barrier_probe_row_streams_progress() -> None:
    output = io.StringIO()
    audits = probe_row(
        4,
        4,
        progress_interval=2,
        heartbeat_seconds=1000.0,
        output=output,
    )

    assert audits
    assert "PROGRESS row=(4,4)" in output.getvalue()
    assert all(audit.abs_error < 1e-12 for audit in audits)
