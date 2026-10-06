"""Extract local Hasse-edge obstructions from the completed small games."""

import csv
import hashlib
import json
import os
import sys
import time
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_c01 import positive_cell_mass
from tools.probe_tra_c3_small import BASE, PANEL, SOURCE, SOURCE_HASH, check_equal, cut


def edge_audit(
    ideals: list[frozenset[int]], masses: list[int], denominator: int, phase: int
) -> tuple[list[list[int]], list[int], list[int]]:
    neighbors = [[j for j, other in enumerate(ideals) if len(ideal ^ other) == 1] for ideal in ideals]
    labels = [cut(m, phase, denominator) for m in masses]
    uncovered = [
        i for i in range(len(ideals)) if not any(labels[i] == labels[j] and labels[i] % 2 for j in neighbors[i])
    ]
    return neighbors, labels, uncovered


def main() -> None:
    start = time.monotonic()
    check_equal(hashlib.sha256(SOURCE.read_bytes()).hexdigest(), SOURCE_HASH, "source hash")
    records = {key: [] for key in PANEL}
    with SOURCE.open(newline="") as handle:
        for row in csv.DictReader(handle):
            key = tuple(int(row[k]) for k in ("n", "u", "z"))
            if key in records:
                records[key].append(row)
    with (
        (BASE / "TRA-c3-edges-checks.csv").open("x", newline="") as output,
        (BASE / "TRA-c3-edges-witnesses.jsonl").open("x") as witnesses,
    ):
        writer = csv.DictWriter(
            output,
            fieldnames=[
                "n",
                "u",
                "z",
                "start",
                "end",
                "zero_class",
                "retention",
                "uncovered",
                "first_profile",
                "branch",
            ],
        )
        writer.writeheader()
        completed = 0
        with (BASE / "TRA-c3-small-classes.jsonl").open() as handle:
            classes = [json.loads(line) for line in handle]
        for key in PANEL:
            ideals = [frozenset(json.loads(row["ideal"])) for row in records[key]]
            masses = [sum(positive_cell_mass(g, u=key[1], z=key[2]) for g in ideal) for ideal in ideals]
            denominator = 2 ** key[0] - 3 ** key[1]
            for record in classes:
                if tuple(record["row"]) != key or record["kind"] == "occupied":
                    continue
                neighbors, labels, uncovered = edge_audit(ideals, masses, denominator, record["start"])
                if uncovered and record["retention"] != 1:
                    raise ArithmeticError(f"edge/game disagreement {key}, {record}")
                branch = (
                    "local_singleton_obstruction"
                    if uncovered
                    else "global_tree_obstruction"
                    if record["retention"] == 1
                    else "proper_family_control"
                )
                writer.writerow(
                    dict(zip(("n", "u", "z"), key))
                    | {
                        "start": record["start"],
                        "end": record["end"],
                        "zero_class": record["zero_class"],
                        "retention": record["retention"],
                        "uncovered": len(uncovered),
                        "first_profile": uncovered[0] + 1 if uncovered else "",
                        "branch": branch,
                    }
                )
                for i in uncovered:
                    witnesses.write(
                        json.dumps(
                            {
                                "row": key,
                                "start": record["start"],
                                "end": record["end"],
                                "zero_class": record["zero_class"],
                                "profile": i + 1,
                                "ideal": sorted(ideals[i]),
                                "mass": masses[i],
                                "cut": labels[i],
                                "neighbors": [
                                    {"profile": j + 1, "mass": masses[j], "cut": labels[j], "ideal": sorted(ideals[j])}
                                    for j in neighbors[i]
                                ],
                            },
                            separators=(",", ":"),
                        )
                        + "\n"
                    )
                completed += 1
                output.flush()
                witnesses.flush()
                os.fsync(output.fileno())
                os.fsync(witnesses.fileno())
                print(
                    f"[class] row={key} start={record['start']} uncovered={len(uncovered)} branch={branch}", flush=True
                )
                if time.monotonic() - start > 60:
                    raise TimeoutError("60-second cap")
        print(f"[complete] classes={completed} elapsed={time.monotonic() - start:.3f}", flush=True)


def fully_covered(state: int, neighbor_masks: list[int]) -> bool:
    return all(not (state >> i & 1) or state & neighbors for i, neighbors in enumerate(neighbor_masks))


def core_main() -> None:  # noqa: C901
    start = last = time.monotonic()
    key, phase = (13, 8, 5), 771
    check_equal(hashlib.sha256(SOURCE.read_bytes()).hexdigest(), SOURCE_HASH, "source hash")
    with SOURCE.open(newline="") as handle:
        records = [r for r in csv.DictReader(handle) if tuple(int(r[k]) for k in ("n", "u", "z")) == key]
    ideals = [frozenset(json.loads(row["ideal"])) for row in records]
    masses = [sum(positive_cell_mass(g, u=key[1], z=key[2]) for g in ideal) for ideal in ideals]
    neighbors, labels, _ = edge_audit(ideals, masses, 1631, phase)
    masks = [sum(1 << j for j in ns if labels[i] == labels[j] and labels[i] % 2) for i, ns in enumerate(neighbors)]
    values = {}
    with (BASE / "TRA-c3-small-states.jsonl").open() as handle:
        for count, line in enumerate(handle, 1):
            r = json.loads(line)
            if tuple(r["row"]) == key and r["phase"] == phase:
                values[int(r["state"])] = r
            if time.monotonic() - last >= 1.5:
                print(f"[scan] records={count} selected={len(values)}", flush=True)
                last = time.monotonic()
    if len(values) > 4000:
        raise ArithmeticError("state cap")
    best = len(ideals) + 1
    ties = []
    with (BASE / "TRA-c3-core.jsonl").open("x") as output:
        for state, record in values.items():
            if record["retention"] != 1 or record["population"] > best or not fully_covered(state, masks):
                continue
            if record["population"] < best:
                best = record["population"]
                ties = []
                output.write(json.dumps({"status": "improving", "population": best, "state": str(state)}) + "\n")
                output.flush()
                print(f"[core] best={best}", flush=True)
            ties.append(state)
            if time.monotonic() - start > 60:
                raise TimeoutError("core cap")
        for state in ties:
            indices = [i for i in range(len(ideals)) if state >> i & 1]
            lower = set.intersection(*(set(ideals[i]) for i in indices))
            upper = set.union(*(set(ideals[i]) for i in indices))
            free = sorted(upper - lower)
            query_obstructions = []
            for g in free:
                yes = sum(1 << i for i in indices if g in ideals[i])
                no = state & ~yes
                a, b = values[yes], values[no]
                if min(a["retention"], b["retention"]) > 1:
                    raise ArithmeticError("core query has two proper children")
                query_obstructions.append(
                    {
                        "cell": g,
                        "yes": str(yes),
                        "no": str(no),
                        "yes_retention": a["retention"],
                        "no_retention": b["retention"],
                    }
                )
            output.write(
                json.dumps(
                    {
                        "status": "minimal",
                        "row": key,
                        "phase": phase,
                        "population": best,
                        "state": str(state),
                        "lower": sorted(lower),
                        "upper": sorted(upper),
                        "free_cells": free,
                        "boolean": best == 2 ** len(free),
                        "depth1": values[state]["depth1"],
                        "members": [
                            {"profile": i + 1, "ideal": sorted(ideals[i]), "mass": masses[i], "cut": labels[i]}
                            for i in indices
                        ],
                        "queries": query_obstructions,
                    },
                    separators=(",", ":"),
                )
                + "\n"
            )
            output.flush()
            os.fsync(output.fileno())
        output.write(
            json.dumps({"status": "complete", "states": len(values), "min_population": best, "ties": len(ties)}) + "\n"
        )
    print(f"[complete] states={len(values)} min_population={best} ties={len(ties)}", flush=True)


if __name__ == "__main__":
    core_main() if "--core" in sys.argv else main()
