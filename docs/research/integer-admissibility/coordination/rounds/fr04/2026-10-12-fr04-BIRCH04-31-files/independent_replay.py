"""Independent FR04 finite odd-to-odd trace checker; no empirical search.

Candidate coordination helper, not canonical library code. A saved trace is a
complete root-indexed odd prefix, never proof of an original ARR selection.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Mapping

ROW_U = 137_528_045_312
ROW_Z = 80_448_749_305
ROOT_LO = (1 << 71) + 3
ROOT_HI = 1 << 75
STATE_MIN = 1 << 71
MAX_STEPS = 20_000
MAX_BITS = 512
S129_J = frozenset((2, 5, 8, 10, 13, 16, 18, 21, 24, 27, 29, 32, 35, 37, 40, 43))


class TraceError(ValueError):
    """Invalid observation encoding or wrong claimed Collatz transition."""


def exact_integer(value: Any, name: str) -> int:
    """Decode decimal JSON text or Python integer, never floats or booleans."""
    if type(value) is int:
        return value
    if isinstance(value, str) and value and value.isascii():
        digits = value.lstrip("-")
        if digits.isdecimal() and (value[0] != "-" or len(value) > 1):
            return int(value)
    raise TraceError(f"{name} must be a decimal integer, not {type(value).__name__}")


def valuation2(n: int) -> int:
    if n <= 0:
        raise TraceError("v2 input must be strictly positive")
    return (n & -n).bit_length() - 1


def odd_to_odd(x: int) -> tuple[int, int]:
    if x <= 0 or x % 2 == 0:
        raise TraceError("state must be positive and odd")
    numerator = 3 * x + 1
    exponent = valuation2(numerator)
    return numerator >> exponent, exponent


def mechanics(phase: int, exponent_sum: int) -> tuple[int, int, int]:
    if phase < 0 or phase > ROW_U:
        raise TraceError("phase must lie within fixed row")
    if exponent_sum < 0:
        raise TraceError("exponent sum cannot be negative")
    Ut, qt = divmod(phase * ROW_Z, ROW_U)
    return phase + Ut - exponent_sum, qt, Ut


def first_support_from_head(x: int) -> dict[str, Any]:
    """Necessary S129 shift bit, NOT an S129-licensed-root certificate."""
    j = valuation2(7153 * x + 1568693)
    for r in range(1, 29):
        up = (r * ROW_Z) // ROW_U
        um = ((r - 1) * ROW_Z) // ROW_U
        if up != um:
            possible_bit=((r * (ROW_U + ROW_Z)) // ROW_U) - 1
            # Necessary first nonzero canonical bridge step index.
            if possible_bit == j:
                return {"j": j, "necessary_shift_bit": j in S129_J,
                        "expected_first_support": r, "license": "UNOBSERVED"}
    return {"j": j, "necessary_shift_bit": False,
            "expected_first_support": None, "license": "UNOBSERVED"}


def observed_packets(states: list[int], exponents: list[int],
                     heights: list[int], remainders: list[int]) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Complete local reset words; never infer global ARR source selection."""
    packets: list[dict[str, Any]] = []
    incomplete: list[dict[str, Any]] = []
    n = len(exponents)
    for s in range(1, n):
        if exponents[s - 1] < 2 or exponents[s] != 1:
            continue
        j = s
        while j < n and exponents[j] == 1:
            j += 1
        if j == n:
            incomplete.append({"s": s, "reason": "run_of_ones_not_terminated"})
            continue
        r = j - s
        p = j
        while j < n and exponents[j] >= 2:
            j += 1
        if j == n:
            incomplete.append({"s": s, "reason": "next_reset_marker_not_observed"})
            continue
        ell = j - p
        if ell == 0:
            raise TraceError("impossible empty positive run")
        Q = sum(exponents[t] - 2 for t in range(p, j))
        E = sum(exponents[t] for t in range(s, j))
        h = heights[s]
        shape = r <= 47 and ell <= 44 and (2 * ell + 5 * Q <= 3 * r + 29)
        packet = {"s": s, "source": str(states[s]), "source_height": h,
                  "source_phase_remainder": remainders[s], "r": r, "ell": ell,
                  "Q": Q, "R": j - s, "E": E, "reset_image_phase": j,
                  "reset_image": str(states[j]), "reset_image_height": heights[j],
                  "observed_incoming54": exponents[s-54:s] if s >= 54 else None,
                  "shape_eligible_only": shape,
                  "cycle_necessary_height_at_source": h >= 0,
                  "dynamic_captured": (E >= h + 75) if h >= 0 else False,
                  "original_ARR_selected": "UNOBSERVED"}
        packets.append(packet)
    return packets, incomplete


def verify_trace(document: Mapping[str, Any], *, max_steps: int = MAX_STEPS,
                 max_bits: int = MAX_BITS) -> dict[str, Any]:
    """Replay *every* saved odd step; report first necessary-cycle failure.

    JSON shape: root, start_phase=0, steps of {t,x,e,next_x}, optional
    declared post-height and post-q, and optional termination/checkpoint.
    All integer states should be decimal strings for JSON interoperability.
    """
    if exact_integer(document.get("start_phase"), "start_phase") != 0:
        raise TraceError("root-indexed trace must start at phase 0 (no rotations)")
    if document.get("claim") in {"cycle", "licensed_root", "original_selected"}:
        raise TraceError("finite trace cannot assert global cycle/license/selection")
    root = exact_integer(document.get("root"), "root")
    if root < 1 or root % 2 == 0:
        raise TraceError("root must be positive odd integer")
    if root.bit_length() > max_bits:
        raise TraceError("root exceeds declared bit ceiling")
    steps = document.get("steps")
    if not isinstance(steps, list) or len(steps) > max_steps:
        raise TraceError("steps must be a bounded complete list")
    if len(steps) >= ROW_U:
        raise TraceError("finite checker is not a full-cycle certification")
    if "checkpoint" in document:
        cp = document["checkpoint"]
        if not isinstance(cp, Mapping) or exact_integer(cp.get("committed_steps"),"checkpoint.committed_steps") != len(steps):
            raise TraceError("checkpoint committed count mismatches persisted steps")
    states = [root]
    exponents: list[int] = []
    exponent_sum = 0
    heights = [0]
    remainders = [0]
    first_bad: dict[str, Any] | None = None
    if not (ROOT_LO <= root < ROOT_HI):
        first_bad = {"phase": 0, "gate": "root_numerical_window"}
    elif root < STATE_MIN:
        first_bad = {"phase": 0, "gate": "cycle_minimum"}

    for i, record in enumerate(steps):
        if not isinstance(record, Mapping):
            raise TraceError(f"step {i} is not an object")
        t = exact_integer(record.get("t"), f"step[{i}].t")
        x = exact_integer(record.get("x"), f"step[{i}].x")
        e = exact_integer(record.get("e"), f"step[{i}].e")
        y = exact_integer(record.get("next_x"), f"step[{i}].next_x")
        if t != i or x != states[-1]:
            raise TraceError(f"step {i}: broken phase/state continuity")
        if x.bit_length() > max_bits or y.bit_length() > max_bits:
            raise TraceError(f"step {i}: state exceeds declared bit ceiling")
        expected_y, expected_e = odd_to_odd(x)
        if (y, e) != (expected_y, expected_e):
            raise TraceError(f"step {i}: odd successor/exponent mismatch")
        exponents.append(e)
        exponent_sum += e
        states.append(y)
        h, q, _ = mechanics(i+1, exponent_sum)
        heights.append(h)
        remainders.append(q)
        if "height_after" in record and exact_integer(record["height_after"],"height_after") != h:
            raise TraceError(f"step {i}: declared post-height mismatch")
        if "q_after" in record and exact_integer(record["q_after"],"q_after") != q:
            raise TraceError(f"step {i}: declared post-phase remainder mismatch")
        if first_bad is None:
            gates: list[str] = []
            if h < 0:
                gates.append("negative_canonical_height")
            if y < STATE_MIN:
                gates.append("cycle_minimum")
            if h >= 0 and not ((1 << h) * root < y < (1 << (h + 1)) * root):
                gates.append("canonical_physical_floor")
            if gates:
                first_bad = {"phase": i + 1, "gates": gates, "L": h, "state": str(y)}
    head = first_support_from_head(root)
    first_actual_support = next((t for t, h in enumerate(heights[1:],1) if h > 0), None)
    head["observed_first_support"] = first_actual_support
    expected_r = head["expected_first_support"]
    if expected_r is not None and len(steps) >= expected_r:
        head["first_support_consistent"] = first_actual_support == expected_r
    else:
        head["first_support_consistent"] = "UNOBSERVED"
    packets, incomplete = observed_packets(states, exponents, heights, remainders)
    status = document.get("termination", {"status": "INTERRUPTED_OR_UNRECORDED"})
    if not isinstance(status, Mapping) or not isinstance(status.get("status"),str):
        raise TraceError("termination must have a status string")
    if status["status"] == "complete_cycle":
        raise TraceError("finite prefix cannot declare a completed full-row cycle")
    return {"verdict": "VALID_ACTUAL_ODD_PREFIX", "root": str(root),
            "observed_odd_steps": len(steps), "ending_phase": len(steps),
            "ending_state": str(states[-1]), "ending_height": heights[-1],
            "ending_q": remainders[-1], "first_cycle_necessary_failure": first_bad,
            "head_necessary": head, "completed_local_packets": packets,
            "incomplete_reset_starts": incomplete,
            "termination_status": status["status"],
            "unobserved_global": ["original_ARR_heavy_selection","licensed_S129_complete_head",
                "full_period_closure", "global_weight_mass", "late_CB10_8m", "occupied_weight_upper"]}


def verify_json(path: str | Path) -> dict[str, Any]:
    with Path(path).open(encoding="utf-8") as f:
        doc = json.load(f)
    if not isinstance(doc, Mapping):
        raise TraceError("trace file must contain a JSON object")
    return verify_trace(doc)


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Independently replay a saved FR04 odd-prefix JSON fixture")
    parser.add_argument("trace", type=Path)
    args = parser.parse_args()
    print(json.dumps(verify_json(args.trace), sort_keys=True, indent=2))
