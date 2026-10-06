"""Audit cross-root, variable-time reuse of exact lower-barrier failure tails."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import OrderedDict
from dataclasses import dataclass
from pathlib import Path

from tools.probe_dx_family_lab import Stream
from tools.probe_dx_prefix_cover import legal_prefix
from tools.probe_dx_survivor_tails import LARGE_ROW


@dataclass(frozen=True)
class Certificate:
    length: int
    threshold: int
    source: int
    source_depth: int


def transfers(n: int, u: int, depth: int, weight: int, certificate: Certificate) -> bool:
    return depth + certificate.length <= n and n * weight - u * depth < certificate.threshold


def replay(record: dict[str, str], n: int, u: int) -> list[tuple[int, int, int]]:
    root = int(record["root"])
    state, q = root, 0
    path = [(0, q, state)]
    failure = 0
    for b, char in enumerate(record["parity"], 1):
        bit = state & 1
        if str(bit) != char:
            raise ArithmeticError("saved parity mismatch")
        state = (3 * state + 1) // 2 if bit else state // 2
        q += bit
        path.append((b, q, state))
        if not failure and not legal_prefix(n, u, b, q):
            failure = b
    if (failure, state, q) != (int(record["first_failure"]), int(record["last_state"]), int(record["last_weight"])):
        raise ArithmeticError("saved terminal witness mismatch")
    if failure and (failure != len(path) - 1 or n * q >= u * failure):
        raise ArithmeticError("input must end at its first lower-barrier failure")
    return path


def score_path(path: list[tuple[int, int, int]], cache: OrderedDict[int, Certificate], n: int, u: int) -> dict:
    end = path[-1][0]
    for b, q, state in path[75:-1]:
        certificate = cache.get(state)
        if certificate is not None and transfers(n, u, b, q, certificate):
            return dict(
                hit=True,
                hit_depth=b,
                endpoint=state,
                witness_root=certificate.source,
                source_depth=certificate.source_depth,
                certificate_length=certificate.length,
                margin=certificate.threshold - (n * q - u * b),
                saved_steps=end - b,
            )
    return dict(
        hit=False,
        hit_depth=-1,
        endpoint=0,
        witness_root=0,
        source_depth=-1,
        certificate_length=0,
        margin=0,
        saved_steps=0,
    )


def cache_path(
    path: list[tuple[int, int, int]], cache: OrderedDict[int, Certificate], root: int, n: int, u: int, limit: int
) -> int:
    end, final_weight, _ = path[-1]
    evictions = 0
    for b, q, state in path[75:-1]:
        candidate = Certificate(end - b, u * (end - b) - n * (final_weight - q), root, b)
        old = cache.get(state)
        if old is None:
            if len(cache) >= limit:
                cache.popitem(last=False)
                evictions += 1
            cache[state] = candidate
        elif candidate.threshold > old.threshold:
            cache[state] = candidate
    return evictions


def run_cohort(source: Path, screened: bool, output: Stream, accepted, deadline: float) -> dict:
    n, u = LARGE_ROW
    cache: OrderedDict[int, Certificate] = OrderedDict()
    seen = set()
    counts = dict(
        inputs=0,
        screen_skips=0,
        duplicates=0,
        unique=0,
        unresolved=0,
        hits=0,
        independent_tail_steps=0,
        saved_steps=0,
        evictions=0,
    )
    status = "complete"
    with source.open() as handle:
        for record in csv.DictReader(handle):
            if time.monotonic() >= deadline:
                status = "time_cap"
                break
            counts["inputs"] += 1
            root = int(record["root"])
            if screened and (root < 1 << 71 or root % 3 == 0):
                counts["screen_skips"] += 1
                continue
            if root in seen:
                counts["duplicates"] += 1
                continue
            seen.add(root)
            accepted.write(
                json.dumps(dict(source=str(source), screened=screened, input_index=counts["inputs"] - 1, root=root))
                + "\n"
            )
            accepted.flush()
            path = replay(record, n, u)
            counts["unique"] += 1
            if int(record["first_failure"]) == 0:
                counts["unresolved"] += 1
                output.event("unresolved", source=str(source), screened=screened, root=root)
                continue
            score = score_path(path, cache, n, u)
            independent = path[-1][0] - 75
            counts["independent_tail_steps"] += independent
            counts["saved_steps"] += score["saved_steps"]
            counts["hits"] += score["hit"]
            counts["evictions"] += cache_path(path, cache, root, n, u, 200000)
            output.emit(dict(source=str(source), screened=screened, root=root, independent_steps=independent, **score))
            if counts["unique"] % 256 == 0:
                output.event("progress", source=str(source), screened=screened, cache_size=len(cache), **counts)
    return dict(source=str(source), screened=screened, status=status, cache_size=len(cache), **counts)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = Stream(args.output, {"schema": "dx-tail-reuse-v1", "seconds": 180, "cache_limit": 200000})
    status = "complete"
    try:
        with (
            (args.output / "accepted.jsonl").open("x") as accepted,
            (args.output / "summary.jsonl").open("x") as summary,
        ):
            for folder in ("DX-H1-01", "DX-H2-01", "DX-H4-01"):
                for screened in (False, True):
                    row = run_cohort(
                        Path("working_data/direct_exclusion") / folder / "rows.csv",
                        screened,
                        output,
                        accepted,
                        output.start + 180,
                    )
                    summary.write(json.dumps(row) + "\n")
                    summary.flush()
                    output.event("cohort_done", **row)
                    if row["status"] != "complete":
                        status = row["status"]
                        return
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
