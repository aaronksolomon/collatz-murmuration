from tools.probe_tft_hole_landing import (
    CellGap,
    cell_geometry,
    interval_coverage,
    merge_cell_gaps,
    residual_intervals,
)


def test_cell_geometry_partitions_each_small_poset() -> None:
    cells, masses, down_masks, up_masks, incomparable_masks = cell_geometry(u=4, z=3)
    full_mask = (1 << len(cells)) - 1
    assert cells == (1, 2, 5)
    assert len(masses) == len(cells)
    for index in range(len(cells)):
        assert down_masks[index] & up_masks[index] == 1 << index
        assert down_masks[index] | up_masks[index] | incomparable_masks[index] == full_mask
        assert not incomparable_masks[index] & (down_masks[index] | up_masks[index])


def test_residual_intervals_cover_only_internal_missing_values() -> None:
    assert residual_intervals([0, 1, 4, 8], 8) == [(1, 4, 2, 3), (4, 8, 5, 7)]


def test_merge_and_coverage_use_only_proper_gaps() -> None:
    gaps = [
        CellGap(1, 3, 6, 4, 10),
        CellGap(2, 6, 9, 4, 2),
        CellGap(3, 20, 21, 2, 1),
    ]
    merged = merge_cell_gaps(gaps)
    assert merged == [(3, 9, (1, 2), 10)]
    assert interval_coverage(1, 7, merged) == 5
    assert interval_coverage(10, 19, merged) == 0
