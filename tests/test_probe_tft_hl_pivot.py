from tools.probe_tft_hl_pivot import all_cell_maxima, boundary_cells, boundary_maxima


def chain_geometry() -> tuple[tuple[int, ...], tuple[int, ...], tuple[int, ...]]:
    return (1, 2), (0b01, 0b11), (0b11, 0b10)


def test_boundary_cells_on_chain_ideals() -> None:
    _, down_masks, up_masks = chain_geometry()

    assert boundary_cells(0, full_mask=0b11, down_masks=down_masks, up_masks=up_masks) == ((), (0,))
    assert boundary_cells(0b01, full_mask=0b11, down_masks=down_masks, up_masks=up_masks) == ((0,), (1,))
    assert boundary_cells(0b11, full_mask=0b11, down_masks=down_masks, up_masks=up_masks) == ((1,), ())


def test_boundary_reduction_matches_all_cells() -> None:
    weights, down_masks, up_masks = chain_geometry()
    ideal = 0b01
    maximal, minimal_complement = boundary_cells(
        ideal,
        full_mask=0b11,
        down_masks=down_masks,
        up_masks=up_masks,
    )

    plus, _ = boundary_maxima(maximal, closure_masks=down_masks, weights=weights, max_depth=2)
    minus, _ = boundary_maxima(minimal_complement, closure_masks=up_masks, weights=weights, max_depth=2)

    assert plus == all_cell_maxima(ideal, closure_masks=down_masks, weights=weights, max_depth=2)
    assert minus == all_cell_maxima(0b10, closure_masks=up_masks, weights=weights, max_depth=2)
    assert plus == (0, 1, 1)
    assert minus == (0, 2, 2)


def test_two_cell_antichain_boundary_maxima() -> None:
    weights = (2, 5)
    closures = (0b01, 0b10)

    maxima, witnesses = boundary_maxima((0, 1), closure_masks=closures, weights=weights, max_depth=3)

    assert maxima == (0, 5, 7, 7)
    assert witnesses[1] == 0b10
    assert witnesses[2] == 0b11
    assert witnesses[3] == 0b11
