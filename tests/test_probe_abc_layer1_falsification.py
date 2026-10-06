"""Tests for the fast ABC Layer 1 falsification wrapper."""

from fractions import Fraction

from tools.probe_abc_layer1_falsification import (
    attach_delta_metadata,
    build_boundary_delta_summaries,
    build_delta_summary_rows,
    build_targeted_sample_rows,
    choose_targeted_entrances,
    flag_falsification_rows,
)


def test_build_boundary_delta_summaries_tracks_boundary_offsets() -> None:
    rows = build_boundary_delta_summaries(
        min_n=8,
        max_n=8,
        n_step=1,
        delta_list=(0, 1, 2),
    )

    assert [(int(row["n"]), int(row["u"])) for row in rows] == [(8, 5), (8, 4), (8, 3)]


def test_flag_falsification_rows_catches_expected_pattern_failures() -> None:
    rows = attach_delta_metadata(
        rows=[
            {
                "n": 8,
                "u": 5,
                "active_cell_count": 3,
                "harmful_middle_nonempty_count": 0,
            },
            {
                "n": 8,
                "u": 4,
                "active_cell_count": 0,
                "harmful_middle_nonempty_count": 0,
            },
            {
                "n": 16,
                "u": 6,
                "active_cell_count": 1,
                "harmful_middle_nonempty_count": 0,
            },
            {
                "n": 16,
                "u": 10,
                "active_cell_count": 2,
                "harmful_middle_nonempty_count": 1,
            },
        ]
    )

    flagged = flag_falsification_rows(
        rows=rows,
        expect_active_deltas={0},
        expect_quiet_deltas={4},
        forbid_harmful_middle=True,
    )

    flagged_keys = {(int(row["n"]), int(row["delta"])) for row in flagged}
    assert (8, 1) not in flagged_keys
    assert (16, 4) in flagged_keys
    assert (16, 0) in flagged_keys
    assert any("harmful-middle-sampled" in str(row["flag_reasons"]) for row in flagged)


def test_build_delta_summary_rows_counts_flagged_rows() -> None:
    rows = [
        {"n": 8, "u": 5, "delta": 0, "active_cell_count": 3, "harmful_middle_nonempty_count": 0},
        {"n": 16, "u": 10, "delta": 0, "active_cell_count": 2, "harmful_middle_nonempty_count": 1},
        {"n": 16, "u": 6, "delta": 4, "active_cell_count": 1, "harmful_middle_nonempty_count": 0},
    ]
    flagged = [
        {"n": 16, "u": 10, "delta": 0},
        {"n": 16, "u": 6, "delta": 4},
    ]

    summary = build_delta_summary_rows(rows=rows, flagged=flagged)

    assert summary == [
        {
            "delta": 0,
            "row_count": 2,
            "active_row_count": 2,
            "harmful_row_count": 1,
            "min_active_cell_count": 2,
            "max_active_cell_count": 3,
            "flagged_row_count": 1,
        },
        {
            "delta": 4,
            "row_count": 1,
            "active_row_count": 1,
            "harmful_row_count": 0,
            "min_active_cell_count": 1,
            "max_active_cell_count": 1,
            "flagged_row_count": 1,
        },
    ]


def test_choose_targeted_entrances_prioritizes_floor_geometry() -> None:
    entrances = choose_targeted_entrances(
        n=100,
        p_star=17,
        m=83,
        sample_count=6,
    )

    assert entrances == (0, 17, 16, 18, 83, 82)


def test_build_targeted_sample_rows_marks_expected_quiet_violation() -> None:
    summaries = build_boundary_delta_summaries(
        min_n=8,
        max_n=8,
        n_step=1,
        delta_list=(0, 1),
    )

    rows = build_targeted_sample_rows(
        catalog_items=summaries,
        centered_gate=Fraction(10, 1),
        floor_gate=Fraction(3, 20),
        sample_count=3,
        minimizer_sample_count=2,
        expect_active_deltas={0},
        expect_quiet_deltas={1},
        forbid_harmful_middle=True,
    )

    d0 = next(row for row in rows if int(row["delta"]) == 0)
    d1 = next(row for row in rows if int(row["delta"]) == 1)

    assert d0["sample_mode"] == "targeted"
    assert int(d0["sampled_entrance_count"]) >= 1
    assert d1["sampled_cn_status"] in {
        "sampled-no-harmful-middle",
        "no-active-cells-sampled",
        "sampled-harmful-middle",
    }
