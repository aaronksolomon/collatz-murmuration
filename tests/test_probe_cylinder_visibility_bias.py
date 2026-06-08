from tools.probe_cylinder_visibility_bias import (
    first_residue_lift_at_or_above,
    record_for_oriented_word,
    unroot_word,
    visibility_entry,
)
from tools.probe_weighted_recovery_profiles import rotate


def test_first_residue_lift_at_or_above_tracks_next_class_member() -> None:
    assert first_residue_lift_at_or_above(residue=1, modulus=4, lower=1) == 1
    assert first_residue_lift_at_or_above(residue=1, modulus=4, lower=2) == 5
    assert first_residue_lift_at_or_above(residue=3, modulus=8, lower=20) == 27


def test_visibility_entry_reports_floor_entry_and_interval_count() -> None:
    entry = visibility_entry(
        (1, 0),
        start_min=1,
        start_max=17,
        floor_value=1,
    )

    assert entry.lower_bound == 1
    assert entry.floor_entry == 1
    assert entry.interval_count == 4


def test_unroot_word_places_root_at_offset() -> None:
    rooted = (1, 0, 0, 1)
    observed = unroot_word(rooted, 2)

    assert rotate(observed, 2) == rooted


def test_record_marks_actual_start_when_it_is_first_visible_entry() -> None:
    record = record_for_oriented_word(
        source="case",
        word=(1, 0),
        root_offset=0,
        loss=1.0,
        floor_ratio=0.5,
        start_min=1,
        start_max=17,
        floor_value=1,
        actual_start=1,
    )

    assert record.interval_count == 4
    assert record.entry_matches_actual is True
    assert record.actual_start_bits == 0.0
