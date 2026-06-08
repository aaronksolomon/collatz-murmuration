from tools.probe_two_sided_cylinder_lift import (
    RootedCylinderRecord,
    key_text,
    lift_records,
)


def record(
    incoming: tuple[int, ...],
    prefix: tuple[int, ...],
    *,
    loss: float = 3.0,
) -> RootedCylinderRecord:
    return RootedCylinderRecord(
        prefix=prefix,
        incoming=incoming,
        floor_ratio=0.1,
        weighted_loss_bits=loss,
    )


def test_key_text_formats_joint_key() -> None:
    assert key_text(((0, 1), (1, 0, 1))) == "in=01 -> out=101"


def test_lift_records_compares_joint_cylinders() -> None:
    integer = (
        record((0,), (1, 0)),
        record((0,), (1, 0)),
        record((1,), (1, 0)),
        record((1,), (0, 1)),
    )
    symbolic = (
        record((0,), (1, 0)),
        record((1,), (1, 0)),
        record((1,), (1, 0)),
        record((1,), (0, 1)),
        record((1,), (0, 1)),
    )

    lifts = lift_records(
        integer_records=integer,
        symbolic_records=symbolic,
        selectors=(("all", lambda _record: True),),
        min_integer_count=1,
        top=10,
    )

    joint = next(lift for lift in lifts if lift.key == ((0,), (1, 0)))
    assert joint.side == "joint"
    assert joint.lift > 2.0
