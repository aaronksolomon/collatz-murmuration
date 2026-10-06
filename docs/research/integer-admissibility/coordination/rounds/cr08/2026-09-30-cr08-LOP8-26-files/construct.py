"""LOP8/26: deterministic positive-integer arithmetic-shadow certificates."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
import time
from pathlib import Path
from typing import Any, TextIO


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def valuation3(value: int) -> int:
    require(value > 0, "valuation requires a positive integer")
    count = 0
    while value % 3 == 0:
        value //= 3
        count += 1
    return count


def numerator(gaps: list[int], progress: Progress | None = None) -> int:
    result, elapsed = 0, 0
    for index, gap in enumerate(gaps):
        if progress is not None and index % 2048 == 0:
            progress.tick("word-numerator", index)
        result = 3 * result + (1 << elapsed)
        elapsed += gap + 1
    return result


def gaps_from_profile(n: int, u: int, profile: list[int]) -> list[int]:
    z = n - u
    require(0 < z < u and math.gcd(z, u) == 1, "invalid row")
    require(len(profile) == u + 1, "profile dimension")
    require(profile[0] == profile[-1] == 0 and min(profile) >= 0, "root")
    gaps = [(t + 1) * z // u - t * z // u + profile[t] - profile[t + 1] for t in range(u)]
    require(min(gaps) >= 0 and sum(gaps) == z, "illegal profile")
    return gaps


class Progress:
    def __init__(self, stream: TextIO) -> None:
        self.started = time.monotonic()
        self.stream = stream

    def tick(self, stage: str, index: int) -> None:
        elapsed = time.monotonic() - self.started
        entry = {"stage": stage, "index": index, "elapsed_seconds": elapsed}
        self.stream.write(json.dumps(entry) + "\n")
        self.stream.flush()
        print(json.dumps(entry), flush=True)
        if elapsed > 180:
            raise TimeoutError("registered 180-second ceiling reached")


def rational_trace(gaps: list[int], rho: int, determinant: int, progress: Progress) -> list[int]:
    value = rho
    trace = []
    for t, gap in enumerate(gaps):
        if t % 2048 == 0:
            progress.tick("rational-trace", t)
        trace.append(valuation3(value + determinant))
        value, remainder = divmod(3 * value + determinant, 1 << (gap + 1))
        require(remainder == 0 and value > 0 and value % 2 == 1, "rational phase")
    require(value == rho, "rational trace does not close")
    return trace


def floor_lift(residue: int, modulus: int, gaps: list[int], repeats: int, floor: int) -> tuple[int, int | None]:
    if floor == 1:
        return 0, None
    state, coefficient, lift, base_max = residue, modulus, 0, residue
    for gap in gaps * repeats:
        lift = max(lift, (floor - state + coefficient - 1) // coefficient)
        state, remainder = divmod(3 * state + 1, 1 << (gap + 1))
        require(remainder == 0 and state % 2 == 1, "base exact gap")
        coefficient = (3 * coefficient) >> (gap + 1)
        base_max = max(base_max, state)
    lift = max(lift, (floor - state + coefficient - 1) // coefficient)
    return lift, base_max


def repair_checks(gaps: list[int], trace: list[int], progress: Progress) -> dict[str, int | bool]:
    u = len(gaps)
    records = []
    for t, gap in enumerate(gaps):
        if t % 2048 == 0:
            progress.tick("repair-identities", t)
        before, after = trace[t], trace[(t + 1) % u]
        if not gap:
            require(after == before + 1, "zero-gap ternary increment")
            continue
        m = valuation3((1 << gap) - 1)
        repair = 1 + before - min(after, m)
        surplus = max(after - m, 0)
        require(repair >= 0, "negative repair")
        if repair:
            require(after == m and before == m + repair - 1, "positive repair identity")
        records.append((t, m, repair, surplus, after, gap))
    total = sum(row[2] for row in records)
    surcharge = sum(row[3] for row in records)
    require(total == u + surcharge, "repair total")
    for i, row in enumerate(records):
        if i % 2048 == 0:
            progress.tick("ordered-repairs", i)
        nxt = records[(i + 1) % len(records)]
        distance = (nxt[0] - row[0]) % u or u
        if nxt[2]:
            require(nxt[2] == distance + min(row[4], row[1]) + row[3] - nxt[1], "ordered repair")
            require(nxt[2] <= distance + row[1] - nxt[1] + row[3], "ordered repair bound")
            if row[2]:
                require(nxt[2] == distance + row[1] - nxt[1] and row[3] == 0, "consecutive repairs")
    even_gaps = sum(row[5] % 2 == 0 for row in records)
    m_sum = sum(row[1] for row in records)
    for k in range(1, max(row[2] for row in records) + 1):
        tail = sum(row[2] >= k for row in records)
        require(tail <= even_gaps + (u + m_sum) // k, "ordered tail1")
        require(tail <= (u + m_sum + surcharge) // k, "ordered tail2")
    return {"repair_sum_per_block": total, "surcharge_per_block": surcharge, "ordered_repair_pass": True}


def replay(
    start: int,
    gaps: list[int],
    repeats: int,
    progress: Progress,
    target_trace: list[int] | None = None,
) -> dict[str, Any]:
    state = start
    minimum = maximum = odd_max = start
    endpoints = [start]
    seen: set[bytes] = set()
    distinct, three_free, physical = True, True, 0
    trace_hash = hashlib.sha256()
    for t, gap in enumerate(gaps * repeats):
        if t % 2048 == 0:
            progress.tick("actual-replay", t)
        require(state > 0 and state % 2 == 1, "odd positive junction")
        if target_trace is not None:
            require(valuation3(state + 1) == target_trace[t % len(gaps)], "ternary shadow mismatch")
        odd_max = max(odd_max, state)
        for step in range(gap + 1):
            require(state % 2 == (1 if step == 0 else 0), "incorrect physical branch")
            raw = state.to_bytes((state.bit_length() + 7) // 8, "big")
            digest = hashlib.sha256(raw).digest()
            # Distinct digests imply distinct integers without a collision assumption.
            distinct = distinct and digest not in seen
            seen.add(digest)
            trace_hash.update(len(raw).to_bytes(4, "big"))
            trace_hash.update(raw)
            three_free = three_free and state % 3 != 0
            state = (3 * state + 1) // 2 if state % 2 else state // 2
            require(state > 0, "nonpositive physical state")
            minimum, maximum = min(minimum, state), max(maximum, state)
            physical += 1
        require(state % 2 == 1, "terminal odd bit missing")
        if (t + 1) % len(gaps) == 0:
            endpoints.append(state)
    odd_max = max(odd_max, state)
    three_free = three_free and state % 3 != 0
    terminal_digest = hashlib.sha256(state.to_bytes((state.bit_length() + 7) // 8, "big")).digest()
    if target_trace is not None:
        require(valuation3(state + 1) == target_trace[0], "endpoint ternary mismatch")
    ratio = abs(state - start) / min(state, start)
    first_ratio = abs(endpoints[1] - start) / min(endpoints[1], start)
    return {
        "start": start,
        "end": state,
        "block_endpoints": endpoints,
        "minimum_physical": minimum,
        "maximum_physical": maximum,
        "maximum_odd_including_endpoint": odd_max,
        "physical_steps": physical,
        "odd_steps": len(gaps) * repeats,
        "all_exact_gaps": True,
        "all_positive_integers": True,
        "all_three_free": three_free,
        "distinct_physical_states_excluding_terminal": distinct,
        "distinct_physical_states_including_terminal": distinct and terminal_digest not in seen,
        "physical_trace_sha256_excluding_terminal": trace_hash.hexdigest(),
        "rational_ternary_trace_match": target_trace is not None,
        "closed": state == start,
        "endpoint_defect": state - start,
        "normalized_cycle_product_numerator": state,
        "normalized_cycle_product_denominator": start,
        "whole_relative_gap": ratio,
        "whole_precision_bits": -math.log2(ratio) if ratio else None,
        "first_block_relative_gap": first_ratio,
        "first_block_precision_bits": -math.log2(first_ratio) if first_ratio else None,
    }


def construct_case(
    case_id: str,
    n: int,
    u: int,
    repeats: int,
    floor: int,
    profile: list[int],
    progress: Progress,
) -> dict[str, Any]:
    gaps = gaps_from_profile(n, u, profile)
    rho = numerator(gaps, progress)
    power3, power2 = 3**u, 1 << n
    determinant = power2 - power3
    require(determinant > 1 and math.gcd(determinant, 6) == 1, "positive determinant")
    trace = rational_trace(gaps, rho, determinant, progress)
    beta = max(trace) + 1
    alpha = repeats * n + 1
    modulus = (1 << alpha) * 3**beta
    residue = rho * pow(determinant, -1, modulus) % modulus
    require(residue > 0 and residue % 2 == 1, "positive residue")
    lift, base_max = floor_lift(residue, modulus, gaps, repeats, floor)
    start = residue + modulus * lift
    result = replay(start, gaps, repeats, progress, trace)
    require(result["minimum_physical"] >= floor, "floor not attained")
    require(result["all_three_free"], "three-free failure")
    require(result["distinct_physical_states_excluding_terminal"], "repeated state/digest")
    require(result["distinct_physical_states_including_terminal"], "repeated terminal state/digest")
    require((determinant * start - rho) % modulus == 0, "CRT congruence")
    for entrance, endpoint in zip(result["block_endpoints"], result["block_endpoints"][1:]):
        require(power2 * endpoint == power3 * entrance + rho, "affine endpoint")
    mechanical_rho = numerator(gaps_from_profile(n, u, [0] * (u + 1)), progress)
    ceiling_num = (1 << (max(profile) + 1)) * mechanical_rho
    if base_max is None:
        base_max = result["maximum_odd_including_endpoint"]
    result.update(
        {
            "id": case_id,
            "n": n,
            "u": u,
            "z": n - u,
            "repetitions": repeats,
            "requested_floor": floor,
            "profile": "mechanical" if max(profile) == 0 else profile,
            "rho": rho,
            "D": determinant,
            "alpha": alpha,
            "beta": beta,
            "residue": residue,
            "lift_q": lift,
            "start_decimal_digits": len(str(start)),
            "start_decimal_sha256": hashlib.sha256(str(start).encode()).hexdigest(),
            "cycle_ceiling_numerator": ceiling_num,
            "cycle_ceiling_denominator": determinant,
            "root_below_cycle_common_ceiling": start * determinant < ceiling_num,
            "all_odd_below_cycle_common_ceiling": result["maximum_odd_including_endpoint"] * determinant < ceiling_num,
            "entire_trace_fiber_upper_bound_empty": base_max * determinant >= ceiling_num,
            "canonical_root_at_most_mechanical": start * determinant <= mechanical_rho,
            "rational_root_integral": rho % determinant == 0,
            "rho_mod_D": rho % determinant,
            "exact_cycle_product_pass": result["closed"],
            "zero_parent_RR_survival_instantiated": False,
            "rational_nu_histogram": {str(k): trace.count(k) for k in sorted(set(trace))},
            **repair_checks(gaps, trace, progress),
        }
    )
    return result


PARENT = [0, 0, 1, 1, 1, 1, 1, 1, 0]
CHILDREN = {
    "K_A": [0, 0, 1, 1, 1, 0, 0, 0, 0],
    "K_B": [0, 0, 0, 0, 1, 1, 1, 0, 0],
    "K_max": [0, 0, 1, 1, 1, 1, 1, 0, 0],
    "K_min": [0, 0, 0, 0, 1, 0, 0, 0, 0],
}


def filter_family(parent: dict[str, Any], progress: Progress) -> dict[str, Any]:
    n, u, bits = 13, 8, 8
    determinant, rho = parent["D"], parent["rho"]
    mechanical_rho = numerator(gaps_from_profile(n, u, [0] * (u + 1)))
    full_mass = (mechanical_rho - rho) // 4
    trials = []
    parent_start = parent["start"]
    parent_drift = parent["block_endpoints"][1] - parent_start
    modulus = 1 << (n - 2 + bits)
    for name, profile in CHILDREN.items():
        require(all(0 <= x <= y for x, y in zip(profile, PARENT)), "child containment")
        gaps = gaps_from_profile(n, u, profile)
        child_rho = numerator(gaps)
        mass, remainder = divmod(child_rho - rho, 4)
        require(remainder == 0 and mass > 0, "removed mass")
        multiplier = mass * pow(determinant, -1, modulus) % modulus or modulus
        trial = replay(parent_start + 4 * multiplier, gaps, 1, progress)
        defect_difference = trial["end"] - trial["start"] - parent_drift
        require((1 << n) * defect_difference == 4 * (mass - determinant * multiplier), "filter relative defect")
        require(defect_difference % (1 << bits) == 0, "matched relative bits")
        trial.update(
            {
                "id": name,
                "profile": profile,
                "removed_mass": mass,
                "m": multiplier,
                "relative_defect_difference": defect_difference,
                "in_coarse_bounded_source_range": 1 <= multiplier <= full_mass // determinant,
                "relative_defect_matches_mod256": True,
            }
        )
        trials.append(trial)
    require(CHILDREN["K_max"] == list(map(max, CHILDREN["K_A"], CHILDREN["K_B"])), "join")
    require(CHILDREN["K_min"] == list(map(min, CHILDREN["K_A"], CHILDREN["K_B"])), "meet")
    require(
        trials[0]["removed_mass"] + trials[1]["removed_mass"] == trials[2]["removed_mass"] + trials[3]["removed_mass"],
        "filter valuation",
    )
    return {
        "parent_start": parent_start,
        "parent_defect": parent_drift,
        "parent_profile": PARENT,
        "parent_mass": full_mass,
        "coarse_source_upper_bound": full_mass // determinant,
        "zero_parent": False,
        "trials": trials,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    sys.set_int_max_str_digits(0)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    with (
        (args.output_dir / "checkpoint.jsonl").open("x") as checkpoints,
        (args.output_dir / "cases.jsonl").open("x") as stream,
    ):
        progress = Progress(checkpoints)
        panel = [
            ("m8-h1", 8, 5, 1, 1, [0] * 6),
            ("m8-h4", 8, 5, 4, 1, [0] * 6),
            ("m8-h16", 8, 5, 16, 1, [0] * 6),
            ("m8-floor", 8, 5, 1, 1 << 71, [0] * 6),
            ("m65-h1", 65, 41, 1, 1, [0] * 42),
            ("m317-h1", 317, 200, 1, 1, [0] * 201),
            ("m317-h4", 317, 200, 4, 1, [0] * 201),
            ("m75235-h1", 75235, 47468, 1, 1, [0] * 47469),
            ("l13-h4", 13, 8, 4, 1, PARENT),
        ]
        cases = []
        for spec in panel:
            progress.tick(spec[0], len(cases))
            result = construct_case(*spec, progress)
            stream.write(json.dumps(result) + "\n")
            stream.flush()
            cases.append(result)
            print(
                json.dumps(
                    {
                        "completed": result["id"],
                        "start_digits": result["start_decimal_digits"],
                        "first_block_bits": result["first_block_precision_bits"],
                        "cycle_ceiling_pass": result["all_odd_below_cycle_common_ceiling"],
                    }
                ),
                flush=True,
            )
        hand = replay(141179, [0, 1, 0, 1, 1], 2, progress)
        require(hand["block_endpoints"] == [141179, 134011, 127207], "hand control")
        trivial = replay(1, [1], 1, progress)
        require(trivial["closed"], "trivial control")
        try:
            replay(319, [0, 1, 0, 1, 1], 1, progress)
        except ArithmeticError as error:
            negative = {"rejected": True, "reason": str(error)}
        else:
            raise ArithmeticError("negative word control unexpectedly passed")
        family = filter_family(cases[-1], progress)
        progress.tick("panel-validated", len(cases))
        summary = {
            "status": "complete",
            "cases": cases,
            "controls": {"hand_two_wrap": hand, "trivial": trivial, "wrong_word": negative},
            "filter_family": family,
            "elapsed_seconds": time.monotonic() - progress.started,
        }
        with (args.output_dir / "summary.json").open("x") as target:
            json.dump(summary, target, indent=2)
            target.write("\n")
        progress.tick("complete", len(cases))


if __name__ == "__main__":
    main()
