"""Fixed exact connector certificates and one preregistered native future.

No basin enumeration or inverse search. Numeric outputs certify only the
declared scalar bounds and fixed paths, not unknown incoming trajectories.
"""

from fractions import Fraction
import json
from math import log1p
from pathlib import Path


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def A(value: int) -> Fraction:
    return Fraction(3 * value + 1, 3 * value)


def exact(value: Fraction) -> dict:
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def ceil_fraction(value: Fraction) -> int:
    return -((-value.numerator) // value.denominator)


def floor_fraction(value: Fraction) -> int:
    return value.numerator // value.denominator


def strict_floor(value: Fraction) -> int:
    return ceil_fraction(value) - 1


def valuation_two(value: int) -> int:
    require(value > 0, "valuation input must be positive")
    return (value & -value).bit_length() - 1


def trace(start: int, max_steps: int, stop_at_two: bool = False) -> list[int]:
    states = [start]
    for _ in range(max_steps):
        if stop_at_two and states[-1] == 2:
            break
        v = states[-1]
        states.append((3 * v + 1) // 2 if v % 2 else v // 2)
    return states


def word(states: list[int]) -> str:
    return "".join(str(v % 2) for v in states[:-1])


def correction(states: list[int]) -> Fraction:
    product = Fraction(1)
    for v in states[:-1]:
        if v % 2:
            product *= A(v)
    n = len(states) - 1
    u = sum(v % 2 for v in states[:-1])
    require(product == Fraction(2**n * states[-1], 3**u * states[0]),
            "exact native product failed")
    return product


def count_candidates(start: int, end: int, n_max: int, u_min: int,
                     u_max: int, lower: Fraction, upper: Fraction) -> list[dict]:
    require(0 < lower <= upper < 2 * lower, "decoder interval must be narrower than two")
    found = []
    for u in range(u_min, u_max + 1):
        threshold = lower * Fraction(3**u * start, end)
        n = max(0, threshold.numerator.bit_length() - threshold.denominator.bit_length())
        while Fraction(2**n) < threshold:
            n += 1
        while n > 0 and Fraction(2 ** (n - 1)) >= threshold:
            n -= 1
        if n < u or n > n_max:
            continue
        value = Fraction(2**n * end, 3**u * start)
        if lower <= value <= upper:
            found.append({"steps": n, "odd_sources": u, "correction": exact(value)})
    return found


def blocks(states: list[int], threshold: int, high: int) -> list[dict]:
    result = []
    i = 0
    while i < len(states) - 1:
        require(states[i] % 2 == 1, "full-block trace must start odd")
        begin = i
        root = states[i]
        a = valuation_two(root + 1)
        q = (root + 1) // 2**a
        peak = 2 * 3 ** (a - 1) * q - 1
        d = valuation_two(3**a * q - 1)
        destination = (3**a * q - 1) // 2**d
        expected_end = begin + a + d
        i = min(expected_end, len(states) - 1)
        complete = i == expected_end
        actual = states[begin:i + 1]
        if complete:
            require(actual[-1] == destination, "block destination mismatch")
            require(word(actual) == "1" * a + "0" * d, "block word mismatch")
        packet_c = 1 + (1 - Fraction(2, 3)**a) / root
        if complete:
            require(correction(actual) == packet_c, "block correction mismatch")
        result.append({
            "start_time": begin, "end_time": i, "root": root,
            "odd_length": a, "even_length": d, "peak": peak,
            "full_destination": destination, "observed_destination": actual[-1],
            "complete": complete, "marked_type": root < threshold and peak < high,
            "word": word(actual), "full_correction": exact(packet_c),
            "states": actual,
        })
    return result


def write_json(name: str, value: dict) -> None:
    path = Path(__file__).with_name(name)
    with path.open("w", encoding="utf-8") as out:
        json.dump(value, out, indent=2)
        out.write("\n")
        out.flush()


def main() -> None:
    n, u = 485, 306
    theta = Fraction(3**u, 2**n)
    lower = (3 + theta) / (4 * theta)
    upper = (5 - theta) / (4 * theta)
    c = Fraction(3**53, 2**84)
    gap_checks = {
        "upper_below_c": upper < c,
        "exact_determinant_identity": c**306 == 2 * theta**53,
        "whole_row_breaks_count_uniqueness": 1 < 1 / theta < upper,
        "first_contracting_coefficient": Fraction(3**94, 2**149) == theta / c**4,
        "second_contracting_coefficient": Fraction(3**41, 2**65) == theta / c**5,
        "mixed_shared_clock_contradiction": 149 + 65 + 3 * 2 > 219,
    }
    require(all(gap_checks.values()), "fixed gap certificate failed")

    fixtures = []
    for k in (0, 1, 2):
        states = trace(108 + 256 * k, 8)
        require(word(states) == "00110111", "lift word failed")
        require(states[-1] == 107 + 243 * k, "lift endpoint failed")
        require(min(states) == 27 + 64 * k, "lift minimum failed")
        row_theta = Fraction(243, 256)
        row_lower, row_upper = (3 + row_theta) / (4 * row_theta), (5 - row_theta) / (4 * row_theta)
        product = correction(states)
        delta = Fraction(abs(states[0] - states[-1]), 1) / ((1 - row_theta) * states[0])
        require((row_lower <= product <= row_upper) == (k == 0), "lift alignment classification failed")
        fixtures.append({"k": k, "states": states, "word": word(states),
                         "steps": 8, "odd_sources": 5,
                         "correction": exact(product), "relative_gap": exact(delta),
                         "absolute_gap": exact(Fraction(256, 13) + 256 * k),
                         "quarter_aligned": k == 0})
    small_theta = Fraction(243, 256)
    small_upper = (5 - small_theta) / (4 * small_theta)
    incoming = count_candidates(108, 27, 5, 0, 3, Fraction(1), small_upper)
    outgoing = count_candidates(31, 107, 5, 0, 3, Fraction(1), small_upper)
    require([(v["steps"], v["odd_sources"]) for v in incoming] == [(2, 0)], "small incoming decoder")
    require([(v["steps"], v["odd_sources"]) for v in outgoing] == [(3, 3)], "small outgoing decoder")
    full_good = count_candidates(8191, 797161, 219, 0, 305, Fraction(1), upper)
    require([(v["steps"], v["odd_sources"]) for v in full_good] == [(14, 13)], "unmarked thirteen-source block decoder")
    sharpness = count_candidates(7, 7, 485, 0, 306, Fraction(1), upper)
    require([(v["steps"], v["odd_sources"]) for v in sharpness] == [(0, 0), (485, 306)], "formal threshold certificate")
    write_json("connector-checks.json", {
        "gap_checks": gap_checks, "theta": exact(theta), "c": exact(c),
        "lower": exact(lower), "upper": exact(upper),
        "second_row_native_fixtures": fixtures,
        "small_control_counts": {"incoming": incoming, "outgoing": outgoing},
        "unmarked_thirteen_source_block": full_good,
        "formal_strip_sharpness_not_a_native_cycle": sharpness,
        "scope": "Fixed certificates only; no native witnesses claimed for I4 or I5.",
    })
    print("Completed fixed count and second-row certificates", flush=True)

    T, H = 2**17, 2**20
    M_A, M_B, F_A = 191069, 2256663, 8601188876
    representatives = [(8191, 12), (20479, 10), (24575, 10), (26623, 10),
                       (29695, 9), (32767, 9), (33791, 9), (35839, 9), (41983, 8)]
    good = []
    for root, length in representatives:
        exit_value = Fraction(3, 2)**length * (root + 1) - 1
        require(exit_value.denominator == 1, "good exit must be integer")
        run_c = 1 + (1 - Fraction(2, 3)**length) / root
        score = run_c * A(H) / A(T)**(length + 1)
        good.append((int(exit_value), score))
    base_high = A(M_B)**87 * A(M_A)**73
    all_good = Fraction(1)
    for _, score in good:
        all_good *= score
    U_star = base_high * A(T)**146 * all_good

    states = trace(12943, 240, stop_at_two=True)
    require(states[-1] == 2, "fixed future did not reach2 inside imported bound")
    observed_blocks = blocks(states, T, H)
    total_steps = len(states) - 1
    total_odds = sum(v % 2 for v in states[:-1])
    require(total_odds <= 146, "fixed future odd count exceeded imported bound")
    evidence = {
        "first_marked_root": 12943,
        "class": "Conditional485/306 target with FIRST marked root exactly12943",
        "first_two_time": total_steps, "completed_future_odd_sources": total_odds,
        "states": states, "word": word(states), "blocks": observed_blocks,
        "lower": exact(lower), "upper": exact(upper), "U_star": exact(U_star),
        "cuts": [], "status": "trace complete; cut checks pending",
    }
    write_json("first-root-12943.json", evidence)
    print(json.dumps({"fixed_future_steps": total_steps, "odd_sources": total_odds,
                      "complete_blocks": sum(b["complete"] for b in observed_blocks)}), flush=True)

    high_cuts, scalar_survivors = [], []
    for t in range(1, min(219, total_steps) + 1):
        current = states[:t + 1]
        endpoint = current[-1]
        suffix_odds = sum(v % 2 for v in current[:-1])
        prefix_steps, prefix_odds = n - t, u - suffix_odds
        basic = {
            "endpoint_above_2H": endpoint > 2 * H,
            "endpoint_within_F_A": endpoint <= F_A,
            "minimum_above_imported_lower_bound": 5 * min(current) > 4 * 977,
            "prefix_has_at_least160_odds": prefix_odds >= 160,
            "prefix_counts_possible": 0 <= prefix_odds <= prefix_steps,
            "same_future_step_budget": total_steps <= 240,
            "same_future_odd_budget": total_odds <= 146,
            "post_endpoint_has_at_least21_steps": total_steps - t >= 21,
        }
        row = {"cut": t, "endpoint": endpoint, "suffix_odd_sources": suffix_odds,
               "prefix_counts": [prefix_steps, prefix_odds],
               "after_counts": [total_steps - t, total_odds - suffix_odds],
               "basic_conditions": basic}
        if not all(basic.values()):
            evidence["cuts"].append(row)
            continue
        high_cuts.append(t)
        native_suffix_c = correction(current)
        marked = [b for b in observed_blocks if b["complete"] and b["marked_type"] and b["end_time"] <= t]
        require(not any(b["marked_type"] and b["start_time"] < t < b["end_time"] for b in observed_blocks),
                "high endpoint unexpectedly truncates a low marked packet")
        packet_score = Fraction(1)
        for b in marked:
            a, root = b["odd_length"], b["root"]
            packet_score *= (1 + (1 - Fraction(2, 3)**a) / root) / A(T)**a
        suffix_sources = {v for v in current[:-1] if v % 2}
        forbidden_exits = [v for v, _ in good if v in suffix_sources]
        prefix_good_capacity = Fraction(1)
        for exit_value, score in good:
            if exit_value not in suffix_sources:
                prefix_good_capacity *= score
        prefix_bound = base_high * A(T)**(prefix_odds - 160) * prefix_good_capacity
        restored_upper = prefix_bound * native_suffix_c
        K = Fraction(2**prefix_steps * 12943, 3**prefix_odds)
        lo = max(M_B, ceil_fraction(Fraction(endpoint) / (theta * upper)),
                 ceil_fraction(K / prefix_bound))
        hi = min(floor_fraction(Fraction(endpoint) / (theta * lower)),
                 strict_floor(Fraction(F_A) / theta), strict_floor(K))
        candidate = lo if lo != endpoint else lo + 1
        integer_interval_nonempty = candidate <= hi
        necessary = {
            "packet_lower_deficit_not_excluded": U_star * packet_score >= lower,
            "native_suffix_below_upper_endpoint": native_suffix_c < upper,
            "restored_suffix_upper_not_below_lower": restored_upper >= lower,
            "nonzero_integer_entrance_interval_nonempty": integer_interval_nonempty,
        }
        row.update({
            "native_suffix_correction": exact(native_suffix_c),
            "marked_roots": [b["root"] for b in marked],
            "signed_packet_product": exact(packet_score),
            "packet_upper_envelope": exact(U_star * packet_score),
            "forbidden_prefix_good_exits": forbidden_exits,
            "unknown_prefix_upper_bound": exact(prefix_bound),
            "restored_suffix_upper_envelope": exact(restored_upper),
            "candidate_entrance_interval": [lo, hi],
            "necessary_scalar_conditions": necessary,
            "display_log_suffix": log1p(float(native_suffix_c - 1)),
            "display_log_restored_upper": log1p(float(restored_upper - 1)),
        })
        if all(necessary.values()):
            total_c = Fraction(endpoint, 1) / (theta * candidate)
            prefix_c = K / candidate
            require(lower <= total_c <= upper and total_c != 1 / theta, "scalar endpoint interval failed")
            require(1 < prefix_c <= prefix_bound, "scalar prefix bound failed")
            require(total_c == prefix_c * native_suffix_c, "outside-factor ledger failed")
            row["scalar_example_not_a_native_arrival"] = {
                "x": candidate, "y": endpoint, "total_correction": exact(total_c),
                "required_prefix_correction": exact(prefix_c),
                "unpaid": "Native arrival, all its sources, minimum timing and full-source rank constraints.",
            }
            scalar_survivors.append(t)
        evidence["cuts"].append(row)
    evidence["status"] = "all fixed cuts checked"
    evidence["high_basic_cuts"] = high_cuts
    evidence["scalar_bound_surviving_cuts"] = scalar_survivors
    evidence["scientific_scope"] = (
        "One deterministic first-root subclass. Any subclass exclusion requires the analytic "
        "coverage proof; a surviving scalar entrance interval is not a target-feasible tuple "
        "or native arrival. Post-observation minimum is not constrained."
    )
    write_json("first-root-12943.json", evidence)
    print(json.dumps({"high_basic_cuts": high_cuts, "scalar_surviving_cuts": scalar_survivors,
                      "evidence": "first-root-12943.json"}), flush=True)


if __name__ == "__main__":
    main()
