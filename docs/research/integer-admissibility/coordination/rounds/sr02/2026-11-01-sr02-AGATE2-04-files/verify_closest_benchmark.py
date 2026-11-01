"""Fixed, preregistered whole-native-orbit benchmark; not a root census.

Mathematical source: 2026-11-01-sr02-AGATE2-04-work.md, CNR3/CNR4.
Preregistration commit: f7edde75d5fe3c01df8352be9bf1ee65570dc9e8.
Run with python -I -S. Every native state is retained through first repetition.
"""
from __future__ import annotations
import argparse
import csv
import hashlib
import json
import math
import platform
import resource
import signal
import time
from pathlib import Path

MAX_STEPS = 1100
MAX_TOTAL = 10000
MAX_BITS = 2048
MEMORY = 256 * 1024 * 1024
SECONDS = 10


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path: Path, data: object) -> None:
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    out = parser.parse_args().output_dir
    out.mkdir(parents=True, exist_ok=True)
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY, MEMORY))
    resource.setrlimit(resource.RLIMIT_CPU, (SECONDS, SECONDS))
    start = time.monotonic()
    interrupted = False

    def timeout(_signum: int, _frame: object) -> None:
        nonlocal interrupted
        interrupted = True
    signal.signal(signal.SIGALRM, timeout)
    signal.alarm(SECONDS)

    inputs = []
    for r in range(2, 7):
        for multiplier in (1, 2):
            k = multiplier * 2 * 3 ** (r - 1)
            numerator, denom = (1 << k) - 1, 3 ** r
            assert numerator % denom == 0
            t = numerator // denom
            x = 1 + (1 << (2 * r)) * t
            inputs.append({"id": f"r{r}-s{multiplier}", "r": r, "multiplier": multiplier,
                           "k": k, "t": str(t), "X": str(x)})
    inputs.append({"id": "formulation-X7", "X": "7"})
    assert len(inputs) == 11
    write_json(out / "inputs.json", inputs)
    total = 0
    records = []
    event_path = out / "events.jsonl"

    with event_path.open("w", encoding="utf-8") as events:
        def event(data: dict[str, object]) -> None:
            events.write(json.dumps(data, sort_keys=True) + "\n")
            events.flush()

        for entry in inputs:
            x0 = int(entry["X"])
            states = [x0]
            seen = {x0: 0}
            odd_count = 0
            closest = None
            closest_time = None
            closest_odd = None
            closest_signed = None
            first_descent = None
            first_one = None
            peak, peak_time = x0, 0
            status, reason = "CENSORED", "per-start transition cap"
            repeat_from = None
            event({"event": "start", "id": entry["id"], "X": str(x0)})
            for step in range(1, MAX_STEPS + 1):
                if interrupted or time.monotonic() - start >= SECONDS:
                    reason = "wall-time limit"
                    break
                if total >= MAX_TOTAL:
                    reason = "total transition limit"
                    break
                previous = states[-1]
                odd_count += previous & 1
                x = (3 * previous + 1) // 2 if previous & 1 else previous // 2
                states.append(x)
                total += 1
                error = abs(x - x0)
                if closest is None or error < closest:
                    closest, closest_time = error, step
                    closest_odd, closest_signed = odd_count, x - x0
                if first_descent is None and x < x0:
                    first_descent = step
                if first_one is None and x == 1:
                    first_one = step
                if x > peak:
                    peak, peak_time = x, step
                if x.bit_length() > MAX_BITS:
                    reason = "integer bit-length limit"
                    break
                if x in seen:
                    status, reason = "ALL_TIME_CERTIFIED", "first repeated state exhausts future"
                    repeat_from = seen[x]
                    break
                seen[x] = step
            used = len(states) - 1
            excursion_end = first_descent if first_descent is not None else used
            excursion_error = min(abs(s - x0) for s in states[1:excursion_end + 1])
            precision = None if closest == 0 else 1 - math.log(closest) / math.log(x0)
            row = {
                "input": entry, "status": status, "reason": reason,
                "transitions": used, "total_transitions_to_here": total,
                "states": [str(s) for s in states],
                "closest_error": str(closest), "earliest_closest_time": closest_time,
                "closest_odd_count": closest_odd, "closest_signed_residual": str(closest_signed),
                "closest_state": str(states[closest_time]),
                "closest_row_ratio": {"numerator": str(1 << closest_time),
                                      "denominator": str(3 ** closest_odd)},
                "closest_log_detuning_approx": closest_time * math.log(2) - closest_odd * math.log(3),
                "H_approx": math.log2(x0), "Q_approx": precision,
                "P_approx": None if closest == 0 else math.log2(x0) - math.log2(closest),
                "exact_return_seen": closest == 0,
                "first_descent_time": first_descent,
                "first_descent_state": None if first_descent is None else str(states[first_descent]),
                "excursion_error": str(excursion_error), "peak": str(peak),
                "earliest_peak_time": peak_time, "first_one_time": first_one,
                "repeat_state": str(states[-1]) if repeat_from is not None else None,
                "repeat_time": used if repeat_from is not None else None,
                "repeat_of_time": repeat_from,
                "max_bits": max(s.bit_length() for s in states),
            }
            # Save the entire path even if a prediction or exhaustion check fails.
            case_path = out / f"case-{entry['id']}.json"
            write_json(case_path, row)
            checks = {"future_exhausted": status == "ALL_TIME_CERTIFIED",
                      "no_return_to_start": closest != 0,
                      "final_repeat_is_two": repeat_from is not None and states[-1] == 2}
            if "r" in entry:
                r, k, t = entry["r"], entry["k"], int(entry["t"])
                checks.update({
                    "family_integral": t * 3 ** r == (1 << k) - 1,
                    "native_block_boundaries": len(states) > 2 * r and all(
                        states[2 * j] == 1 + 3 ** j * 4 ** (r-j) * t for j in range(r+1)),
                    "terminal_power_of_two": len(states) > 2 * r and states[2*r] == 1 << k,
                    "closest_error_formula": closest == (x0 + 7) // 8 and (x0+7) % 8 == 0,
                    "earliest_closest_three": closest_time == 3,
                    "minimizer_odd_count_two": closest_odd == 2,
                    "signed_residual_positive": closest_signed == (x0+7)//8,
                    "first_descent_two": first_descent == 2,
                    "excursion_error_formula": excursion_error == (x0-1)//4,
                    "peak_formula": peak == (3*x0+1)//2 and peak_time == 1,
                    "first_one_formula": first_one == 2*r+k,
                    "complete_prefix_length": used == 2*r+k+1,
                })
            else:
                checks.update({
                    "supplied_orbit": states == [7,11,17,26,13,20,10,5,8,4,2,1,2],
                    "first_descent_seven": first_descent == 7,
                    "excursion_error_two": excursion_error == 2,
                    "closest_error_one": closest == 1,
                    "earliest_closest_eight": closest_time == 8,
                    "peak_twenty_six": peak == 26,
                })
            row["checks"] = checks
            write_json(case_path, row)
            compact = {k: v for k, v in row.items() if k != "states"}
            compact["path_file"] = case_path.name
            compact["path_sha256"] = digest(case_path)
            records.append(compact)
            passed = all(checks.values())
            event({"event": "case_complete", "id": entry["id"], "status": status,
                   "transitions": used, "total": total, "checks_pass": passed})
            if not passed:
                write_json(out / "partial-receipt.json", {"cases": records, "status": "FAIL_OR_CENSORED"})
                raise AssertionError(f"Failed/censored {entry['id']}: {checks}")

    signal.alarm(0)
    elapsed = time.monotonic() - start
    receipt = {"status": "PASS_FIXED_CONTROLS_ONLY", "case_count": len(records),
               "native_transitions": total, "censored_count": sum(r["status"] != "ALL_TIME_CERTIFIED" for r in records),
               "exact_return_count": sum(r["exact_return_seen"] for r in records),
               "elapsed_seconds": elapsed, "python": platform.python_version(),
               "limits": {"steps_per_start": MAX_STEPS, "total_steps": MAX_TOTAL,
                          "bits": MAX_BITS, "seconds": SECONDS, "memory_bytes": MEMORY},
               "preregistration_commit": "f7edde75d5fe3c01df8352be9bf1ee65570dc9e8",
               "code_sha256": digest(Path(__file__)), "inputs_sha256": digest(out / "inputs.json"),
               "events_sha256": digest(event_path), "cases": records,
               "interpretation": "Author execution of fixed exact all-time controls; not independent review, not a universal all-time bound."}
    write_json(out / "receipt.json", receipt)
    fields = ["id", "r", "k", "X", "error", "time", "odd_count", "first_descent", "excursion_error", "peak", "transitions", "Q_approx", "status"]
    with (out / "summary.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in records:
            p = row["input"]
            writer.writerow({"id": p["id"], "r": p.get("r", ""), "k": p.get("k", ""), "X": p["X"],
                             "error": row["closest_error"], "time": row["earliest_closest_time"],
                             "odd_count": row["closest_odd_count"], "first_descent": row["first_descent_time"],
                             "excursion_error": row["excursion_error"], "peak": row["peak"],
                             "transitions": row["transitions"], "Q_approx": row["Q_approx"], "status": row["status"]})
    print(json.dumps({k: v for k, v in receipt.items() if k != "cases"}, indent=2))

if __name__ == "__main__":
    main()
