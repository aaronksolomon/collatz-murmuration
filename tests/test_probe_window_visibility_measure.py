from tools.probe_window_visibility_measure import (
    build_summaries,
    count_residue_lifts,
    visibility_count,
    visibility_lower_bound,
)


def test_count_residue_lifts_uses_half_open_interval() -> None:
    assert count_residue_lifts(residue=1, modulus=4, lower=1, upper=17) == 4
    assert count_residue_lifts(residue=1, modulus=4, lower=2, upper=17) == 3
    assert count_residue_lifts(residue=1, modulus=4, lower=17, upper=20) == 1


def test_visibility_count_counts_parity_cylinder_lifts_above_floor() -> None:
    word = (1, 0)

    count, lower = visibility_count(
        word,
        start_min=1,
        start_max=17,
        floor_value=1,
    )

    assert lower == 1
    assert count == 4


def test_visibility_lower_bound_tracks_prefix_floor() -> None:
    # For word (1,0), starts are 1 mod 4.  The start 1 stays at floor 1,
    # while floor 2 excludes it and leaves 5, 9, 13 in [1, 17).
    word = (1, 0)

    assert visibility_lower_bound(word, floor_value=2) == 3
    count, _lower = visibility_count(
        word,
        start_min=1,
        start_max=17,
        floor_value=2,
    )
    assert count == 3


def test_build_summaries_reports_visible_and_top_visibility() -> None:
    from tools.probe_window_visibility_measure import VisibilityRecord

    records = (
        VisibilityRecord(1, 0, float("-inf"), 4.0, 0.1, 3.0),
        VisibilityRecord(2, 8, 3.0, 4.0, 0.2, 2.0),
        VisibilityRecord(3, 4, 2.0, 4.0, 0.3, 1.0),
    )

    summaries = build_summaries(
        records,
        floor_thresholds=(0.2,),
        max_losses=(2.0,),
        top_fractions=(0.5,),
    )

    counts = {summary.label: (summary.count, summary.visible) for summary in summaries}
    assert counts["all"] == (3, 2)
    assert counts["visible"] == (2, 2)
    assert counts["top visibility 0.5"] == (2, 2)
    assert counts["smallest lower bound 0.5"] == (2, 1)
    assert counts["floor>=0.2"] == (2, 2)
    assert counts["loss<=2"] == (2, 2)
