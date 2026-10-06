"""Stream independently replayed tails, stratified by exact 75-bit odd weight."""

from __future__ import annotations

import argparse
import json
import random
import time
from pathlib import Path

from tools.probe_dx_envelope import prefix_layers
from tools.probe_dx_family_lab import Stream
from tools.probe_dx_prefix_cover import legal_prefix
from tools.probe_dx_survivor_tails import HORIZONS, LARGE_ROW, survival, trace_root, unrank_prefix


def weight_completions(n: int, u: int, depth: int, final_weight: int) -> list[list[int]]:
    if not 0 <= depth <= n or not legal_prefix(n, u, depth, final_weight):
        raise ValueError("invalid weight stratum")
    counts = [[0] * (depth + 2) for _ in range(depth + 1)]
    counts[depth][final_weight] = 1
    for b in range(depth - 1, -1, -1):
        for q in range(b + 1):
            if legal_prefix(n, u, b, q):
                counts[b][q] = counts[b + 1][q] + counts[b + 1][q + 1]
    return counts


def main() -> None:  # noqa: C901 -- explicit exhaustive/sampled strata and cap dispositions
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = Stream(
        args.output, {"schema": "dx-weight-tails-v1", "seed": 2026091303, "per_stratum": 2000, "seconds": 300}
    )
    status = "complete"
    rng = random.Random(2026091303)
    try:
        with (
            (args.output / "accepted.jsonl").open("x") as accepted,
            (args.output / "summary.jsonl").open("x") as summary,
        ):
            populations = dict(prefix_layers(*LARGE_ROW, 75))[75]
            for q, population in sorted(populations.items()):
                counts = weight_completions(*LARGE_ROW, 75, q)
                if counts[0][0] != population:
                    raise ArithmeticError("independent stratum population mismatch")
                exhaustive = population <= 2000
                target = min(population, 2000)
                totals = {h: [0, 0] for h in HORIZONS}
                completed = worst = 0
                for index in range(target):
                    if time.monotonic() - output.start >= 300:
                        status = "time_cap"
                        break
                    rank = index if exhaustive else rng.randrange(population)
                    root, endpoint, weight, prefix = unrank_prefix(counts, rank)
                    accepted.write(
                        json.dumps(dict(stratum=q, population=population, index=index, rank=rank, root=root)) + "\n"
                    )
                    accepted.flush()
                    record = trace_root(*LARGE_ROW, root, 1000, 1 << 71)
                    output.emit(
                        dict(stratum=q, population=population, exhaustive=exhaustive, index=index, rank=rank, **record)
                    )
                    if (
                        weight != q
                        or record["initial_weight"] != q
                        or record["initial_state"] != endpoint
                        or record["parity"][:75] != prefix
                    ):
                        raise ArithmeticError("stratified unranking/replay mismatch; root persisted")
                    completed += 1
                    for h in HORIZONS:
                        totals[h][0] += survival(record, h)
                        totals[h][1] += survival(record, h, True)
                    if record["last_depth"] > worst:
                        worst = record["last_depth"]
                        output.event(
                            "worst_history", stratum=q, root=root, depth=worst, first_failure=record["first_failure"]
                        )
                    if completed % 256 == 0:
                        output.event("progress", stratum=q, completed=completed, target=target, survival_counts=totals)
                for h in HORIZONS:
                    row = dict(
                        stratum=q,
                        population=population,
                        exhaustive=exhaustive and completed == target,
                        completed=completed,
                        status=status,
                        horizon=h,
                        canonical_survivors=totals[h][0],
                        screened_survivors=totals[h][1],
                        worst_depth=worst,
                    )
                    summary.write(json.dumps(row) + "\n")
                    summary.flush()
                output.event(
                    "stratum_done", stratum=q, completed=completed, target=target, worst_depth=worst, status=status
                )
                if status != "complete":
                    break
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
