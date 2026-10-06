"""Exact small wrapped cell-query games with replayed family certificates."""

from __future__ import annotations

import csv
import hashlib
import json
import math
import os
import resource
import signal
import sys
import time
from functools import cache
from pathlib import Path
from typing import Callable

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tools.audit_tra_c01 import check_equal, cut
from tools.probe_tra_c01 import positive_cell_mass

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "working_data/tractable-row-atlas"
PREFIX = "TRA-c3-small"
SOURCE = ROOT / "working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv"
SOURCE_HASH = "eb9c1fbf97eb94809402350a828f2137c43d7552ca732270f3bf838e756835d9"
PANEL = ((8, 5, 3), (13, 8, 5))
INF = 10000


class Game:
    def __init__(
        self,
        ideals: list[frozenset[int]],
        masses: list[int],
        denominator: int,
        phase: int,
        emit: Callable[[dict], None] = lambda _r: None,
    ) -> None:
        self.ideals, self.masses, self.denominator, self.phase = ideals, masses, denominator, phase
        self.full = (1 << len(ideals)) - 1
        cells = sorted(set().union(*ideals))
        self.queries = [(g, sum(1 << i for i, ideal in enumerate(ideals) if g in ideal)) for g in cells]
        self.labels = [cut(m, phase, denominator) for m in masses]
        self.emit = emit
        self.values = {}
        self.solve = cache(self._solve)

    def indices(self, state: int) -> list[int]:
        return [i for i in range(len(self.ideals)) if state >> i & 1]

    def _solve(self, state: int) -> tuple[int, int, int]:
        indices = self.indices(state)
        labels = {self.labels[i] for i in indices}
        terminal = len(labels) == 1 and next(iter(labels)) % 2 == 1
        population = len(indices)
        retention, depth1, depth2 = (population, 0, 0 if population >= 2 else INF) if terminal else (0, INF, INF)
        choices = [None, None, None]
        if not terminal:
            for cell, yes_mask in self.queries:
                yes, no = state & yes_mask, state & ~yes_mask
                if not yes or not no:
                    continue
                a, b = self.solve(yes), self.solve(no)
                r = min(a[0], b[0])
                if r > retention:
                    retention, choices[0] = r, cell
                for index in (1, 2):
                    depth = min(INF, 1 + max(a[index], b[index]))
                    current = depth1 if index == 1 else depth2
                    if depth < current:
                        if index == 1:
                            depth1 = depth
                        else:
                            depth2 = depth
                        choices[index] = cell
        record = {
            "state": str(state),
            "population": population,
            "terminal": int(terminal),
            "retention": retention,
            "depth1": depth1,
            "depth2": depth2,
            "query_retention": choices[0],
            "query1": choices[1],
            "query2": choices[2],
        }
        self.values[state] = record
        self.emit(record)
        return retention, depth1, depth2

    def policy(self, state: int, floor: int) -> dict:
        record = self.values[state]
        if record["terminal"]:
            if state.bit_count() < floor:
                raise ArithmeticError("invalid retained floor")
            return {"state": str(state), "leaf": True}
        cell = record[f"query{floor}"]
        if cell is None:
            raise ArithmeticError("no policy for infeasible state")
        mask = dict(self.queries)[cell]
        return {
            "state": str(state),
            "cell": cell,
            "yes": self.policy(state & mask, floor),
            "no": self.policy(state & ~mask, floor),
        }

    def replay(self, tree: dict, phase: int, floor: int, state: int | None = None) -> tuple[int, int]:
        state = self.full if state is None else state
        check_equal(int(tree["state"]), state, "policy state")
        if tree.get("leaf"):
            values = [self.masses[i] for i in self.indices(state)]
            if len(values) < floor:
                raise ArithmeticError("replay retained floor")
            lo, hi = min(values), max(values)
            first_lift = phase + ((lo - phase + self.denominator - 1) // self.denominator) * self.denominator
            if first_lift <= hi:
                raise ArithmeticError("replay leaf contains target lift")
            return 0, len(values)
        mask = dict(self.queries)[tree["cell"]]
        a, b = state & mask, state & ~mask
        if not a or not b:
            raise ArithmeticError("replay vacuous query")
        x, y = self.replay(tree["yes"], phase, floor, a), self.replay(tree["no"], phase, floor, b)
        return 1 + max(x[0], y[0]), min(x[1], y[1])


def phase_classes(masses: list[int], denominator: int) -> list[tuple[int, int, str]]:
    occupied = sorted({m % denominator for m in masses})
    classes = []
    cursor = 0
    for phase in occupied:
        if cursor < phase:
            classes.append((cursor, phase - 1, "missing"))
        classes.append((phase, phase, "occupied"))
        cursor = phase + 1
    if cursor < denominator:
        classes.append((cursor, denominator - 1, "missing"))
    return classes


def main() -> int:  # noqa: C901
    start = last = time.monotonic()
    stopped = []
    for sig in (signal.SIGTERM, signal.SIGINT):
        signal.signal(sig, lambda s, _f: stopped.append(s))
    handles = {
        name: (BASE / f"{PREFIX}-{name}.jsonl").open("x")
        for name in ("states", "classes", "policies", "sources", "events", "failures")
    }
    state = {"status": "running", "states": 0, "classes": 0, "phase": "init"}

    def tick(force: bool = False) -> None:
        nonlocal last
        now = time.monotonic()
        if not force and now - last < 1:
            return
        last = now
        for handle in handles.values():
            handle.flush()
            os.fsync(handle.fileno())
        state["elapsed"] = round(now - start, 3)
        path = BASE / f"{PREFIX}-checkpoint.json"
        temporary = path.with_suffix(".tmp")
        temporary.write_text(json.dumps(state, sort_keys=True) + "\n")
        temporary.replace(path)
        print(json.dumps(state, sort_keys=True), flush=True)
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * (1 if sys.platform == "darwin" else 1024)
        size = sum(os.fstat(h.fileno()).st_size for h in handles.values())
        if stopped or now - start > 300 or rss > 4 * 1024**3 or size > 128 * 1024**2 or state["states"] > 1000000:
            raise TimeoutError("resource or signal cap")

    try:
        tick(True)
        digest = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
        check_equal(digest, SOURCE_HASH, "source hash")
        handles["sources"].write(json.dumps({"path": str(SOURCE), "sha256": digest}) + "\n")
        with (BASE / "TRA-c01-01-rows.csv").open(newline="") as handle:
            metadata = {(int(r["n"]), int(r["u"]), int(r["z"])): r for r in csv.DictReader(handle)}
        records = {key: [] for key in PANEL}
        with SOURCE.open(newline="") as handle:
            for i, row in enumerate(csv.DictReader(handle)):
                key = tuple(int(row[k]) for k in ("n", "u", "z"))
                if key in records:
                    records[key].append(row)
                if i % 2000 == 0:
                    tick()
        for key in PANEL:
            meta = metadata[key]
            denominator, kappa, zero = int(meta["D"]), int(meta["kappa"]), int(meta["zero_phase"])
            ideals = [frozenset(json.loads(row["ideal"])) for row in records[key]]
            masses = [sum(positive_cell_mass(g, u=key[1], z=key[2]) for g in ideal) for ideal in ideals]
            check_equal(len(ideals), math.comb(key[0], key[1]) // key[0], "population")
            for mass, row in zip(masses, records[key]):
                check_equal((1 + kappa * mass) % denominator, int(row["flat_endpoint"]), "endpoint")
            classes = phase_classes(masses, denominator)
            check_equal(sum(hi - lo + 1 for lo, hi, _ in classes), denominator, "target coverage")
            classes.sort(key=lambda c: (not (c[0] <= zero <= c[1]), c[0]))
            for lo, hi, kind in classes:
                phase = zero if lo <= zero <= hi else lo
                state.update(row=key, phase=phase)

                def emit(record: dict) -> None:
                    handles["states"].write(
                        json.dumps({"row": key, "phase": phase, **record}, separators=(",", ":")) + "\n"
                    )
                    state["states"] += 1
                    tick()

                game = Game(ideals, masses, denominator, phase, emit)
                retention, d1, d2 = game.solve(game.full)
                if kind == "occupied":
                    check_equal((retention, d1, d2), (0, INF, INF), "occupied control")
                elif d1 == INF:
                    raise ArithmeticError("missing target cannot fail the singleton reconstruction tree")
                for floor, depth in ((1, d1), (2, d2)):
                    if depth == INF:
                        continue
                    tree = game.policy(game.full, floor)
                    for target in {lo, phase, hi}:
                        observed, retained = game.replay(tree, target, floor)
                        check_equal(observed, depth, "policy optimal depth")
                        if retained < floor:
                            raise ArithmeticError("policy population")
                    handles["policies"].write(
                        json.dumps(
                            {"row": key, "start": lo, "end": hi, "floor": floor, "tree": tree}, separators=(",", ":")
                        )
                        + "\n"
                    )
                record = {
                    "row": key,
                    "start": lo,
                    "end": hi,
                    "kind": kind,
                    "zero_class": lo <= zero <= hi,
                    "target_class_size": hi - lo + 1,
                    "phase_decoded_by_full_cut": lo == hi,
                    "retention": retention,
                    "depth1": None if d1 == INF else d1,
                    "depth2": None if d2 == INF else d2,
                    "states": len(game.values),
                    "branch": "occupied_control" if kind == "occupied" else "TRA-C3G" if retention >= 2 else "TRA-C3R",
                }
                handles["classes"].write(json.dumps(record, separators=(",", ":")) + "\n")
                state["classes"] += 1
                tick(True)
                game.solve.cache_clear()
        state.update(status="complete")
        handles["events"].write(json.dumps(state) + "\n")
        tick(True)
        return 0
    except Exception as exc:
        state.update(status="failed", error=repr(exc))
        handles["failures"].write(json.dumps(state) + "\n")
        for handle in handles.values():
            handle.flush()
        (BASE / f"{PREFIX}-checkpoint.json").write_text(json.dumps(state) + "\n")
        print(json.dumps(state), flush=True)
        return 2
    finally:
        for handle in handles.values():
            handle.close()


if __name__ == "__main__":
    raise SystemExit(main())
