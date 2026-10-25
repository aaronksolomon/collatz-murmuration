"""Fixed TOPAZ1/06 head diagnoses and terminal-run budgets; no carrier census."""
from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import sys
import time
from typing import Any

HERE = Path(__file__).resolve().parent
CAPS = (960407, 68028, 234461, 416436, 616237, 836618)
V_VALUES = (6291, 5626, 4961, 4296, 3631, 6597)
LOW = 605
LIMIT_SECONDS = 20.0


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def ceildiv(a: int, b: int) -> int:
    return -((-a) // b)


def native_classes(residue: int, modulus: int, cap: int) -> list[dict[str, int]]:
    """Two CRT progressions, counted arithmetically; no starts iterated."""
    result = []
    g = math.gcd(modulus, 12)
    for native in (7, 11):
        if (native - residue) % g:
            continue
        k0 = (((native - residue) // g) * pow(modulus // g, -1, 12 // g)) % (12 // g)
        joint_modulus = modulus * (12 // g)
        address = (residue + modulus * k0) % joint_modulus
        first = address + joint_modulus * ceildiv(LOW - address, joint_modulus)
        count = max(0, (cap - first) // joint_modulus + 1)
        result.append({"residue_mod12": native, "residue": address,
                       "modulus": joint_modulus, "first": first,
                       "count": count, "last": first + (count - 1) * joint_modulus if count else -1})
    return result


def main() -> None:
    started = time.monotonic()
    source_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    counters = {"prefix_updates": 0, "dyadic_extension_tests": 0,
                "position_comparisons": 0, "integer_transitions": 0,
                "budget_power_comparisons": 0, "full_words": 0,
                "rational_transitions": 0}
    positions = [(3**t).bit_length() - 1 for t in range(42)]
    require(positions[0] == 0 and positions[-1] >= 64, "head position coverage")
    for i in range(5):
        j, a = 485 + 1054*i, 306 + 665*i
        for t, pos in enumerate(positions):
            counters["position_comparisons"] += 1
            require(j*t // a == pos, "five subblock heads agree")
    original = [int(p in positions) for p in range(64)]
    require(original[:21] == [int(b) for b in "110110110101101101011"], "original head source fidelity")
    altered = original.copy()
    require(altered[8:10] == [0, 1], "prescribed single adjacent edit")
    altered[8:10] = [1, 0]
    summaries: dict[str, Any] = {}
    records_path = HERE / "repair-checks.jsonl"
    with records_path.open("x", encoding="utf-8") as records:
        def save(row: dict[str, Any]) -> None:
            records.write(json.dumps(row, sort_keys=True, separators=(",", ":")) + "\n")
            records.flush()

        for name, bits in (("original_control", original), ("single_swap", altered)):
            translation, odds, residue = 0, 0, 0
            first_height = None
            first_native: dict[int, Any] = {cap: None for cap in CAPS}
            prior_counts: dict[int, int] = {}
            prior_classes: dict[int, Any] = {}
            for length, bit in enumerate(bits, 1):
                old_translation, old_odds, old_residue = translation, odds, residue
                half_modulus = 1 << (length - 1)
                if bit:
                    translation = 3 * translation + half_modulus
                    odds += 1
                modulus = 2 * half_modulus
                residue = (-translation * pow(3**odds, -1, modulus)) % modulus
                accepted = []
                for candidate in (old_residue, old_residue + half_modulus):
                    numerator = (3**old_odds) * candidate + old_translation
                    require(numerator % half_modulus == 0, "prior cylinder integrality")
                    counters["dyadic_extension_tests"] += 1
                    if (numerator // half_modulus) % 2 == bit:
                        accepted.append(candidate)
                require(accepted == [residue], "unique dyadic lift disagrees")
                counters["prefix_updates"] += 1
                least_positive = residue if residue else modulus
                if first_height is None and least_positive > CAPS[0]:
                    first_height = {"length": length, "address": least_positive,
                                    "previous_address": old_residue or half_modulus}
                counts = {}
                for cap in CAPS:
                    classes = native_classes(residue, modulus, cap)
                    count = sum(row["count"] for row in classes)
                    counts[str(cap)] = count
                    if first_native[cap] is None and count == 0:
                        first_native[cap] = {"length": length,
                            "address": least_positive,
                            "previous_count": prior_counts.get(cap),
                            "previous_classes": prior_classes.get(cap)}
                    prior_counts[cap] = count
                    prior_classes[cap] = classes
                save({"kind": "head", "word": name, "length": length, "bit": bit,
                      "odd_count": odds, "translation": translation,
                      "address": residue, "least_positive": least_positive,
                      "native_counts_by_cap": counts})
            summaries[name] = {"bits": "".join(map(str, bits)),
                "first_height_failure": first_height,
                "first_native_failure_by_cap": {str(k): v for k, v in first_native.items()}}
            print(json.dumps({"completed": name, "first_height_failure": first_height}), flush=True)

        head = "1"*18 + "0"
        expected_prefix = head + "11"
        local_histories = []
        for start in (262143, 786431):
            states, bits = [start], []
            x = start
            for _ in range(21):
                bit = x % 2
                x = (3*x + 1)//2 if bit else x//2
                bits.append(bit)
                states.append(x)
                counters["integer_transitions"] += 1
            require("".join(map(str, bits[:19])) == head, "local H does not match")
            first_mismatch = next((i+1 for i, (a,b) in enumerate(zip(bits, map(int, expected_prefix))) if a != b), None)
            row = {"kind": "local_history", "start": start, "states": states,
                   "bits": "".join(map(str, bits)), "three_unit": start % 3 != 0,
                   "expected_H_then_odd": expected_prefix, "first_mismatch": first_mismatch}
            local_histories.append(row)
            save(row)
        require((1 << 18)-1 == 262143 and 262143 + (1 << 19) == 786431, "fixed H representatives")
        require(786431 <= CAPS[0] < 262143 + 2*(1 << 19), "H representative coverage")
        require(all((1 << j) < 3**min(j,18) for j in range(1,20)), "H not expanding at every prefix")

        universal = {}
        for cap in (960407, 960484):
            lhs = 3**21 * (cap+1)
            rhs = 1 << 54
            require(lhs < rhs, "uniform 54-bit budget")
            universal[str(cap)] = {"lhs": lhs, "rhs": rhs, "strict": True}
        budgets = []
        for v in V_VALUES:
            target = 1 << v
            lo, hi = 0, v
            while hi-lo > 1:
                mid = (lo+hi)//2
                counters["budget_power_comparisons"] += 1
                if 3**mid * (CAPS[0]+1) >= target:
                    hi = mid
                else:
                    lo = mid
            left = 3**(hi-1)*(CAPS[0]+1)
            right = 3**hi*(CAPS[0]+1)
            counters["budget_power_comparisons"] += 2
            require(left < target <= right, "budget threshold not minimal")
            budgets.append({"total_odd_count": v, "least_prior_odd_count": hi,
                            "maximum_residual_odd_run": v-hi,
                            "left_strict": True, "right_weak": True,
                            "left_sha256": hashlib.sha256(hex(left).encode()).hexdigest(),
                            "right_sha256": hashlib.sha256(hex(right).encode()).hexdigest()})
        require(counters["prefix_updates"] == 128, "prefix work bound")
        require(counters["dyadic_extension_tests"] == 256, "lift work bound")
        require(counters["position_comparisons"] == 210, "position work bound")
        require(counters["integer_transitions"] == 42, "integer work bound")
        require(counters["budget_power_comparisons"] <= 100, "power comparison bound")
        require(time.monotonic()-started < LIMIT_SECONDS, "wall bound")
    summary = {"status": "PASS_FIXED_REPAIR_CHECKS", "author_check_only": True,
        "row": [10456,6597], "python": sys.version.split()[0],
        "heads": summaries, "local_histories": local_histories,
        "uniform_budget": universal, "tail_budgets": budgets, "counters": counters,
        "elapsed_seconds": time.monotonic()-started,
        "sha256": {Path(__file__).name: source_hash,
                   records_path.name: hashlib.sha256(records_path.read_bytes()).hexdigest()}}
    with (HERE / "repair-summary.json").open("x", encoding="utf-8") as fh:
        json.dump(summary, fh, indent=2, sort_keys=True)
        fh.write("\n")
    total_bytes = sum((HERE/name).stat().st_size for name in
                      ("repair_budget.py", "repair-checks.jsonl", "repair-summary.json"))
    require(total_bytes < 200_000, "output byte limit")
    print(json.dumps({"status": summary["status"], "counters": counters,
                      "tail_budgets": budgets, "bytes": total_bytes}, sort_keys=True), flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(json.dumps({"status": "FAIL", "error_type": type(exc).__name__, "error": str(exc)}), flush=True)
        raise
