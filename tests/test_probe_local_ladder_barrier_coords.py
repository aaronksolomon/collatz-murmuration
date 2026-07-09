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

    assert audit.zero_returns == (0, 1, 2, 6)
    assert audit.n_negative_blocks == 1
    assert [round(block.normalized_c, 12) for block in audit.blocks] == [
        0.0,
        -1.0,
        round(8.74485596707819, 12),
    ]
    assert audit.margin > 0


def test_transport_inequality_holds_on_negative_block_witness() -> None:
    audit = audit_necklace((0, 1, 1, 2, 1, 1))

    assert audit.transport_failures == 0
    assert audit.min_transport_margin is not None
    assert audit.min_transport_margin > 0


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
