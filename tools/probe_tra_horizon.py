"""Conditioned numerator bounds and bounded canonical availability preflight."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import BASE, Run, check_equal
from tools.probe_tra_hidden import pinned_json, trajectory


def residual_ok(terminal: int, current: int, length: int, weight: int) -> bool:
    if not 0 <= weight <= length:
        return False
    low = 3**weight - 2**weight
    return low <= 2**length * terminal - 3**weight * current <= 2 ** (length - weight) * low


def scan(initial: int, n: int, u: int, upper: int, critical: bool = True) -> dict:
    if initial < 1 or not 0 < u < n or 2**n - 3**u <= 1:
        raise ValueError("positive coprime-row candidate required")
    threshold = n + u - ((2**n - 3**u).bit_length() - 1)
    value, ones, bits = initial, 0, ""
    states, seen = [initial], {initial}
    for step in range(n + 1):
        failures = []
        if not 1 <= value <= upper:
            failures.append("window")
        if not 0 <= u - ones <= n - step:
            failures.append("weight")
        elif not residual_ok(initial, value, n - step, u - ones):
            failures.append("envelope")
        if step and value in seen and not (step == n and value == initial):
            failures.append("repeat")
        if failures or (critical and step + ones >= threshold) or step == n:
            return {
                "initial": initial,
                "step": step,
                "ones": ones,
                "bits": bits,
                "states": states,
                "failures": failures,
                "status": failures[0] if failures else "critical" if step < n else "cycle",
            }
        seen.add(value)
        bit = value % 2
        bits += str(bit)
        ones += bit
        value = (3 * value + 1) // 2 if bit else value // 2
        states.append(value)
    raise ArithmeticError("unreachable")


def arithmetic_panel() -> list[tuple[int, int]]:
    panel = []
    for lower, upper in [(29, 50), (51, 100), (101, 200), (201, 500), (501, 1000)]:
        candidates = []
        for n in range(lower, upper + 1):
            eligible = [u for u in range(n // 2 + 1, n) if math.gcd(n, u) == 1 and 2**n - 3**u > 1]
            if eligible:
                u = max(eligible)
                candidates.append((Fraction(2**n - 3**u, 2**n), n, u))
        panel.extend((n, u) for _, n, u in sorted(candidates)[:3])
    return panel


def canonical_ceiling(n: int, u: int) -> int:
    z = n - u
    rho = sum(2 ** (t + t * z // u) * 3 ** (u - 1 - t) for t in range(u))
    return rho // (2**n - 3**u)


def main() -> int:  # noqa: C901
    run = Run("TRA-horizon-01", 120, 64 * 1024**2)
    out = run.open("candidates.jsonl")
    control = csv.writer(run.open("controls.csv"))
    control.writerow(["n", "carrier", "proper", "x", "y", "depth", "failure"])
    rows = csv.writer(run.open("rows.csv"))
    rows.writerow(["n", "u", "ceiling", "tested", "complete_pool", "critical", "max_depth", "counts"])
    try:
        run.tick(True)
        preg = Path(
            "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-horizon-01.md"
        )
        for path in [Path(__file__), preg]:
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        source = pinned_json(
            run,
            BASE / "TRA-root-01-witnesses.jsonl",
            "a76396cab98f1c3937cc9641b8e5845bb4d38fe938f7bf49af560563af9a036a",
        )
        depths = Counter()
        for record in source:
            if not record["states"]["retained"]:
                continue
            n, u, _ = record["row"]
            x = record["states"]["prefix"]["prefix_progression"]["first"]
            y = trajectory(x, record["prefix"])[-1]
            length, weight, value, ones = n - record["k"], u - record["A"], y, 0
            for depth in range(length + 1):
                failure = "weight" if not 0 <= weight - ones <= length - depth else "envelope"
                if not residual_ok(x, value, length - depth, weight - ones):
                    control.writerow([n, record["carrier"], int(record["proper"]), x, y, depth, failure])
                    if record["proper"]:
                        depths[depth] += 1
                    break
                if depth == length:
                    raise ArithmeticError("unexpected closure control")
                bit = value % 2
                ones += bit
                value = (3 * value + 1) // 2 if bit else value // 2
            run.tick()
        run.emit({"kind": "controls_complete", "proper_depths": dict(depths)})
        del source
        panel = arithmetic_panel()
        run.emit(
            {
                "kind": "arithmetic_panel",
                "rows": panel,
                "determinant_type": "unknown",
                "actual_cycle_window": "unassessed",
            }
        )
        for n, u in panel:
            ceiling = canonical_ceiling(n, u)
            limit = min(ceiling, 2500)
            upper = 2 ** (n - u) * (3**u - 2**u) // (2**n - 3**u)
            counts, maximum = Counter(), 0
            run.state.update(phase="canonical_preflight", n=n, u=u, ceiling=ceiling, tested=0)
            for initial in range(1, limit + 1):
                result = scan(initial, n, u, upper)
                if result["status"] == "cycle":
                    raise ArithmeticError("unexpected cycle candidate")
                maximum = max(maximum, result["step"])
                counts[result["status"]] += 1
                out.write(json.dumps({"n": n, "u": u, "V": upper, **result}) + "\n")
                run.state.update(tested=initial, counts=dict(counts), max_depth=maximum)
                run.state["queries"] += 1
                run.tick()
            rows.writerow(
                [n, u, ceiling, limit, int(ceiling == limit), counts["critical"], maximum, json.dumps(counts)]
            )
            run.emit(
                {
                    "kind": "row_complete",
                    "n": n,
                    "u": u,
                    "ceiling": ceiling,
                    "tested": limit,
                    "complete_pool": ceiling == limit,
                    "max_depth": maximum,
                    "counts": dict(counts),
                }
            )
            run.tick(True)
        check_equal(len(panel), 15, "arithmetic panel size")
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
