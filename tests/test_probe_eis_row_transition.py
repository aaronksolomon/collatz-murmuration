from __future__ import annotations

import math

from tools.probe_eis_row_transition import (
    APStats,
    RowSpec,
    ap_stats,
    centered_residue,
    rotations,
)
from tools.probe_xrs_attainable_defects import enumerate_segment, mechanical_increments


def test_row_spec_has_catalan_necklace_count() -> None:
    row = RowSpec(8, 5)
    assert row.z == 3
    assert row.determinant == 13
    assert row.profiles == 7
    assert row.profiles * row.n == math.comb(row.n, row.u)


def test_centered_residue_is_exact_for_odd_modulus() -> None:
    assert [centered_residue(value, 13) for value in range(13)] == [
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        -6,
        -5,
        -4,
        -3,
        -2,
        -1,
    ]


def test_rotations_preserve_length_and_weight() -> None:
    values = rotations("11010")
    assert len(values) == 5
    assert len(set(values)) == 5
    assert all(len(value) == 5 and value.count("1") == 3 for value in values)


def test_ap_stats_measure_runs_holes_and_inflation() -> None:
    stats = ap_stats((7, 11, 19))
    assert isinstance(stats, APStats)
    assert stats.hull.step == 4
    assert stats.hull.size == 4
    assert stats.run_count == 2
    assert stats.largest_hole == 1
    assert stats.inflation == 4 / 3


def test_ap_stats_singleton_conventions() -> None:
    stats = ap_stats((5,))
    assert stats.hull.step == 0
    assert stats.run_count == 1
    assert stats.largest_hole == 0
    assert stats.inflation == 1


def test_small_canonical_channels_cover_every_rooted_word_once() -> None:
    row = RowSpec(5, 3)
    full = enumerate_segment(
        mechanical_increments(row.u, row.z),
        start_height=0,
        end_height=0,
    )
    rooted = {rotated for value in full.values() for rotated in rotations(value.word)}
    expected = {f"{value:05b}" for value in range(1 << row.n) if value.bit_count() == row.u}
    assert rooted == expected
