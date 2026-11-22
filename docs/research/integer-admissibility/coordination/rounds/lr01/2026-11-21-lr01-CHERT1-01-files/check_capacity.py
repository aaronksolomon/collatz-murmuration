"""Exact algebraic low-ascent packing; no native carrier search."""

from __future__ import annotations

import heapq
import json
import math
import platform
from fractions import Fraction
from pathlib import Path


def encoded(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def next_allowed(q: int, e: int) -> int:
    q += (q + 1) % 2
    while (2**e * q - 1) % 3 == 0:
        q += 2
    return q


def main() -> None:
    destination = Path(__file__).with_name("capacity.json")
    destination.write_text(json.dumps({"status": "running", "selected": 0}) + "\n")
    print("Starting exact 20-progression, 219-source capacity check", flush=True)
    threshold, count, floor_b, floor_a = 2**20, 219, 2256663, 191069
    heap: list[tuple[int, int, int]] = []
    intervals = []
    for e in range(1, 21):
        divisor = 2 * 3 ** (e - 1)
        lower = (threshold + divisor) // divisor
        upper = threshold // 2**e
        q = next_allowed(lower, e)
        intervals.append({"e": e, "q_lower": lower, "q_upper": upper, "first_q": q})
        if q <= upper:
            heapq.heappush(heap, (2**e * q - 1, e, q))
    selected = []
    while len(selected) < count:
        require(bool(heap), "Fewer than 219 eligible values")
        value, e, q = heapq.heappop(heap)
        require(value < threshold and value % 2 == 1 and value % 3 != 0, "Eligibility residue failed")
        last_odd = 2 * 3 ** (e - 1) * q - 1
        require(last_odd >= threshold, "Ascent cannot escape low band")
        selected.append({"value": value, "e": e, "q": q, "last_ascent_odd": last_odd})
        new_q = next_allowed(q + 2, e)
        if new_q <= threshold // 2**e:
            heapq.heappush(heap, (2**e * new_q - 1, e, new_q))
    values = [entry["value"] for entry in selected]
    require(values == sorted(set(values)), "Generation not strictly sorted and distinct")
    theta = Fraction(3**306, 2**485)
    target = (1 - (1 - theta) / 4) / theta
    high_product = Fraction(3 * floor_b + 1, 3 * floor_b) ** 87
    packing = high_product * math.prod((Fraction(3 * v + 1, 3 * v) for v in values), start=Fraction(1))
    one_path_six = Fraction(8192, 8191) * high_product * Fraction(3 * floor_a + 1, 3 * floor_a) ** 207 * Fraction(3 * 8191 + 1, 3 * 8191) ** 6
    result = {
        "status": "completed", "python": platform.python_version(),
        "domain": {"H": threshold, "progressions": 20, "selected": count, "M_A": floor_a, "M_B": floor_b},
        "progression_intervals": intervals, "selected": selected,
        "smallest": values[0], "largest": values[-1],
        "target_product": encoded(target), "packing_product": encoded(packing),
        "packing_excludes_no_low_descents": packing < target,
        "one_record_path_at_most_six_low_outside_product": encoded(one_path_six),
        "one_record_path_requires_seven_low_outside": one_path_six < target,
        "approximate_target_log": math.log(float(target)),
        "approximate_packing_log": math.log(float(packing)),
        "approximate_one_path_six_log": math.log(float(one_path_six)),
        "boundary": "Eligible values are a relaxation, not a joined path; no orbit census or basin computation.",
    }
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: result[key] for key in ["status", "smallest", "largest", "packing_excludes_no_low_descents", "one_record_path_requires_seven_low_outside", "approximate_target_log", "approximate_packing_log", "approximate_one_path_six_log"]}), flush=True)


if __name__ == "__main__":
    main()
