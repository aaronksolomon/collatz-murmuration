#!/usr/bin/env python3
"""Independent V1 replay, with no producer imports and no inverse search.

Run from any directory with Python 3's standard library. The fixed domain is
the preregistered 396 R1 inputs, four R3 inputs, and one 121-step R2 tail.
Selected paths are slices of those replays; saved inverse representatives are
checked by their equations, never by regenerating the beam. Decimal values
are display checks only. All eligibility, rankings, and identities use ints
or fractions. This checker does not rerun the inherited recovery certificate.
"""

import hashlib
import json
import resource
import signal
import time
import traceback
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
N, U, HORIZON = 485, 306, 2048
A, C = 1 << N, 3 ** U
D = A - C
B, M_A, F_A, M, F = 78533882356, 191069, 8601188876, 2256663, 78457189112
FORWARD_LIMIT, INVERSE_LIMIT = 819321, 48841
START_WALL, START_CPU = time.monotonic(), time.process_time()
FORWARD = INVERSE = ASSERTIONS = 0
CHECKS = []
TRAJECTORIES = {}
SELECTED_DIAGNOSTICS = {}
INPUT_NAMES = [
    "family_probe.py", "family-progress.jsonl", "family-windows.jsonl",
    "family-summary.json", "family-witnesses.json", "attachment_probe.py",
    "attachment-progress.jsonl", "attachment-summary.json",
    "attachment-witnesses.json", "delay_probe.py", "delay-progress.jsonl",
    "delay-windows.jsonl", "delay-summary.json", "delay-witnesses.json",
    "run.md", "../2026-11-19-sr04-ONYX4-02-work.md",
]
INPUT_HASHES = {name: hashlib.sha256((HERE / name).read_bytes()).hexdigest()
                for name in INPUT_NAMES}


def require(condition, label):
    global ASSERTIONS
    ASSERTIONS += 1
    if not condition:
        raise AssertionError(label)


def checkpoint(label, **details):
    CHECKS.append({"check": label, "status": "pass", **details})
    print(json.dumps({"checkpoint": label, "forward_transitions": FORWARD,
                      "inverse_operations": INVERSE}), flush=True)


def deadline(*_args):
    raise RuntimeError("V1 time ceiling reached")


def guard():
    require(FORWARD <= FORWARD_LIMIT, "forward transition ceiling")
    require(INVERSE <= INVERSE_LIMIT, "inverse operation ceiling")
    require(time.monotonic() - START_WALL < 60, "wall time ceiling")
    require(time.process_time() - START_CPU < 30, "CPU time ceiling")


def read_json(name):
    return json.loads((HERE / name).read_text())


def read_lines(name):
    return [json.loads(line) for line in (HERE / name).read_text().splitlines()
            if line.strip()]


def trajectory(seed, fixed_steps=None):
    global FORWARD
    states = [seed]
    steps = HORIZON if fixed_steps is None else fixed_steps
    for _ in range(steps):
        value = states[-1]
        if fixed_steps is None and value <= 2:
            break
        require(value > 0 and value.bit_length() <= 4096, "native state domain")
        states.append((3 * value + 1) // 2 if value % 2 else value // 2)
        FORWARD += 1
        require(FORWARD <= FORWARD_LIMIT, "forward transition ceiling")
    guard()
    return states


def odd_prefix(states):
    counts = [0]
    for value in states[:-1]:
        counts.append(counts[-1] + value % 2)
    return counts


def affine_numerator(bits):
    """Direct odd-position polynomial, not endpoint subtraction."""
    positions = [j for j, bit in enumerate(bits) if bit]
    weight = len(positions)
    return sum((1 << j) * 3 ** (weight - r - 1)
               for r, j in enumerate(positions))


def eligible_windows(label, seed, states):
    counts = odd_prefix(states)
    rows, tested, all_counts = [], 0, []
    for offset in range(max(0, len(states) - N)):
        window = states[offset:offset + N + 1]
        if min(window) <= 2:
            continue
        tested += 1
        weight = counts[offset + N] - counts[offset]
        all_counts.append(weight)
        if weight != U:
            continue
        x, y = window[0], window[-1]
        rho = affine_numerator([v % 2 for v in window[:-1]])
        require(rho == A * y - C * x and rho > 0, "native affine polynomial")
        rows.append({"origin": label, "seed": str(seed), "offset": offset,
                     "x": str(x), "y": str(y), "signed_miss": str(y - x),
                     "n": N, "u": U, "rho": str(rho)})
    return rows, tested, all_counts


def alignment(row):
    return Fraction(A * abs(int(row["signed_miss"])), D * int(row["x"]))


def update_best(best, row, states, include_descent):
    x = int(row["x"])
    strata = ["overall", "small" if x <= B else "large"]
    if include_descent:
        k = row["offset"]
        if states[k + N] < x and all(z >= x for z in states[k + 1:k + N]):
            strata.append("first_descent_485")
    for category in strata:
        if category not in best or alignment(row) < alignment(best[category]):
            best[category] = row


def fraction_record(value):
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def dec(value):
    value = Fraction(value)
    return Decimal(value.numerator) / Decimal(value.denominator)


def log2(value):
    return dec(value).ln() / Decimal(2).ln()


def close_decimal(observed, expected, label):
    # Producers used 100-digit arithmetic. Dividing two logs near 1e-30
    # loses about 30 digits after cancellation in log(1+tiny); all other
    # displayed quantities admit the tighter absolute tolerance.
    tolerance = Decimal("1e-65" if "share_of_log_correction" in label else "1e-85")
    require(abs(Decimal(observed) - expected) < tolerance, label)


def product_correction(states):
    result = Fraction(1)
    for value in states:
        if value % 2:
            result *= Fraction(3 * value + 1, 3 * value)
    return result


def inspect_witness(witness, rminus, rplus):
    seed, offset = int(witness["seed"]), witness["offset"]
    states = TRAJECTORIES[seed][offset:offset + N + 1]
    require(len(states) == N + 1 and min(states) > 2, "selected native domain")
    bits = [value % 2 for value in states[:-1]]
    counts = odd_prefix(states)
    x, y, error = states[0], states[-1], abs(states[-1] - states[0])
    require(sum(bits) == U, "selected odd SOURCE count")
    require([str(v) for v in states] == witness["states"], "all saved states")
    require("".join(str(v) for v in bits) == witness["word"], "all saved word bits")
    rho = affine_numerator(bits)
    require(rho == A * y - C * x == int(witness["rho"]), "selected numerator")
    require(int(witness["D"]) == D, "selected gap denominator")
    require(int(witness["delta_numerator"]) == A * error, "selected alignment numerator")
    require(int(witness["delta_denominator"]) == D * x, "selected alignment denominator")
    require(int(witness["correction_numerator"]) == A * y, "selected correction numerator")
    require(int(witness["correction_denominator"]) == C * x, "selected correction denominator")
    first = next((j for j in range(1, N + 1) if states[j] < x), None)
    minimum, min_step = min(states), states.index(min(states))
    minimum_odd = min(value for value in states[:-1] if value % 2)
    min_odd_step = states[:-1].index(minimum_odd)
    require(first == witness["first_descent"], "first descent timing")
    require((str(minimum), min_step) == (witness["minimum"], witness["minimum_step"]),
            "whole-path minimum")
    require((str(minimum_odd), min_odd_step) ==
            (witness["minimum_odd"], witness["minimum_odd_step"]), "minimum odd SOURCE")
    heights = [U * j - N * counts[j] for j in range(N)]
    k = max(range(N), key=heights.__getitem__)
    require(heights.count(heights[k]) == 1 and bits[k] == 1, "unique odd canonical cut")
    require((k, str(states[k]), counts[k]) ==
            (witness["canonical_step"], witness["canonical_state"],
             witness["canonical_prefix_odds"]), "saved canonical location")
    rotated = bits[k:] + bits[:k]
    rho_can = affine_numerator(rotated)
    require(rho_can == int(witness["canonical_root_numerator"]), "rotated rational numerator")
    xi, xi_can = Fraction(rho, D), Fraction(rho_can, D)
    prefix_rho = affine_numerator(bits[:k])
    require((3 ** counts[k] * xi + prefix_rho) / (1 << k) == xi_can,
            "canonical rational transport without native rotation")
    require(rminus <= xi_can <= rplus, "canonical rational bounds")
    correction = product_correction(states[:-1])
    pre = product_correction(states[:k])
    tail = product_correction(states[k:-1])
    require(correction == Fraction(A * y, C * x) == pre * tail, "whole correction product")
    require(pre == Fraction((1 << k) * states[k], 3 ** counts[k] * x),
            "prefix correction product")
    require(tail == Fraction((1 << (N - k)) * y, 3 ** (U - counts[k]) * states[k]),
            "suffix correction product")
    require(1 - xi_can / states[k] == (1 - xi / x) / pre,
            "root-ratio correction transport")
    require(0 < xi < x and y < x, "selected descending branch")
    block_end = k
    while block_end < N and bits[block_end]:
        block_end += 1
    block = product_correction(states[k:block_end])
    closest_error = min(abs(value - x) for value in states[1:])
    closest_steps = [j for j in range(1, N + 1) if abs(states[j] - x) == closest_error]
    require(closest_steps == [N], "descending endpoint uniquely closest through 485")
    source_minimum_steps = [j for j in range(N) if states[j] == min(states[:-1])]
    require(source_minimum_steps == [k], "canonical unique SOURCE minimum")
    with localcontext() as context:
        context.prec = 120
        delta = Fraction(A * error, D * x)
        min_factor_log = log2(Fraction(3 * minimum_odd + 1, 3 * minimum_odd))
        total_log = log2(correction)
        values = {
            "xi_over_x": dec(xi / x), "delta_align": dec(delta),
            "P_align": -log2(delta), "row_precision": -log2(Fraction(D, A)),
            "P_end": -log2(Fraction(error, x)), "log2_x": log2(x),
            "log2_correction": total_log,
            "minimum_odd_factor_share_of_log_correction": min_factor_log / total_log,
        }
        for name, expected in values.items():
            close_decimal(witness["decimals"][name], expected, "display " + name)
        display = {name: str(value) for name, value in values.items()}
        display.update({
            "root": str(dec(xi)), "canonical_root": str(dec(xi_can)),
            "canonical_root_over_state": str(dec(xi_can / states[k])),
            "log2_prefix_correction": str(log2(pre)),
            "log2_suffix_correction": str(log2(tail)),
            "log2_minimum_initial_odd_block_correction": str(log2(block)),
            "minimum_initial_odd_block_share_of_total_log_correction": str(log2(block) / total_log),
            "minimum_initial_odd_block_share_of_suffix_log_correction": str(log2(block) / log2(tail)),
        })
    return {
        "x": str(x), "y": str(y), "absolute_error": str(error),
        "seed": str(seed), "offset": offset, "n": N, "u": U,
        "rho": str(rho), "root": fraction_record(xi),
        "root_over_x": fraction_record(xi / x), "delta_align": fraction_record(delta),
        "first_descent": first, "whole_minimum": str(minimum), "whole_minimum_step": min_step,
        "minimum_odd_source": str(minimum_odd), "minimum_odd_source_step": min_odd_step,
        "canonical_step": k, "canonical_state": str(states[k]),
        "canonical_prefix_odds": counts[k], "canonical_suffix_steps": N - k,
        "canonical_suffix_odds": U - counts[k], "canonical_rho": str(rho_can),
        "canonical_root": fraction_record(xi_can),
        "prefix_correction": fraction_record(pre), "suffix_correction": fraction_record(tail),
        "total_correction": fraction_record(correction),
        "minimum_initial_odd_block_steps": block_end - k,
        "minimum_initial_odd_block_end_state": str(states[block_end]),
        "minimum_initial_odd_block_correction": fraction_record(block),
        "closest_return_steps": closest_steps, "canonical_unique_source_minimum": True,
        "canonical_unique_whole_minimum": states.count(states[k]) == 1 and states[k] == minimum,
        "display_precision_decimal_digits": 120, "decimals": display,
    }


def fixed_arithmetic():
    rminus = Fraction(C - (1 << U), D)
    rplus = Fraction(sum(3 ** (U - t - 1) * (1 << ((N * t) // U))
                         for t in range(U)), D)
    predicates = {
        "positive_row_gap": A > C,
        "theta_greater_than_500_over_501": 501 * C > 500 * A,
        "one_plus_g_less_than_neighbor_coefficient": (1 << 401) * 3 ** 53 + C > 2 * A,
        "R_minus_positive_and_at_most_R_plus": 0 < rminus <= rplus,
        "R_plus_less_than_72059": rplus < 72059,
        "twice_R_plus_less_than_144118": 2 * rplus < 144118,
        "twice_R_plus_less_than_phase_A_floor": 2 * rplus < M_A,
        "ten_R_plus_less_than_720590": 10 * rplus < 720590,
        "phase_A_entrance_cap_less_than_2_pow_34": F_A * A < (1 << 34) * C,
        "phase_B_entrance_cap_less_than_2_pow_37": F * A < (1 << 37) * C,
        "3_pow_221_greater_than_2_pow_349": 3 ** 221 > (1 << 349),
        "fixed_tail_end_exceeds_phase_A_envelope": 23285935970 > F_A,
    }
    for name, value in predicates.items():
        require(value, name)
    checkpoint("declared_fixed_integer_and_rational_predicates", predicates=predicates)
    return rminus, rplus


def verify_r1():
    inputs = [(f"q{q}_a{a}", q * (1 << a) - 1)
              for q in (1, 3, 5, 7, 9, 11, 13, 15) for a in range(16, 65)]
    inputs.extend([("receipt_peak", 1988859), ("receipt_longest", 1723519),
                   ("AGATE4_W1", 417 * (1 << 63) - 1),
                   ("ONYX4_W1", 23 * (1 << 94) - 1)])
    require(len(inputs) == len(set(seed for _, seed in inputs)) == 396, "R1 exact input domain")
    progress, summary = read_lines("family-progress.jsonl"), read_json("family-summary.json")
    require(len(progress) == 396, "R1 progress coverage")
    counters = dict.fromkeys(("trajectories", "transitions", "windows_tested",
                             "eligible_occurrences", "small_occurrences", "large_occurrences",
                             "ascending_occurrences", "descending_occurrences", "exact_closures",
                             "truncated_trajectories"), 0)
    rows, best = [], {}
    for number, (label, seed) in enumerate(inputs):
        states = trajectory(seed)
        TRAJECTORIES[seed] = states
        found, tested, _ = eligible_windows(label, seed, states)
        counters["trajectories"] += 1
        counters["transitions"] += len(states) - 1
        counters["windows_tested"] += tested
        counters["eligible_occurrences"] += len(found)
        terminated = states[-1] <= 2
        counters["truncated_trajectories"] += not terminated
        for row in found:
            counters["small_occurrences" if int(row["x"]) <= B else "large_occurrences"] += 1
            difference = int(row["signed_miss"])
            counters["ascending_occurrences" if difference > 0 else
                     "descending_occurrences" if difference < 0 else "exact_closures"] += 1
            update_best(best, row, states, True)
        rows.extend(found)
        expected = {"label": label, "seed": str(seed), "transitions": len(states) - 1,
                    "terminated": terminated, "eligible": len(found),
                    "counters": dict(counters), "best": dict(best)}
        require(progress[number] == expected, "R1 complete per-input checkpoint " + label)
    require(rows == read_lines("family-windows.jsonl"), "R1 full eligible row agreement")
    require(summary["counters"] == counters and summary["best"] == best, "R1 summary counts and exact ranking")
    require(summary["declared_seeds"] == 396 and summary["horizon"] == HORIZON,
            "R1 declared domain and horizon")
    require(summary["distinct_eligible_starts"] == len({r["x"] for r in rows}), "R1 distinct starts")
    require(summary["status"] == "completed_declared_panel" and not counters["truncated_trajectories"],
            "R1 completion status")
    witnesses = read_json("family-witnesses.json")
    require(witnesses["selected"] == best, "R1 selected exact rows")
    controls = [row for row in rows if row["offset"] == 0 and row["origin"] in ("AGATE4_W1", "ONYX4_W1")]
    require(witnesses["calibrations"] == controls, "R1 calibration controls")
    require(set(witnesses["witnesses"]) == {row["x"] for row in rows}, "R1 detailed selection completeness")
    checkpoint("R1_all_396_trajectories_checkpoints_windows_and_rankings", **counters,
               distinct_eligible_starts=len({r["x"] for r in rows}))
    return witnesses, summary, rows


def plateaus(offsets):
    result = []
    for offset in offsets:
        if result and offset == result[-1][1] + 1:
            result[-1][1] = offset
        else:
            result.append([offset, offset])
    return result


def verify_r3():
    seeds = [63728127, 670617279, 9780657630, 75128138247]
    reports, rows, best, total, tested_total = [], [], {}, 0, 0
    for seed in seeds:
        states = trajectory(seed)
        TRAJECTORIES[seed] = states
        found, tested, counts = eligible_windows("supplied_delay", seed, states)
        offsets = [row["offset"] for row in found]
        report = {"seed": str(seed), "transitions": len(states) - 1,
                  "total_odds": sum(v % 2 for v in states[:-1]), "terminated": states[-1] <= 2,
                  "first_window_count": counts[0] if counts else None,
                  "maximum_window_count": max(counts) if counts else None,
                  "minimum_window_count": min(counts) if counts else None,
                  "eligible_offsets": offsets, "eligible_plateaus": plateaus(offsets)}
        reports.append(report)
        rows.extend(found)
        total += len(states) - 1
        tested_total += tested
        for row in found:
            update_best(best, row, states, False)
    summary, witnesses = read_json("delay-summary.json"), read_json("delay-witnesses.json")
    require(reports == read_lines("delay-progress.jsonl") == summary["reports"], "R3 all checkpoints")
    require(rows == read_lines("delay-windows.jsonl"), "R3 complete exact eligible row agreement")
    require(summary["seeds"] == seeds and summary["transitions"] == total and
            summary["windows_tested"] == tested_total and summary["eligible_occurrences"] == len(rows),
            "R3 summary domain and counts")
    require(summary["status"] == "completed_declared_inputs" and all(r["terminated"] for r in reports),
            "R3 completion")
    require(summary["best"] == witnesses["selected"] == best, "R3 exact selection ranking")
    require(set(witnesses["witnesses"]) == {r["x"] for r in best.values()}, "R3 detailed selection completeness")
    distinct = sorted({int(row["x"]) for row in rows})
    checkpoint("R3_all_four_trajectories_checkpoints_windows_and_rankings", trajectories=4,
               transitions=total, windows_tested=tested_total, eligible_occurrences=len(rows),
               distinct_eligible_starts=len(distinct), distinct_sources=[str(x) for x in distinct],
               separate_plateaus=sum(len(r["eligible_plateaus"]) for r in reports), reports=reports)
    return witnesses, summary, rows


def verify_r2():
    global INVERSE
    tail = trajectory(1723519, fixed_steps=121)
    require(len(tail) == 122 and min(tail) > 2 and tail[-1] == 23285935970 and
            sum(v % 2 for v in tail[:-1]) == 85, "R2 fixed native 121/85 tail")
    summary, records = read_json("attachment-summary.json"), read_lines("attachment-progress.jsonl")
    require(summary["tail"] == {"start": 1723519, "n": 121, "u": 85, "end": 23285935970},
            "R2 fixed tail declaration")
    lower_target, upper_target = Fraction(10 * A * tail[-1], 10 * A + 9 * D), Fraction(10 * A * tail[-1], 10 * A - 9 * D)
    floor3 = 3 * M_A
    power3 = [3 ** p for p in range(222)]
    power_h = [floor3 ** p for p in range(222)]
    power_h1 = [(floor3 + 1) ** p for p in range(222)]

    def intervals_meet(z, clock, odds):
        scaled = (1 << clock) * z
        # Cross products: no interval rounding and no inverse branch search.
        return (scaled * power_h[odds] * upper_target.denominator <=
                upper_target.numerator * power3[odds] * power_h1[odds] and
                scaled * lower_target.denominator >= lower_target.numerator * power3[odds])

    require(intervals_meet(1723519, 364, 221), "R2 initial necessary intervals overlap")
    require(records[0] == {"event": "initial", "tail_verified": True, "initial_interval_intersects": True},
            "R2 initial checkpoint")
    prior = dict.fromkeys(summary["counts"], 0)
    prior["tail_replay_transitions"] = 121
    previous_retained, representatives = 1, 0
    rejection_names = ("noninteger", "clock_rejected", "floor_rejected", "nonunit_rejected", "interval_rejected")
    for depth, row in enumerate(records[1:], 1):
        counters = row["counters"]
        delta = {key: counters[key] - prior[key] for key in counters}
        require(row["event"] == "layer" and row["depth"] == depth and row["remaining_odds"] == 221 - depth,
                "R2 layer clock and odd inventory")
        require(counters["layers"] == depth and all(v >= 0 for v in delta.values()), "R2 monotone counters")
        require(delta["attempted_choices"] == 8 * previous_retained, "R2 attempts from retained parents")
        require(sum(delta[key] for key in rejection_names) + delta["admitted_children"] == delta["attempted_choices"],
                "R2 disjoint disposition arithmetic")
        require(delta["admitted_children"] - delta["duplicate_states"] - delta["beam_discarded"] == row["retained"],
                "R2 retention arithmetic")
        require(0 <= row["clock_buckets"] <= 144 and 0 <= row["retained"] <= 4 * row["clock_buckets"] <= 576,
                "R2 declared layer ceilings")
        require(counters["tail_replay_transitions"] == 121 and counters["attachment_replay_transitions"] == 0,
                "R2 reported replay accounting")
        representative = row["representative"]
        if row["retained"]:
            require(representative is not None, "R2 retained layer representative")
            exponents = representative["reverse_exponents"]
            require(len(exponents) == depth, "R2 representative route depth")
            z, clock, odds = 1723519, 364, 221
            for exponent in exponents:
                INVERSE += 1
                require(INVERSE <= INVERSE_LIMIT and 1 <= exponent <= 8, "R2 bounded inverse operation")
                numerator = (1 << exponent) * z - 1
                require(numerator % 3 == 0, "R2 inverse divisibility")
                predecessor = numerator // 3
                require(predecessor % 2 == 1 and predecessor >= M_A and predecessor.bit_length() <= 4096,
                        "R2 inverse native odd source and floor")
                clock -= exponent
                odds -= 1
                require(clock >= odds >= 0 and (not odds or predecessor % 3), "R2 remaining inventory and three-unit")
                require(3 * predecessor + 1 == (1 << exponent) * z, "R2 inverse block equation")
                z = predecessor
                require(intervals_meet(z, clock, odds), "R2 representative necessary interval")
            require((str(z), clock) == (representative["z"], representative["K"]), "R2 representative endpoint")
            require(M_A <= int(row["minimum_state"]) <= z and int(row["minimum_state"]) % 2,
                    "R2 reported minimum compatible with representative")
            representatives += 1
        else:
            require(representative is None and row["minimum_state"] == "0" and row["clock_buckets"] == 0,
                    "R2 empty final layer")
            require(depth == len(records) - 1, "R2 no continuation after empty beam")
        prior, previous_retained = counters, row["retained"]
        guard()
    require(summary["counts"] == records[-1]["counters"], "R2 final counts agree")
    require(summary["status"] == "exhausted_retained_grammar" and previous_retained == 0 and
            summary["initial_interval_intersects"] is True, "R2 scoped ending status")
    require(summary["hits"] == [] and summary["selected_replays"] == 0 and read_json("attachment-witnesses.json") == [],
            "R2 no complete attachment claimed")
    require(summary["grammar_max_exponent"] == 8 and summary["beam_per_remaining_clock"] == 4, "R2 declared grammar")
    checkpoint("R2_fixed_tail_saved_inverse_routes_and_counter_consistency_only",
               tail_forward_transitions=121, saved_representatives=representatives,
               inverse_operations=INVERSE, reported_counts=summary["counts"],
               tail_minimum_state=str(min(tail)), tail_minimum_state_step=tail.index(min(tail)),
               tail_minimum_source=str(min(tail[:-1])), tail_minimum_source_step=tail[:-1].index(min(tail[:-1])),
               tail_minimum_odd_source=str(min(z for z in tail[:-1] if z % 2)),
               tail_minimum_exceeds_720590=min(tail) > 720590,
               limitation="No beam rerun; omitted/retained state choices and discarded classifications are not independently exhaustively certified.")


def main():
    rminus, rplus = fixed_arithmetic()
    family_w, family_s, family_rows = verify_r1()
    delay_w, delay_s, delay_rows = verify_r3()
    verify_r2()
    for prefix, witnesses, summary in (("family", family_w, family_s), ("delay", delay_w, delay_s)):
        for x, witness in witnesses["witnesses"].items():
            require(x == witness["x"], "witness source key")
            SELECTED_DIAGNOSTICS[x] = inspect_witness(witness, rminus, rplus)
            require(witness["decimals"] == summary["selected_decimals"][x], "summary diagnostic agreement")
        checkpoint(prefix + "_full_selected_paths_polynomials_canonical_roots_correction_and_displays",
                   selected_paths=len(witnesses["witnesses"]))
    for prefix in ("family", "attachment", "delay"):
        require(read_json(prefix + "-summary.json")["producer_sha256"] == INPUT_HASHES[prefix + "_probe.py"],
                prefix + " producer hash matches preserved code")
    require(delay_s["diagnostic_dependency_sha256"] == INPUT_HASHES["family_probe.py"], "R3 diagnostic dependency hash")
    checkpoint("producer_and_dependency_source_hashes")
    require(FORWARD == family_s["counters"]["transitions"] + delay_s["transitions"] + 121,
            "all independent forward work accounted exactly once")
    guard()
    return {
        "canonical_bounds": {"R_minus": fraction_record(rminus), "R_plus": fraction_record(rplus)},
        "selected_diagnostics": SELECTED_DIAGNOSTICS,
        "all_panels_distinct_eligible_sources": len({r["x"] for r in family_rows + delay_rows}),
    }


if __name__ == "__main__":
    signal.signal(signal.SIGALRM, deadline)
    signal.signal(signal.SIGXCPU, deadline)
    signal.alarm(60)
    resource.setrlimit(resource.RLIMIT_CPU, (30, 31))
    resource.setrlimit(resource.RLIMIT_FSIZE, (16 * 1024 * 1024, 16 * 1024 * 1024))
    payload, failure = {}, None
    try:
        payload = main()
    except Exception:
        failure = traceback.format_exc()
    finally:
        signal.alarm(0)
    receipt = {
        "status": "pass" if failure is None else "failed_or_partial",
        "reviewer": "/root/onyx4_witness_audit (independent nonauthor)",
        "scope": "Preregistered V1 only; no producer imports, beam rerun, new seeds, or finite-envelope replay.",
        "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "input_sha256": INPUT_HASHES, "checks": CHECKS, "assertions_passed": ASSERTIONS - int(failure is not None),
        "accounting": {"forward_transitions": FORWARD, "forward_limit": FORWARD_LIMIT,
                       "inverse_operations": INVERSE, "inverse_limit": INVERSE_LIMIT,
                       "wall_seconds": time.monotonic() - START_WALL,
                       "cpu_seconds": time.process_time() - START_CPU},
        "decision_arithmetic": "Exact integers and rational fractions. Decimal arithmetic is for displays only.",
        "limitations": [
            "R2 representative routes and count consistency are verified; its beam search is not rerun or exhaustively certified.",
            "Inherited recovery-envelope coverage and prior canonical theorems are not recomputed by this evidence checker.",
            "Producer runtime measurements and external selection provenance are not certified by replaying the fixed integers.",
            "Finite panels establish their own outcomes and selected attainments, not prevalence or unrestricted optimality.",
        ], **payload,
    }
    if failure is not None:
        receipt["failure"] = failure
        receipt["partial_selected_diagnostics"] = SELECTED_DIAGNOSTICS
    target = HERE / "independent-verification.json"
    target.write_text(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps({"status": receipt["status"], "receipt": target.name,
                      "accounting": receipt["accounting"]}), flush=True)
    if failure is not None:
        raise SystemExit(1)
