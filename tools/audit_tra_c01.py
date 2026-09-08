"""Detached streaming acceptance audit of the TRA-C01 census."""

from __future__ import annotations

import bisect
import csv
import hashlib
import json
import math
import os
import resource
import signal
import sys
import time
from array import array
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "working_data/tractable-row-atlas"
INPUT = "TRA-c01-01"
OUTPUT = "TRA-c01-audit"
ORACLE = ROOT / "working_data/target-fiber-testing/TFT-t0-01-profile-endpoints.csv"
ORACLE_HASH = "db371b47e545fd8098ef5de6323136e91dd03be8dee2a570c32815a0f37f5c60"


def cut(mass: int, phase: int, denominator: int) -> int:
    quotient, remainder = divmod(mass - phase, denominator)
    return 2 * quotient + bool(remainder)


def check_equal(actual: object, expected: object, context: object) -> None:
    if actual != expected:
        raise ArithmeticError(f"{context}: got {actual!r}; expected {expected!r}")


def row_key(row: dict[str, str]) -> tuple[int, int, int]:
    return tuple(int(row[k]) for k in ("n", "u", "z"))


def lag_counts(lifts: list[int]) -> tuple[Counter[int], Counter[int]]:
    pairs = Counter(abs(a - b) for i, a in enumerate(lifts) for b in lifts[i + 1 :])
    return pairs, Counter({lag: 1 for lag in pairs})


class Audit:
    def __init__(self) -> None:
        self.start = self.last = time.monotonic()
        self.state: dict[str, object] = {"status": "running", "phase": "init", "count": 0}
        self.handles = {}
        self.writers = {}
        self.stopped = False
        for sig in (signal.SIGTERM, signal.SIGINT):
            signal.signal(sig, self.request_stop)
        specs = {
            "sources": ["path", "sha256", "bytes"],
            "rows": [
                "n",
                "u",
                "z",
                "profiles",
                "oracle_matches",
                "runs",
                "root_excluded",
                "residual",
                "max_run",
                "singleton_runs",
                "status",
            ],
            "zero": [
                "n",
                "u",
                "z",
                "start",
                "end",
                "zero_phase",
                "alias_phase",
                "cut_aliases",
                "cut_comparisons",
                "status",
            ],
            "lags": ["n", "u", "z", "lag", "pairs", "fibers"],
        }
        for name, fields in specs.items():
            handle = (BASE / f"{OUTPUT}-{name}.csv").open("x", newline="")
            self.handles[name] = handle
            self.writers[name] = csv.DictWriter(handle, fieldnames=fields)
            self.writers[name].writeheader()
        for name in ("events", "failures"):
            self.handles[name] = (BASE / f"{OUTPUT}-{name}.jsonl").open("x")
        self.tick("init", 0, force=True)

    def request_stop(self, _signum: int, _frame: object) -> None:
        self.stopped = True

    def tick(self, phase: str, count: int, *, force: bool = False) -> None:
        now = time.monotonic()
        self.state.update(phase=phase, count=count, elapsed=round(now - self.start, 3))
        if not force and now - self.last < 1.5:
            return
        self.last = now
        for handle in self.handles.values():
            handle.flush()
            os.fsync(handle.fileno())
        path = BASE / f"{OUTPUT}-checkpoint.json"
        temporary = path.with_suffix(".tmp")
        temporary.write_text(json.dumps(self.state, sort_keys=True) + "\n")
        temporary.replace(path)
        print(json.dumps(self.state, sort_keys=True), flush=True)
        rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        if sys.platform != "darwin":
            rss *= 1024
        size = sum(os.fstat(h.fileno()).st_size for h in self.handles.values())
        if self.stopped or now - self.start > 600 or rss > 4 * 1024**3 or size > 64 * 1024**2:
            raise TimeoutError(f"resource/signal cap: rss={rss}, bytes={size}, stopped={self.stopped}")

    def csv_rows(self, path: Path):
        with path.open(newline="") as handle:
            for index, row in enumerate(csv.DictReader(handle), 1):
                if index % 2000 == 0:
                    self.tick(path.name, index)
                yield row

    def pin(self, path: Path) -> str:
        digest = hashlib.sha256()
        count = 0
        with path.open("rb") as handle:
            for chunk in iter(lambda: handle.read(1 << 20), b""):
                digest.update(chunk)
                count += len(chunk)
                self.tick(f"hash:{path.name}", count)
        result = digest.hexdigest()
        self.writers["sources"].writerow({"path": str(path.relative_to(ROOT)), "sha256": result, "bytes": count})
        return result

    def run(self) -> None:  # noqa: C901
        paths = {
            name: BASE / f"{INPUT}-{name}.csv"
            for name in ("rows", "aliases", "mass-lifts", "missing-runs", "collision-lags")
        }
        for path in paths.values():
            self.pin(path)
        check_equal(self.pin(ORACLE), ORACLE_HASH, "oracle hash")
        rows = {row_key(row): row for row in self.csv_rows(paths["rows"])}
        expected_keys = {
            (n, u, n - u)
            for n in range(5, 29)
            for u in range(1, n)
            if 0 < n - u < u and math.gcd(n, u) == 1 and 2**n - 3**u > 1
        }
        check_equal(set(rows), expected_keys, "row allowlist")
        aliases = {row_key(row): row for row in self.csv_rows(paths["aliases"])}
        oracle = {}
        oracle_total = 0
        for row in self.csv_rows(ORACLE):
            key = (*row_key(row), int(row["profile_index"]))
            if key in oracle:
                raise ArithmeticError(f"duplicate oracle locator {key}")
            oracle[key] = int(row["flat_endpoint"])
            oracle_total += 1
        check_equal(oracle_total, 528700, "oracle population")
        masses = {key: array("Q") for key in rows}
        matched = Counter()
        profiles = 0
        for record in self.csv_rows(paths["mass-lifts"]):
            key = row_key(record)
            meta = rows[key]
            index = int(record["profile_index"])
            check_equal(index, len(masses[key]) + 1, (key, "profile locator"))
            denominator = 2 ** key[0] - 3 ** key[1]
            mass, phase, lift = (int(record[field]) for field in ("positive_mass", "phase", "lift"))
            check_equal(int(meta["D"]), denominator, (key, "D"))
            check_equal((lift, phase), divmod(mass, denominator), (key, index, "lift"))
            endpoint = (1 + int(meta["kappa"]) * mass) % denominator
            check_equal(int(record["computed_endpoint"]), endpoint, (key, index, "map"))
            check_equal(int(record["source_endpoint"]), endpoint, (key, index, "source"))
            locator = (*key, index)
            if locator in oracle:
                check_equal(oracle.pop(locator), endpoint, (key, index, "oracle"))
                matched[key] += 1
            masses[key].append(mass)
            profiles += 1
        check_equal(len(oracle), 0, "unmatched oracle records")
        check_equal(profiles, 4646114, "mass population")
        self.state.update(profiles=profiles, oracle_matches=sum(matched.values()))
        self.tick("mass_replay_complete", profiles, force=True)
        original_lags = {(row_key(row), int(row["lag"])): row for row in self.csv_rows(paths["collision-lags"])}
        run_iter = iter(self.csv_rows(paths["missing-runs"]))
        totals = Counter()
        for key, meta in rows.items():
            denominator, width = int(meta["D"]), int(meta["W"])
            zero = (-pow(int(meta["kappa"]), -1, denominator)) % denominator
            check_equal(zero, int(meta["zero_phase"]), (key, "zero phase"))
            values = sorted(masses.pop(key))
            check_equal(len(values), math.comb(key[0], key[1]) // key[0], (key, "population"))
            check_equal(len(set(values)), len(values), (key, "mass injectivity"))
            check_equal((values[0], values[-1]), (0, width), (key, "width"))
            phase_lifts = sorted((mass % denominator, mass // denominator) for mass in values)
            phases = []
            pair_counts, fiber_counts = Counter(), Counter()
            lifts = []
            last_phase = -1
            for phase, lift in phase_lifts:
                if phase != last_phase:
                    pairs, fibers = lag_counts(lifts)
                    pair_counts.update(pairs)
                    fiber_counts.update(fibers)
                    phases.append(phase)
                    last_phase, lifts = phase, []
                lifts.append(lift)
            pairs, fibers = lag_counts(lifts)
            pair_counts.update(pairs)
            fiber_counts.update(fibers)
            check_equal(len(phases), int(meta["occupied_phases"]), (key, "occupied"))
            for lag in pair_counts:
                old = original_lags.pop((key, lag))
                check_equal(pair_counts[lag], int(old["unordered_pairs"]), (key, lag, "pairs"))
                check_equal(fiber_counts[lag], int(old["contributing_fibers"]), (key, lag, "fibers"))
                self.writers["lags"].writerow(
                    dict(zip(("n", "u", "z"), key))
                    | {"lag": lag, "pairs": pair_counts[lag], "fibers": fiber_counts[lag]}
                )
            stats = Counter()
            for left, right in zip([-1, *phases], [*phases, denominator]):
                if right - left <= 1:
                    continue
                lo, hi = left + 1, right - 1
                stored = next(run_iter)
                check_equal(row_key(stored), key, "run row order")
                check_equal((int(stored["start"]), int(stored["end"])), (lo, hi), (key, "run boundaries"))
                cap = max(0, (width - lo) // denominator + 1)
                check_equal(int(stored["capacity"]), cap, (key, lo, "capacity"))
                kind = "residual" if cap else "root_excluded"
                check_equal(stored["target_class"], kind, (key, lo, "class"))
                check_equal(int(stored["length"]), hi - lo + 1, (key, lo, "length"))
                ranks = [bisect.bisect_left(values, lo + q * denominator) for q in range(cap)]
                check_equal(json.loads(stored["cut_ranks_json"]), ranks, (key, lo, "ranks"))
                lower = [values[r - 1] if r else None for r in ranks]
                upper = [values[r] if r < len(values) else None for r in ranks]
                check_equal(json.loads(stored["lower_masses_json"]), lower, (key, lo, "lower"))
                check_equal(json.loads(stored["upper_masses_json"]), upper, (key, lo, "upper"))
                stats[kind] += hi - lo + 1
                stats["runs"] += 1
                stats["singleton_runs"] += hi == lo
                stats["max_run"] = max(stats["max_run"], hi - lo + 1)
                if lo <= zero <= hi and key in aliases:
                    alias = aliases[key]
                    check_equal(
                        (lo, hi, hi - lo),
                        tuple(int(alias[field]) for field in ("cut_run_start", "cut_run_end", "cut_aliases")),
                        (key, "zero aliases"),
                    )
                    for i, mass in enumerate(values, 1):
                        check_equal(cut(mass, lo, denominator), cut(mass, zero, denominator), (key, i, "left cut"))
                        check_equal(cut(mass, hi, denominator), cut(mass, zero, denominator), (key, i, "right cut"))
                        if i % 2000 == 0:
                            self.tick(f"cut:{key}", i)
                    self.writers["zero"].writerow(
                        dict(zip(("n", "u", "z"), key))
                        | {
                            "start": lo,
                            "end": hi,
                            "zero_phase": zero,
                            "alias_phase": lo if lo != zero else lo + 1,
                            "cut_aliases": hi - lo,
                            "cut_comparisons": 2 * len(values),
                            "status": "pass",
                        }
                    )
                    totals["zero_rows"] += 1
                    totals["cut_comparisons"] += 2 * len(values)
            check_equal(stats["residual"], int(meta["residual_holes"]), (key, "residual count"))
            check_equal(stats["root_excluded"], int(meta["root_excluded_phases"]), (key, "root count"))
            self.writers["rows"].writerow(
                dict(zip(("n", "u", "z"), key))
                | {"profiles": len(values), "oracle_matches": matched[key], **stats, "status": "pass"}
            )
            totals.update(stats)
            self.tick(f"row:{key}", len(values), force=True)
        check_equal(next(run_iter, None), None, "extra run records")
        check_equal(original_lags, {}, "extra lag records")
        check_equal(totals["zero_rows"], 9, "zero replay rows")
        self.state.update(status="complete", totals=dict(totals))
        self.handles["events"].write(json.dumps(self.state, sort_keys=True) + "\n")
        self.tick("complete", profiles, force=True)


def main() -> int:
    audit = Audit()
    try:
        audit.run()
        return 0
    except Exception as exc:
        audit.state.update(status="failed", error=repr(exc))
        audit.handles["failures"].write(json.dumps(audit.state, sort_keys=True) + "\n")
        for handle in audit.handles.values():
            handle.flush()
        (BASE / f"{OUTPUT}-checkpoint.json").write_text(json.dumps(audit.state, sort_keys=True) + "\n")
        print(json.dumps(audit.state, sort_keys=True), flush=True)
        return 2
    finally:
        for handle in audit.handles.values():
            handle.close()


if __name__ == "__main__":
    raise SystemExit(main())
