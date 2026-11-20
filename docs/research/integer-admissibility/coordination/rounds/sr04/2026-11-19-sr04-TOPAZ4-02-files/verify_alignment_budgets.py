#!/usr/bin/env python3
"""The fixed, preregistered TOPAZ4/02 verification; no search or expansion."""

from decimal import Decimal, localcontext
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import platform
import sys
import time


HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "2026-11-18-sr04-TOPAZ4-01-files"
N, U = 485, 306
M, F, B = 2256663, 78457189112, 78533882356
D = 2**N - 3**U
ALPHA = Fraction(3**U, 2**N)
G = 1 - ALPHA
A = 1 + Fraction(1, 3 * M)
E0 = Fraction(1023, 1024)
EXPECTED_INPUTS = {
    "phase-verification.json": "8872cac1f9449f1371c75f025d4a66347c735bdb58f80f493eccf6ee867ffc45",
    "peer-verification.json": "3c7697a2dd6a0c29a8fd242fe7ddea87944264f4d5f46aba1abf6aa14d607520",
}
MAX_SECONDS = 20
MAX_BYTES = 4 * 1024 * 1024
START = time.perf_counter()
TRANSITIONS = 0
BYTES_WRITTEN = 0
CURRENT_INPUT = None
RECORDS = []


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def gate():
    require(time.perf_counter() - START <= MAX_SECONDS, "20-second limit exceeded")
    require(TRANSITIONS <= 3890, "native-transition limit exceeded")
    require(BYTES_WRITTEN <= MAX_BYTES, "4-MiB output limit exceeded")


def rational(value):
    value = Fraction(value)
    return {"numerator": str(value.numerator), "denominator": str(value.denominator)}


def log2(value):
    value = Fraction(value)
    require(value > 0, "logarithm requires a positive rational")
    with localcontext() as context:
        context.prec = 100
        number = Decimal(value.numerator) / Decimal(value.denominator)
        return str(number.ln() / Decimal(2).ln())


def decimal(value):
    value = Fraction(value)
    with localcontext() as context:
        context.prec = 100
        return str(Decimal(value.numerator) / Decimal(value.denominator))


def emit(record, stream):
    global BYTES_WRITTEN
    raw = json.dumps(record, sort_keys=True) + "\n"
    require(BYTES_WRITTEN + len(raw.encode()) <= MAX_BYTES, "output limit before write")
    stream.write(raw)
    stream.flush()
    BYTES_WRITTEN += len(raw.encode())
    RECORDS.append(record)
    print("passed:", record["kind"], record.get("label", ""), flush=True)
    gate()


def replay(source, steps):
    global TRANSITIONS
    states = [source]
    for _ in range(steps):
        x = states[-1]
        states.append((3 * x + 1) // 2 if x % 2 else x // 2)
        TRANSITIONS += 1
        gate()
    return states


def numerator(word):
    rho = 0
    for j, bit in enumerate(word):
        if bit == "1":
            rho = 3 * rho + 2**j
    return rho


def prefix_product(states, length):
    result = Fraction(1)
    for x in states[:length]:
        if x % 2:
            result *= 1 + Fraction(1, 3 * x)
    return result


def main(stream):
    global CURRENT_INPUT
    inputs = {}
    for name, expected in EXPECTED_INPUTS.items():
        raw = (OLD / name).read_bytes()
        require(sha256(raw).hexdigest() == expected, "saved input hash mismatch: " + name)
        inputs[name] = json.loads(raw)
    phase_data = inputs["phase-verification.json"]
    supplied = phase_data["records"] + [
        item for item in inputs["peer-verification.json"]["records"]
        if item["label"] == "ONYX4-W1"
    ]
    require(len(supplied) == 8, "exactly eight supplied records required")
    require(len({int(item["source"]) for item in supplied}) == 8, "distinct sources required")
    require(0 < G < Fraction(1, 768), "contracting row scalar")
    scalar_checks = {
        "0<g<1/768": True,
        "alpha*A^306<1023/1024": ALPHA * A**306 < E0,
        "3^12>2^19": 3**12 > 2**19,
        "3^26>32F": 3**26 > 32 * F,
        "3^242>2^347F": 3**242 > 2**347 * F,
    }
    prefix_bounds = []
    for q in (66, 138, 306):
        scalar_checks[f"(1023/1024)*A^{q}<1-g/2"] = E0 * A**q < 1 - G / 2
        gap = (1 - E0 * A**q) / G
        require(gap > 0, "positive prefix guard")
        prefix_bounds.append({
            "q": q, "source_fraction_ceiling": rational(1 - A**(-q)),
            "delta_lower_bound": rational(gap),
            "delta_lower_bound_decimal": decimal(gap),
            "alignment_ceiling_bits": log2(1 / gap),
        })
    require(all(scalar_checks.values()), "fixed scalar predicate failed: " + str(scalar_checks))
    phase_ceiling = 1 + G / 6
    propagated_reciprocal = Fraction(6145, 6) * G
    require(phase_ceiling > 1 and propagated_reciprocal > 1, "positive phase ceilings")
    emit({
        "kind": "fixed-scalars", "status": "passed", "checks": scalar_checks,
        "g": rational(G), "g_decimal": decimal(G),
        "row_baseline_bits": log2(1 / G),
        "phase_gain_ceiling_bits": log2(phase_ceiling),
        "original_alignment_ceiling_bits": log2(1024 * G),
        "propagated_alignment_ceiling_bits": log2(propagated_reciprocal),
        "propagation_extra_bits": log2(Fraction(6145, 6144)),
        "prefix_bounds": prefix_bounds,
    }, stream)
    paths = {}
    for item in supplied:
        CURRENT_INPUT = item
        label, source = item["label"], int(item["source"])
        states = replay(source, N)
        word = "".join(str(x % 2) for x in states[:-1])
        positions = [j for j, bit in enumerate(word) if bit == "1"]
        require(word == item["word"], "supplied word mismatch: " + label)
        require(states[-1] == int(item["endpoint"]), "endpoint mismatch: " + label)
        require(len(positions) == U and min(states) > 2, "full-row eligibility: " + label)
        rho = numerator(word)
        require(rho == int(item["rho"]), "saved numerator mismatch: " + label)
        require(2**N * states[-1] - 3**U * source == rho, "affine numerator identity")
        root = Fraction(rho, D)
        delta = abs(1 - root / source)
        require(delta == Fraction(abs(states[-1] - source), 1) / (G * source), "own-root gap")
        full_correction = prefix_product(states, N)
        require(ALPHA * full_correction == Fraction(states[-1], source), "full correction telescope")
        require(root / source == ALPHA * (full_correction - 1) / G, "root/correction identity")
        split = positions[65] + 1
        head_correction = prefix_product(states, split)
        require(head_correction == Fraction(2**split * states[split], 3**66 * source), "head telescope")
        head_min = min(states[j] for j in positions[:66])
        require(head_min >= M and 1 < head_correction <= A**66, "first66 floor/budget")
        require(states[-1] > F and source > B, "large endpoint control")
        require(ALPHA < Fraction(states[-1], source) <= ALPHA * A**306 < E0, "endpoint-fiber guard")
        require(delta > 1 / (1024 * G) > 6 / (6145 * G), "inherited and propagated guard")
        paths[label] = {"states": states, "word": word, "rho": rho, "root": root,
                        "delta": delta, "split": split, "head_correction": head_correction}
        emit({
            "kind": "native-full-row", "label": label, "status": "passed",
            "source": str(source), "endpoint": str(states[-1]), "n": N, "u": U,
            "word": word, "odd_positions": positions, "rho": str(rho), "determinant": str(D),
            "root": rational(root), "root_source_ratio": rational(root / source),
            "alignment_gap": rational(delta), "alignment_bits": log2(1 / delta),
            "full_correction": rational(full_correction),
            "first66_cut": split, "first66_odd_minimum": str(head_min),
            "first66_correction": rational(head_correction),
            "tail_correction": rational(full_correction / head_correction),
            "survival": True, "full_minimum": str(min(states)),
        }, stream)
    CURRENT_INPUT = {"phase_labels": ["phase-minus3", "phase-minus2", "phase-minus1", "phase-zero", "phase-plus1"]}
    labels = CURRENT_INPUT["phase_labels"]
    first = paths[labels[0]]
    initial_error = abs(first["states"][-1] - first["states"][0])
    valuation = (initial_error & -initial_error).bit_length() - 1
    odd_part = initial_error // 2**valuation
    require(valuation == 4 and first["word"][:4] == "1001", "saved complete phase span")
    phase_checks = []
    for j, label in enumerate(labels):
        path = paths[label]
        require(path["states"][0] == first["states"][j], "actual phase source")
        require(path["states"][:N + 1 - j] == first["states"][j:], "overlapping actual histories")
        prefix = first["word"][:j]
        r, rho = prefix.count("1"), numerator(prefix)
        error = abs(path["states"][-1] - path["states"][0])
        require(error == Fraction(3**r * initial_error, 2**j), "transported integer miss")
        gain = 1 / path["delta"] - 1 / first["delta"]
        require(gain == G * rho / (3**r * initial_error), "P1 exact gain")
        if r:
            maximum = 2**(j-r) * (3**r - 2**r)
            bound = G / odd_part * Fraction(2**j, 2**valuation) * (Fraction(1, 2**r) - Fraction(1, 3**r))
            require(0 < rho <= maximum and 0 < gain <= bound <= G / (6 * odd_part), "P2/P3 budget")
            require(gain == bound * Fraction(rho, maximum), "P4 placement factor")
        else:
            maximum, bound = 0, Fraction(0)
            require(gain == 0, "even-only zero gain")
        require(first["delta"] / path["delta"] <= 1 + G * first["delta"] / (6 * odd_part), "P5 equivalent exact ratio")
        if j < 4:
            require(path["states"][0] % 2 == path["states"][-1] % 2, "matching plateau boundary")
        else:
            require(path["states"][0] % 2 != path["states"][-1] % 2, "count exits after final cut")
        phase_checks.append({"label": label, "j": j, "r": r, "rho": str(rho),
                             "rho_max": str(maximum), "reciprocal_alignment_gain": rational(gain),
                             "placement_bound": rational(bound)})
    x = paths["phase-zero"]["states"][0]
    error0 = x - paths["phase-zero"]["states"][-1]
    whole_gain = 1 / paths["phase-plus1"]["delta"] - 1 / first["delta"]
    ratio = first["delta"] / paths["phase-plus1"]["delta"]
    require(numerator("1001") == 11 and 2**2 * (3**2 - 2**2) == 20, "four-step numerator maximum")
    require(whole_gain == 11 * G / (24 * error0), "P7 reciprocal gain")
    require(ratio == 1 + Fraction(11, 24 * x - 3), "P7 exact alignment ratio")
    require(1 / paths["phase-plus1"]["delta"] - 1 / paths["phase-zero"]["delta"] == G / (3 * error0), "original one-odd gain")
    emit({"kind": "phase-plateau", "status": "passed", "L": valuation,
          "odd_part_e": str(odd_part), "prefix": "1001", "checks": phase_checks,
          "whole_reciprocal_gain": rational(whole_gain), "alignment_gain_ratio": rational(ratio),
          "alignment_gain_bits": log2(ratio)}, stream)
    for pair in phase_data["pairs"]:
        CURRENT_INPUT = pair
        large = paths[pair["larger_source_case"]]
        small = paths[pair["smaller_source_case"]]
        x, xp = large["states"][0], small["states"][0]
        require(x - xp == 1, "saved unit gap")
        first_merger = next(j for j in range(N + 1) if large["states"][j] == small["states"][j])
        require(first_merger == 3 and large["states"][3] == int(pair["merger_state"]), "saved first merger")
        require(large["states"][-1] == small["states"][-1] == int(pair["common_endpoint"]), "same actual endpoint")
        require(large["split"] == small["split"], "common66 boundary")
        checks = []
        for cut in (3, large["split"]):
            wp, wq = large["word"][:cut], small["word"][:cut]
            q = wp.count("1")
            require(q == wq.count("1") and 1 <= q <= 66, "equal odd inventories")
            w = large["states"][cut]
            require(w == small["states"][cut], "same prefix endpoint")
            cp, cq = prefix_product(large["states"], cut), prefix_product(small["states"], cut)
            source_ratio = Fraction(x, xp)
            require(source_ratio == cq / cp and 1 < source_ratio < A**q, "R3 joint correction ratio")
            c = Fraction(x - xp, x)
            bp, bq = Fraction(numerator(wp), 2**cut), Fraction(numerator(wq), 2**cut)
            require(c * w == bq - (1-c) * bp < Fraction(3, 2)**q - 1, "R2 joint offsets")
            require(0 < c < 1 - A**(-q) < Fraction(q, 3*M), "R3 fractional reduction")
            require(small["delta"] > (1 - E0*A**q) / G, "R4 repaired gap")
            checks.append({"cut": cut, "q": q, "merger_state": str(w),
                           "larger_source_correction": rational(cp),
                           "smaller_source_correction": rational(cq),
                           "source_ratio": rational(source_ratio), "source_fraction_reduction": rational(c)})
        emit({"kind": "equal-count-merger", "label": pair["smaller_source_case"] + " / " + pair["larger_source_case"],
              "status": "passed", "source_gap": 1, "first_merger": 3, "checks": checks}, stream)
    CURRENT_INPUT = {"seed": 9, "steps": 10, "row": [2, 1], "cuts": [0, 1, 8]}
    toy = replay(9, 10)
    require(toy == [9, 14, 7, 11, 17, 26, 13, 20, 10, 5, 8], "fixed native toy path")
    toy_g = Fraction(1, 4)
    gaps = {}
    toy_records = []
    for cut in (0, 1, 8):
        word = "".join(str(z % 2) for z in toy[cut:cut+2])
        require(word.count("1") == 1 and min(toy[cut:cut+3]) > 2, "toy row eligibility")
        root = Fraction(numerator(word), 1)
        delta = abs(1 - root / toy[cut])
        require(delta == Fraction(abs(toy[cut+2] - toy[cut]), 1) / (toy_g * toy[cut]), "toy root gap")
        gaps[cut] = delta
        toy_records.append({"cut": cut, "source": toy[cut], "endpoint": toy[cut+2],
                            "word": word, "root": rational(root), "gap": rational(delta)})
    require(1/gaps[1] - 1/gaps[0] == Fraction(1, 24) == toy_g/6, "native generic equality")
    require(1/gaps[8] - 1/gaps[0] == Fraction(1, 8) > toy_g/6, "count re-entry escapes budget")
    require(any(sum(z % 2 for z in toy[j:j+2]) != 1 for j in range(2, 8)), "intervening count change")
    emit({"kind": "native-sharpness-and-reentry", "status": "passed", "states": toy,
          "cuts": toy_records, "contiguous_gain": rational(Fraction(1, 24)),
          "reentry_gain": rational(Fraction(1, 8)), "scope": "2/1 only; not a 485/306 witness"}, stream)
    require(TRANSITIONS == 3890, "exact registered transition count")
    return {"status": "passed", "python": platform.python_version(),
            "script_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
            "input_sha256": EXPECTED_INPUTS, "full_row_replays": 8,
            "toy_replays": 1, "native_transitions": TRANSITIONS,
            "record_count": len(RECORDS), "elapsed_seconds": time.perf_counter()-START,
            "scope": "fixed saved sources and scalar gates only; no census, new witness or sharp fixed-row claim"}


if __name__ == "__main__":
    try:
        with (HERE / "verification.jsonl").open("w") as stream:
            summary = main(stream)
    except Exception as error:
        failure = {"status": "failed", "error_type": type(error).__name__, "error": str(error),
                   "input": CURRENT_INPUT, "native_transitions": TRANSITIONS,
                   "elapsed_seconds": time.perf_counter()-START}
        with (HERE / "verification.jsonl").open("a") as stream:
            stream.write(json.dumps(failure, sort_keys=True) + "\n")
            stream.flush()
        print(json.dumps(failure, sort_keys=True), flush=True)
        raise
    final = json.dumps({"summary": summary, "records": RECORDS}, indent=2, sort_keys=True) + "\n"
    require(BYTES_WRITTEN + len(final.encode()) <= MAX_BYTES, "combined output cap")
    (HERE / "verification.json").write_text(final)
    print(json.dumps(summary, sort_keys=True), flush=True)
