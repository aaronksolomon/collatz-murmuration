"""Four preregistered long-delay inputs; native count re-entry diagnostics."""

from __future__ import annotations

import hashlib
import json
import time
from pathlib import Path

from family_probe import A, B, C, N, U, better, detail, step, write_json

HERE = Path(__file__).resolve().parent
SEEDS = (63728127, 670617279, 9780657630, 75128138247)


def main() -> None:
    start = time.monotonic()
    cpu = time.process_time()
    reports = []
    best = {}
    selected_paths = {}
    occurrences = transitions = tested = 0
    status = "running"
    with (HERE / "delay-progress.jsonl").open("w") as progress, (HERE / "delay-windows.jsonl").open("w") as rows:
        for seed in SEEDS:
            if time.monotonic() - start > 30 or time.process_time() - cpu > 10 or rows.tell() > 16 * 1024**2:
                status = "partial_resource_stop"
                break
            states = [seed]
            odds = [0]
            while states[-1] > 2 and len(states) <= 2048:
                if states[-1].bit_length() > 4096:
                    raise ValueError("Integer resource ceiling exceeded")
                odds.append(odds[-1] + (states[-1] & 1))
                states.append(step(states[-1]))
            transitions += len(states) - 1
            count_values = []
            eligible_offsets = []
            for j in range(max(0, len(states) - N)):
                if states[j + N] <= 2:
                    continue
                tested += 1
                count = odds[j + N] - odds[j]
                count_values.append(count)
                if count != U:
                    continue
                x, y = states[j], states[j + N]
                row = {"origin": "supplied_delay", "seed": str(seed), "offset": j,
                       "x": str(x), "y": str(y), "signed_miss": str(y - x),
                       "n": N, "u": U, "rho": str(A * y - C * x)}
                rows.write(json.dumps(row, separators=(",", ":")) + "\n")
                rows.flush()
                occurrences += 1
                eligible_offsets.append(j)
                strata = ["overall", "small" if x <= B else "large"]
                if y < x and min(states[j + 1:j + N]) >= x:
                    strata.append("first_descent_485")
                for stratum in strata:
                    if better(row, best.get(stratum)):
                        best[stratum] = row
                        selected_paths[x] = states[j:j + N + 1]
            plateaus = []
            for j in eligible_offsets:
                if plateaus and j == plateaus[-1][1] + 1:
                    plateaus[-1][1] = j
                else:
                    plateaus.append([j, j])
            report = {"seed": str(seed), "transitions": len(states) - 1,
                      "total_odds": odds[-1], "terminated": states[-1] <= 2,
                      "first_window_count": count_values[0] if count_values else None,
                      "maximum_window_count": max(count_values, default=None),
                      "minimum_window_count": min(count_values, default=None),
                      "eligible_offsets": eligible_offsets, "eligible_plateaus": plateaus}
            reports.append(report)
            progress.write(json.dumps(report, separators=(",", ":")) + "\n")
            progress.flush()
            print(json.dumps(report), flush=True)
        else:
            status = "completed_declared_inputs"
    unique = {int(row["x"]): row for row in best.values()}
    witnesses = {str(x): detail(row, selected_paths[x]) for x, row in unique.items()}
    write_json(HERE / "delay-witnesses.json", {"selected": best, "witnesses": witnesses})
    summary = {"status": status, "seeds": SEEDS, "transitions": transitions,
               "windows_tested": tested, "eligible_occurrences": occurrences,
               "reports": reports, "best": best,
               "selected_decimals": {x: w["decimals"] for x, w in witnesses.items()},
               "producer_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               "diagnostic_dependency_sha256": hashlib.sha256((HERE / "family_probe.py").read_bytes()).hexdigest(),
               "elapsed_wall_seconds": time.monotonic() - start,
               "elapsed_cpu_seconds": time.process_time() - cpu}
    write_json(HERE / "delay-summary.json", summary)
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
