"""Tests for the cheap D.5 Delta-boundary slack probe."""

from tools.probe_abc_layer1_d5_delta_slack import build_summary_rows, parse_int_list


def test_parse_int_list_reads_positive_values() -> None:
    assert parse_int_list("4,8,12") == (4, 8, 12)


def test_build_summary_rows_groups_by_delta() -> None:
    rows = [
        {
            "delta": 0,
            "active_sample_flag": 1,
            "harmful_sample_flag": 0,
            "layer0_negative_slack_flag": 1,
            "epsilon_direct": "0.1",
            "layer0_slack": "-0.1",
        },
        {
            "delta": 0,
            "active_sample_flag": 1,
            "harmful_sample_flag": 0,
            "layer0_negative_slack_flag": 1,
            "epsilon_direct": "0.2",
            "layer0_slack": "-0.2",
        },
        {
            "delta": 1,
            "active_sample_flag": 0,
            "harmful_sample_flag": 0,
            "layer0_negative_slack_flag": 1,
            "epsilon_direct": "1.7",
            "layer0_slack": "-1.7",
        },
    ]

    summary = build_summary_rows(rows)

    assert summary == [
        {
            "delta": 0,
            "row_count": 2,
            "active_row_count": 2,
            "harmful_row_count": 0,
            "negative_slack_row_count": 2,
            "min_epsilon": 0.1,
            "max_epsilon": 0.2,
            "min_layer0_slack": -0.2,
            "max_layer0_slack": -0.1,
        },
        {
            "delta": 1,
            "row_count": 1,
            "active_row_count": 0,
            "harmful_row_count": 0,
            "negative_slack_row_count": 1,
            "min_epsilon": 1.7,
            "max_epsilon": 1.7,
            "min_layer0_slack": -1.7,
            "max_layer0_slack": -1.7,
        },
    ]
