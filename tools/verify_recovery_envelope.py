"""Producer-free replay of complete saved finite recovery certificates."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
from math import log2
from pathlib import Path


def replay(seed: int) -> dict:
    x = seed
    peak = seed
    peak_time = peak_odds = odds = 0
    for j in range(486):
        if x > peak:
            peak = x
            peak_time = j
            peak_odds = odds
        if x <= 2 or j == 485:
            return dict(
                seed=seed,
                steps=j,
                end=x,
                peak=peak,
                peak_step=peak_time,
                peak_odds=peak_odds,
                odds=odds,
                alive_last=j - int(x <= 2),
            )
        if x & 1:
            x += 2 * x + 1
            odds += 1
        x //= 2
    raise RuntimeError("Unreachable")


def saved_records(path: Path):
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", newline="") as stream:
        yield from csv.DictReader(stream)


def main():  # noqa: C901 -- sequential complete certificate verification
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, nargs="?")
    parser.add_argument(
        "--recompute", action="store_true", help="Explicitly reproduce both finite envelopes without raw CSVs."
    )
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.directory is None and not args.recompute:
        parser.error("Supply a certificate directory or explicitly request --recompute")
    next_seed = 3
    count = transitions = 0
    greatest = longest = None
    reports = []
    sources = {}
    for phase, cap, d, height in (("A", 191069, 2048, 110), ("B", 2256663, 1024, 100)):
        if args.recompute:
            rows = ({"seed": seed} for seed in range(next_seed, cap, 2))
        else:
            path = args.directory / f"phase-{phase}.csv"
            if not path.exists():
                path = args.directory / f"phase-{phase}.csv.gz"
                if not path.exists():
                    if phase == "A":
                        raise FileNotFoundError(path)
                    break
            sources[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
            rows = saved_records(path)
        for row in rows:
            recorded = {k: int(v) for k, v in row.items()}
            if recorded["seed"] != next_seed or next_seed >= cap:
                raise ValueError("Coverage gap, duplicate or extra seed")
            actual = replay(next_seed)
            if not args.recompute and actual != recorded:
                raise ValueError(f"Replay mismatch at {next_seed}")
            next_seed += 2
            count += 1
            transitions += actual["steps"]
            if greatest is None or actual["peak"] > greatest["peak"]:
                greatest = actual
            if longest is None or actual["alive_last"] > longest["alive_last"]:
                longest = actual
            if count % 65536 == 0:
                print(f"Verified {count} seeds", flush=True)
        if next_seed != cap:
            raise ValueError("Incomplete phase coverage")
        if not 3**306 * (3 * cap + 1) ** 306 * d < 2**485 * (3 * cap) ** 306 * (d - 1):
            raise ValueError("Low-state implication failed")
        bound = d * greatest["peak"] // (d - 1)
        if d**10 != 2**height:
            raise ValueError("Q/height threshold mismatch")
        reports.append(
            dict(
                phase=phase,
                cap_exclusive=cap,
                relative_denominator=d,
                height_threshold=height,
                seeds=count,
                transitions=transitions,
                maximum=greatest,
                longest=longest,
                start_cap=bound,
                start_cap_bits=log2(bound),
                large_start_class_excluded=bound < 2**height,
                earliest_possible_low_visit=485 - longest["alive_last"],
            )
        )
    receipt = dict(
        status="PASS",
        scope="485/306, all486states>2; finite verified recovery envelope",
        source_sha256=sources,
        phases=reports,
    )
    args.output.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
