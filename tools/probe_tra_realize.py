"""Bounded canonical-prior realization of first-critical candidate states."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import BASE, Root, Run, check_equal, numerator
from tools.probe_tra_hidden import envelope_contains, pinned_json, prehistories, trajectory
from tools.probe_tra_root import root_states


class FrontierCap(Exception):
    """A preserved per-case incomplete inverse search."""


def canonical_prefix(prefix: str, n: int, u: int) -> bool:
    if set(prefix) - {"0", "1"} or len(prefix) > n or not 0 < u < n:
        raise ValueError("invalid canonical prefix domain")
    ones = 0
    for j, bit in enumerate(prefix, 1):
        ones += int(bit)
        if n * ones < u * j:
            return False
    return True


def main() -> int:  # noqa: C901
    run = Run("TRA-realize-02", 120, 64 * 1024**2)
    out = run.open("words.jsonl")
    cases = csv.writer(run.open("cases.csv"))
    cases.writerow(["n", "u", "x", "q", "status", "positive", "canonical", "phases", "window", "hard", "nodes"])
    try:
        run.tick(True)
        preg = Path(
            "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-realize-01.md"
        )
        for path in [Path(__file__), preg]:
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        source = pinned_json(
            run,
            BASE / "TRA-horizon-01-candidates.jsonl",
            "c9e547c4c9daa248f3d9d3195a1222819b401c95cf913867f3edb088d72de096",
        )
        selected = sorted((r for r in source if r["status"] == "critical"), key=lambda r: (-r["n"], r["initial"]))
        check_equal(len(selected), 127, "complete preflight survivor panel")
        totals = Counter()
        for rec in selected:
            n, u, x, q, a, prefix, upper = (rec[k] for k in ["n", "u", "initial", "step", "ones", "bits", "V"])
            origin = {"n": n, "u": u, "x": x, "q": q}
            run.state.update(phase="realization", **origin)
            nodes = 0
            if not canonical_prefix(prefix, n, u):
                cases.writerow([n, u, x, q, "noncanonical_prefix", "", "", "", "", "", 0])
                totals["noncanonical_prefix"] += 1
                run.state["counts"] = dict(totals)
                run.tick(True)
                continue
            length, weight, denominator = n - q, u - a, 2**n - 3**u
            r2 = -pow(3**a, -1, 2**q) * numerator(prefix) % 2**q
            root = Root(prefix + "1" * weight + "0" * (length - weight), q, a, prefix, r2, x % 3**weight)
            states = root_states(root, upper)
            if states["retained"] != 1:
                cases.writerow([n, u, x, q, "multi_or_empty_state", "", "", "", "", "", 0])
                totals["multi_or_empty_state"] += 1
                run.tick(True)
                continue
            check_equal(states["prefix"]["prefix_progression"]["first"], x, "pinned observation")

            def progress(frontier: dict) -> None:
                nonlocal nodes
                nodes += len(frontier["frontier"])
                run.emit({"kind": "frontier", **origin, **frontier})
                run.state["queries"] += len(frontier["frontier"])
                run.tick()
                if len(frontier["frontier"]) > 4000 or nodes > 20_000:
                    run.tick(True)
                    raise FrontierCap

            try:
                positive = prehistories(x, length, weight, progress=progress)
            except FrontierCap:
                cases.writerow([n, u, x, q, "inverse_cap", "", "", "", "", "", nodes])
                totals["inverse_cap"] += 1
                run.state["counts"] = dict(totals)
                run.tick(True)
                continue
            canonical = {h: v for h, v in positive.items() if canonical_prefix(prefix + h, n, u)}
            residues, window = set(), {}
            y = trajectory(x, prefix)[-1]
            for hidden, entrance in canonical.items():
                trace = trajectory(entrance, hidden)
                check_equal(trace[-1], x, "hidden terminal")
                word = prefix + hidden
                rho = numerator(word)
                check_equal(rho - denominator * x, 2**q * 3**weight * (y - entrance), "closure identity")
                residue = rho % denominator
                residues.add(residue)
                valid = max(trace) <= upper
                if valid:
                    window[hidden] = entrance
                out.write(
                    json.dumps(
                        {
                            **origin,
                            "word": word,
                            "entrance": entrance,
                            "states": trace,
                            "canonical_rho_residue": residue,
                            "window": valid,
                        }
                    )
                    + "\n"
                )
                if entrance == y:
                    raise ArithmeticError("closure match requires audit")
                run.tick()
            proper = len(canonical) >= 2 and len(residues) >= 2
            status = "proper" if proper else "nonproper" if canonical else "unrealized"
            hard = proper and bool(window) and envelope_contains(x, y, length, weight, upper)
            cases.writerow(
                [n, u, x, q, status, len(positive), len(canonical), len(residues), len(window), int(hard), nodes]
            )
            totals[status] += 1
            totals["hard"] += int(hard)
            run.state["counts"] = dict(totals)
            run.emit(
                {
                    "kind": "case_complete",
                    **origin,
                    "status": status,
                    "positive": len(positive),
                    "canonical": len(canonical),
                    "window": len(window),
                    "hard": hard,
                }
            )
            run.tick(True)
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
