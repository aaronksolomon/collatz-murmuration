#!/usr/bin/env python3
"""QZNUM2 independent registered capacity-depth reproduction.

Only the eleven declared count pairs and depths 1 through 21 are evaluated.
The primary stage-two source is neither read nor imported. Own frozen
stage-one pure arithmetic helpers are imported without invoking main or
their receipt-writing functions. The old width is fixed: no cap feedback.
"""

import hashlib
import importlib.util
import json
import platform
import resource
import signal
import sys
import time
import traceback
from fractions import Fraction
from pathlib import Path


DIRECTORY = Path(__file__).resolve().parent
RECEIPT_PATH = DIRECTORY / "capacity-independent-receipt.json"
START_WALL = time.perf_counter()
START_CPU = time.process_time()
PINS = {
    "run.md": "26c9f6525144195547cf16c08af3d63138ab8da8f6dc068beada1838f0d0fc78",
    "inputs.json": "274cab4c36a238dc75ab2a0cd096b8bf57381fa82932a003b68c63f5dbfe2c4d",
    "capacity-inputs.json": "4cc5b2499b8bd22181743cb22a5b9b023a87ee8a5d0bd8ccf163d165923b1352",
    "multiplicity-source.md": "17d6886307c9c10a38e81180819fa7bf6ae05531defd9f7d6bab96d0400abb6a",
    "multiplicity-review.md": "28a698f8291708aa645902ff05b9cd154b93593f306b4f9c697ea4dfa9c38f87",
    "verify_root_caps_independent.py": "2b4c87e9d1625cd1a3b214031518c924a1cbb8cf2c2ac1c9fab56fd9728be5fb",
    "independent-receipt.json": "f6a34d1ebd6972f5a88e5e14bfe1a3bdd757e0d99de0d1a4ded98389fc407c98",
}
RECEIPT = {
    "schema": "quartz2-capacity-depths-independent-v1",
    "reviewer": "QZNUM2",
    "status": "initializing",
    "native_iterations": 0,
    "root_enumerations": 0,
    "parity_word_enumerations": 0,
    "cap_feedback_rounds": 0,
    "primary_stage2_implementation_read_or_imported": False,
    "integer_hash_encoding": "SHA256 of exact signed ASCII base-10 integer, no LF",
    "strict_brackets_checked": 0,
    "nonstrict_comparison_brackets_checked": 0,
    "residue_maximality_checks": 0,
    "score_ceiling_checks": 0,
    "blocks": [],
    "proper_branches": [],
    "publication_pins_supplied_by_owner": {
        "registration_commit": "3de3183af866775a08377680d0eba67ed3b5ef07",
        "registration_blob": "10e241281682489aa3800f08e4f9928c0e1f8467",
        "work_entries_5_6_commit": "99e13a940da9b43c5271b08837240c6f630b6087",
    },
}


def digest_bytes(data):
    return hashlib.sha256(data).hexdigest()


def save_receipt():
    RECEIPT["elapsed_wall_seconds"] = round(time.perf_counter() - START_WALL, 6)
    RECEIPT["elapsed_cpu_seconds"] = round(time.process_time() - START_CPU, 6)
    RECEIPT["maximum_resident_set_kib"] = resource.getrusage(
        resource.RUSAGE_SELF
    ).ru_maxrss
    temporary = DIRECTORY / "capacity-independent-receipt.tmp"
    temporary.write_text(
        json.dumps(RECEIPT, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )
    temporary.replace(RECEIPT_PATH)


def checkpoint(message):
    print("CHECKPOINT:", message, flush=True)
    save_receipt()


def alarm_handler(signum, frame):
    raise TimeoutError("Registered stage-two 30-second alarm reached")


def checked_ceiling(numerator, denominator):
    assert denominator > 0
    quotient, remainder = divmod(numerator, denominator)
    ceiling = quotient + int(remainder != 0)
    assert (ceiling - 1) * denominator < numerator <= ceiling * denominator
    RECEIPT["score_ceiling_checks"] += 1
    return ceiling


def main():
    data_bytes = {}
    for filename, expected in PINS.items():
        value = (DIRECTORY / filename).read_bytes()
        assert digest_bytes(value) == expected, "Changed pinned file: " + filename
        data_bytes[filename] = value
    base = json.loads(data_bytes["inputs.json"])
    capacity = json.loads(data_bytes["capacity-inputs.json"])
    prior = json.loads(data_bytes["independent-receipt.json"])
    assert base["full"]["N"] == 10456 and base["full"]["A"] == 6597
    assert base["proper"] == [
        {"i": i, "N": 485 + 1054 * i, "A": 306 + 665 * i}
        for i in range(10)
    ]
    assert capacity["schema"] == "quartz2-capacity-depths-v1"
    assert capacity["base_inputs_sha256"] == PINS["inputs.json"]
    assert capacity["multiplicity_source_sha256"] == PINS["multiplicity-source.md"]
    assert capacity["multiplicity_review_sha256"] == PINS["multiplicity-review.md"]
    assert capacity["uniform_interval_width"] == 1929371
    assert capacity["uniform_interval_width"] == (
        2 * base["old_other_endpoint_cap"] + base["full"]["A"]
    )
    assert capacity["depth_minimum"] == 1
    assert capacity["depth_maximum"] == 21
    assert capacity["three_unit_modulus"] == 3
    assert capacity["full_minimum_advanced_slots"] == 2
    assert capacity["slot_cost_denominator"] == 12
    assert capacity["full_extra_cost_numerator"] == 1
    assert capacity["full_extra_cost_denominator"] == 24
    assert capacity["cap_feedback_rounds"] == 0
    assert capacity["memory_limit_bytes"] == 512 * 1024 * 1024
    assert capacity["alarm_seconds"] == 30
    assert base["maximum_propagation_rounds"] == 4
    assert prior["status"] == "completed"
    allowed = tuple(base["allowed_residues_mod_12"])
    assert allowed == (7, 11)

    resource.setrlimit(
        resource.RLIMIT_AS,
        (capacity["memory_limit_bytes"], capacity["memory_limit_bytes"]),
    )
    signal.signal(signal.SIGALRM, alarm_handler)
    signal.alarm(capacity["alarm_seconds"])

    specification = importlib.util.spec_from_file_location(
        "qznum2_frozen_stage1_arithmetic",
        DIRECTORY / "verify_root_caps_independent.py",
    )
    assert specification is not None and specification.loader is not None
    helper = importlib.util.module_from_spec(specification)
    sys.modules[specification.name] = helper
    specification.loader.exec_module(helper)
    helper.RECEIPT = RECEIPT
    # No call to helper.main(), helper.save_receipt(), or helper.checkpoint().
    RECEIPT.update({
        "status": "running",
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "source_sha256": digest_bytes(Path(__file__).read_bytes()),
        "pinned_files_sha256": PINS,
        "base_inputs": base,
        "capacity_inputs": capacity,
        "helper_main_called": False,
        "helper_receipt_functions_called": False,
        "F_method": "direct sum using exact powers and odd-position bit lengths",
        "resource_limits": {
            "address_space_bytes": capacity["memory_limit_bytes"],
            "internal_alarm_seconds": 30,
            "outer_timeout_seconds": 30,
        },
        "stage1_values_used_only_for_comparison": True,
        "stage1_global_comparison": prior["global_cover"],
    })
    checkpoint("registered stage-two bytes, old width, and own helper verified")

    depths = list(range(
        capacity["depth_minimum"], capacity["depth_maximum"] + 1
    ))
    assert depths == list(range(1, 22))
    width = capacity["uniform_interval_width"]
    depth_capacities = []
    for depth in depths:
        modulus = 1 << depth
        quotient, remainder = divmod(width, modulus)
        progression_capacity = quotient + int(remainder != 0)
        three_unit_capacity = progression_capacity - progression_capacity // 3
        assert (progression_capacity - 1) * modulus < width
        assert width <= progression_capacity * modulus
        depth_capacities.append({
            "b": depth,
            "modulus": modulus,
            "K_b": progression_capacity,
            "T_b": three_unit_capacity,
        })
    assert depth_capacities[-1]["K_b"] == depth_capacities[-1]["T_b"] == 1
    RECEIPT["resolution_capacities"] = depth_capacities
    RECEIPT["unbounded_depth_reduction"] = {
        "proof_source": PINS["multiplicity-source.md"],
        "threshold": 21,
        "K_and_T_equal_one_at_threshold": True,
        "generic_tail_expression": "(N+2)/(b+2)-2",
        "full_tail_expression": "N/(b+2)-1",
        "ceil_and_clip_preserve_nonincrease": True,
        "depths_above_21_evaluated": 0,
    }

    powers_of_three = [1]
    for exponent in range(1, base["full"]["A"] + 1):
        powers_of_three.append(powers_of_three[-1] * 3)
    prior_by_count = {
        (item["N"], item["A"]): item for item in prior["blocks"]
    }
    prior_by_index = {
        item["i"]: item for item in prior["proper_branches"]
    }
    rows = base["proper"] + [{
        "i": None, "N": base["full"]["N"], "A": base["full"]["A"]
    }]
    assert len(rows) == 11
    computed = {}
    for row in rows:
        length, weight = row["N"], row["A"]
        full_case = row["i"] is None
        scores = []
        for item in depth_capacities:
            depth = item["b"]
            capacity_for_factors = (depth + 1) * item["T_b"]
            generic_deficit = length - depth - 1 - capacity_for_factors
            numerator = generic_deficit + (depth if full_case else 0)
            denominator = depth + 2
            raw_ceiling = checked_ceiling(numerator, denominator)
            clipping_floor = (
                capacity["full_minimum_advanced_slots"] if full_case else 0
            )
            score = max(clipping_floor, raw_ceiling)
            scores.append({
                "b": depth, "K_b": item["K_b"], "T_b": item["T_b"],
                "factor_capacity": capacity_for_factors,
                "ceiling_numerator": numerator,
                "ceiling_denominator": denominator,
                "unclipped_ceiling": raw_ceiling,
                "clipping_floor": clipping_floor,
                "lower_bound": score,
                "ceiling_bracket_verified": True,
            })
        winning_count = max(item["lower_bound"] for item in scores)
        maximizing_depths = [
            item["b"] for item in scores
            if item["lower_bound"] == winning_count
        ]
        previous_block = prior_by_count[(length, weight)]
        previous_count = (
            previous_block["selected_full_slot_lower_bound"]
            if full_case else previous_block["generic_advanced_slot_lower_bound"]
        )
        assert scores[-1]["lower_bound"] == previous_count
        assert winning_count >= previous_count > 0
        defect = Fraction(winning_count, capacity["slot_cost_denominator"])
        if full_case:
            defect += Fraction(
                capacity["full_extra_cost_numerator"],
                capacity["full_extra_cost_denominator"],
            )
        prior_defect = Fraction(
            previous_block["selected_defect_floor"]["numerator"],
            previous_block["selected_defect_floor"]["denominator"],
        )
        assert defect >= prior_defect

        three_power = powers_of_three[weight]
        two_power = 1 << length
        assert (1 << (length - 1)) < three_power < two_power
        determinant = two_power - three_power
        envelope = sum(
            powers_of_three[weight - 1 - j]
            << (powers_of_three[j].bit_length() - 1)
            for j in range(weight)
        )
        envelope_fingerprint = helper.integer_fingerprint(envelope)
        assert envelope_fingerprint == previous_block["F_A"]
        upper_numerator = Fraction(envelope) - three_power * defect
        computed[(length, weight)] = {
            "F": envelope, "P2": two_power, "P3": three_power,
            "D": determinant, "U": upper_numerator, "L": defect,
            "r": winning_count, "depths": maximizing_depths,
        }
        RECEIPT["blocks"].append({
            "i": row["i"],
            "role": "full_first_hit" if full_case else "proper",
            "N": length, "A": weight,
            "scores": scores,
            "maximizing_depths": maximizing_depths,
            "selected_advanced_slot_lower_bound": winning_count,
            "depth_21_stage1_count": previous_count,
            "depth_21_equality_verified": True,
            "selected_defect_floor": {
                "numerator": defect.numerator,
                "denominator": defect.denominator,
                "strict": True,
            },
            "stage1_defect_comparison": [
                prior_defect.numerator, prior_defect.denominator
            ],
            "first_hit_power_predicate_verified": True,
            "F_A": envelope_fingerprint,
            "F_matches_frozen_own_stage1": True,
            "three_power": helper.integer_fingerprint(three_power),
            "two_power": helper.integer_fingerprint(two_power),
            "block_determinant": helper.integer_fingerprint(determinant),
            "U_A": helper.rational_fingerprint(upper_numerator),
            "direct_sum_term_count": weight,
        })
        checkpoint("21 scores and direct F sum complete for N=%d A=%d" % (
            length, weight
        ))

    assert RECEIPT["score_ceiling_checks"] == 231
    assert sum(len(item["scores"]) for item in RECEIPT["blocks"]) == 231
    full_key = (base["full"]["N"], base["full"]["A"])
    full = computed[full_key]
    full_determinant = full["D"]
    full_component = helper.bound_record(
        full["U"] / full_determinant, "U_full / D_full", allowed
    )
    full_cap = helper.permitted_predecessor(min(
        full_component["residue_cap"],
        base["old_minimum_cap"],
        base["old_canonical_cap"],
    ), allowed)
    previous_full = prior["full_first_hit"]
    assert full_cap <= previous_full["final_caps"]["c"]
    RECEIPT["full_first_hit"] = {
        "N": full_key[0], "A": full_key[1],
        "selected_advanced_slot_lower_bound": full["r"],
        "maximizing_depths": full["depths"],
        "selected_defect_floor": [
            full["L"].numerator, full["L"].denominator
        ],
        "new_component": full_component,
        "final_caps": {"m": full_cap, "c": full_cap},
        "stage1_comparison": previous_full,
        "improvement_vs_stage1": previous_full["final_caps"]["c"] - full_cap,
        "improvement_vs_own_unpenalized_residue_cap": (
            previous_full["unpenalized_comparison"]["residue_cap"] - full_cap
        ),
    }
    checkpoint("full-first-hit new strict cap evaluated")

    for row in base["proper"]:
        index = row["i"]
        back = base["proper"][9 - index]
        assert row["N"] + back["N"] == full_key[0]
        assert row["A"] + back["A"] == full_key[1]
        forward = computed[(row["N"], row["A"])]
        backward = computed[(back["N"], back["A"])]
        values = {
            "paired_m": (
                backward["P3"] * forward["U"]
                + forward["P2"] * backward["U"]
            ) / full_determinant,
            "paired_y": (
                forward["P3"] * backward["U"]
                + backward["P2"] * forward["U"]
            ) / full_determinant,
            "gap_m": (
                forward["U"] - base["minimum_gap"] * forward["P2"]
            ) / forward["D"],
            "gap_y": (
                forward["U"] - base["minimum_gap"] * forward["P3"]
            ) / forward["D"],
        }
        expressions = {
            "paired_m": "(3^B U_P + 2^N U_S) / D_full",
            "paired_y": "(3^A U_S + 2^M U_P) / D_full",
            "gap_m": "(U_P - 4*2^N) / D_P",
            "gap_y": "(U_P - 4*3^A) / D_P",
        }
        components = {
            name: helper.bound_record(value, expressions[name], allowed)
            for name, value in values.items()
        }
        previous = prior_by_index[index]
        for name, component in components.items():
            for field in ("integer_cap", "residue_cap"):
                assert component[field] <= previous["components"][name][field]
        canonical_variable = "y" if index <= 4 else "m"
        initial_m = min(
            components["paired_m"]["residue_cap"],
            components["gap_m"]["residue_cap"],
            base["old_minimum_cap"],
        )
        initial_y = min(
            components["paired_y"]["residue_cap"],
            components["gap_y"]["residue_cap"],
            base["old_other_endpoint_cap"],
        )
        if canonical_variable == "m":
            initial_m = min(initial_m, base["old_canonical_cap"])
        else:
            initial_y = min(initial_y, base["old_canonical_cap"])
        m_cap, y_cap, history = helper.propagate_caps(
            initial_m, initial_y, base, allowed
        )
        c_cap = y_cap if canonical_variable == "y" else m_cap
        final_caps = {"m": m_cap, "y": y_cap, "c": c_cap}
        for variable, value in final_caps.items():
            assert value <= previous["final_caps"][variable]
        RECEIPT["proper_branches"].append({
            "i": index, "complement": 9 - index,
            "N": row["N"], "A": row["A"],
            "complement_N": back["N"], "complement_A": back["A"],
            "selected_advanced_slot_lower_bound": forward["r"],
            "maximizing_depths": forward["depths"],
            "selected_defect_floor": [
                forward["L"].numerator, forward["L"].denominator
            ],
            "canonical_variable": canonical_variable,
            "control_status": (
                "already_excluded_by_SRNP_R4_comparison_only"
                if index == 0 else "surviving_branch_not_excluded_here"
            ),
            "components": components,
            "final_caps": final_caps,
            "stage1_comparison_caps": previous["final_caps"],
            "stage1_unpenalized_comparisons": previous["comparisons"],
            "propagation": {
                "history": history, "rounds_applied": len(history) - 1,
                "converged": True,
            },
            "all_component_caps_at_least_as_strong_as_stage1": True,
        })
        checkpoint("new cap intersection complete for proper i=%d" % index)

    surviving = [
        item for item in RECEIPT["proper_branches"] if item["i"] != 0
    ]
    global_minimum = max(
        [full_cap] + [item["final_caps"]["m"] for item in surviving]
    )
    global_canonical = max(
        [full_cap] + [item["final_caps"]["c"] for item in surviving]
    )
    other_endpoint = max(item["final_caps"]["y"] for item in surviving)
    RECEIPT["global_cover"] = {
        "covered_cases": ["full_first_hit"] + [
            "proper_i=%d" % item["i"] for item in surviving
        ],
        "minimum_cap": global_minimum,
        "canonical_cap": global_canonical,
        "other_proper_endpoint_cap": other_endpoint,
        "old_adopted_cap": base["old_canonical_cap"],
        "stage1_comparison_cap": prior["global_cover"]["canonical_cap"],
        "improvement_vs_old_adopted_cap": (
            base["old_canonical_cap"] - global_canonical
        ),
        "improvement_vs_stage1": (
            prior["global_cover"]["canonical_cap"] - global_canonical
        ),
        "excluded_control_omitted": "proper_i=0, already excluded by SRNP-R4",
        "attainment_or_new_branch_exclusion_claimed": False,
    }
    assert global_canonical <= prior["global_cover"]["canonical_cap"]
    assert RECEIPT["strict_brackets_checked"] == 41
    assert RECEIPT["nonstrict_comparison_brackets_checked"] == 0
    assert len(RECEIPT["blocks"]) == 11
    assert len(RECEIPT["proper_branches"]) == 10

    print("\nEXACT CAPACITY DEPTH WINNERS; all 231 scores saved in receipt")
    print("case | N | A | depth21 | selected R | all maximizing b | strict L")
    for block in RECEIPT["blocks"]:
        label = "full" if block["i"] is None else str(block["i"])
        floor = block["selected_defect_floor"]
        print(
            "%s | %d | %d | %d | %d | %s | %s"
            % (
                label, block["N"], block["A"],
                block["depth_21_stage1_count"],
                block["selected_advanced_slot_lower_bound"],
                ",".join(map(str, block["maximizing_depths"])),
                str(Fraction(floor["numerator"], floor["denominator"])),
            )
        )
    print("\nPROPER COMPONENT CAPS: integer_cap/residue_cap")
    print("i | paired_m | paired_y | gap_m | gap_y")
    for item in RECEIPT["proper_branches"]:
        print("%d | %s" % (
            item["i"],
            " | ".join(
                "%d/%d" % (
                    item["components"][name]["integer_cap"],
                    item["components"][name]["residue_cap"],
                )
                for name in ("paired_m", "paired_y", "gap_m", "gap_y")
            ),
        ))
    print("\nFULL FIRST HIT")
    print(
        "strict integer cap = %d; final m=c cap = %d; stage1 cap = %d"
        % (
            full_component["integer_cap"], full_cap,
            previous_full["final_caps"]["c"],
        )
    )
    print("\nFINAL BRANCH CAPS; i=0 remains an already excluded comparison")
    print("i | m | y | c | canonical variable")
    for item in RECEIPT["proper_branches"]:
        cap = item["final_caps"]
        print("%d | %d | %d | %d | %s" % (
            item["i"], cap["m"], cap["y"], cap["c"],
            item["canonical_variable"],
        ))
    print("\nGLOBAL COVER", json.dumps(RECEIPT["global_cover"], sort_keys=True))
    print(
        "PASS: 231 score ceilings, 11 depth21 recoveries, 11 first-hit "
        "power predicates, 41 strict rational caps, and stage1 dominance."
    )
    RECEIPT["status"] = "completed"
    RECEIPT["all_registered_assertions_passed"] = True
    save_receipt()
    print("RECEIPT_SHA256", digest_bytes(RECEIPT_PATH.read_bytes()), flush=True)
    print(
        "COMPLETED in %.6f wall seconds and %.6f CPU seconds"
        % (RECEIPT["elapsed_wall_seconds"], RECEIPT["elapsed_cpu_seconds"]),
        flush=True,
    )


if __name__ == "__main__":
    if RECEIPT_PATH.exists():
        print("Refusing to overwrite an existing stage-two receipt", flush=True)
        sys.exit(2)
    try:
        main()
    except BaseException as error:
        RECEIPT["status"] = "failed"
        RECEIPT["error_type"] = type(error).__name__
        RECEIPT["error_message"] = str(error)
        traceback.print_exc()
        try:
            save_receipt()
        except BaseException:
            traceback.print_exc()
        raise
    finally:
        signal.alarm(0)
