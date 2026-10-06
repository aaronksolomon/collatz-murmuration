"""Tests for the cheap local D.4 continuation."""

from tools.probe_abc_layer1_d4_local_h_window import parse_rows_spec


def test_parse_rows_spec_reads_pairs() -> None:
    assert parse_rows_spec("4701:2966,19457:12276") == ((4701, 2966), (19457, 12276))
