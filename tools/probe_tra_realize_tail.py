"""Early exact canonical-prior pruning and matched forward controls."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import BASE, Run, check_equal, numerator
from tools.probe_tra_hidden import pinned_json, prehistories, trajectory
from tools.probe_tra_horizon import scan
from tools.probe_tra_realize import FrontierCap, canonical_prefix


def main() -> int:  # noqa: C901
    run = Run("TRA-realize-tail", 120, 64 * 1024**2)
    cases = csv.writer(run.open("cases.csv"))
    cases.writerow(["n", "u", "x", "status", "canonical", "phases", "nodes", "forward_depth", "forward_failure"])
    out = run.open("words.jsonl")
    try:
        run.tick(True)
        preg = Path(
            "docs/research/integer-admissibility/shared-research/tractable-row-atlas/preregistrations/TRA-realize-tail.md"
        )
        for path in [Path(__file__), preg, BASE / "TRA-realize-02-cases.csv", BASE / "TRA-realize-02-words.jsonl"]:
            run.emit({"source": str(path), "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
        records = pinned_json(
            run,
            BASE / "TRA-horizon-01-candidates.jsonl",
            "c9e547c4c9daa248f3d9d3195a1222819b401c95cf913867f3edb088d72de096",
        )
        with (BASE / "TRA-realize-02-cases.csv").open() as handle:
            selected = {
                (int(r["n"]), int(r["x"]))
                for r in csv.DictReader(handle)
                if r["status"] in {"inverse_cap", "nonproper"}
            }
        known = {
            (r["n"], r["x"]): r["word"]
            for r in map(json.loads, (BASE / "TRA-realize-02-words.jsonl").read_text().splitlines())
        }
        check_equal(len(selected), 13, "tail retry panel")
        totals = Counter()
        for rec in records:
            n, u, x = rec["n"], rec["u"], rec["initial"]
            if (n, x) not in selected:
                continue
            q, a, prefix, upper = rec["step"], rec["ones"], rec["bits"], rec["V"]
            origin = {"n": n, "u": u, "x": x}
            run.state.update(origin, phase="early_prior")
            nodes = 0
            forward = scan(x, n, u, upper, critical=False)
            run.emit({"kind": "forward", **origin, **forward})
            if forward["status"] == "cycle":
                raise ArithmeticError("unexpected closure")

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
                family = prehistories(x, n - q, u - a, progress=progress, admit_suffix=lambda d, b: u * d >= n * b)
                check_equal(all(canonical_prefix(prefix + h, n, u) for h in family), True, "early prior equivalence")
                if (n, x) in known:
                    check_equal({prefix + h for h in family}, {known[n, x]}, "known full canonical family")
                residues = set()
                for hidden, entrance in family.items():
                    trace = trajectory(entrance, hidden)
                    check_equal(trace[-1], x, "inverse trajectory")
                    residue = numerator(prefix + hidden) % (2**n - 3**u)
                    residues.add(residue)
                    out.write(
                        json.dumps(
                            {
                                **origin,
                                "word": prefix + hidden,
                                "entrance": entrance,
                                "states": trace,
                                "canonical_rho_residue": residue,
                            }
                        )
                        + "\n"
                    )
                status = "proper" if len(residues) >= 2 else "nonproper" if family else "unrealized"
                size, phases = len(family), len(residues)
            except FrontierCap:
                status, size, phases = "inverse_cap", "", ""
            cases.writerow([n, u, x, status, size, phases, nodes, forward["step"], forward["status"]])
            totals[status] += 1
            run.state["counts"] = dict(totals)
            run.tick(True)
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
