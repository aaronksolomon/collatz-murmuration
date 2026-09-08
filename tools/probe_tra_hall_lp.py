"""Exact fractional-cover and signed-adversary audit of saved TRA intervals."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import resource
import sys
import time
from fractions import Fraction
from pathlib import Path
from typing import Callable

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_c3_small import BASE, check_equal

PREFIX = "TRA-hall-lp"


def fractional_gate(n: int, masks: list[int], progress: Callable[[], None] = lambda: None) -> dict:
    import z3

    cover = z3.Solver()
    cover.set(timeout=2000)
    variables = [z3.Real(f"x_{j}") for j in range(len(masks))]
    cover.add([x >= 0 for x in variables])
    for i in range(n):
        cover.add(z3.Sum([x for x, mask in zip(variables, masks) if mask >> i & 1]) == 1)
    progress()
    answer = cover.check()
    progress()
    result = {"fractional": str(answer), "ideals": n, "intervals": len(masks)}
    if answer == z3.sat:
        model = cover.model()
        values = [Fraction(str(model.eval(x, model_completion=True))) for x in variables]
        if any(x < 0 for x in values):
            raise ArithmeticError("negative cover coefficient")
        for i in range(n):
            check_equal(sum(x for x, mask in zip(values, masks) if mask >> i & 1), 1, "fractional coverage")
        result["cover"] = [[j, str(x)] for j, x in enumerate(values) if x]
    elif answer == z3.unsat:
        dual = z3.Solver()
        dual.set(timeout=2000)
        y = [z3.Real(f"y_{i}") for i in range(n)]
        dual.add(z3.Sum(y) == 1)
        dual.add([z3.Sum([y[i] for i in range(n) if mask >> i & 1]) <= 0 for mask in masks])
        progress()
        verdict = dual.check()
        progress()
        result["dual"] = str(verdict)
        if verdict == z3.sat:
            model = dual.model()
            values = [Fraction(str(model.eval(v, model_completion=True))) for v in y]
            denominator = math.lcm(*(v.denominator for v in values))
            weights = [int(v * denominator) for v in values]
            divisor = math.gcd(*weights)
            weights = [v // divisor for v in weights]
            if sum(weights) <= 0 or any(sum(weights[i] for i in range(n) if mask >> i & 1) > 0 for mask in masks):
                raise ArithmeticError("invalid signed certificate")
            maximum = max(weights)
            result.update(
                weights=weights,
                support=sum(v != 0 for v in weights),
                total=sum(weights),
                minimum=min(weights),
                maximum=maximum,
                singleton_bound=-(-sum(weights) // maximum),
            )
        elif verdict == z3.unsat:
            raise ArithmeticError("infeasible fractional problem without alternative")
        else:
            result["reason"] = dual.reason_unknown()
    else:
        result["reason"] = cover.reason_unknown()
    return result


def main() -> int:
    start = time.monotonic()
    source_paths = [BASE / "TRA-hall-01-classes.csv", BASE / "TRA-hall-01-partitions.jsonl"]
    with source_paths[0].open(newline="") as handle:
        classes = list(csv.DictReader(handle))
    selected = [r for r in classes if r["branch"] == "higher_partition_obstruction"]
    selected += [next(r for r in classes if r["n"] == "13" and r["zero"] == "True")]
    selected += [min((r for r in classes if r["branch"] == "tree_obstruction"), key=lambda r: int(r["start"]))]
    check_equal(
        [(int(r["start"]), int(r["end"])) for r in selected[:4]],
        [(662, 692), (841, 863), (865, 876), (1166, 1178)],
        "fixed panel",
    )
    with source_paths[1].open() as handle:
        instances = {(tuple(r["row"]), r["start"]): r for r in map(json.loads, handle)}
    state = {"status": "running", "classes": 0}
    with (
        (BASE / f"{PREFIX}-certificates.jsonl").open("x") as certificates,
        (BASE / f"{PREFIX}-classes.csv").open("x", newline="") as output,
    ):
        columns = [
            "start",
            "end",
            "prior_branch",
            "fractional",
            "dual",
            "support",
            "total",
            "minimum",
            "maximum",
            "singleton_bound",
            "intervals",
        ]
        writer = csv.DictWriter(output, fieldnames=columns, extrasaction="ignore")
        writer.writeheader()

        def tick() -> None:
            for handle in (certificates, output):
                handle.flush()
                os.fsync(handle.fileno())
            state["elapsed"] = round(time.monotonic() - start, 3)
            temporary = BASE / f"{PREFIX}-checkpoint.tmp"
            temporary.write_text(json.dumps(state) + "\n")
            temporary.replace(BASE / f"{PREFIX}-checkpoint.json")
            print(json.dumps(state), flush=True)
            rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * (1 if sys.platform == "darwin" else 1024)
            size = sum(os.fstat(handle.fileno()).st_size for handle in (certificates, output))
            if state["elapsed"] > 60 or rss > 1024**3 or size > 16 * 1024**2:
                raise TimeoutError("resource cap")

        certificates.write(
            json.dumps(
                {
                    "sources": [
                        {"path": str(p), "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in source_paths
                    ]
                }
            )
            + "\n"
        )
        tick()
        try:
            for row in selected:
                state["start"] = int(row["start"])
                instance = instances[((13, 8, 5), int(row["start"]))]
                masks = [int(item[2]) for item in instance["intervals"]]
                outcome = fractional_gate(99, masks, tick)
                outcome.update(start=int(row["start"]), end=int(row["end"]), prior_branch=row["branch"])
                if row["zero"] == "True" and outcome["fractional"] == "sat":
                    raise ArithmeticError("Hall control has fractional cover")
                if row["branch"] == "tree_obstruction" and outcome["fractional"] == "unsat":
                    raise ArithmeticError("integral partition control lacks fractional cover")
                certificates.write(json.dumps(outcome) + "\n")
                writer.writerow(outcome)
                state["classes"] += 1
                tick()
            state["status"] = "complete"
        except Exception as error:
            state.update(status="failed", error=repr(error))
            certificates.write(json.dumps(state) + "\n")
            tick()
            raise
        tick()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
