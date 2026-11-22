"""Exact finite capacity for complete native ascent visits; joining relaxed."""

from __future__ import annotations

import hashlib
import json
import math
import platform
import time
from collections import defaultdict
from fractions import Fraction
from pathlib import Path


def encoded(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def main() -> None:
    started = time.monotonic()
    destination = Path(__file__).with_name("channels.json")
    destination.write_text(json.dumps({"status": "running", "phase": "generation"}) + "\n")
    h, truncation, budget, high_count, floor_b = 2**20, 2**17, 219, 87, 2256663
    baseline_factor = Fraction(3 * truncation + 1, 3 * truncation)
    exit_factor = Fraction(3 * h + 1, 3 * h)
    groups: dict[int, list[dict]] = defaultdict(list)
    options = []
    for e in range(1, 21):
        denominator = 2 * 3 ** (e - 1)
        q_min = (h + denominator) // denominator
        q_max = truncation // 2**e
        q_min += (q_min + 1) % 2
        for q in range(q_min, q_max + 1, 2):
            value = 2**e * q - 1
            if value % 3 == 0:
                continue
            require(value < truncation, "Truncation bound failed")
            require(2 * 3 ** (e - 1) * q - 1 >= h, "Ineligible start")
            states = []
            current = value
            while current < h:
                require(current % 2 == 1 and (3 * current + 1) % 4 == 2, "Non-one valuation before exit")
                states.append(current)
                current = (3 * current + 1) // 2
                require(len(states) <= 20, "Ascent length cap exceeded")
            r = len(states)
            low_product = Fraction(value + 1, value) / Fraction(current + 1, current)
            direct = math.prod((Fraction(3 * v + 1, 3 * v) for v in states), start=Fraction(1))
            require(low_product == direct, "Ascent product identity mismatch")
            score = low_product * exit_factor / baseline_factor ** (r + 1)
            option = {"start": value, "e": e, "q": q, "low_states": states, "exit": current,
                      "low_count": r, "cost_with_exit": r + 1, "low_product": encoded(low_product),
                      "score": score, "profitable": score > 1}
            options.append(option)
            if score > 1:
                groups[current].append(option)
    require(len(options) < 1000, "Preregistered option cap exceeded")
    print(json.dumps({"phase": "generation_completed", "options": len(options), "profitable_groups": len(groups)}), flush=True)
    serialized_options = [{key: (encoded(value) if key == "score" else value) for key, value in option.items()} for option in sorted(options, key=lambda item: item["start"])]
    destination.write_text(json.dumps({"status": "running", "phase": "dynamic_program", "options": serialized_options}, indent=2) + "\n")
    dp: list[tuple[Fraction, tuple[int, ...]] | None] = [None] * (budget + 1)
    dp[0] = (Fraction(1), ())
    group_items = sorted(groups.items())
    for group_index, (exit_state, group) in enumerate(group_items, start=1):
        updated = dp.copy()
        for cost, previous in enumerate(dp):
            if previous is None:
                continue
            score0, choices = previous
            for option in group:
                new_cost = cost + option["cost_with_exit"]
                if new_cost > budget:
                    continue
                candidate = score0 * option["score"]
                old = updated[new_cost]
                if old is None or candidate > old[0]:
                    updated[new_cost] = (candidate, choices + (option["start"],))
        dp = updated
        if group_index % 20 == 0 or group_index == len(group_items):
            current_best = max(item[0] for item in dp if item is not None)
            print(json.dumps({"groups_completed": group_index, "groups_total": len(group_items), "best_score": float(current_best)}), flush=True)
            destination.write_text(json.dumps({"status": "running", "phase": "dynamic_program", "groups_completed": group_index,
                                               "options": serialized_options, "current_best_score": encoded(current_best)}, indent=2) + "\n")
        require(time.monotonic() - started < 29, "Computation time ceiling reached")
    best_cost, best = max(((cost, item) for cost, item in enumerate(dp) if item is not None), key=lambda item: item[1][0])
    score, choice_starts = best
    baseline = Fraction(3 * floor_b + 1, 3 * floor_b) ** high_count * baseline_factor**budget
    capacity = baseline * score
    theta = Fraction(3**306, 2**485)
    target = (1 - (1 - theta) / 4) / theta
    choices = [option for option in serialized_options if option["start"] in choice_starts]
    digest = hashlib.sha256()
    dp_summary = []
    for cost, item in enumerate(dp):
        text_value = "none" if item is None else f"{item[0].numerator}/{item[0].denominator}"
        digest.update(f"{cost}:{text_value}\n".encode())
        if item is not None:
            dp_summary.append({"cost": cost, "approximate_best_log_score": math.log(float(item[0]))})
    result = {"status": "completed", "python": platform.python_version(),
              "domain": {"H": h, "T": truncation, "budget": budget, "first_high_count": high_count, "M_B": floor_b},
              "options": serialized_options, "option_count": len(options), "profitable_groups": len(groups),
              "dp_summary": dp_summary, "exact_final_dp_sha256": digest.hexdigest(),
              "selected_options": choices, "selected_cost": best_cost, "filler_slots": budget - best_cost,
              "capacity": encoded(capacity), "target": encoded(target), "best_score": encoded(score),
              "excludes_no_low_rank_descents": capacity < target,
              "approximate_capacity_log": math.log(float(capacity)), "approximate_target_log": math.log(float(target)),
              "elapsed_seconds": time.monotonic() - started,
              "scope": "Exact upper bound in a symbolic channel relaxation; no high-excursion joining, native target attainment, or carrier census."}
    destination.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({key: result[key] for key in ["status", "option_count", "profitable_groups", "selected_cost", "filler_slots", "excludes_no_low_rank_descents", "approximate_capacity_log", "approximate_target_log", "elapsed_seconds"]}), flush=True)


if __name__ == "__main__":
    main()
