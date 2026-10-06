"""Typed control: evolve the pinned state without inspecting hidden words."""

from __future__ import annotations

import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_cover import BASE, Run, check_equal


def evolve(initial: int, n: int, u: int, upper: int, prefix: str) -> dict:
    if initial < 1 or upper < initial or not 0 < u < n:
        raise ValueError("invalid candidate or row")
    value, ones = initial, 0
    seen = {initial: 0}
    bits = []
    states = [initial]
    for step in range(1, n + 1):
        bit = value % 2
        if step <= len(prefix):
            check_equal(bit, int(prefix[step - 1]), "observed prefix replay")
        bits.append(str(bit))
        ones += bit
        value = (3 * value + 1) // 2 if bit else value // 2
        states.append(value)
        failures = []
        if not 1 <= value <= upper:
            failures.append("window")
        if ones > u or step - ones > n - u:
            failures.append("weight")
        if step < n and value in seen:
            failures.append("repeat")
        if step == n and value != initial:
            failures.append("closure")
        if failures:
            return {
                "initial": initial,
                "step": step,
                "pre_lap": step < n,
                "failures": failures,
                "branch": failures[0],
                "ones": ones,
                "bits": "".join(bits),
                "states": states,
            }
        seen[value] = step
    return {"initial": initial, "step": n, "branch": "cycle", "ones": ones, "bits": "".join(bits), "states": states}


def main() -> int:
    run = Run("TRA-evolve-01", 30, 16 * 1024**2)
    output = run.open("trajectories.jsonl")
    try:
        run.tick(True)
        check_equal(
            json.loads((BASE / "TRA-root-01-checkpoint.json").read_text())["status"], "complete", "root source complete"
        )
        source = BASE / "TRA-root-01-witnesses.jsonl"
        digest = hashlib.sha256()
        counts = Counter()
        selected_rows = Counter()
        with source.open("rb") as handle:
            for line in handle:
                digest.update(line)
                record = json.loads(line)
                if not record["states"]["retained"]:
                    run.tick()
                    continue
                check_equal(record["states"]["retained"], 1, "unique candidate")
                initial = record["states"]["prefix"]["prefix_progression"]["first"]
                n, u, _ = record["row"]
                result = evolve(initial, n, u, record["upper"], record["prefix"])
                result.update(
                    row=record["row"],
                    carrier=record["carrier"],
                    proper=record["proper"],
                    population=len(record["members"]),
                    prefix_length=len(record["prefix"]),
                )
                output.write(json.dumps(result) + "\n")
                run.state["queries"] += 1
                selected_rows[n] += 1
                proper_label = "proper" if record["proper"] else "nonproper"
                depth_label = "pre" if result.get("pre_lap") else "full"
                label = f"{n}_{proper_label}_{result['branch']}_{depth_label}"
                counts[label] += 1
                run.state["counts"] = dict(counts)
                if result["branch"] == "cycle":
                    raise ArithmeticError("candidate cycle requires independent audit")
                run.tick()
        check_equal(selected_rows, Counter({21: 29, 22: 13}), "all state survivors")
        run.emit({"source": str(source), "sha256": digest.hexdigest(), "counts": dict(counts)})
        return run.finish()
    except Exception as error:
        return run.finish(error)


if __name__ == "__main__":
    raise SystemExit(main())
