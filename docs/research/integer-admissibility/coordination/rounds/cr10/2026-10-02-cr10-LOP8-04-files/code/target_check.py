"""Fixed-input common-parent target checks; no sampling or filter enumeration.

Reuse the TRA exact numerator decoder. A retained dyadic lift still needs
canonical legality, containment and exact cell-mass replay. This is an
engineering adapter, not a new decoder or an integer-cycle existence test.
Run from the repository root with PYTHONPATH=. and an explicit input JSON.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from collatz.mcc import Ideal, Row, contained
from tools.probe_tra_dense import decode_lift

MAX_LENGTH = 256
MAX_TARGETS = 16


def checked_integer(value: object, name: str) -> int:
    """Require JSON integers; reject bools and lossy numeric coercions."""
    if type(value) is not int:
        raise ValueError(f"{name} must be an integer")
    return value


def checked_profile(row: Row, value: object) -> Ideal:
    if not isinstance(value, list):
        raise ValueError("L must be a list of integer heights")
    return Ideal(row, tuple(checked_integer(h, "height") for h in value))


def checked_context(parent: Ideal, core_child: Ideal | None) -> None:
    if parent.row.n > MAX_LENGTH:
        raise ValueError(f"Explicit parent checker supports n <= {MAX_LENGTH}")
    if core_child is not None and not contained(core_child, parent):
        raise ValueError("Core complement must be a legal child of the same parent")


def check_target(parent: Ideal, target: int, core_child: Ideal | None = None) -> dict[str, Any]:
    """Decide one exact mass on a supplied full parent, optionally above a core.

    core_child encodes the complement of the required removed core. All target
    filters checked in a packet must contain that same core. Passing says
    nothing about why the original problem would force the supplied data.
    """
    checked_integer(target, "target mass")
    checked_context(parent, core_child)
    row = parent.row
    record: dict[str, Any] = {
        "target_mass": target,
        "exists": False,
        "proper": False,
        "contains_required_core": None,
    }
    if target < 0 or target > parent.mass:
        return {**record, "status": "outside_mass_range"}

    target_rho = parent.rho + 4 * target
    decoded = decode_lift(target_rho, row.n, row.u)
    record.update(
        requested_rho=target_rho,
        decoded_word=decoded.word,
        decoded_weight=decoded.weight,
        decoded_rho=decoded.numerator,
        dyadic_residue=decoded.dyadic_residue,
    )
    if decoded.weight != row.u:
        return {**record, "status": "wrong_weight"}
    if decoded.numerator != target_rho:
        return {**record, "status": "dyadic_alias"}

    positions = [j for j, bit in enumerate(decoded.word) if bit == "1"]
    heights = tuple(t + row.U[t] - j for t, j in enumerate(positions)) + (0,)
    record["child_L"] = list(heights)
    try:
        child = Ideal(row, heights)
    except ValueError:
        return {**record, "status": "noncanonical_child"}
    if child.word != decoded.word or child.rho != target_rho:
        raise ArithmeticError("Independent profile and decoded numerator disagree")
    if not contained(child, parent):
        return {**record, "status": "outside_parent"}

    removed = parent.gaps - child.gaps
    cell_sum = sum(c.mass for c in parent.cells if c.gap in removed)
    if parent.mass - child.mass != target or cell_sum != target:
        raise ArithmeticError("Exact profile and removed-cell masses disagree")
    proper = bool(child.cells) and child != parent
    contains_core = core_child is None or contained(child, core_child)
    record.update(
        exists=True,
        proper=proper,
        contains_required_core=contains_core,
        removed_gaps=sorted(removed),
        removed_cells=len(removed),
        cell_mass_sum=cell_sum,
        child_phase=child.phase,
        neutral=target % row.D == 0,
    )
    status = "exact_filter" if proper else "empty_filter" if child == parent else "full_filter"
    if not contains_core:
        status = "missing_required_core"
    return {**record, "status": status}


def check_packet(packet: dict[str, Any]) -> dict[str, Any]:
    """Check an explicit parent with simultaneous independent target demands."""
    n = checked_integer(packet.get("n"), "n")
    u = checked_integer(packet.get("u"), "u")
    if not 1 <= n <= MAX_LENGTH:
        raise ValueError(f"Require 1 <= n <= {MAX_LENGTH}")
    row = Row(n, u)
    parent = checked_profile(row, packet.get("parent_L"))
    targets = packet.get("targets")
    if not isinstance(targets, list) or not 1 <= len(targets) <= MAX_TARGETS:
        raise ValueError(f"Supply 1..{MAX_TARGETS} explicitly named targets")
    core_child = None
    if "core_child_L" in packet:
        core_child = checked_profile(row, packet["core_child_L"])
        if not contained(core_child, parent):
            raise ValueError("Core complement must be contained in parent")
    names: set[str] = set()
    records = []
    for item in targets:
        if not isinstance(item, dict):
            raise ValueError("Each target must be a named mass object")
        label = item.get("label")
        if not isinstance(label, str) or not label or label in names:
            raise ValueError("Target labels must be distinct nonempty strings")
        names.add(label)
        records.append({"label": label, **check_target(parent, item.get("mass"), core_child)})
    jointly_realized = all(r["exists"] and r["proper"] and r["contains_required_core"] for r in records)
    union = sorted({g for r in records if r["exists"] for g in r["removed_gaps"]})
    return {
        "status": "checked_explicit_input",
        "n": n,
        "u": u,
        "D": row.D,
        "criticality": {"numerator": row.D, "denominator": 3**u},
        "parent_L": list(parent.L),
        "parent_word": parent.word,
        "parent_rho": parent.rho,
        "parent_phase": parent.phase,
        "parent_is_zero": parent.phase == 0,
        "parent_mass": parent.mass,
        "parent_exposure": parent.exposure,
        "required_core_mass": None if core_child is None else parent.mass - core_child.mass,
        "targets": records,
        "joint_proper_filter_realization": jointly_realized,
        "union_mass": sum(c.mass for c in parent.cells if c.gap in union) if jointly_realized else None,
        "scope": "Exact supplied-parent filter targets only; no actual-return, minimality, or population claim",
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    packet = json.loads(args.input.read_text())
    if not isinstance(packet, dict):
        raise ValueError("Input must contain one explicit parent packet")
    result = check_packet(packet)
    with args.output.open("x") as stream:
        json.dump(result, stream, indent=2, sort_keys=True)
        stream.write("\n")
    print(json.dumps({"status": result["status"], "output": str(args.output)}), flush=True)


if __name__ == "__main__":
    main()
