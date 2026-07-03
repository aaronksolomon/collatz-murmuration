"""Tests for the D.4 `h = b - p` ledger probe."""

from tools.probe_abc_layer1_d4_h_ledger import build_h_ledger, parse_rows_spec


def test_parse_rows_spec_accepts_n_u_pairs() -> None:
    assert parse_rows_spec("65:41,149:94") == ((65, 41), (149, 94))


def test_build_h_ledger_recovers_expected_small_row_interval() -> None:
    ledger_rows, summary_rows = build_h_ledger(
        row_pairs=((65, 41),),
        progress_every=0,
    )

    assert len(summary_rows) == 1
    summary = summary_rows[0]
    assert summary["active_phase"] == 21
    assert summary["target_cylinder_flag"] == 1
    assert summary["negative_h_start"] == 0
    assert summary["negative_h_end"] == 6
    assert summary["negative_h_contiguous_flag"] == 1
    assert summary["negative_h_values"] == "[0,1,2,3,4,5,6]"
    assert len(ledger_rows) == 7
