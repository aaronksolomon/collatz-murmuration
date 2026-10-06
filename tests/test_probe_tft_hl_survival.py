from tools.probe_tft_hl_survival import TargetSearch


def chain_engine() -> TargetSearch:
    return TargetSearch(
        weights=(1, 2),
        down_masks=(0b01, 0b11),
        up_masks=(0b11, 0b10),
    )


def test_missing_chain_mass_first_fires_reconstructively() -> None:
    search = chain_engine()

    assert not search.certify(2, 0, search.full_mask, 0, floor=1)
    assert search.certify(2, 0, search.full_mask, 1, floor=1)
    assert not search.certify(2, 0, search.full_mask, 1, floor=2)
    assert search.policy(2, 0, search.full_mask, 1, floor=1) is not None


def test_occupied_chain_mass_survives_every_available_depth() -> None:
    search = chain_engine()

    for depth in range(5):
        assert not search.certify(1, 0, search.full_mask, depth, floor=1)
        decision = search.memo[(1, 1, 0, search.full_mask, depth)]
        assert decision.chosen_cell is None


def test_filter_slacks_reflect_the_ideal_hull() -> None:
    search = chain_engine()

    assert search.slacks(2, 0, search.full_mask) == (1, 2)
    positive, negative = search.children(0, search.full_mask, 1)
    assert positive == (0b11, 0b11)
    assert negative == (0, 0b01)
    assert search.slacks(2, *positive) == (1, -1)
    assert search.slacks(2, *negative) == (-1, 2)
