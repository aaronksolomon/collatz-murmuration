#!/usr/bin/env python3
"""QZNUM2 independent exact scalar reproduction of the registered eleven pairs.

F_A is evaluated by its direct weighted odd-position sum. This program does
not import or inspect the primary checker, iterate the native Collatz map,
enumerate roots, or generate parity words. Large integers are represented in
the receipt by bit lengths and SHA256 of their exact ASCII decimal strings.
"""

import hashlib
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
RECEIPT_PATH = DIRECTORY / "independent-receipt.json"
INPUT_HASH = "274cab4c36a238dc75ab2a0cd096b8bf57381fa82932a003b68c63f5dbfe2c4d"
REGISTRATION_HASH = "25489dba84b40f50375e3b57e4ef98db92092d9f3c199ecaf99a03adc5cde3d5"
START_WALL = time.perf_counter()
START_CPU = time.process_time()
RECEIPT = {
    "schema": "quartz2-root-caps-independent-v1",
    "reviewer": "QZNUM2",
    "status": "initializing",
    "method": "direct weighted sum for each of exactly eleven fixed F_A values",
    "native_iterations": 0,
    "root_enumerations": 0,
    "parity_word_enumerations": 0,
    "primary_implementation_read_or_imported": False,
    "publication_pins_supplied_by_owner": {
        "registration_commit": "bbdae235d923597a47a2f6dfd3fb45f2ab8cf6c3",
        "inputs_commit": "917e54ef0dc7dffcaa7920bd1ade23d4b6e6b9d1",
        "work_entries_3_4_commit": "d9c207ccd45c9605eeb8162a5e4cb30c048a562b",
    },
    "integer_hash_encoding": "SHA256 of exact signed ASCII base-10 integer",
    "strict_brackets_checked": 0,
    "nonstrict_comparison_brackets_checked": 0,
    "residue_maximality_checks": 0,
    "blocks": [],
    "proper_branches": [],
}


def digest_bytes(value):
    return hashlib.sha256(value).hexdigest()


def integer_fingerprint(value):
    return {
        "bit_length": abs(value).bit_length(),
        "sha256": digest_bytes(str(value).encode("ascii")),
    }


def rational_fingerprint(value):
    return {
        "numerator": integer_fingerprint(value.numerator),
        "denominator": integer_fingerprint(value.denominator),
        "lowest_terms": True,
        "positive_denominator": value.denominator > 0,
    }


def save_receipt():
    RECEIPT["elapsed_wall_seconds"] = round(time.perf_counter() - START_WALL, 6)
    RECEIPT["elapsed_cpu_seconds"] = round(time.process_time() - START_CPU, 6)
    RECEIPT["maximum_resident_set_kib"] = resource.getrusage(
        resource.RUSAGE_SELF
    ).ru_maxrss
    temporary = DIRECTORY / "independent-receipt.tmp"
    temporary.write_text(
        json.dumps(RECEIPT, sort_keys=True, indent=2) + "\n",
        encoding="utf-8",
    )
    temporary.replace(RECEIPT_PATH)


def checkpoint(message):
    print("CHECKPOINT:", message, flush=True)
    save_receipt()


def alarm_handler(signum, frame):
    raise TimeoutError("Registered 30-second internal alarm reached")


def ceil_divide(numerator, denominator):
    assert denominator > 0
    return -((-numerator) // denominator)


def permitted_predecessor(ceiling, allowed):
    result = max(ceiling - ((ceiling - residue) % 12) for residue in allowed)
    assert result <= ceiling and result % 12 in allowed
    for residue in allowed:
        next_with_residue = result + 1 + ((residue - result - 1) % 12)
        assert next_with_residue > ceiling
    RECEIPT["residue_maximality_checks"] += 1
    return result


def bound_record(value, expression, allowed, strict=True):
    value = Fraction(value)
    numerator, denominator = value.numerator, value.denominator
    assert denominator > 0
    if strict:
        integer_cap = (numerator - 1) // denominator
        assert integer_cap * denominator < numerator
        assert (integer_cap + 1) * denominator >= numerator
        RECEIPT["strict_brackets_checked"] += 1
    else:
        integer_cap = numerator // denominator
        assert integer_cap * denominator <= numerator
        assert (integer_cap + 1) * denominator > numerator
        RECEIPT["nonstrict_comparison_brackets_checked"] += 1
    return {
        "expression": expression,
        "relation": "<" if strict else "<=",
        "exact_rational": rational_fingerprint(value),
        "bound_is_integer": denominator == 1,
        "integer_cap": integer_cap,
        "residue_cap": permitted_predecessor(integer_cap, allowed),
        "integer_bracket_verified": True,
        "residue_maximality_verified": True,
    }


def propagate_caps(minimum_cap, endpoint_cap, inputs, allowed):
    minimum_cap = permitted_predecessor(minimum_cap, allowed)
    endpoint_cap = permitted_predecessor(endpoint_cap, allowed)
    history = [{"round": 0, "m": minimum_cap, "y": endpoint_cap}]
    converged = False
    for round_number in range(1, inputs["maximum_propagation_rounds"] + 1):
        next_minimum = permitted_predecessor(
            min(minimum_cap, endpoint_cap - inputs["minimum_gap"]), allowed
        )
        next_endpoint = permitted_predecessor(
            min(endpoint_cap, minimum_cap + inputs["maximum_gap"]), allowed
        )
        assert next_minimum <= minimum_cap
        assert next_endpoint <= endpoint_cap
        history.append(
            {"round": round_number, "m": next_minimum, "y": next_endpoint}
        )
        if (next_minimum, next_endpoint) == (minimum_cap, endpoint_cap):
            minimum_cap, endpoint_cap = next_minimum, next_endpoint
            converged = True
            break
        minimum_cap, endpoint_cap = next_minimum, next_endpoint
    assert converged, "Caps did not stabilize within registered four rounds"
    assert minimum_cap <= endpoint_cap - inputs["minimum_gap"]
    assert endpoint_cap <= minimum_cap + inputs["maximum_gap"]
    return minimum_cap, endpoint_cap, history


def main():
    assert not RECEIPT_PATH.exists(), "Preserve the existing independent receipt"
    input_bytes = (DIRECTORY / "inputs.json").read_bytes()
    registration_bytes = (DIRECTORY / "run.md").read_bytes()
    assert digest_bytes(input_bytes) == INPUT_HASH, "Registered inputs changed"
    assert digest_bytes(registration_bytes) == REGISTRATION_HASH, (
        "Preregistration bytes changed before independent execution"
    )
    inputs = json.loads(input_bytes)
    assert inputs["schema"] == "quartz2-first-hit-root-caps-v1"
    assert inputs["full"] == {
        "N": 10456, "A": 6597,
        "defect_numerator": 303, "defect_denominator": 8,
    }
    assert inputs["proper"] == [
        {"i": i, "N": 485 + 1054 * i, "A": 306 + 665 * i}
        for i in range(10)
    ]
    assert inputs["memory_limit_bytes"] == 512 * 1024 * 1024
    assert inputs["alarm_seconds"] == 30
    assert inputs["maximum_propagation_rounds"] == 4
    allowed = tuple(inputs["allowed_residues_mod_12"])
    assert allowed == (7, 11)

    resource.setrlimit(
        resource.RLIMIT_AS,
        (inputs["memory_limit_bytes"], inputs["memory_limit_bytes"]),
    )
    signal.signal(signal.SIGALRM, alarm_handler)
    signal.alarm(inputs["alarm_seconds"])
    RECEIPT.update({
        "status": "running",
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "resource_limits": {
            "address_space_bytes": inputs["memory_limit_bytes"],
            "internal_alarm_seconds": inputs["alarm_seconds"],
            "outer_timeout_seconds": 30,
        },
        "input_sha256": digest_bytes(input_bytes),
        "registration_sha256": digest_bytes(registration_bytes),
        "source_sha256": digest_bytes(Path(__file__).read_bytes()),
        "inputs": inputs,
        "propagation_method": (
            "simultaneous monotone m/y updates with residue rounding, "
            "stop at equality, at most four rounds"
        ),
        "comparison_envelopes_are_nonstrict": True,
    })
    checkpoint("registered bytes and exact eleven-pair domain verified")

    maximum_odd_count = inputs["full"]["A"]
    powers_of_three = [1]
    for odd_count in range(1, maximum_odd_count + 1):
        powers_of_three.append(powers_of_three[-1] * 3)

    records = inputs["proper"] + [{
        "i": None, "N": inputs["full"]["N"], "A": inputs["full"]["A"]
    }]
    assert len(records) == 11
    assert sum(item["A"] for item in records) == 39582
    computed = {}
    for item in records:
        length, weight = item["N"], item["A"]
        three_power = powers_of_three[weight]
        two_power = 1 << length
        assert (1 << (length - 1)) < three_power < two_power
        numerator_envelope = 0
        for odd_index in range(weight):
            position = powers_of_three[odd_index].bit_length() - 1
            numerator_envelope += powers_of_three[
                weight - 1 - odd_index
            ] << position
        determinant = two_power - three_power
        assert determinant > 0
        generic_count = ceil_divide(
            length - inputs["defect_count_offset"],
            inputs["defect_count_divisor"],
        )
        assert generic_count > 0
        if item["i"] is None:
            defect = Fraction(
                inputs["full"]["defect_numerator"],
                inputs["full"]["defect_denominator"],
            )
            assert defect == Fraction(454, 12) + Fraction(1, 24)
            role = "full_first_hit"
        else:
            defect = Fraction(
                generic_count, inputs["defect_slot_denominator"]
            )
            role = "proper"
        penalized_envelope = Fraction(numerator_envelope) - three_power * defect
        computed[(length, weight)] = {
            "F": numerator_envelope, "P3": three_power, "P2": two_power,
            "D": determinant, "U": penalized_envelope,
            "r_generic": generic_count, "L": defect,
        }
        RECEIPT["blocks"].append({
            "role": role,
            "i": item["i"],
            "N": length,
            "A": weight,
            "first_hit_power_predicate_verified": True,
            "generic_advanced_slot_lower_bound": generic_count,
            "generic_full_count_is_comparison_only": item["i"] is None,
            "selected_defect_floor": {
                "numerator": defect.numerator,
                "denominator": defect.denominator,
                "strict": True,
            },
            "selected_full_slot_lower_bound": (
                454 if item["i"] is None else None
            ),
            "three_power": integer_fingerprint(three_power),
            "two_power": integer_fingerprint(two_power),
            "block_determinant": integer_fingerprint(determinant),
            "F_A": integer_fingerprint(numerator_envelope),
            "U_A": rational_fingerprint(penalized_envelope),
            "direct_sum_term_count": weight,
        })
        checkpoint(
            "direct scalar sum complete for N=%d A=%d" % (length, weight)
        )

    full_key = (inputs["full"]["N"], inputs["full"]["A"])
    full = computed[full_key]
    full_determinant = full["D"]
    full_new = bound_record(
        full["U"] / full_determinant, "U_full / D_full", allowed
    )
    full_baseline = bound_record(
        Fraction(full["F"], full_determinant),
        "F_full / D_full", allowed, strict=False,
    )
    full_cap = permitted_predecessor(min(
        full_new["residue_cap"],
        inputs["old_minimum_cap"],
        inputs["old_canonical_cap"],
    ), allowed)
    RECEIPT["full_first_hit"] = {
        "N": full_key[0], "A": full_key[1],
        "new_component": full_new,
        "unpenalized_comparison": full_baseline,
        "final_caps": {"m": full_cap, "c": full_cap},
        "improvement_vs_own_unpenalized_residue_cap": (
            full_baseline["residue_cap"] - full_cap
        ),
        "improvement_vs_old_global_cap": (
            inputs["old_canonical_cap"] - full_cap
        ),
    }
    checkpoint("full-first-hit strict cap and own baseline evaluated")

    for item in inputs["proper"]:
        index = item["i"]
        companion = inputs["proper"][9 - index]
        length, weight = item["N"], item["A"]
        back_length, back_weight = companion["N"], companion["A"]
        assert length + back_length == full_key[0]
        assert weight + back_weight == full_key[1]
        forward = computed[(length, weight)]
        backward = computed[(back_length, back_weight)]
        paired_minimum = (
            backward["P3"] * forward["U"]
            + forward["P2"] * backward["U"]
        ) / full_determinant
        paired_endpoint = (
            forward["P3"] * backward["U"]
            + backward["P2"] * forward["U"]
        ) / full_determinant
        gap_minimum = (
            forward["U"] - inputs["minimum_gap"] * forward["P2"]
        ) / forward["D"]
        gap_endpoint = (
            forward["U"] - inputs["minimum_gap"] * forward["P3"]
        ) / forward["D"]
        components = {
            "paired_m": bound_record(
                paired_minimum, "(3^B U_P + 2^N U_S) / D_full", allowed
            ),
            "paired_y": bound_record(
                paired_endpoint, "(3^A U_S + 2^M U_P) / D_full", allowed
            ),
            "gap_m": bound_record(
                gap_minimum, "(U_P - 4*2^N) / D_P", allowed
            ),
            "gap_y": bound_record(
                gap_endpoint, "(U_P - 4*3^A) / D_P", allowed
            ),
        }
        comparisons = {
            "unpenalized_paired_m": bound_record(
                Fraction(
                    backward["P3"] * forward["F"]
                    + forward["P2"] * backward["F"],
                    full_determinant,
                ),
                "(3^B F_A + 2^N F_B) / D_full",
                allowed, strict=False,
            ),
            "unpenalized_paired_y": bound_record(
                Fraction(
                    forward["P3"] * backward["F"]
                    + backward["P2"] * forward["F"],
                    full_determinant,
                ),
                "(3^A F_B + 2^M F_A) / D_full",
                allowed, strict=False,
            ),
        }
        canonical_variable = "y" if index <= 4 else "m"
        initial_minimum = min(
            components["paired_m"]["residue_cap"],
            components["gap_m"]["residue_cap"],
            inputs["old_minimum_cap"],
        )
        initial_endpoint = min(
            components["paired_y"]["residue_cap"],
            components["gap_y"]["residue_cap"],
            inputs["old_other_endpoint_cap"],
        )
        if canonical_variable == "m":
            initial_minimum = min(
                initial_minimum, inputs["old_canonical_cap"]
            )
        else:
            initial_endpoint = min(
                initial_endpoint, inputs["old_canonical_cap"]
            )
        minimum_cap, endpoint_cap, history = propagate_caps(
            initial_minimum, initial_endpoint, inputs, allowed
        )
        canonical_cap = (
            minimum_cap if canonical_variable == "m" else endpoint_cap
        )
        RECEIPT["proper_branches"].append({
            "i": index,
            "complement": 9 - index,
            "N": length,
            "A": weight,
            "complement_N": back_length,
            "complement_A": back_weight,
            "generic_advanced_slot_lower_bound": forward["r_generic"],
            "selected_defect_floor": [
                forward["L"].numerator, forward["L"].denominator
            ],
            "control_status": (
                "already_excluded_by_SRNP_R4_comparison_only"
                if index == 0 else "surviving_branch_not_excluded_here"
            ),
            "canonical_variable": canonical_variable,
            "components": components,
            "comparisons": comparisons,
            "propagation": {
                "history": history,
                "rounds_applied": len(history) - 1,
                "converged": True,
            },
            "final_caps": {
                "m": minimum_cap, "y": endpoint_cap, "c": canonical_cap
            },
        })
        checkpoint("proper orientation i=%d and complement verified" % index)

    surviving = [
        item for item in RECEIPT["proper_branches"] if item["i"] != 0
    ]
    RECEIPT["global_cover"] = {
        "covered_cases": ["full_first_hit"] + [
            "proper_i=%d" % item["i"] for item in surviving
        ],
        "excluded_control_omitted": "proper_i=0, already excluded by SRNP-R4",
        "minimum_cap": max(
            [full_cap] + [item["final_caps"]["m"] for item in surviving]
        ),
        "canonical_cap": max(
            [full_cap] + [item["final_caps"]["c"] for item in surviving]
        ),
        "other_proper_endpoint_cap": max(
            item["final_caps"]["y"] for item in surviving
        ),
        "old_global_cap": inputs["old_canonical_cap"],
        "attainment_or_cycle_exclusion_claimed": False,
    }
    RECEIPT["global_cover"]["canonical_improvement"] = (
        inputs["old_canonical_cap"] - RECEIPT["global_cover"]["canonical_cap"]
    )
    assert RECEIPT["strict_brackets_checked"] == 41
    assert RECEIPT["nonstrict_comparison_brackets_checked"] == 21
    assert len(RECEIPT["blocks"]) == 11
    assert len(RECEIPT["proper_branches"]) == 10

    print("\nFULL FIRST HIT")
    print("generic comparison count =", full["r_generic"])
    print("selected defect floor = 303/8; selected slot count = 454")
    print(
        "strict integer cap = %d; residue/final m=c cap = %d"
        % (full_new["integer_cap"], full_cap)
    )
    print(
        "own unpenalized integer/residue caps = %d / %d"
        % (full_baseline["integer_cap"], full_baseline["residue_cap"])
    )
    print("\nPROPER COMPONENT CAPS: each cell is integer_cap/residue_cap")
    print("i | paired_m | paired_y | gap_m | gap_y")
    for item in RECEIPT["proper_branches"]:
        cells = []
        for name in ("paired_m", "paired_y", "gap_m", "gap_y"):
            component = item["components"][name]
            cells.append(
                "%d/%d" % (component["integer_cap"], component["residue_cap"])
            )
        print("%d | %s" % (item["i"], " | ".join(cells)))
    print("\nUNPENALIZED PAIRED COMPARISONS: integer_cap/residue_cap")
    print("i | m | y")
    for item in RECEIPT["proper_branches"]:
        cells = []
        for name in ("unpenalized_paired_m", "unpenalized_paired_y"):
            component = item["comparisons"][name]
            cells.append(
                "%d/%d" % (component["integer_cap"], component["residue_cap"])
            )
        print("%d | %s" % (item["i"], " | ".join(cells)))
    print("\nFINAL BRANCH CAPS (i=0 is an already excluded comparison)")
    print("i | N | A | r | complement | m | y | c | c_variable")
    for item in RECEIPT["proper_branches"]:
        cap = item["final_caps"]
        print(
            "%d | %d | %d | %d | %d | %d | %d | %d | %s"
            % (
                item["i"], item["N"], item["A"],
                item["generic_advanced_slot_lower_bound"],
                item["complement"],
                cap["m"], cap["y"], cap["c"],
                item["canonical_variable"],
            )
        )
    print("\nGLOBAL COVER", json.dumps(RECEIPT["global_cover"], sort_keys=True))
    print(
        "BRACKET CHECKS: 41 strict, 21 non-strict comparison envelopes; PASS"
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
        print("Refusing to overwrite an existing independent receipt", flush=True)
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
