#!/usr/bin/env python3
"""Bounded, exact CR-01 CFOX1 transport calibration; no external dependencies."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import sys
import time
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from typing import Iterator

ROWS = ((8, 5), (13, 8), (19, 12), (21, 13), (22, 13))
DEPTHS = (3, 5, 8, 12)
MAX_CPU_SECONDS = 120
START_CPU = time.process_time()


def check(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def shortcut(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def itinerary(x: int, length: int) -> tuple[tuple[int, ...], int]:
    bits = []
    for _ in range(length):
        bits.append(x & 1)
        x = shortcut(x)
    return tuple(bits), x


@lru_cache(maxsize=150000)
def cylinder(bits: tuple[int, ...]) -> tuple[int, int, int, int]:
    rho, q = 0, 0
    for j, bit in enumerate(bits):
        rho = (3 if bit else 1) * rho + bit * (1 << j)
        q += bit
    modulus = 1 << len(bits)
    power = 3**q
    r = (-rho * pow(power, -1, modulus)) % modulus
    e, remainder = divmod(power * r + rho, modulus)
    check(remainder == 0, "nonintegral cylinder")
    return r, e, q, rho


def canonical(bits: tuple[int, ...], n: int, u: int) -> bool:
    count = 0
    for depth, bit in enumerate(bits, 1):
        count += bit
        if n * count < u * depth:
            return False
    return True


def legal_positions(n: int, u: int) -> Iterator[tuple[int, ...]]:
    positions = [0]
    def visit(t: int) -> Iterator[tuple[int, ...]]:
        if t == u:
            yield tuple(positions)
            return
        for value in range(positions[-1] + 1, (t * n) // u + 1):
            positions.append(value)
            yield from visit(t + 1)
            positions.pop()
    yield from visit(1)


class Recorder:
    def __init__(self, out: Path) -> None:
        out.mkdir(parents=True, exist_ok=True)
        self.out = out
        self.events = out / "progress.jsonl"
        self.events.write_text("", encoding="utf-8")
        self.records: dict[str, object] = {
            "status": "active", "python": sys.version,
            "platform": platform.platform(), "depth_rows": [],
            "legal_rows": [], "strict_fixtures": [], "checks": {},
        }

    def event(self, record: dict[str, object]) -> None:
        line = json.dumps(record, sort_keys=True)
        with self.events.open("a", encoding="utf-8") as stream:
            stream.write(line + "\n")
            stream.flush()
        self.save()
        print(line, flush=True)
        if time.process_time() - START_CPU > MAX_CPU_SECONDS:
            raise TimeoutError("preregistered CPU ceiling")

    def save(self) -> None:
        dest = self.out / "transport.json"
        temporary = dest.with_suffix(".tmp")
        temporary.write_text(json.dumps(self.records, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        temporary.replace(dest)


def cylinder_census(rec: Recorder) -> None:
    total = 0
    first_odd = None
    first_critical = None
    first_core = None
    for ell in range(1, 17):
        groups: dict[str, dict[tuple[int, int], list[int]]] = {
            key: defaultdict(list) for key in ("all", "odd", "critical_prefix", "core_canonical")
        }
        for r in range(1 << ell):
            bits, endpoint = itinerary(r, ell)
            rr, ee, q, rho = cylinder(bits)
            check((rr, ee) == (r, endpoint), "direct/affine cylinder discrepancy")
            check(0 <= ee < 3**q, "endpoint representative range")
            key = (q, endpoint)
            groups["all"][key].append(r)
            if r & 1:
                groups["odd"][key].append(r)
            if canonical(bits, 65, 41):
                groups["critical_prefix"][key].append(r)
            if (ell / 2 < q < ell and math.gcd(ell, q) == 1
                    and (1 << ell) - 3**q > 1 and canonical(bits, ell, q)):
                groups["core_canonical"][key].append(r)
        row: dict[str, object] = {"ell": ell, "roots": 1 << ell}
        for name, mapping in groups.items():
            collisions = [(key, roots) for key, roots in mapping.items() if len(roots) > 1]
            row[name] = {
                "words": sum(len(v) for v in mapping.values()),
                "fibers": len(mapping), "collision_fibers": len(collisions),
                "max_fiber": max(map(len, mapping.values()), default=0),
            }
            if collisions:
                key, roots = min(collisions)
                fixture = {"ell": ell, "q": key[0], "endpoint": key[1],
                           "roots": roots[:8],
                           "words": ["".join(map(str, itinerary(r, ell)[0])) for r in roots[:8]]}
                if name == "odd" and first_odd is None:
                    first_odd = fixture
                if name == "critical_prefix" and first_critical is None:
                    first_critical = fixture
                if name == "core_canonical" and first_core is None:
                    first_core = fixture
        rec.records["depth_rows"].append(row)  # type: ignore[union-attr]
        total += 1 << ell
        rec.records["first_odd_collision"] = first_odd
        rec.records["first_critical_prefix_collision"] = first_critical
        rec.records["first_core_canonical_collision"] = first_core
        rec.records["cylinder_roots_checked"] = total
        rec.event({"stage": "cylinders", "ell": ell, "roots_checked": total,
                   "odd_collision_fibers": row["odd"]["collision_fibers"],  # type: ignore[index]
                   "cpu_seconds": round(time.process_time() - START_CPU, 4)})


def floor_profile(bits: tuple[int, ...], rho: int, determinant: int) -> list[int]:
    numerators = []
    current = rho
    for bit in bits:
        numerators.append(current)
        current, rem = divmod((3 if bit else 1) * current + bit * determinant, 2)
        check(rem == 0, "rotation numerator not integral")
    check(current == rho, "rational profile did not close")
    return numerators


def hall_pass(items: list[dict[str, int]], fields: tuple[str, ...]) -> tuple[bool, list[dict[str, int]]]:
    groups: dict[tuple[int, ...], list[dict[str, int]]] = defaultdict(list)
    for item in items:
        groups[tuple(item[field] for field in fields)].append(item)
    for group in groups.values():
        ordered = sorted(group, key=lambda item: (item["K"], item["t"]))
        if any(item["K"] < rank for rank, item in enumerate(ordered)):
            return False, ordered
    return True, []


def entrance_assignment(items: list[dict[str, int]], ell: int) -> list[int]:
    groups: dict[int, list[dict[str, int]]] = defaultdict(list)
    for item in items:
        groups[item["r"]].append(item)
    assignment = [0] * len(items)
    for group in groups.values():
        for rank, item in enumerate(sorted(group, key=lambda v: (v["K"], v["t"]))):
            x = item["r"] + (1 << ell) * rank
            check(0 < x <= item["B"], "invalid entrance witness")
            assignment[item["t"]] = x
    check(len(set(assignment)) == len(assignment), "entrance witness not distinct")
    return assignment


def legal_census(rec: Recorder) -> None:
    total = 0
    for n, u in ROWS:
        determinant = (1 << n) - 3**u
        deadlines = [(t * n) // u for t in range(u)]
        stats = {ell: {"n": n, "u": u, "ell": ell, "legal_words": 0,
                       "entrance_pass": 0, "transport_pass": 0, "strict": 0}
                 for ell in DEPTHS if ell < n}
        captured = set()
        for positions in legal_positions(n, u):
            one_set = set(positions)
            bits = tuple(int(j in one_set) for j in range(n))
            check(canonical(bits, n, u), "position generator not canonical")
            rho = sum((1 << pos) * 3**(u - 1 - t) for t, pos in enumerate(positions))
            numerators = floor_profile(bits, rho, determinant)
            bounds = [numerators[pos] // determinant for pos in positions]
            heights = [deadlines[t] - positions[t] for t in range(u)]
            for ell, stat in stats.items():
                items = []
                for t, pos in enumerate(positions):
                    block = tuple(bits[(pos + d) % n] for d in range(ell))
                    r, e, q, _ = cylinder(block)
                    check(r > 0, "odd-start residue zero")
                    items.append({"t": t, "j": pos, "r": r, "e": e, "q": q,
                                  "B": bounds[t], "K": (bounds[t] - r) // (1 << ell)})
                old, _ = hall_pass(items, ("r",))
                new, failed_group = hall_pass(items, ("q", "e"))
                check(not new or old, "transport did not dominate entrance Hall")
                stat["legal_words"] += 1
                stat["entrance_pass"] += int(old)
                stat["transport_pass"] += int(new)
                stat["strict"] += int(old and not new)
                if old and not new and ell not in captured:
                    assignment = entrance_assignment(items, ell)
                    endpoints = [itinerary(x, ell)[1] for x in assignment]
                    check(all(itinerary(x, ell)[0] == tuple(bits[(positions[t] + d) % n]
                          for d in range(ell)) for t, x in enumerate(assignment)), "wrong entrance itinerary")
                    fixture = {"n": n, "u": u, "ell": ell, "D": determinant,
                               "word": "".join(map(str, bits)), "rho": rho,
                               "positions": list(positions), "heights": heights,
                               "odd_numerators": [numerators[p] for p in positions],
                               "items": items, "entrance_assignment": assignment,
                               "assigned_endpoints": endpoints,
                               "failed_endpoint_group": failed_group}
                    rec.records["strict_fixtures"].append(fixture)  # type: ignore[union-attr]
                    captured.add(ell)
            total += 1
            if total % 2000 == 0:
                rec.records["legal_words_checked"] = total
                rec.event({"stage": "legal_progress", "n": n, "u": u,
                           "legal_words_checked": total,
                           "cpu_seconds": round(time.process_time() - START_CPU, 4)})
            if total > 1_000_000:
                raise RuntimeError("preregistered legal-word ceiling")
        expected = math.comb(n, u) // n
        check(all(s["legal_words"] == expected for s in stats.values()), "rational Catalan count mismatch")
        for stat in stats.values():
            rec.records["legal_rows"].append(stat)  # type: ignore[union-attr]
            rec.records["legal_words_checked"] = total
            rec.event({"stage": "legal_row_complete", **stat,
                       "cpu_seconds": round(time.process_time() - START_CPU, 4)})


def fixed_checks(rec: Recorder) -> None:
    count = 0
    for k in range(1000):
        w0, endpoint0 = itinerary(4 + 8 * k, 3)
        w1, endpoint1 = itinerary(5 + 8 * k, 3)
        check(w0 == (0, 0, 1) and w1 == (1, 0, 0), "diamond word mismatch")
        check(endpoint0 == endpoint1 == 2 + 3 * k, "diamond endpoint mismatch")
        count += 1
    rec.records["checks"] = {"diamond_parameters": count}
    rec.event({"stage": "fixed_checks", "diamond_parameters": count})


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    rec = Recorder(args.out)
    rec.records["source_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    try:
        cylinder_census(rec)
        legal_census(rec)
        fixed_checks(rec)
        rec.records["status"] = "complete"
    except BaseException as error:
        rec.records["status"] = "partial_or_failed"
        rec.records["error"] = f"{type(error).__name__}: {error}"
        rec.save()
        raise
    finally:
        rec.records["cpu_seconds"] = round(time.process_time() - START_CPU, 6)
        rec.save()
    rec.event({"stage": "terminal", "status": rec.records["status"],
               "cylinder_roots_checked": rec.records.get("cylinder_roots_checked"),
               "legal_words_checked": rec.records.get("legal_words_checked"),
               "cpu_seconds": rec.records["cpu_seconds"]})
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
