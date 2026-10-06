from tools.probe_tft_hl_depth2 import interval_contains
from tools.probe_tft_hl_depth3 import FamilyRecurrence


def test_chain_requires_reconstruction_for_its_only_hole() -> None:
    engine = FamilyRecurrence(
        weights=(1, 2),
        down_masks=(0b01, 0b11),
        up_masks=(0b11, 0b10),
    )

    depth_one = engine.family(0, engine.full_mask, 1)

    assert depth_one.q1 == ((2, 2),)
    assert depth_one.q2 == ()
    assert engine.policy(2, 0, engine.full_mask, 1, floor=1) is not None
    assert engine.policy(2, 0, engine.full_mask, 1, floor=2) is None


def test_retained_floor_and_depth_monotonicity() -> None:
    engine = FamilyRecurrence(
        weights=(1, 3, 8),
        down_masks=(0b001, 0b010, 0b111),
        up_masks=(0b101, 0b110, 0b100),
    )

    previous_q1: set[int] = set()
    previous_q2: set[int] = set()
    for depth in range(4):
        family = engine.family(0, engine.full_mask, depth)
        q1 = {phase for phase in range(engine.total_mass + 1) if interval_contains(list(family.q1), phase)}
        q2 = {phase for phase in range(engine.total_mass + 1) if interval_contains(list(family.q2), phase)}
        assert q2 <= q1
        assert previous_q1 <= q1
        assert previous_q2 <= q2
        previous_q1 = q1
        previous_q2 = q2


def test_children_are_strict_consistent_intervals() -> None:
    engine = FamilyRecurrence(
        weights=(1, 2),
        down_masks=(0b01, 0b11),
        up_masks=(0b11, 0b10),
    )

    positive, negative = engine.children(0, engine.full_mask, 0)

    assert positive == (0b01, 0b11)
    assert negative == (0, 0)
