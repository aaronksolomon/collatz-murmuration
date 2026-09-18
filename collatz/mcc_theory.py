"""Scoped theorem checks and reference controls for the small-row MCC lab."""

from collections.abc import Sequence

from collatz.mcc import Ideal, Row, _require_complete_catalog, contained


def bottom_obstruction() -> Ideal:
    """OAC-R21: legal nonzero-phase counterexample to retained-bottom completion."""
    return Ideal(Row(13, 8), (0, 0, 1, 1, 2, 2, 2, 3, 0))


def cap_ideal(row: Row, c: int) -> Ideal:
    """TRA-S98 cap; phase injectivity additionally needs cap_certificate()."""
    if type(c) is not int or not 0 <= c <= row.z - 2:
        raise ValueError("Require integer 0 <= c <= z-2")
    return Ideal(row, tuple(max(v - c, 0) for v in row.U[:-1]) + (0,))


def cap_certificate(row: Row, c: int) -> bool:
    cap_ideal(row, c)
    tau = ((c + 1) * row.u + row.z - 1) // row.z
    return 2 ** (tau + c) * row.D > Ideal(row, (0,) * (row.u + 1)).rho


def seam_applicable(row: Row) -> bool:
    """Geometric hypotheses used in the OAC-R13 proof / TRA-S122."""
    return row.u >= 5 and 2 * row.z > row.u and 3 * row.z < 2 * row.u


def audit_catalog(ideals: Sequence[Ideal]) -> tuple[dict[str, object], ...]:
    """Deterministic representation invariants, not a new research search."""
    _require_complete_catalog(ideals)
    row = ideals[0].row
    reference = Ideal(row, (0,) * (row.u + 1))
    checks = {
        "SH: integer mass injectivity": len({i.mass for i in ideals}) == len(ideals),
        "SH: rho0-rho = 4 S": all(reference.rho - i.rho == 4 * i.mass for i in ideals),
        "SH: full-zero equivalence (core / rho)": all((i.phase == 0) == (i.core_residue == 0) for i in ideals),
        "SH: empty ideal is nonzero": reference.phase != 0,
        "SH: phase equality agrees with core equality": (
            len({(i.phase, i.core_residue) for i in ideals})
            == len({i.phase for i in ideals})
            == len({i.core_residue for i in ideals})
        ),
    }
    for c in range(row.z - 1):
        if cap_certificate(row, c):
            phases = [i.phase for i in ideals if contained(i, cap_ideal(row, c))]
            checks[f"TRA-S98: certified cap c={c} phase injectivity"] = len(set(phases)) == len(phases)
    return tuple({"invariant": name, "passed": passed} for name, passed in checks.items())
