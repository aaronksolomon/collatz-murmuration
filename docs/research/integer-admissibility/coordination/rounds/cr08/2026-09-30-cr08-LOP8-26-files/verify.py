"""Independent replay of the fixed LOP8/26 certificates; no constructor imports."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
import time
from collections import Counter
from pathlib import Path
from typing import Any, TextIO


class CertificateError(ValueError):
    """The saved certificate or a claimed property disagrees with replay."""


class WrongWord(CertificateError):
    """The supplied gap differs from the exact outgoing integer valuation."""


def check(condition: bool, message: str) -> None:
    if not condition:
        raise CertificateError(message)


class Progress:
    def __init__(self, stream: TextIO) -> None:
        self.stream = stream
        self.started = time.monotonic()
        self.physical_steps = 0

    def periodic(self, stage: str, index: int) -> None:
        if index % 2048 == 0:
            self.emit(stage, index)

    def emit(self, stage: str, index: int = 0, **extra: Any) -> None:
        elapsed = time.monotonic() - self.started
        event = {"stage": stage, "index": index, "elapsed_seconds": elapsed, **extra}
        line = json.dumps(event)
        self.stream.write(line + "\n")
        self.stream.flush()
        print(line, flush=True)
        if elapsed > 180:
            raise TimeoutError("registered independent replay exceeded 180 seconds")


def v3(value: int) -> int:
    check(value > 0, "nonpositive valuation argument")
    answer = 0
    while value % 3 == 0:
        answer += 1
        value //= 3
    return answer


def profile_word(n: int, u: int, profile: Any) -> tuple[list[int], list[int]]:
    heights = [0] * (u + 1) if profile == "mechanical" else list(profile)
    z = n - u
    check(0 < z < u and math.gcd(z, u) == 1, "ineligible row")
    check(len(heights) == u + 1 and heights[0] == heights[-1] == 0, "profile endpoints")
    check(all(isinstance(x, int) and x >= 0 for x in heights), "negative profile")
    positions = [t + t * z // u - heights[t] for t in range(u + 1)]
    exponents = [b - a for a, b in zip(positions, positions[1:])]
    check(min(exponents) >= 1 and sum(exponents) == n, "illegal gap word")
    return [e - 1 for e in exponents], heights


def word_numerator(gaps: list[int], progress: Progress) -> int:
    """Evaluate the defining weighted sum, rather than affine Horner iteration."""
    weight = 3 ** (len(gaps) - 1)
    exponent = 0
    answer = 0
    for t, gap in enumerate(gaps):
        if t % 2048 == 0:
            progress.emit("weighted-numerator", t)
        answer += weight << exponent
        weight //= 3
        exponent += gap + 1
    return answer


def rational_valuations(gaps: list[int], rho: int, d: int, progress: Progress) -> list[int]:
    current = rho
    values = []
    for t, gap in enumerate(gaps):
        if t % 2048 == 0:
            progress.emit("rational-valuations", t)
        check(current > 0 and current % 2 == 1 and current % 3 != 0, "rational phase units")
        values.append(v3(current + d))
        numerator = 3 * current + d
        denominator = 1 << (gap + 1)
        check(numerator % denominator == 0, "rational phase integrality")
        current = numerator // denominator
    check(current == rho, "rational periodicity")
    return values


def compare_fields(record: dict[str, Any], integers: dict[str, int], booleans: dict[str, bool]) -> None:
    for key, value in integers.items():
        if key in record:
            check(int(record[key]) == value, f"integer field {key}")
    for key, value in booleans.items():
        if key in record:
            check(record[key] is value, f"boolean field {key}")


def replay(
    record: dict[str, Any],
    gaps: list[int],
    repeats: int,
    progress: Progress,
    target: list[int] | None = None,
    modulus: int = 0,
    lift: int = 0,
) -> dict[str, Any]:
    start = current = int(record["start"])
    check(start > 0 and start % 2 == 1, "start must be positive odd")
    minimum = maximum = maximum_odd = current
    base_max = current - modulus * lift
    previous_lift_min = current - modulus
    coefficient = modulus
    endpoints = [start]
    valuations = []
    seen: set[bytes] = set()
    unique = three_free = True
    trace_digest = hashlib.sha256()
    count = 0
    for t in range(len(gaps) * repeats):
        progress.periodic("integer-replay", t)
        check(current > 0 and current % 2 == 1, "odd junction")
        valuations.append(v3(current + 1))
        if target is not None:
            check(valuations[-1] == target[t % len(gaps)], "ternary phase match")
        unhalved = 3 * current + 1
        observed_exponent = (unhalved & -unhalved).bit_length() - 1
        expected_exponent = gaps[t % len(gaps)] + 1
        if observed_exponent != expected_exponent:
            raise WrongWord(f"odd phase {t}: observed exponent {observed_exponent}, expected {expected_exponent}")
        odd_successor = unhalved >> observed_exponent
        for step in range(observed_exponent):
            raw = current.to_bytes((current.bit_length() + 7) // 8, "big")
            digest = hashlib.sha256(raw).digest()
            unique = unique and digest not in seen
            seen.add(digest)
            trace_digest.update(len(raw).to_bytes(4, "big"))
            trace_digest.update(raw)
            three_free = three_free and current % 3 != 0
            current = unhalved // 2 if step == 0 else current // 2
            minimum = min(minimum, current)
            maximum = max(maximum, current)
            count += 1
            progress.physical_steps += 1
        check(current == odd_successor, "physical and odd maps disagree")
        maximum_odd = max(maximum_odd, current)
        if modulus:
            numerator = 3 * coefficient
            check(numerator % (1 << observed_exponent) == 0, "common-lift coefficient")
            coefficient = numerator >> observed_exponent
            base = current - coefficient * lift
            check(base > 0 and base % 2 == 1, "positive base lift")
            base_max = max(base_max, base)
            previous_lift_min = min(previous_lift_min, current - coefficient)
        if (t + 1) % len(gaps) == 0:
            endpoints.append(current)
    valuations.append(v3(current + 1))
    if target is not None:
        check(valuations[-1] == target[0], "terminal ternary phase")
    three_free = three_free and current % 3 != 0
    terminal_hash = hashlib.sha256(current.to_bytes((current.bit_length() + 7) // 8, "big")).digest()
    unique_terminal = unique and terminal_hash not in seen
    check(int(record["end"]) == current, "terminal integer")
    if "block_endpoints" in record:
        check([int(x) for x in record["block_endpoints"]] == endpoints, "block endpoints")
    check(record["physical_trace_sha256_excluding_terminal"] == trace_digest.hexdigest(), "full physical trace digest")
    compare_fields(
        record,
        {
            "minimum_physical": minimum,
            "maximum_physical": maximum,
            "maximum_odd_including_endpoint": maximum_odd,
            "physical_steps": count,
            "odd_steps": len(gaps) * repeats,
            "endpoint_defect": current - start,
            "normalized_cycle_product_numerator": current,
            "normalized_cycle_product_denominator": start,
        },
        {
            "all_exact_gaps": True,
            "all_positive_integers": True,
            "all_three_free": three_free,
            "distinct_physical_states_excluding_terminal": unique,
            "distinct_physical_states_including_terminal": unique_terminal,
            "rational_ternary_trace_match": target is not None,
            "closed": current == start,
        },
    )
    for prefix, endpoint in [("whole", current), ("first_block", endpoints[1])]:
        gap = abs(endpoint - start) / min(endpoint, start)
        check(math.isclose(record[f"{prefix}_relative_gap"], gap, rel_tol=1e-13, abs_tol=0), "relative return")
        precision = record[f"{prefix}_precision_bits"]
        check(
            precision is None if gap == 0 else math.isclose(precision, -math.log2(gap), abs_tol=1e-12),
            "return precision",
        )
    return {
        "start": start,
        "end": current,
        "minimum": minimum,
        "maximum_odd": maximum_odd,
        "base_max": base_max,
        "previous_lift_min": previous_lift_min,
        "endpoints": endpoints,
        "valuations": valuations,
        "physical_steps": count,
        "three_free": three_free,
        "unique_terminal": unique_terminal,
    }


def repair_totals(gaps: list[int], actual: list[int], progress: Progress) -> tuple[int, int]:
    repairs, surcharges, sites, masses = [], [], [], []
    u = len(gaps)
    for t, gap in enumerate(gaps):
        progress.periodic("actual-repairs", t)
        before, after = actual[t], actual[t + 1]
        if gap == 0:
            check(after == before + 1, "zero-gap trace")
            continue
        m = v3((1 << gap) - 1)
        repair = before + 1 - min(after, m)
        surcharge = max(0, after - m)
        check(repair >= 0, "repair nonnegativity")
        if repair > 0:
            check(after == m and before == m + repair - 1, "positive repair trace")
        repairs.append(repair)
        surcharges.append(surcharge)
        sites.append(t)
        masses.append(m)
    check(actual[0] == actual[u], "repair period endpoints")
    check(sum(repairs) == u + sum(surcharges), "cyclic-shaped repair total")
    for j, site in enumerate(sites):
        if j % 2048 == 0:
            progress.emit("ordered-repairs", j)
        predecessor = (j - 1) % len(sites)
        distance = (site - sites[predecessor]) % u or u
        if repairs[j]:
            check(repairs[j] == distance + actual[sites[predecessor] + 1] - masses[j], "ordered repair identity")
            check(
                repairs[j] <= distance + masses[predecessor] - masses[j] + surcharges[predecessor],
                "ordered repair bound",
            )
            if repairs[predecessor]:
                check(
                    surcharges[predecessor] == 0 and repairs[j] == distance + masses[predecessor] - masses[j],
                    "consecutive repair identity",
                )
    even = sum(gaps[t] % 2 == 0 for t in sites)
    for k in range(1, max(repairs) + 1):
        if k % 2048 == 0:
            progress.emit("repair-tails", k)
        tail = sum(r >= k for r in repairs)
        check(tail <= even + (u + sum(masses)) // k, "first ordered tail")
        check(tail <= (u + sum(masses) + sum(surcharges)) // k, "second ordered tail")
    return sum(repairs), sum(surcharges)


PARENT = [0, 0, 1, 1, 1, 1, 1, 1, 0]
PANEL = [
    ("m8-h1", 8, 5, 1, 1, "mechanical"),
    ("m8-h4", 8, 5, 4, 1, "mechanical"),
    ("m8-h16", 8, 5, 16, 1, "mechanical"),
    ("m8-floor", 8, 5, 1, 1 << 71, "mechanical"),
    ("m65-h1", 65, 41, 1, 1, "mechanical"),
    ("m317-h1", 317, 200, 1, 1, "mechanical"),
    ("m317-h4", 317, 200, 4, 1, "mechanical"),
    ("m75235-h1", 75235, 47468, 1, 1, "mechanical"),
    ("l13-h4", 13, 8, 4, 1, PARENT),
]


def verify_case(record: dict[str, Any], spec: tuple[Any, ...], progress: Progress) -> dict[str, Any]:
    label, n, u, repeats, floor, profile = spec
    check(
        (
            record["id"],
            record["n"],
            record["u"],
            record["repetitions"],
            int(record["requested_floor"]),
            record["profile"],
        )
        == spec,
        "frozen panel definition",
    )
    check(record["z"] == n - u, "row excess")
    gaps, heights = profile_word(n, u, profile)
    rho = word_numerator(gaps, progress)
    a, b = 3**u, 1 << n
    d = b - a
    check(d > 1 and math.gcd(d, 6) == 1, "determinant domain")
    target = rational_valuations(gaps, rho, d, progress)
    alpha, beta = repeats * n + 1, max(target) + 1
    check((record["alpha"], record["beta"]) == (alpha, beta), "CRT precision")
    modulus = (1 << alpha) * 3**beta
    start, lift = int(record["start"]), int(record["lift_q"])
    residue = rho * pow(d, -1, modulus) % modulus
    check(lift >= 0 and start == residue + modulus * lift, "specified CRT lift")
    check((d * start - rho) % modulus == 0, "combined congruence")
    check(record["start_decimal_digits"] == len(str(start)), "decimal size")
    check(record["start_decimal_sha256"] == hashlib.sha256(str(start).encode()).hexdigest(), "start digest")
    result = replay(record, gaps, repeats, progress, target, modulus, lift)
    check(result["minimum"] >= floor, "requested physical floor")
    check(lift == 0 or result["previous_lift_min"] < floor, "floor lift minimality")
    check(result["three_free"] and result["unique_terminal"], "positive distinct three-free trace")
    for x, y in zip(result["endpoints"], result["endpoints"][1:]):
        check(b * y - a * x == rho, "exact block affine response")
    mechanical_gaps, _ = profile_word(n, u, "mechanical")
    mechanical_rho = rho if profile == "mechanical" else word_numerator(mechanical_gaps, progress)
    ceiling_num = (1 << (max(heights) + 1)) * mechanical_rho
    flags = {
        "root_below_cycle_common_ceiling": start * d < ceiling_num,
        "all_odd_below_cycle_common_ceiling": result["maximum_odd"] * d < ceiling_num,
        "entire_trace_fiber_upper_bound_empty": result["base_max"] * d >= ceiling_num,
        "canonical_root_at_most_mechanical": start * d <= mechanical_rho,
        "rational_root_integral": rho % d == 0,
        "exact_cycle_product_pass": result["end"] == start,
        "zero_parent_RR_survival_instantiated": False,
        "ordered_repair_pass": True,
    }
    repairs, surcharge = repair_totals(gaps, result["valuations"], progress)
    compare_fields(
        record,
        {
            "rho": rho,
            "D": d,
            "residue": residue,
            "rho_mod_D": rho % d,
            "cycle_ceiling_numerator": ceiling_num,
            "cycle_ceiling_denominator": d,
            "repair_sum_per_block": repairs,
            "surcharge_per_block": surcharge,
        },
        flags,
    )
    check(record["rational_nu_histogram"] == {str(k): v for k, v in Counter(target).items()}, "valuation histogram")
    check(
        not flags["root_below_cycle_common_ceiling"] and flags["entire_trace_fiber_upper_bound_empty"],
        "reported ceiling failure",
    )
    check(not flags["exact_cycle_product_pass"], "reported nonclosure")
    return {
        "id": label,
        "status": "verified",
        "physical_steps": result["physical_steps"],
        "repair_sum_per_block": repairs,
        "surcharge_per_block": surcharge,
        **flags,
    }


def verify_controls_and_filters(data: dict[str, Any], progress: Progress) -> dict[str, Any]:
    controls = data["controls"]
    hand = replay(controls["hand_two_wrap"], [0, 1, 0, 1, 1], 2, progress)
    check(hand["endpoints"] == [141179, 134011, 127207], "fixed hand control")
    trivial = replay(controls["trivial"], [1], 1, progress)
    check(trivial["start"] == trivial["end"] == 1, "fixed trivial control")
    try:
        replay({"start": 319}, [0, 1, 0, 1, 1], 1, progress)
    except WrongWord:
        check(controls["wrong_word"]["rejected"] is True, "negative control record")
    else:
        raise CertificateError("negative word control passed")
    family = data["filter_family"]
    parent = data["cases"][-1]
    check(family["parent_profile"] == PARENT and family["zero_parent"] is False, "filter parent definition")
    check(int(family["parent_start"]) == int(parent["start"]), "same actual parent")
    parent_gaps, _ = profile_word(13, 8, PARENT)
    rho = word_numerator(parent_gaps, progress)
    mechanical, _ = profile_word(13, 8, "mechanical")
    numerator = word_numerator(mechanical, progress) - rho
    check(numerator % 4 == 0, "full filter mass")
    full_mass, d = numerator // 4, (1 << 13) - 3**8
    parent_start = int(parent["start"])
    parent_drift = ((3**8 - (1 << 13)) * parent_start + rho) // (1 << 13)
    compare_fields(
        family,
        {"parent_mass": full_mass, "parent_defect": parent_drift, "coarse_source_upper_bound": full_mass // d},
        {},
    )
    profiles = {
        "K_A": [0, 0, 1, 1, 1, 0, 0, 0, 0],
        "K_B": [0, 0, 0, 0, 1, 1, 1, 0, 0],
        "K_max": [0, 0, 1, 1, 1, 1, 1, 0, 0],
        "K_min": [0, 0, 0, 0, 1, 0, 0, 0, 0],
    }
    check(len(family["trials"]) == 4, "filter panel size")
    masses = {}
    child_steps = 0
    for trial, (label, profile) in zip(family["trials"], profiles.items()):
        check(trial["id"] == label and trial["profile"] == profile, "frozen filter child")
        check(all(child <= parent for child, parent in zip(profile, PARENT)), "legal containment")
        gaps, _ = profile_word(13, 8, profile)
        difference = word_numerator(gaps, progress) - rho
        check(difference > 0 and difference % 4 == 0, "removed mass integrality")
        mass = difference // 4
        m = int(trial["m"])
        modulus = 1 << 19
        check(1 <= m <= modulus and (d * m - mass) % modulus == 0, "least positive filter multiplier")
        check(int(trial["start"]) == parent_start + 4 * m, "filter trial start")
        result = replay(trial, gaps, 1, progress)
        child_steps += result["physical_steps"]
        delta = result["end"] - result["start"] - parent_drift
        check((1 << 13) * delta == 4 * (mass - d * m) and delta % 256 == 0, "relative actual defect")
        compare_fields(
            trial,
            {"removed_mass": mass, "relative_defect_difference": delta},
            {"in_coarse_bounded_source_range": m <= full_mass // d, "relative_defect_matches_mod256": True},
        )
        masses[label] = mass
    check(profiles["K_min"] == list(map(min, profiles["K_A"], profiles["K_B"])), "filter meet")
    check(profiles["K_max"] == list(map(max, profiles["K_A"], profiles["K_B"])), "filter join")
    check(masses["K_A"] + masses["K_B"] == masses["K_min"] + masses["K_max"], "filter valuation identity")
    return {
        "controls_verified": 3,
        "filter_children_verified": 4,
        "positive_control_physical_steps": hand["physical_steps"] + trivial["physical_steps"],
        "filter_physical_steps": child_steps,
        "relative_matching_verified": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--checkpoint", type=Path, required=True)
    args = parser.parse_args()
    sys.set_int_max_str_digits(0)
    raw = args.input.read_bytes()
    data = json.loads(raw)
    with args.checkpoint.open("x") as checkpoint:
        progress = Progress(checkpoint)
        records = []
        try:
            check(len(data["cases"]) == len(PANEL), "nine-case domain")
            for record, spec in zip(data["cases"], PANEL):
                progress.emit("case-start", len(records), case_id=spec[0])
                outcome = verify_case(record, spec, progress)
                records.append(outcome)
                progress.emit("case-verified", len(records), **outcome)
            additional = verify_controls_and_filters(data, progress)
            progress.emit("all-checks-passed", len(records))
            outcome = {
                "status": "verified",
                "cases_verified": len(records),
                "cases": records,
                **additional,
                "case_physical_steps": sum(r["physical_steps"] for r in records),
                "all_replayed_physical_steps_including_negative_prefix": progress.physical_steps,
                "elapsed_seconds": time.monotonic() - progress.started,
                "input": str(args.input),
                "input_sha256": hashlib.sha256(raw).hexdigest(),
                "checker_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            }
        except Exception as error:
            outcome = {
                "status": "failed",
                "cases_verified": len(records),
                "cases": records,
                "error": f"{type(error).__name__}: {error}",
                "elapsed_seconds": time.monotonic() - progress.started,
            }
            with args.output.open("x") as target:
                json.dump(outcome, target, indent=2)
                target.write("\n")
            raise
        with args.output.open("x") as target:
            json.dump(outcome, target, indent=2)
            target.write("\n")
        print(json.dumps({k: v for k, v in outcome.items() if k != "cases"}), flush=True)


if __name__ == "__main__":
    main()
