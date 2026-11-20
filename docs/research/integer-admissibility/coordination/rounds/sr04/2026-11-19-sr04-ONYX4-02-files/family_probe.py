"""Preregistered fixed forced-rise panel; all computations are exact until display."""

from __future__ import annotations

import hashlib
import json
import time
from decimal import Decimal, localcontext
from pathlib import Path

N = 485
U = 306
A = 1 << N
C = 3**U
D = A - C
B = 78533882356
HORIZON = 2048
HERE = Path(__file__).resolve().parent


def step(value: int) -> int:
    return (3 * value + 1) // 2 if value & 1 else value // 2


def write_json(path: Path, value: object) -> None:
    path.write_text(json.dumps(value, indent=2) + "\n", encoding="utf-8")


def better(candidate: dict, previous: dict | None) -> bool:
    if previous is None:
        return True
    left = abs(int(candidate["y"]) - int(candidate["x"])) * int(previous["x"])
    right = abs(int(previous["y"]) - int(previous["x"])) * int(candidate["x"])
    return (left, int(candidate["x"])) < (right, int(previous["x"]))


def detail(record: dict, states: list[int]) -> dict:
    x = int(record["x"])
    counts = [0]
    for value in states[:-1]:
        counts.append(counts[-1] + (value & 1))
    y = states[-1]
    if counts[-1] != U or min(states) <= 2:
        raise ValueError("Selected record failed its stored-path checks")
    rho = A * y - C * x
    if rho <= 0:
        raise ValueError("Affine offset is not positive")
    canonical = max(range(N), key=lambda j: U * j - N * counts[j])
    z = states[canonical]
    rho_can = D * z - 3 ** counts[canonical] * (1 << (N - canonical)) * (x - y)
    odd_min, odd_min_j = min((v, j) for j, v in enumerate(states[:-1]) if v & 1)
    first_descent = next((j for j, v in enumerate(states[1:], 1) if v < x), None)
    with localcontext() as ctx:
        ctx.prec = 100
        dec_x = Decimal(x)
        root_ratio = Decimal(rho) / (Decimal(D) * dec_x)
        delta = Decimal(A) * abs(y - x) / (Decimal(D) * dec_x)
        log2 = Decimal(2).ln()
        alignment = -(delta.ln() / log2) if delta else None
        baseline = -(Decimal(D) / Decimal(A)).ln() / log2
        correction_log2 = (Decimal(A * y) / Decimal(C * x)).ln() / log2
        min_factor_log2 = (Decimal(3 * odd_min + 1) / Decimal(3 * odd_min)).ln() / log2
        displays = {
            "xi_over_x": str(root_ratio),
            "delta_align": str(delta),
            "P_align": str(alignment),
            "row_precision": str(baseline),
            "P_end": str(baseline + alignment) if alignment is not None else "Infinity",
            "log2_x": str(dec_x.ln() / log2),
            "log2_correction": str(correction_log2),
            "minimum_odd_factor_share_of_log_correction": str(min_factor_log2 / correction_log2),
        }
    return {
        **record,
        "rho": str(rho),
        "D": str(D),
        "delta_numerator": str(A * abs(y - x)),
        "delta_denominator": str(D * x),
        "correction_numerator": str(A * y),
        "correction_denominator": str(C * x),
        "word": "".join(str(v & 1) for v in states[:-1]),
        "states": [str(v) for v in states],
        "first_descent": first_descent,
        "minimum": str(min(states)),
        "minimum_step": states.index(min(states)),
        "minimum_odd": str(odd_min),
        "minimum_odd_step": odd_min_j,
        "canonical_step": canonical,
        "canonical_state": str(z),
        "canonical_prefix_odds": counts[canonical],
        "canonical_root_numerator": str(rho_can),
        "decimals": displays,
    }


def main() -> None:
    started = time.monotonic()
    cpu_started = time.process_time()
    panel = [(f"q{q}_a{a}", q * (1 << a) - 1) for q in range(1, 16, 2) for a in range(16, 65)]
    controls = [
        ("receipt_peak", 1988859),
        ("receipt_longest", 1723519),
        ("AGATE4_W1", 417 * (1 << 63) - 1),
        ("ONYX4_W1", 23 * (1 << 94) - 1),
    ]
    if len(panel) != 392 or len({s for _, s in panel}) != 392:
        raise ValueError("Preregistered domain mismatch")
    best: dict[str, dict] = {}
    counters = {"trajectories": 0, "transitions": 0, "windows_tested": 0,
                "eligible_occurrences": 0, "small_occurrences": 0,
                "large_occurrences": 0, "ascending_occurrences": 0,
                "descending_occurrences": 0, "exact_closures": 0,
                "truncated_trajectories": 0}
    distinct: set[int] = set()
    calibrations = []
    selected_states: dict[int, list[int]] = {}
    status = "running"
    progress_path = HERE / "family-progress.jsonl"
    windows_path = HERE / "family-windows.jsonl"
    with progress_path.open("w", encoding="utf-8") as progress, windows_path.open("w", encoding="utf-8") as rows:
        for label, seed in panel + controls:
            if time.monotonic() - started > 60 or time.process_time() - cpu_started > 30 or rows.tell() > 64 * 1024**2:
                status = "partial_resource_stop"
                break
            states = [seed]
            prefix = [0]
            while states[-1] > 2 and len(states) <= HORIZON:
                if states[-1].bit_length() > 4096:
                    status = "partial_integer_limit"
                    break
                prefix.append(prefix[-1] + (states[-1] & 1))
                states.append(step(states[-1]))
            if status == "partial_integer_limit":
                break
            transitions = len(states) - 1
            counters["transitions"] += transitions
            counters["trajectories"] += 1
            counters["truncated_trajectories"] += int(states[-1] > 2)
            count = 0
            for j in range(max(0, len(states) - N)):
                if states[j + N] <= 2:
                    continue
                counters["windows_tested"] += 1
                if prefix[j + N] - prefix[j] != U:
                    continue
                x, y = states[j], states[j + N]
                rho = A * y - C * x
                if rho <= 0:
                    raise ValueError("Native affine identity failed")
                row = {"origin": label, "seed": str(seed), "offset": j,
                       "x": str(x), "y": str(y), "signed_miss": str(y - x),
                       "n": N, "u": U, "rho": str(rho)}
                rows.write(json.dumps(row, separators=(",", ":")) + "\n")
                rows.flush()
                count += 1
                distinct.add(x)
                counters["eligible_occurrences"] += 1
                counters["small_occurrences" if x <= B else "large_occurrences"] += 1
                counters["ascending_occurrences" if y > x else "descending_occurrences"] += int(y != x)
                counters["exact_closures"] += int(y == x)
                strata = ["overall", "small" if x <= B else "large"]
                if y < x and min(states[j + 1:j + N]) >= x:
                    strata.append("first_descent_485")
                for stratum in strata:
                    if better(row, best.get(stratum)):
                        best[stratum] = row
                        selected_states[x] = states[j:j + N + 1]
                if label in {"AGATE4_W1", "ONYX4_W1"} and j == 0:
                    calibrations.append(row)
                    selected_states[x] = states[j:j + N + 1]
            checkpoint = {"label": label, "seed": str(seed), "transitions": transitions,
                          "terminated": states[-1] <= 2, "eligible": count,
                          "counters": counters.copy(), "best": best.copy()}
            progress.write(json.dumps(checkpoint, separators=(",", ":")) + "\n")
            progress.flush()
            if counters["trajectories"] % 32 == 0 or label.startswith("receipt_") or label.endswith("W1"):
                print(json.dumps({"completed": counters["trajectories"], "eligible": counters["eligible_occurrences"],
                                  "transitions": counters["transitions"]}), flush=True)
        else:
            status = "completed_declared_panel"
    unique_selected = {int(row["x"]): row for row in list(best.values()) + calibrations}
    witnesses = {str(x): detail(row, selected_states[x]) for x, row in unique_selected.items()}
    write_json(HERE / "family-witnesses.json", {"selected": best, "calibrations": calibrations, "witnesses": witnesses})
    summary = {"status": status, "counters": counters, "distinct_eligible_starts": len(distinct),
               "declared_seeds": len(panel) + len(controls), "horizon": HORIZON,
               "elapsed_wall_seconds": time.monotonic() - started,
               "elapsed_cpu_seconds": time.process_time() - cpu_started,
               "producer_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
               "best": best,
               "selected_decimals": {x: w["decimals"] for x, w in witnesses.items()}}
    write_json(HERE / "family-summary.json", summary)
    print(json.dumps(summary, indent=2), flush=True)


if __name__ == "__main__":
    main()
