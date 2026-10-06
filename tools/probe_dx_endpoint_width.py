"""Evaluate exact canonical-prefix endpoint multiplicity bounds and a fair-bit model."""

from __future__ import annotations

import argparse
import json
import time
from fractions import Fraction
from pathlib import Path

from tools.probe_dx_envelope import prefix_layers
from tools.probe_dx_family_lab import Stream
from tools.probe_dx_prefix_cover import legal_prefix
from tools.probe_dx_survivor_tails import HORIZONS, LARGE_ROW, POPULATION


def offset_width(n: int, u: int, depth: int, weight: int) -> Fraction:
    if not 2 <= depth <= n or not legal_prefix(n, u, depth, weight) or 2 * u <= n:
        raise ValueError("require a feasible majority-odd prefix")
    return sum(
        (Fraction((1 << min(i * n // u, depth - weight + i)) - (1 << i), 3 ** (i + 1)) for i in range(weight)),
        Fraction(),
    )


def multiplicity_cap(width: Fraction) -> int:
    if width < 0:
        raise ValueError("negative offset width")
    return 1 + width // 4


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    output = Stream(args.output, {"schema": "dx-endpoint-width-v1", "seconds": 60})
    status = "complete"
    try:
        with (args.output / "summary.jsonl").open("x") as summary:
            for depth, counts in prefix_layers(*LARGE_ROW, 1000):
                if time.monotonic() - output.start >= 60:
                    status = "time_cap"
                    break
                if 2 <= depth <= 75:
                    lower = 0
                    largest_cap = 0
                    for q, count in sorted(counts.items()):
                        width = offset_width(*LARGE_ROW, depth, q)
                        cap = multiplicity_cap(width)
                        lower += (count + cap - 1) // cap
                        largest_cap = max(largest_cap, cap)
                        output.emit(dict(depth=depth, weight=q, population=count, width=str(width), cap=cap))
                    record = dict(
                        kind="quotient_bound",
                        depth=depth,
                        population=sum(counts.values()),
                        states_lower=lower,
                        max_cap=largest_cap,
                    )
                    summary.write(json.dumps(record) + "\n")
                    summary.flush()
                    output.event("bound_done", **{k: v for k, v in record.items() if k != "kind"})
                if depth in HORIZONS:
                    probability = Fraction(sum(counts.values()), POPULATION << (depth - 75))
                    record = dict(
                        kind="fair_future_model",
                        horizon=depth,
                        probability=str(probability),
                        decimal=float(probability),
                    )
                    summary.write(json.dumps(record) + "\n")
                    summary.flush()
                    output.event("model_done", horizon=depth, probability=float(probability))
    except BaseException:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
