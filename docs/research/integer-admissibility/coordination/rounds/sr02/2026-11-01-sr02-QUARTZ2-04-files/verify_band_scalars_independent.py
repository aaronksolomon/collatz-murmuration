#!/usr/bin/env python3
"""Independent, fixed-scope QUARTZ2/04 scalar reproduction by QZNUM2.

Written without consulting the primary implementation or its output.
This source must be published and explicitly released before its one run.
Canonical C is constructed by summing its independently formed terms,
not by Horner accumulation. No native orbit or population is evaluated.
"""

import argparse
from fractions import Fraction
import hashlib
import json
from math import gcd
from pathlib import Path
import resource
import signal
import sys
import time
import traceback


N, U, Z = 10456, 6597, 3859
OLD_NATIVE_CAP = 960407
INPUT_CAP = 933143
MAX_SUMMANDS = 6597
MAX_CHECKS = 100
MAX_BITS = 32768
COMPUTE_SECONDS = 15
MEMORY_BYTES = 256 * 1024 * 1024
SOURCE_HASHES = {
    "band-source-v2.md": "2aa69f491b7c0f804b07d9aacb517fc457517d51e3f8d2476b1cbe081b530b1b",
    "band-source-v3.md": "e8168df271a0e781e82177a72c08a55d095d8a7f2721675e4fbfbd4afee40bcd",
    "compression-source.md": "78685250cf64c0f8bdddcb277a0bc4b3cbdb0291ebf127762f0687975e10bef8",
}


class FixedVerification:
    def __init__(self):
        self.checks = []
        self.summands = 0
        self.max_bits = 0
        self.results = {}

    def integer(self, value):
        if not isinstance(value, int):
            raise TypeError("An exact integer was required")
        bits = abs(value).bit_length()
        self.max_bits = max(self.max_bits, bits)
        if bits >= MAX_BITS:
            raise RuntimeError("Registered integer-size cap exceeded")
        return value

    def fraction(self, numerator, denominator=1):
        self.integer(numerator)
        self.integer(denominator)
        value = Fraction(numerator, denominator)
        self.integer(value.numerator)
        self.integer(value.denominator)
        return value

    def exact(self, value):
        if isinstance(value, bool) or value is None or isinstance(value, str):
            return value
        if isinstance(value, int):
            return str(self.integer(value))
        if isinstance(value, Fraction):
            return {
                "numerator": str(self.integer(value.numerator)),
                "denominator": str(self.integer(value.denominator)),
            }
        if isinstance(value, dict):
            return {key: self.exact(item) for key, item in value.items()}
        if isinstance(value, (list, tuple)):
            return [self.exact(item) for item in value]
        raise TypeError("Unsupported proof-value type: " + type(value).__name__)

    def check(self, name, lhs, operation, rhs):
        if len(self.checks) >= MAX_CHECKS:
            raise RuntimeError("Registered scalar-check cap exceeded")
        if operation == "==":
            passed = lhs == rhs
        elif operation == "<":
            passed = lhs < rhs
        elif operation == ">":
            passed = lhs > rhs
        elif operation == "<=":
            passed = lhs <= rhs
        else:
            raise ValueError("Unregistered comparison operation")
        record = {
            "id": name,
            "lhs": self.exact(lhs),
            "operation": operation,
            "rhs": self.exact(rhs),
            "passed": passed,
        }
        self.checks.append(record)
        if not passed:
            raise AssertionError("Failed scalar predicate: " + name)

    def fingerprint(self, value):
        self.integer(value)
        return {
            "bit_length": abs(value).bit_length(),
            "sha256_decimal_lf": hashlib.sha256(
                (str(value) + "\n").encode("ascii")
            ).hexdigest(),
        }


def ceil_fraction(value):
    return -((-value.numerator) // value.denominator)


def largest_integer_strictly_below(value):
    return (value.numerator - 1) // value.denominator


def native_cap_below(value):
    last_integer = largest_integer_strictly_below(value)
    return max(last_integer - ((last_integer - residue) % 12) for residue in (7, 11))


def timeout_handler(_signum, _frame):
    raise TimeoutError("Registered 15-second measured compute limit reached")


def dump_receipt(handle, receipt):
    handle.seek(0)
    json.dump(receipt, handle, sort_keys=True, separators=(",", ":"))
    handle.write("\n")
    handle.truncate()
    handle.flush()


def price_rank_slots(v, label, high_count, split, expected_cap,
                     integer_price_threshold, expected_excess):
    # Ranks 1,...,32 are removed in their entirety. Remaining ranks start
    # at 33; using the least possible distinct ranks is conservative.
    k = high_count - 32
    first_rank, last_rank = 33, high_count
    rank_sum = v.integer(k * (first_rank + last_rank) // 2)
    logarithm_lower_bound = v.fraction(56, 81)
    defect = v.fraction(k, 12) + logarithm_lower_bound * v.fraction(rank_sum, 12 * U)
    price = 604 * defect
    excess = price - integer_price_threshold
    upper_root = 960484 - price
    cap = native_cap_below(upper_root)
    v.check(label + ".price_excess", excess, "==", expected_excess)
    v.check(label + ".positive_excess", excess, ">", 0)
    v.check(label + ".native_ceiling", cap, "==", expected_cap)
    v.check(label + ".lower_split_covered", split - 1, "<", cap)
    return {
        "high_count": high_count,
        "exceptional_ranks_removed": 32,
        "advanced_count": k,
        "rank_first": first_rank,
        "rank_last": last_rank,
        "rank_sum": rank_sum,
        "defect_lower_bound": defect,
        "price_604_times_defect": price,
        "price_threshold": integer_price_threshold,
        "exact_price_excess": excess,
        "strict_root_upper_bound": upper_root,
        "native_cap": cap,
        "high_root_split": split,
    }


def compute(v, checkpoint):
    v.check("row.counts", N, "==", U + Z)
    v.check("row.coprimality", gcd(N, U), "==", 1)
    two_n = v.integer(1 << N)
    three_u = v.integer(3 ** U)
    denominator = v.integer(two_n - three_u)
    v.check("row.positive_D", denominator, ">", 0)

    # Direct definition, independently constructing each of the 6597 terms.
    # These are fixed canonical-envelope summands, not native word samples.
    canonical = 0
    for j in range(U):
        power_three = v.integer(3 ** (U - 1 - j))
        position = (N * j) // U
        term = v.integer(power_three << position)
        canonical = v.integer(canonical + term)
        v.summands += 1
        if v.summands > MAX_SUMMANDS:
            raise RuntimeError("Registered canonical-summand cap exceeded")

    v.check("row.canonical_summands", v.summands, "==", MAX_SUMMANDS)
    v.check("row.canonical_ratio_bound", canonical, "<", 960484 * denominator)
    lower_numerator = v.integer(three_u - (1 << U))
    lower_ceiling = (lower_numerator + denominator - 1) // denominator
    v.check("row.lower_envelope_ceiling", lower_ceiling, "==", 605)
    v.check("row.eta_bound", 604 * denominator, "<", three_u)
    v.check("row.affine_prefix_budget", v.fraction(2199 * 605, 604), "<", 2203)
    v.results["canonical"] = {
        "construction": "direct sum of independently formed 3^(u-1-j)*2^floor(n*j/u) terms",
        "C": v.fingerprint(canonical),
        "D": v.fingerprint(denominator),
        "three_to_u": v.fingerprint(three_u),
        "lower_envelope_ceiling": lower_ceiling,
        "canonical_ratio_strict_cap": 960484,
        "eta_strict_cap": v.fraction(1, 604),
    }
    checkpoint("canonical")

    v.check("C1.lower_slope", 1 << 19, "<", 3 ** 12)
    v.check("C1.ratio_81_over_80", 80 * 3 ** 12, ">", 81 * (1 << 19))
    v.check("C1.ratio_41_over_40", 40 * (1 << 46), ">", 41 * 3 ** 29)
    v.check("C1.odd_count_cap", 1 << 64, "<", 3 ** 41)
    v.check("C1.zero_t_root_bound", v.fraction(1160, 3), "<", 400)
    v.check("C1.negative_t_root_bound", v.fraction(128000, 363), "<", 400)
    v.check("C4.count_determinant", 29 * N - 46 * U, "==", -238)
    v.check("C4.equality_length", 227 * 46 + 14, "==", N)
    v.check("C4.equality_odds", 227 * 29 + 14, "==", U)
    v.results["compression"] = {
        "fixed_point_strict_cap": 400,
        "count_determinant": 29 * N - 46 * U,
        "anchor_floor": 14,
        "equality_short_blocks": 227,
        "equality_short_counts": [46, 29],
    }

    q_numerator, q_denominator = v.integer(1 << 485), v.integer(3 ** 306)
    v.check("gap.imported_Q_bound", (q_numerator - q_denominator) * OLD_NATIVE_CAP,
            "<", 983 * q_denominator)
    v.check("gap.old_cap_cross_product", 983 * INPUT_CAP, "<", 956 * OLD_NATIVE_CAP)
    old_gap = 4 * ((956 - 1) // 4)
    v.check("gap.old_lattice_bound", old_gap, "==", 952)
    v.results["old_gap"] = {
        "cap_input": INPUT_CAP,
        "strict_integer_threshold": 956,
        "four_unit_gap_cap": old_gap,
    }
    checkpoint("compression_and_old_gap")

    # Revision 2: the only selected depth is b=7.
    b_v2 = 7
    modulus_v2 = 1 << (3 ** b_v2).bit_length()
    K_v2 = (INPUT_CAP + modulus_v2 - 1) // modulus_v2
    T_v2 = K_v2 - K_v2 // 3
    h_v2 = (U + b_v2) // (b_v2 + 1) - T_v2
    v.check("v2.modulus", modulus_v2, "==", 4096)
    v.check("v2.K", K_v2, "==", 228)
    v.check("v2.T", T_v2, "==", 152)
    v.check("v2.high_count", h_v2, "==", 673)
    v.check("v2.exceptional_rank_threshold", U * 81 * (2203 + 980),
            "<", 33 * 56 * (925000 - 980))
    v2 = price_rank_slots(v, "v2", h_v2, 925000, 927023, 33457,
                          v.fraction(1099284, 4809213))
    v.check("v2.advanced_count", v2["advanced_count"], "==", 641)
    v2.update({"depth": b_v2, "modulus": modulus_v2, "K": K_v2, "T": T_v2})
    v.results["revision2"] = v2
    checkpoint("revision2")

    # Revision 3 source-cell comparison: only b=6, not an additive charge.
    b_source = 6
    modulus_source = 1 << (3 ** b_source).bit_length()
    source_upper = v.fraction(2 * INPUT_CAP, 3 * modulus_source) + v.fraction(4 * (b_source + 1), 3)
    source_L = largest_integer_strictly_below(source_upper)
    source_h = ceil_fraction(v.fraction(U - source_L, b_source + 1))
    v.check("v3_source.modulus", modulus_source, "==", 1024)
    v.check("v3_source.exact_bound", source_upper, "==", v.fraction(1894958, 3072))
    v.check("v3_source.strict_bound", source_upper, "<", 617)
    v.check("v3_source.L", source_L, "==", 616)
    v.check("v3_source.high_count", source_h, "==", 855)
    v.results["revision3_source_only"] = {
        "depth": b_source, "modulus": modulus_source,
        "strict_L_upper_bound": source_upper, "L_cap": source_L, "high_count": source_h,
    }

    # Revision 3 image capacity: only b=5 with the original input cap.
    b_image = 5
    image_denominator = 3 ** (b_image + 1)
    image_constant = v.fraction(4 * (b_image + 1), 3)
    image_upper = v.fraction(INPUT_CAP, image_denominator) + image_constant
    image_L = largest_integer_strictly_below(image_upper)
    image_h = ceil_fraction(v.fraction(U - image_L, b_image + 1))
    v.check("v3_image.L", image_L, "==", 1288)
    v.check("v3_image.high_count", image_h, "==", 885)
    v.check("v3_image.exceptional_rank_threshold", U * 81 * (2203 + old_gap),
            "<", 33 * 56 * (914000 - old_gap))
    v3 = price_rank_slots(v, "v3_image", image_h, 914000, 915479, 44999,
                          v.fraction(2835162, 4809213))
    v.check("v3_image.advanced_count", v3["advanced_count"], "==", 853)
    v3.update({"depth": b_image, "cap_input": INPUT_CAP,
               "strict_L_upper_bound": image_upper, "L_cap": image_L})
    v.results["revision3_image"] = v3
    checkpoint("revision3")

    # Exactly one declared logical feedback. The exception calculation is
    # unchanged; its valid old gap 952 is retained in the high-root case.
    feedback_input = v3["native_cap"]
    feedback_upper = v.fraction(feedback_input, image_denominator) + image_constant
    feedback_L = largest_integer_strictly_below(feedback_upper)
    feedback_h = ceil_fraction(v.fraction(U - feedback_L, b_image + 1))
    v.check("feedback.L", feedback_L, "==", 1263)
    v.check("feedback.high_count", feedback_h, "==", 889)
    feedback = price_rank_slots(v, "feedback", feedback_h, 914000, 915263, 45219,
                                v.fraction(3119586, 4809213))
    v.check("feedback.advanced_count", feedback["advanced_count"], "==", 857)
    v.check("feedback.rank_sum", feedback["rank_sum"], "==", 857 * 922 // 2)
    feedback.update({"depth": b_image, "cap_input": feedback_input,
                     "strict_L_upper_bound": feedback_upper, "L_cap": feedback_L,
                     "logical_feedback_passes": 1})
    v.results["one_feedback"] = feedback

    # The registration permits this one plateau check, and no further pass.
    final_cap = feedback["native_cap"]
    plateau_upper = v.fraction(final_cap, image_denominator) + image_constant
    plateau_L = largest_integer_strictly_below(plateau_upper)
    plateau_h = ceil_fraction(v.fraction(U - plateau_L, b_image + 1))
    v.check("plateau.L_unchanged", plateau_L, "==", feedback_L)
    v.check("plateau.high_count_unchanged", plateau_h, "==", feedback_h)
    v.results["registered_plateau_check"] = {
        "cap_input": final_cap, "strict_L_upper_bound": plateau_upper,
        "L_cap": plateau_L, "high_count": plateau_h,
        "another_defect_or_cap_pass_evaluated": False,
    }

    v.check("gap.final_cross_product", 983 * final_cap, "<", 940 * OLD_NATIVE_CAP)
    final_gap = 4 * ((940 - 1) // 4)
    v.check("gap.final_lattice_bound", final_gap, "==", 936)
    proper_y_cap = final_cap + final_gap
    v.check("gap.uniform_proper_y", proper_y_cap, "==", 916199)
    v.results["final_caps"] = {
        "minimum_and_canonical_cap": final_cap,
        "proper_gap_cap": final_gap,
        "uniform_proper_y_cap": proper_y_cap,
        "high_count_floor": feedback_h,
    }

    remainder_coefficient = U - Z - feedback_h
    v.check("nonfiring.remaining_coefficient", remainder_coefficient, "==", 1849)
    v.check("nonfiring.remaining_positive", remainder_coefficient, ">", 0)
    v.check("nonfiring.z_positive", Z, ">", 0)
    nonfiring_numerator = 3 * Z + 2 * remainder_coefficient
    v.check("nonfiring.strict_cross_product", nonfiring_numerator * 604, ">", 9000009)
    v.results["nonfiring_companion"] = {
        "high_count": feedback_h, "z": Z,
        "remaining_coefficient": remainder_coefficient,
        "comparison_numerator": nonfiring_numerator,
        "left_cross_product": nonfiring_numerator * 604,
        "right_cross_product": 9000009,
        "native_feasibility_claim": False,
    }
    checkpoint("feedback_and_final_bounds")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    here = Path(__file__).resolve().parent
    destination = Path(args.output).resolve()
    if destination != here / "scalar-independent.json":
        raise ValueError("Only the registered independent receipt path is accepted")
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(12000)
    resource.setrlimit(resource.RLIMIT_AS, (MEMORY_BYTES, MEMORY_BYTES))
    resource.setrlimit(resource.RLIMIT_CPU, (20, 20))

    v = FixedVerification()
    receipt = {
        "reviewer": "QZNUM2",
        "status": "RUNNING",
        "row": [N, U, Z],
        "scope": "registered fixed scalars only; no native updates, populations, or depth search",
        "hash_encoding": {
            "integer": "SHA256 of ASCII decimal integer followed by LF",
            "file": "SHA256 of exact file bytes",
        },
        "limits": {"canonical_summands": MAX_SUMMANDS, "scalar_checks": MAX_CHECKS,
                   "integer_bits_exclusive": MAX_BITS, "compute_seconds": COMPUTE_SECONDS,
                   "memory_bytes": MEMORY_BYTES},
        "source_sha256": {},
        "checks": v.checks,
        "results": {},
    }
    # Exclusive creation preserves an earlier execution instead of rerunning it.
    with destination.open("x", encoding="utf-8") as output:
        wall_start = time.perf_counter()
        cpu_start = time.process_time()
        signal.signal(signal.SIGALRM, timeout_handler)
        signal.setitimer(signal.ITIMER_REAL, COMPUTE_SECONDS)

        def checkpoint(label):
            receipt["last_checkpoint"] = label
            receipt["results"] = v.exact(v.results)
            receipt["counters"] = {
                "canonical_summands": v.summands,
                "scalar_boolean_checks": len(v.checks),
                "maximum_integer_bits": v.max_bits,
                "native_updates": 0,
                "native_roots_enumerated": 0,
                "native_words_enumerated": 0,
            }
            dump_receipt(output, receipt)
            print("CHECKPOINT", label, "summands", v.summands,
                  "checks", len(v.checks), flush=True)

        try:
            for filename, expected_hash in SOURCE_HASHES.items():
                actual_hash = hashlib.sha256((here / filename).read_bytes()).hexdigest()
                receipt["source_sha256"][filename] = actual_hash
                if actual_hash != expected_hash:
                    raise RuntimeError("Pinned analytic source changed: " + filename)
            receipt["source_sha256"]["run.md"] = hashlib.sha256((here / "run.md").read_bytes()).hexdigest()
            receipt["source_sha256"][Path(__file__).name] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
            checkpoint("source_pins")
            compute(v, checkpoint)
            elapsed_wall = time.perf_counter() - wall_start
            elapsed_cpu = time.process_time() - cpu_start
            if elapsed_wall > COMPUTE_SECONDS or elapsed_cpu > COMPUTE_SECONDS:
                raise TimeoutError("Measured compute budget exceeded")
            receipt["status"] = "PASS"
            receipt["timing"] = {"wall_seconds": elapsed_wall, "cpu_seconds": elapsed_cpu}
            receipt["maximum_rss_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            checkpoint("complete")
            print("PASS", "canonical_summands=" + str(v.summands),
                  "scalar_checks=" + str(len(v.checks)),
                  "maximum_integer_bits=" + str(v.max_bits),
                  "wall_seconds=" + format(elapsed_wall, ".9f"), flush=True)
            print("FINAL", json.dumps(v.exact(v.results["final_caps"]), sort_keys=True), flush=True)
            return 0
        except BaseException as error:
            receipt["status"] = "FAIL"
            receipt["error"] = {"type": type(error).__name__, "message": str(error)}
            receipt["timing"] = {
                "wall_seconds": time.perf_counter() - wall_start,
                "cpu_seconds": time.process_time() - cpu_start,
            }
            signal.setitimer(signal.ITIMER_REAL, 0)
            checkpoint("failure_preserved")
            traceback.print_exc()
            return 1
        finally:
            signal.setitimer(signal.ITIMER_REAL, 0)


if __name__ == "__main__":
    sys.exit(main())
