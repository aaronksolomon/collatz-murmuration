#!/usr/bin/env python3
"""Prepare-only SR02 stage 2: arbitrary-depth conservative capacity.

No execution, import, or compilation by the preparer.  The released final
program is check_capacity_depths.py, reading inputs.json and
capacity-inputs.json, writing a new capacity-receipt.json, and printing its
table into capacity-run.log.  The parent must first publish stage 2's exact
preregistration and release its command.

For the fixed old width W=1929371 and b=1,...,21, use
    K_b = ceil(W/2**b), T_b = K_b-floor(K_b/3).
Proper blocks require
    R_b = max(0,ceil((N-b-1-(b+1)*T_b)/(b+2))),
and the full first-hit case alone uses
    R_b = max(2,ceil((N-1-(b+1)*T_b)/(b+2))).
Take R=max_b R_b, with L=R/12 (proper) or L=R/12+1/24 (full).
These depths price the same defect; their lower bounds are NEVER added.

The accepted source proves b>=21 cannot improve this conservative model.
All 21 scores and all maximizers are retained.  There is no native root,
word, trajectory, or other-row enumeration, nor cap/width feedback.

One reference recurrence supplies the same eleven F_A values for both
stages.  Stage-1 comparisons are regenerated from their original floors;
stage-2 caps use the unchanged same-cycle/gap/residue formulas.  Only
unchanged helper definitions are imported from the hash-pinned stage-1
program, after resource and input gates.  Neither imported main nor its
full build_receipt function is called.
"""

from __future__ import annotations

import hashlib
import importlib.util
import json
import resource
import signal
import sys
from fractions import Fraction
from pathlib import Path
from typing import Any


INPUT_SHA256 = "274cab4c36a238dc75ab2a0cd096b8bf57381fa82932a003b68c63f5dbfe2c4d"
STAGE1_CODE_SHA256 = "287c6cbe4f747e219ff6edf88360577ee027ea5df1e9c8b6043d5a006f735143"
SOURCE_SHA256 = "17d6886307c9c10a38e81180819fa7bf6ae05531defd9f7d6bab96d0400abb6a"
CAPACITY_INPUT_SHA256 = "4cc5b2499b8bd22181743cb22a5b9b023a87ee8a5d0bd8ccf163d165923b1352"
MEMORY_LIMIT_BYTES = 536870912
ALARM_SECONDS = 30


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ArithmeticError(message)


def read_pinned_json(path: Path, expected: str) -> tuple[dict[str, Any], str]:
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    require(digest == expected, f"registered input hash mismatch: {path}")
    return json.loads(raw), digest


def depth_scores(n: int, full: bool, occupancy: list[dict[str, int]],
                 full_minimum: int, base: Any) -> dict[str, Any]:
    scores = []
    for row in occupancy:
        b, t = row["b"], row["T"]
        numerator = n - 1 - (b + 1) * t
        if not full:
            numerator -= b
        denominator = b + 2
        ceiling = base.ceil_div(numerator, denominator)
        r_b = max(full_minimum if full else 0, ceiling)
        scores.append({
            "b": b, "K": row["K"], "T": t,
            "score_numerator": numerator, "score_denominator": denominator,
            "unclipped_ceiling": ceiling, "R": r_b,
        })
    best = max(row["R"] for row in scores)
    return {
        "scores": scores,
        "R": best,
        "all_maximizing_depths": [row["b"] for row in scores if row["R"] == best],
        "depth_21_R": scores[-1]["R"],
    }


def scalar_caps(inputs: dict[str, Any], refs: dict[int, tuple[int, int]],
                uppers: list[Fraction], base: Any) -> dict[str, Any]:
    """Unchanged strict formulas and at-most-four-round upper propagation."""
    pairs = [(row["N"], row["A"]) for row in inputs["proper"]]
    full_n, full_a = inputs["full"]["N"], inputs["full"]["A"]
    full_d = (1 << full_n) - refs[full_a][1]
    rows = []
    for i, (n, a) in enumerate(pairs):
        m_length, b = pairs[9 - i]
        require(n + m_length == full_n and a + b == full_a,
                "complement does not reconstruct the registered full row")
        two_n, two_m = 1 << n, 1 << m_length
        three_a, three_b = refs[a][1], refs[b][1]
        d_p = two_n - three_a
        u_p, u_s = uppers[i], uppers[9 - i]
        gap = inputs["minimum_gap"]
        values = {
            "same_cycle_m": (three_b * u_p + two_n * u_s) / full_d,
            "same_cycle_y": (three_a * u_s + two_m * u_p) / full_d,
            "gap4_m": (u_p - gap * two_n) / d_p,
            "gap4_y": (u_p - gap * three_a) / d_p,
        }
        components = {name: base.bound_receipt(q, strict=True)
                      for name, q in values.items()}
        early = i <= 4
        old_y = inputs["old_other_endpoint_cap"]
        if early:
            old_y = min(old_y, inputs["old_canonical_cap"])
        combined = base.close_upper_caps(
            min(inputs["old_minimum_cap"],
                components["same_cycle_m"]["integer_cap"],
                components["gap4_m"]["integer_cap"]),
            min(old_y, components["same_cycle_y"]["integer_cap"],
                components["gap4_y"]["integer_cap"]), inputs
        )
        combined["c"] = combined["y"] if early else combined["m"]
        require(combined["m"] <= combined["c"] <= inputs["old_canonical_cap"],
                "canonical cap ordering failed")
        rows.append({
            "i": i, "j": 9 - i, "N": n, "A": a,
            "canonical_orientation": "c=y" if early else "c=m",
            "already_excluded_SRNP_R4": i == 0,
            "components": components, "combined": combined,
            "minimum_interval_not_contradicted": combined["m"] >= 68059,
            "joint_native_attainment_certified": False,
        })
    full_bound = base.bound_receipt(uppers[-1] / full_d, strict=True)
    return {
        "proper": rows,
        "full": {
            "canonical_orientation": "c=m",
            "defect_bound_strict": full_bound,
            "combined_native_m_c_upper": base.native_floor(min(
                inputs["old_minimum_cap"], inputs["old_canonical_cap"],
                full_bound["integer_cap"])),
            "joint_native_attainment_certified": False,
        },
    }


def build_receipt(inputs: dict[str, Any], capacity: dict[str, Any],
                  hashes: dict[str, str], base: Any) -> dict[str, Any]:
    pairs = [(row["N"], row["A"]) for row in inputs["proper"]]
    pairs.append((inputs["full"]["N"], inputs["full"]["A"]))
    require(len(pairs) == 11 and len({a for _, a in pairs}) == 11,
            "domain must be exactly the eleven registered count pairs")
    refs = base.reference_snapshots({a for _, a in pairs})
    width = capacity["uniform_interval_width"]
    depths = list(range(capacity["depth_minimum"], capacity["depth_maximum"] + 1))
    occupancy = []
    for b in depths:
        k = base.ceil_div(width, 1 << b)
        occupancy.append({"b": b, "K": k,
                          "T": k - k // capacity["three_unit_modulus"]})
    require(occupancy[-1] == {"b": 21, "K": 1, "T": 1},
            "registered tail-depth reduction failed")

    blocks, stage1_uppers, stage2_uppers = [], [], []
    for index, (n, a) in enumerate(pairs):
        full = index == 10
        scores = depth_scores(n, full, occupancy,
                              capacity["full_minimum_advanced_slots"], base)
        if full:
            stage1_r = base.ceil_div(n - 23, 23)
            stage1_l = Fraction(inputs["full"]["defect_numerator"],
                                inputs["full"]["defect_denominator"])
            new_l = Fraction(scores["R"], capacity["slot_cost_denominator"]) + Fraction(
                capacity["full_extra_cost_numerator"],
                capacity["full_extra_cost_denominator"])
        else:
            stage1_r = base.ceil_div(n - inputs["defect_count_offset"],
                                    inputs["defect_count_divisor"])
            stage1_l = Fraction(stage1_r, inputs["defect_slot_denominator"])
            new_l = Fraction(scores["R"], capacity["slot_cost_denominator"])
        require(scores["depth_21_R"] == stage1_r,
                "depth 21 does not recover the unchanged stage-1 count")
        require(scores["R"] >= stage1_r and new_l >= stage1_l,
                "maximization unexpectedly weakens the stage-1 premise")
        require(scores["R"] > 0, "strict defect bound requires positive slot count")
        reference, power3 = refs[a]
        label = "full" if full else f"proper_{index}"
        block, upper, _, _ = base.make_block(
            n, a, reference, power3, new_l, scores["R"], label
        )
        block["depth_capacity"] = scores
        block["stage1_advanced_slot_lower"] = stage1_r
        block["stage1_defect_lower"] = base.small_fraction(stage1_l)
        block["defect_strengthening"] = base.small_fraction(new_l - stage1_l)
        blocks.append(block)
        stage1_uppers.append(Fraction(reference) - power3 * stage1_l)
        stage2_uppers.append(upper)

    stage1 = scalar_caps(inputs, refs, stage1_uppers, base)
    stage2 = scalar_caps(inputs, refs, stage2_uppers, base)
    for old, new in zip(stage1["proper"], stage2["proper"]):
        require(all(new["combined"][key] <= old["combined"][key]
                    for key in ("m", "y", "c")),
                "stronger defect floors unexpectedly weaken a combined cap")
        new["cap_reduction_from_stage1"] = {
            key: old["combined"][key] - new["combined"][key]
            for key in ("m", "y", "c")
        }
    full_n, full_a = pairs[-1]
    full_d = (1 << full_n) - refs[full_a][1]
    old_full = stage1["full"]["combined_native_m_c_upper"]
    new_full = stage2["full"]["combined_native_m_c_upper"]
    require(new_full <= old_full, "stronger full defect unexpectedly weakens cap")
    stage2["full"]["cap_reduction_from_stage1"] = old_full - new_full

    return {
        "schema": "quartz2-depth-capacity-receipt-v1",
        "status": "exact conservative scalar bounds; no native attainment certificate",
        "hashes": hashes,
        "source_sha256": SOURCE_SHA256,
        "independent_source_review_sha256": capacity["multiplicity_review_sha256"],
        "registered_stage1_receipt_reference_sha256":
            capacity["base_primary_receipt_sha256"],
        "domain": {
            "pairs": [[n, a] for n, a in pairs],
            "depths": depths, "old_uniform_width": width,
            "count_depth_evaluations": len(pairs) * len(depths),
            "cap_feedback": False, "native_words_roots_or_orbits_enumerated": 0,
        },
        "single_defect_policy": "maximum of depth bounds; never sum",
        "depths_above_21": "proved nonincreasing; maximum complete in this model",
        "occupancy": occupancy,
        "blocks": blocks,
        "stage1_regenerated_for_comparison": stage1,
        "stage2": stage2,
        "full_reference_baseline_nonstrict": base.bound_receipt(
            Fraction(refs[full_a][0], full_d), strict=False),
        "old_global_canonical_cap": inputs["old_canonical_cap"],
        "enforced_resources": {
            "RLIMIT_AS_bytes": MEMORY_LIMIT_BYTES, "alarm_seconds": ALARM_SECONDS,
        },
        "hash_encoding": {
            "integer": "SHA256 of ASCII decimal integer followed by LF",
            "fraction": "SHA256 of ASCII reduced numerator/denominator followed by LF",
        },
    }


def print_tables(receipt: dict[str, Any]) -> None:
    print("# SR02 stage 2: arbitrary-depth conservative capacity\n")
    print("Fixed old width 1929371; strongest single bound across depths 1..21. "
          "No cap feedback or native enumeration. All 231 exact depth scores "
          "and all maximizing depths are preserved in capacity-receipt.json.\n")
    print("| Block | N | A | Stage-1 R | New R | All maximizing b | Stage-1 L | New L |")
    print("|:---|---:|---:|---:|---:|:---|---:|---:|")
    for row in receipt["blocks"]:
        scores = row["depth_capacity"]
        maxima = ",".join(str(b) for b in scores["all_maximizing_depths"])
        print(f"| {row['label']} | {row['N']} | {row['A']} | "
              f"{row['stage1_advanced_slot_lower']} | {scores['R']} | {maxima} | "
              f"{row['stage1_defect_lower']['text']} | {row['defect_lower']['text']} |")
    print("\n| i | Canonical cut | Stage-1 m | Stage-1 y | Stage-1 c | "
          "Stage-2 m | Stage-2 y | Stage-2 c |")
    print("|---:|:---:|---:|---:|---:|---:|---:|---:|")
    for old, new in zip(receipt["stage1_regenerated_for_comparison"]["proper"],
                        receipt["stage2"]["proper"]):
        a, b = old["combined"], new["combined"]
        print(f"| {new['i']} | {new['canonical_orientation']} | {a['m']} | "
              f"{a['y']} | {a['c']} | {b['m']} | {b['y']} | {b['c']} |")
    old_full = receipt["stage1_regenerated_for_comparison"]["full"]
    new_full = receipt["stage2"]["full"]
    print(f"\nFull c=m: reference native cap "
          f"{receipt['full_reference_baseline_nonstrict']['residue_cap']}; "
          f"stage 1 {old_full['combined_native_m_c_upper']}; "
          f"stage 2 {new_full['combined_native_m_c_upper']}.\n")
    print("The i=0 row remains an already excluded SRNP-R4 comparison control. "
          "All other rows remain scalar upper envelopes; no joint attainment "
          "or branch exclusion is certified by the calculation.\n")
    for name, digest in receipt["hashes"].items():
        print(f"{name}: {digest}")


def main() -> None:
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY_LIMIT_BYTES, MEMORY_LIMIT_BYTES))
    signal.alarm(ALARM_SECONDS)
    require(len(sys.argv) == 1, "registered program takes no command-line arguments")
    inputs, input_hash = read_pinned_json(Path("inputs.json"), INPUT_SHA256)
    capacity, capacity_hash = read_pinned_json(
        Path("capacity-inputs.json"), CAPACITY_INPUT_SHA256
    )
    require(capacity["schema"] == "quartz2-capacity-depths-v1", "capacity schema changed")
    require(capacity["base_inputs_sha256"] == input_hash, "base input pin mismatch")
    require(capacity["base_primary_script_sha256"] == STAGE1_CODE_SHA256,
            "base helper pin mismatch")
    require(capacity["multiplicity_source_sha256"] == SOURCE_SHA256,
            "accepted mathematical source pin mismatch")
    require(capacity["uniform_interval_width"] == 1929371, "old uniform width changed")
    require(capacity["depth_minimum"] == 1 and capacity["depth_maximum"] == 21,
            "registered depth domain changed")
    require(capacity["three_unit_modulus"] == 3 and
            capacity["full_minimum_advanced_slots"] == 2 and
            capacity["slot_cost_denominator"] == 12 and
            capacity["full_extra_cost_numerator"] == 1 and
            capacity["full_extra_cost_denominator"] == 24,
            "registered occupancy or slot-cost premises changed")
    require(capacity["cap_feedback_rounds"] == 0, "cap feedback is outside this domain")
    require(capacity["memory_limit_bytes"] == MEMORY_LIMIT_BYTES and
            capacity["alarm_seconds"] == ALARM_SECONDS, "resource limits changed")
    require(inputs["proper"] == [
        {"i": i, "N": 485 + 1054 * i, "A": 306 + 665 * i} for i in range(10)
    ] and inputs["full"]["N"] == 10456 and inputs["full"]["A"] == 6597,
            "fixed count domain changed")
    helper_path = Path(__file__).resolve().with_name("check_root_caps.py")
    helper_hash = hashlib.sha256(helper_path.read_bytes()).hexdigest()
    require(helper_hash == STAGE1_CODE_SHA256, "frozen stage-1 helper changed")
    output = Path("capacity-receipt.json")
    require(not output.exists(), "refusing to overwrite capacity-receipt.json")
    hashes = {
        "inputs_sha256": input_hash, "capacity_inputs_sha256": capacity_hash,
        "stage1_helper_sha256": helper_hash,
        "stage2_code_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    print("Beginning registered stage-2 scalar calculation.", flush=True)
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("_quartz2_stage1_helpers", helper_path)
    require(spec is not None and spec.loader is not None, "cannot load frozen helper")
    base = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(base)
    receipt = build_receipt(inputs, capacity, hashes, base)
    with output.open("x", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(receipt, sort_keys=True, separators=(",", ":")) + "\n")
    print_tables(receipt)
    signal.alarm(0)


if __name__ == "__main__":
    main()
