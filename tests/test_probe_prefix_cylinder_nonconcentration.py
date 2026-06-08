from collections import Counter

from tools.probe_prefix_cylinder_nonconcentration import (
    PrefixRecord,
    compare_cylinders,
    prefix_counts,
)


def record(prefix: tuple[int, ...], *, floor: float = 0.1, loss: float = 3.0) -> PrefixRecord:
    return PrefixRecord(
        floor_ratio=floor,
        weighted_loss_bits=loss,
        prefixes={len(prefix): prefix},
    )


def test_prefix_counts_respects_selector() -> None:
    records = (
        record((1, 0), floor=0.2),
        record((1, 0), floor=0.05),
        record((0, 1), floor=0.2),
    )

    counts = prefix_counts(records, depth=2, selector=lambda item: item.floor_ratio >= 0.1)

    assert counts == Counter({(1, 0): 1, (0, 1): 1})


def test_compare_cylinders_reports_integer_lift() -> None:
    integer_records = (
        record((1, 0)),
        record((1, 0)),
        record((1, 0)),
        record((0, 1)),
    )
    symbolic_records = (
        record((1, 0)),
        record((0, 1)),
        record((0, 1)),
        record((0, 1)),
    )

    lifts = compare_cylinders(
        integer_records=integer_records,
        symbolic_records=symbolic_records,
        depths=(2,),
        selectors=(("all", lambda _item: True),),
        min_integer_count=1,
        top=1,
    )

    assert len(lifts) == 1
    assert lifts[0].prefix == (1, 0)
    assert lifts[0].lift == 3.0
