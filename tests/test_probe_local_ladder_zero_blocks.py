"""Tests for zero-return block compression probe."""

import io

from tools.probe_local_ladder_zero_blocks import (
    audit_necklace,
    probe_row,
)


def test_zero_block_identity_small_witness() -> None:
    audit = audit_necklace((0, 1, 1, 2, 1, 1))

    assert audit.identity_ok is True
    assert audit.gsum == audit.sum_c
    assert audit.gsum == 1612
    assert audit.zero_returns == (0, 1, 2, 6)
    assert [block.c_value for block in audit.blocks] == [0, -324, 1936]


def test_negative_block_does_not_imply_global_failure() -> None:
    audit = audit_necklace((0, 1, 1, 2, 1, 1))

    assert audit.n_negative_c == 1
    assert audit.min_c < 0
    assert audit.min_prefix_c < 0
    assert audit.gsum > 0


def test_shifted_zero_return_pair_diagnostics() -> None:
    audit = audit_necklace((0, 1, 1, 2, 1, 1))

    assert [pair.d_value for pair in audit.shifted_pairs] == [1612, 428, -460]
    assert [pair.a_q_drop for pair in audit.shifted_pairs] == [0, 592, 1036]
    assert [pair.a_r_raise for pair in audit.shifted_pairs] == [0, 296, 518]
    assert audit.plateau_shift_violations == 0
    assert audit.candidate_a_matches == 0
    assert audit.candidate_b_matches == 1


def test_probe_row_streams_progress() -> None:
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
    assert all(audit.identity_ok for audit in audits)
