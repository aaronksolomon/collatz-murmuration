"""Stream exact Hall witnesses and interval-partition checks for TRA."""

from __future__ import annotations

import csv
import hashlib
import json
import os
import resource
import signal
import sys
import time
from collections import Counter, deque
from pathlib import Path
from typing import Callable

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.probe_tra_c01 import positive_cell_mass
from tools.probe_tra_c3_small import BASE, SOURCE, SOURCE_HASH, check_equal, cut, phase_classes

PREFIX = "TRA-hall-01"
PANEL = ((8, 5, 3), (13, 8, 5), (18, 11, 7), (21, 13, 8), (22, 13, 9), (23, 14, 9))


def matching_witness(adjacency: dict[int, list[int]], progress: Callable[[], None] = lambda: None) -> dict:  # noqa: C901
    """Maximum bipartite matching plus a directly checked deficient Hall set."""
    left_match, right_match = {}, {}
    for start in adjacency:
        queue = deque([start])
        seen_left, via = {start}, {}
        end = None
        while queue and end is None:
            left = queue.popleft()
            for right in adjacency[left]:
                if right in via:
                    continue
                via[right] = left
                if right not in right_match:
                    end = right
                    break
                next_left = right_match[right]
                if next_left not in seen_left:
                    seen_left.add(next_left)
                    queue.append(next_left)
        while end is not None:
            left = via[end]
            previous = left_match.get(left)
            left_match[left], right_match[end] = end, left
            end = previous
        progress()
    x = set(adjacency) - set(left_match)
    queue = deque(x)
    neighbors = set()
    while queue:
        left = queue.popleft()
        for right in adjacency[left]:
            neighbors.add(right)
            mate = right_match.get(right)
            if mate is not None and mate not in x:
                x.add(mate)
                queue.append(mate)
    check_equal(neighbors, {right for left in x for right in adjacency[left]}, "Hall neighborhood")
    check_equal(len(x) - len(neighbors), len(adjacency) - len(left_match), "Hall deficiency")
    return {
        "left_count": len(adjacency),
        "matching": sorted(left_match.items()),
        "deficiency": len(adjacency) - len(left_match),
        "X": sorted(x),
        "neighbors": sorted(neighbors),
    }


def hasse(masks: list[int], progress: Callable[[], None] = lambda: None) -> tuple[list[list[int]], list[list[int]]]:
    index = {mask: i for i, mask in enumerate(masks)}
    upper, lower = [[] for _ in masks], [[] for _ in masks]
    full = max(masks, key=int.bit_count)
    for i, mask in enumerate(masks):
        absent = full & ~mask
        while absent:
            bit = absent & -absent
            absent -= bit
            j = index.get(mask | bit)
            if j is not None:
                upper[i].append(j)
                lower[j].append(i)
        if i % 100 == 0:
            progress()
    return upper, lower


def hall_by_label(
    labels: list[int], upper: list[list[int]], lower: list[list[int]], progress: Callable[[], None] = lambda: None
) -> list[dict]:
    witnesses = []
    for label in sorted(set(labels)):
        if label % 2 == 0:
            continue
        for direction, toward, away in (("minimal", upper, lower), ("maximal", lower, upper)):
            lefts = [
                i for i, value in enumerate(labels) if value == label and not any(labels[j] == label for j in away[i])
            ]
            adjacency = {i: [j for j in toward[i] if labels[j] == label] for i in lefts}
            witnesses.append({"label": label, "direction": direction, **matching_witness(adjacency, progress)})
    return witnesses


def intervals(masks: list[int]) -> list[tuple[int, int, int]]:
    return [
        (a, b, sum(1 << i for i, mask in enumerate(masks) if masks[a] & mask == masks[a] and mask & masks[b] == mask))
        for a in range(len(masks))
        for b in range(len(masks))
        if a != b and masks[a] & masks[b] == masks[a]
    ]


def exact_partition(labels: list[int], candidates: list[tuple[int, int, int]]) -> dict:
    import z3

    valid = [(a, b, mask) for a, b, mask in candidates if labels[a] == labels[b] and labels[a] % 2]
    solver = z3.Solver()
    solver.set(timeout=2000, random_seed=0)
    variables = [z3.Bool(f"interval_{i}") for i in range(len(valid))]
    for vertex in range(len(labels)):
        covering = [(variables[i], 1) for i, (_, _, mask) in enumerate(valid) if mask >> vertex & 1]
        solver.assert_and_track(z3.PbEq(covering, 1) if covering else z3.BoolVal(False), f"vertex_{vertex}")
    answer = solver.check()
    result = {"status": str(answer), "intervals": [[a, b, str(mask)] for a, b, mask in valid]}
    if answer == z3.sat:
        model = solver.model()
        selected = [i for i, var in enumerate(variables) if z3.is_true(model.eval(var))]
        covered = 0
        for i in selected:
            mask = valid[i][2]
            if covered & mask:
                raise ArithmeticError("partition overlap")
            covered |= mask
        check_equal(covered, (1 << len(labels)) - 1, "partition coverage")
        result["selected"] = selected
    elif answer == z3.unsat:
        result["unsat_core"] = [str(item) for item in solver.unsat_core()]
    else:
        result["reason"] = solver.reason_unknown()
    return result


def main() -> int:  # noqa: C901
    start = last = time.monotonic()
    stopped = []
    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, lambda s, _f: stopped.append(s))
    handles = {
        name: (BASE / f"{PREFIX}-{name}.jsonl").open("x")
        for name in ("hall", "partitions", "sources", "events", "failures")
    }
    rows_handle = (BASE / f"{PREFIX}-classes.csv").open("x", newline="")
    writer = csv.DictWriter(
        rows_handle,
        fieldnames=[
            "n",
            "u",
            "z",
            "D",
            "prime_status",
            "wrapped",
            "start",
            "end",
            "kind",
            "zero",
            "retention",
            "hall_bound",
            "partition",
            "branch",
        ],
    )
    writer.writeheader()
    state = {"status": "running", "phase": "init", "classes": 0}

    def tick(force: bool = False) -> None:
        nonlocal last
        now = time.monotonic()
        if not force and now - last < 1.5:
            return
        last = now
        for handle in [*handles.values(), rows_handle]:
            handle.flush()
            os.fsync(handle.fileno())
        state["elapsed"] = round(now - start, 3)
        checkpoint = BASE / f"{PREFIX}-checkpoint.json"
        temporary = checkpoint.with_suffix(".tmp")
        temporary.write_text(json.dumps(state) + "\n")
        temporary.replace(checkpoint)
        print(json.dumps(state), flush=True)
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * (1 if sys.platform == "darwin" else 1024)
        size = sum(os.fstat(h.fileno()).st_size for h in [*handles.values(), rows_handle])
        if stopped or now - start > 300 or rss > 4 * 1024**3 or size > 128 * 1024**2:
            raise TimeoutError("resource/signal cap")

    try:
        tick(True)
        sources = [
            SOURCE,
            BASE / "TRA-c01-01-rows.csv",
            BASE / "TRA-c01-01-aliases.csv",
            BASE / "TRA-c3-small-classes.jsonl",
        ]
        for path in sources:
            digest = hashlib.sha256(path.read_bytes()).hexdigest()
            if path == SOURCE:
                check_equal(digest, SOURCE_HASH, "source hash")
            handles["sources"].write(json.dumps({"path": str(path), "sha256": digest}) + "\n")
        with sources[1].open(newline="") as handle:
            metadata = {tuple(int(r[k]) for k in ("n", "u", "z")): r for r in csv.DictReader(handle)}
        with sources[3].open() as handle:
            small_classes = [json.loads(line) for line in handle]
        records = {key: [] for key in PANEL}
        with SOURCE.open(newline="") as handle:
            for count, row in enumerate(csv.DictReader(handle), 1):
                key = tuple(int(row[k]) for k in ("n", "u", "z"))
                if key in records:
                    records[key].append(row)
                if count % 2000 == 0:
                    state.update(phase="source", count=count)
                    tick()
        positives = 0
        for key in PANEL:
            if key not in PANEL[:2] and not positives:
                state.update(phase="scale_gate_nonfiring")
                break
            ideals = [frozenset(json.loads(r["ideal"])) for r in records[key]]
            masks = [sum(1 << g for g in ideal) for ideal in ideals]
            masses = [sum(positive_cell_mass(g, u=key[1], z=key[2]) for g in ideal) for ideal in ideals]
            meta = metadata[key]
            denominator, zero, width = int(meta["D"]), int(meta["zero_phase"]), int(meta["W"])
            check_equal(len(ideals), int(meta["profiles"]), "population")
            for mass, r in zip(masses, records[key]):
                check_equal((1 + int(meta["kappa"]) * mass) % denominator, int(r["flat_endpoint"]), "source map")
            state.update(phase="graph", row=key)
            upper, lower = hasse(masks, tick)
            if key in PANEL[:2]:
                candidates = intervals(masks)
                classes = [c for c in small_classes if tuple(c["row"]) == key]
            else:
                missing = [(lo, hi) for lo, hi, kind in phase_classes(masses, denominator) if kind == "missing"]
                position = next(i for i, (lo, hi) in enumerate(missing) if lo <= zero <= hi)
                classes = [
                    {
                        "start": missing[i][0],
                        "end": missing[i][1],
                        "kind": "missing",
                        "zero_class": i == position,
                        "retention": "uncomputed",
                    }
                    for i in (position, position - 1, position + 1)
                    if 0 <= i < len(missing)
                ]
            for record in classes:
                phase = zero if record["zero_class"] else record["start"]
                state.update(phase="hall", target=phase)
                labels = [cut(m, phase, denominator) for m in masses]
                witnesses = hall_by_label(labels, upper, lower, tick)
                bounds = Counter()
                for witness in witnesses:
                    bounds[witness["label"]] = max(bounds[witness["label"]], witness["deficiency"])
                    handles["hall"].write(
                        json.dumps(
                            {"row": key, "start": record["start"], "end": record["end"], **witness},
                            separators=(",", ":"),
                        )
                        + "\n"
                    )
                bound = sum(bounds.values())
                if record["kind"] == "occupied":
                    part, branch = "not_applicable", "occupied_control"
                elif key in PANEL[:2]:
                    state.update(phase="partition")
                    tick(True)
                    certificate = exact_partition(labels, candidates)
                    part = certificate["status"]
                    handles["partitions"].write(
                        json.dumps(
                            {"row": key, "start": record["start"], "end": record["end"], **certificate},
                            separators=(",", ":"),
                        )
                        + "\n"
                    )
                    if (bound and (record["retention"] != 1 or part == "sat")) or (
                        record["retention"] >= 2 and part == "unsat"
                    ):
                        raise ArithmeticError("Hall/partition/game mismatch")
                    branch = (
                        "hall_obstruction"
                        if bound
                        else "higher_partition_obstruction"
                        if part == "unsat"
                        else "tree_obstruction"
                        if record["retention"] == 1 and part == "sat"
                        else "proper_control"
                        if part == "sat"
                        else "underpowered"
                    )
                    positives += bool(bound)
                else:
                    part = "not_run"
                    branch = "hall_obstruction" if bound else "hall_nonfiring"
                writer.writerow(
                    dict(zip(("n", "u", "z"), key))
                    | {
                        "D": denominator,
                        "prime_status": meta["prime_status"],
                        "wrapped": width > denominator,
                        "start": record["start"],
                        "end": record["end"],
                        "kind": record["kind"],
                        "zero": record["zero_class"],
                        "retention": record["retention"],
                        "hall_bound": bound,
                        "partition": part,
                        "branch": branch,
                    }
                )
                state["classes"] += 1
                tick(True)
        state.update(status="complete")
        handles["events"].write(json.dumps(state) + "\n")
        tick(True)
        return 0
    except Exception as exc:
        state.update(status="failed", error=repr(exc))
        handles["failures"].write(json.dumps(state) + "\n")
        for handle in [*handles.values(), rows_handle]:
            handle.flush()
        (BASE / f"{PREFIX}-checkpoint.json").write_text(json.dumps(state) + "\n")
        print(json.dumps(state), flush=True)
        return 2
    finally:
        for handle in [*handles.values(), rows_handle]:
            handle.close()


if __name__ == "__main__":
    raise SystemExit(main())
