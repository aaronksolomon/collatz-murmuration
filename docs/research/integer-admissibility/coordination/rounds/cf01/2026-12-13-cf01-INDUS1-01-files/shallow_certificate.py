"""Exact finite orbit certificate for the CF01 minimum-degree reduction."""
from __future__ import annotations

import json
import resource
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SEEDS = list(range(1, 128, 2))
WALL_SECONDS = 60
DEGREE_LIMIT = 2048
STEP_LIMIT = 100000


def step(f: int) -> int:
    if f & 1:
        return ((f << 2) ^ (f << 1) ^ f ^ 1) >> 1
    return f >> 1


def canonical(cycle: list[int]) -> list[int]:
    index = cycle.index(min(cycle))
    return cycle[index:] + cycle[:index]


def main() -> None:
    resource.setrlimit(resource.RLIMIT_AS, (512 * 1024**2, 512 * 1024**2))
    start = time.monotonic()
    edges: dict[int, int] = {}
    labels: dict[int, int] = {}
    cycles: dict[int, list[int]] = {}
    outcomes: list[dict[str, object]] = []
    maximum_degree = 0
    with (ROOT / "progress.jsonl").open("w") as progress, (ROOT / "edges.jsonl").open("w") as edge_log:
        for seed in SEEDS:
            path: list[int] = []
            local: dict[int, int] = {}
            f = seed
            failure = None
            while f not in labels and f not in local:
                if time.monotonic() - start > WALL_SECONDS:
                    failure = "wall_limit"
                    break
                if len(path) >= STEP_LIMIT:
                    failure = "step_limit"
                    break
                if f.bit_length() - 1 > DEGREE_LIMIT:
                    failure = "degree_limit"
                    break
                local[f] = len(path)
                path.append(f)
                maximum_degree = max(maximum_degree, f.bit_length() - 1)
                nxt = step(f)
                if nxt == 0:
                    raise ValueError("A nonzero trajectory unexpectedly reached zero")
                edges[f] = nxt
                edge_log.write(json.dumps([f, nxt]) + "\n")
                f = nxt
                if len(path) % 1000 == 0:
                    edge_log.flush()
                    print(json.dumps({"seed": seed, "steps": len(path), "degree": f.bit_length() - 1}), flush=True)
            if failure:
                result = {"seed": seed, "status": failure, "new_steps": len(path), "last": f}
                outcomes.append(result)
                progress.write(json.dumps(result) + "\n")
                progress.flush()
                edge_log.flush()
                print(json.dumps(result), flush=True)
                break
            if f in labels:
                label = labels[f]
            else:
                cycle = canonical(path[local[f]:])
                label = cycle[0]
                cycles[label] = cycle
            for item in path:
                labels[item] = label
            result = {"seed": seed, "status": "resolved", "cycle": label, "new_steps": len(path)}
            outcomes.append(result)
            progress.write(json.dumps(result) + "\n")
            progress.flush()
            edge_log.flush()
            print(json.dumps(result), flush=True)
    cycle_data = [
        {
            "representative": rep,
            "states": cyc,
            "length": len(cyc),
            "odd_count": sum(f & 1 for f in cyc),
            "word": "".join(str(f & 1) for f in cyc),
            "minimum_degree": min(f.bit_length() - 1 for f in cyc),
        }
        for rep, cyc in sorted(cycles.items())
    ]
    certificate = {
        "field": "F2",
        "multiplier_mask": 7,
        "seeds": SEEDS,
        "outcomes": outcomes,
        "complete": len(outcomes) == len(SEEDS) and all(r["status"] == "resolved" for r in outcomes),
        "edges": [[f, nxt] for f, nxt in sorted(edges.items())],
        "cycles": cycle_data,
        "maximum_degree": maximum_degree,
        "elapsed_seconds": time.monotonic() - start,
        "limits": {"wall_seconds": WALL_SECONDS, "degree": DEGREE_LIMIT, "steps_per_seed": STEP_LIMIT, "bytes": 512 * 1024**2},
    }
    (ROOT / "certificate.json").write_text(json.dumps(certificate, indent=2) + "\n")
    print(json.dumps({k: certificate[k] for k in ["complete", "maximum_degree", "elapsed_seconds"]} | {"edges": len(edges), "cycles": [{k: c[k] for k in ["representative", "length", "odd_count", "minimum_degree", "word"]} for c in cycle_data]}), flush=True)


if __name__ == "__main__":
    main()
