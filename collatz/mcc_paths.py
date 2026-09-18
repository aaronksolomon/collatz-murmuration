"""Exact nested legal removals; carry coordinates never replace ideal identity."""

from collections.abc import Sequence

from collatz.mcc import Ideal, Removal, contained, removals


def generators(move: Removal) -> tuple[int, ...]:
    row = move.parent.row
    return tuple(
        c.mass
        for c in move.parent.cells
        if c.gap in move.gaps and c.gap - row.u not in move.gaps and c.gap - row.z not in move.gaps
    )


def next_steps(
    origin: Ideal, current: Ideal, ideals: Sequence[Ideal], *, mode: str = "Single cell", target: Ideal | None = None
) -> tuple[Removal, ...]:
    """All permitted successors in the supplied catalog; no existence inference.

    Threshold steps are inclusion-minimal upper filters at D-e (OAC-R16).
    An optional nonempty target restricts the remaining filter. Termination at
    zero defect is guaranteed only if that target is an existing neutral child.
    """
    if not contained(current, origin):
        raise ValueError("Current ideal must be contained in the origin")
    if target is not None and (not target.cells or not contained(target, current)):
        raise ValueError("Target must be nonempty and contained in the current ideal")
    if mode not in ("Single cell", "Next threshold"):
        raise ValueError("Unknown step mode")
    threshold = origin.row.D - (origin.mass - current.mass) % origin.row.D
    return tuple(
        move
        for move in removals(current, ideals)
        if (target is None or contained(target, move.child))
        and (
            len(move.gaps) == 1
            if mode == "Single cell"
            else move.mass >= threshold and all(move.mass - w < threshold for w in generators(move))
        )
    )


def walk_records(path: Sequence[Ideal]) -> tuple[dict[str, object], ...]:
    if not path:
        raise ValueError("A walk needs an origin")
    origin = path[0]
    records = []
    for step, ideal in enumerate(path):
        crossing = None
        bound = None
        corners = None
        if step:
            move = Removal(path[step - 1], ideal)
            previous_e = (origin.mass - path[step - 1].mass) % origin.row.D
            threshold = origin.row.D - previous_e
            crossing = move.mass >= threshold and all(move.mass - w < threshold for w in generators(move))
            corners = move.corners
            if crossing and corners >= 2:
                advance, new_e = divmod(previous_e + move.mass, origin.row.D)
                bound = (
                    advance == 1
                    and (corners - 1) * new_e < threshold
                    and previous_e + (corners - 1) * new_e + corners * (corners + 1) // 2 <= origin.row.D
                )
        mass = origin.mass - ideal.mass
        carry, defect = divmod(mass, origin.row.D)
        records.append(
            dict(
                step=step,
                word=ideal.word,
                retained_gaps=tuple(sorted(ideal.gaps)),
                removed_mass=mass,
                carry=carry,
                defect=defect,
                neutral_endpoint=step > 0 and defect == 0,
                root=str(ideal.root),
                step_corners=corners,
                minimal_threshold_step=crossing,
                shifted_bound=bound,
            )
        )
    return tuple(records)
