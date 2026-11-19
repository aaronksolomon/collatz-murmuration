"""Independent replay of two prescribed phase/edit controls derived from W1.

No producer imports, random sampling, search, or external dependencies.  Only
W1 and the two fixed entrances stated in the review request are replayed.
"""
from __future__ import annotations

from decimal import Decimal, localcontext
import hashlib
import json
from pathlib import Path


def replay(entrance: int) -> tuple[list[int], str]:
    if entrance <= 2:
        raise ValueError("Expected a positive entrance exceeding two")
    states = [entrance]
    bits: list[str] = []
    for _ in range(485):
        state = states[-1]
        if state % 2:
            bits.append("1")
            states.append((3 * state + 1) // 2)
        else:
            bits.append("0")
            states.append(state // 2)
    return states, "".join(bits)


def describe(states: list[int], word: str) -> dict:
    entrance, endpoint = states[0], states[-1]
    miss = entrance - endpoint
    cut = next(t for t in range(486)
               if states[t] + 1 >= 1 << (486 - t))
    remaining_steps = 485 - cut
    remaining_odds = word[cut:].count("1")
    lift = states[cut] // (1 << remaining_steps)
    floor_log_three_endpoint_over_two = 0
    power = 1
    while 2 * (3 * power) <= endpoint:
        floor_log_three_endpoint_over_two += 1
        power *= 3
    with localcontext() as context:
        context.prec = 70
        quality = (Decimal(entrance) / abs(miss)).ln() / Decimal(entrance).ln()
    return {
        "entrance": entrance,
        "endpoint": endpoint,
        "n": len(word),
        "odd_sources": word.count("1"),
        "positive_miss": miss,
        "word": word,
        "word_sha256": hashlib.sha256(word.encode()).hexdigest(),
        "states_sha256": hashlib.sha256(json.dumps(states, separators=(",", ":")).encode()).hexdigest(),
        "first_four_states": states[:4],
        "minimum": min(states),
        "first_descent": next((t for t in range(1, 486)
                               if states[t] < entrance), None),
        "all_states_gt_two": min(states) > 2,
        "quality_gt_one_tenth_exact": 0 < abs(miss)**10 < entrance**9,
        "quality_description_only": str(quality),
        "canonical_cut": {
            "k": cut,
            "state": states[cut],
            "remaining_steps_N": remaining_steps,
            "remaining_odd_sources_q": remaining_odds,
            "lift_ell": lift,
            "suffix_residue": states[cut] % (1 << remaining_steps),
            "endpoint_quotient_floor": endpoint // 3**remaining_odds,
            "floor_log_three_endpoint_over_two": floor_log_three_endpoint_over_two,
            "endpoint_on_two_times_power_boundary": endpoint == 2 * power,
        },
    }


def main() -> None:
    directory = Path(__file__).resolve().parent
    source_path = directory / "result.json"
    source_raw = source_path.read_bytes()
    source = json.loads(source_raw)["witness"]
    x = 3846146139368441511935
    y = 3842216467152293957969
    p = 10256389704982510698493
    p_small = 10256389704982510698492
    endpoint = 10245910579072783887917
    base_states, base_word = replay(x)
    states_p, word_p = replay(p)
    states_small, word_small = replay(p_small)
    row_p, row_small = describe(states_p, word_p), describe(states_small, word_small)
    first_merge = next((t for t in range(486)
                        if states_p[t] == states_small[t]), None)
    prefix_odd_run = len(base_word) - len(base_word.lstrip("1"))
    miss = x - y
    valuation_three = 0
    reduced_miss = miss
    while reduced_miss % 3 == 0:
        reduced_miss //= 3
        valuation_three += 1
    cut_p, cut_small = row_p["canonical_cut"], row_small["canonical_cut"]
    checks = {
        "saved_W1_entrance_matches": source["start"] == x,
        "saved_W1_endpoint_matches": source["end"] == y,
        "saved_W1_all_states_replayed": source["states"] == base_states,
        "saved_W1_word_replayed": source["word"] == base_word,
        "W1_ends_1100": base_word.endswith("1100"),
        "W1_has_exactly_63_initial_odd_sources": prefix_odd_run == 63,
        "W1_v3_miss_equals_one": valuation_three == 1,
        "reverse_three_entrance_formula": 3 * p == 8 * x - 1,
        "reverse_three_endpoint_formula": 3 * endpoint == 8 * y - 1,
        "unit_source_gap": p_small + 1 == p,
        "phase_word_100U": word_p == "100" + base_word[:482],
        "edited_word_001U": word_small == "001" + base_word[:482],
        "phase_prefix_states": states_p[:4] == [p, 4 * x, 2 * x, x],
        "edited_prefix_states": states_small[:4] == [p_small, p_small // 2, p_small // 4, x],
        "first_synchronized_merger_is_step_three": first_merge == 3,
        "entire_suffix_from_step_three_is_shared": states_p[3:] == states_small[3:],
        "shared_suffix_is_actual_W1_prefix": states_p[3:] == base_states[:483],
        "same_prescribed_endpoint": states_p[-1] == states_small[-1] == endpoint,
        "both_lengths_485": len(word_p) == len(word_small) == 485,
        "both_odd_counts_306": word_p.count("1") == word_small.count("1") == 306,
        "both_survive": min(states_p) > 2 and min(states_small) > 2,
        "both_descend": endpoint < p_small < p,
        "both_exact_quality_gt_one_tenth": row_p["quality_gt_one_tenth_exact"] and row_small["quality_gt_one_tenth_exact"],
        "both_entrances_below_two_to_100": p_small < p < 1 << 100,
        "phase_miss_formula": 3 * (p - endpoint) == 8 * miss,
        "edited_miss_is_phase_miss_minus_one": p_small - endpoint == p - endpoint - 1,
        "edited_relative_miss_strictly_smaller_exact": (p_small - endpoint) * p < (p - endpoint) * p_small,
        "edited_entrance_strictly_smaller_and_gt_one": 1 < p_small < p,
        "early_states_below_two_to_100": max(states_p[:4] + states_small[:4]) < 1 << 100,
        "canonical_cuts_after_merger": cut_p["k"] > 3 and cut_small["k"] > 3,
        "identical_canonical_cut_data": cut_p == cut_small,
        "canonical_lift_in_one_to_five": cut_p["lift_ell"] in range(1, 6),
        "endpoint_quotient_equals_cut_lift": cut_p["endpoint_quotient_floor"] == cut_p["lift_ell"],
        "remaining_odds_equal_endpoint_log_index": cut_p["remaining_odd_sources_q"] == cut_p["floor_log_three_endpoint_over_two"],
        "source_result_unchanged": source_path.read_bytes() == source_raw,
    }
    receipt = {
        "reviewer": "/root/finite_height_literature",
        "status": "PASS" if all(checks.values()) else "FAIL",
        "scope": "Independent recurrence replay of W1 and exactly two prescribed derived entrances; no search",
        "source_result_sha256": hashlib.sha256(source_raw).hexdigest(),
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "checks": checks,
        "first_synchronized_merger_step": first_merge,
        "shared_merger_state": states_p[first_merge] if first_merge is not None else None,
        "phase_window": row_p,
        "edited_window": row_small,
        "quality_improvement_basis": "Exact strict relative-miss decrease, smaller positive logarithmic denominator, and positive precision",
        "isolation_scope": {
            "W1_initial_odd_run": prefix_odd_run,
            "TOPAZ_T4_A_blob": "a09f932b0e071f002bab252ab474e7c453686801",
            "status": "Conditional on T4-A; local graph fixes cut and outside bits; phase transport changes cut and endpoint",
        },
    }
    (directory / "merger-verification.json").write_text(
        json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"status": receipt["status"], "checks": len(checks),
                      "failed": [name for name, value in checks.items() if not value],
                      "canonical_cut": cut_p,
                      "phase_quality_description": row_p["quality_description_only"],
                      "edited_quality_description": row_small["quality_description_only"]}, indent=2))
    if not all(checks.values()):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
