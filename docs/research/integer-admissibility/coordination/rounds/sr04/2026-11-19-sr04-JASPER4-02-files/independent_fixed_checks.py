#!/usr/bin/env python3
"""J4LIT independent fixed validation under SR04 wave-2 preregistration C.

No producer implementation is read or imported. Numerical inputs below are
the displayed fixed mathematical parameters. Mutable source files are hashed
only as provenance; their current contents do not determine the predicates.
Run once. Existing evidence files cause refusal, not replacement or retry.
"""

from __future__ import annotations

import hashlib
import json
import signal
import sys
import time
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path


OUT = Path(__file__).resolve().parent
LOG_PATH = OUT / "independent-fixed.jsonl"
SUMMARY_PATH = OUT / "independent-fixed-summary.json"
CONSOLE_PATH = OUT / "independent-fixed-console.log"
MAX_SECONDS = 20
MAX_TRANSITIONS = 2000
MAX_OUTPUT_BYTES = 1048576
EXPECTED_TRANSITIONS = 1070
PREREG_COMMIT = "2d6f2571b57af22d10641ada0effe6924483e602"
WORK_NAME = "2026-11-19-sr04-JASPER4-02-work.md"

N = 485
U = 306
M_A = 191069
M_B = 2256663
F_A = 8601188876
F_B = 78457189112
B = 78533882356
ANCHOR = 2237467
THETA = Fraction(3**U, 2**N)
G = 1 - THETA
D = 2**N - 3**U
A_A = 1 + Fraction(1, 3 * M_A)
A_B = 1 + Fraction(1, 3 * M_B)
C = Fraction(3, 2)


class PredicateFailure(Exception):
    pass


class LimitFailure(Exception):
    pass


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def optional_digest(path):
    return digest(path) if path.is_file() else None


def exact_json(value):
    if isinstance(value, Fraction):
        return {"numerator": str(value.numerator), "denominator": str(value.denominator)}
    if isinstance(value, dict):
        return {str(k): exact_json(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [exact_json(v) for v in value]
    if isinstance(value, int) and abs(value) > 2**53 - 1:
        return str(value)
    return value


def json_line(value):
    return json.dumps(exact_json(value), sort_keys=True, separators=(",", ":")) + "\n"


def fixed_decimal(value, places=30):
    """Display only; no mathematical predicate depends on Decimal."""
    value = Fraction(value)
    with localcontext() as ctx:
        ctx.prec = 90
        return format(Decimal(value.numerator) / Decimal(value.denominator), f".{places}f")


def ceil_fraction(value):
    value = Fraction(value)
    return -((-value.numerator) // value.denominator)


def parity_ceiling(value, parity):
    ordinary = ceil_fraction(value)
    return ordinary + ((parity - ordinary) % 2)


def v2(value):
    if not isinstance(value, int) or value <= 0:
        raise ValueError("v2 requires a positive integer")
    return (value & -value).bit_length() - 1


def least_crt(ternary_modulus, residue, exponent, dyadic_exponent):
    """Two modular inverses, no scan of possible sources or parameters."""
    modulus = 2**dyadic_exponent
    dyadic_residue = pow(pow(3, exponent, modulus), -1, modulus)
    multiplier = ((residue - dyadic_residue) * pow(modulus, -1, ternary_modulus)) % ternary_modulus
    return dyadic_residue + modulus * multiplier


def first_reset_floor(start, odds, a, b):
    return 1 + (1 + (2**b - 1) * C**(-a) - 2**b * C**(-odds)) / start


class Harness:
    def __init__(self):
        self.started = time.perf_counter()
        present = [str(p) for p in (LOG_PATH, SUMMARY_PATH, CONSOLE_PATH) if p.exists()]
        if present:
            raise FileExistsError("Refusing existing output files: " + ", ".join(present))
        self.log = LOG_PATH.open("x", encoding="utf-8", newline="\n")
        self.evidence_bytes = 0
        self.console_bytes = 0
        self.transitions = 0
        self.checks = 0
        self.native_cases = 0
        self.completed = []
        self.current = None
        self.console_lines = []
        self.failures = []
        self.constants = None
        self.source_hashes = {
            "independent_checker_sha256": digest(Path(__file__).resolve()),
            "preregistration_run_md_sha256": optional_digest(OUT / "run.md"),
            "work_at_execution_sha256": optional_digest(OUT.parent / WORK_NAME),
        }
        for ancestor in OUT.parents:
            receipt = ancestor / "data/sr-recovery-envelope/verification.json"
            if receipt.is_file():
                self.source_hashes["local_inherited_receipt_sha256"] = digest(receipt)
                break
        self.emit("START independent fixed C; no producer imports; one invocation")

    def check_time(self):
        if time.perf_counter() - self.started >= MAX_SECONDS:
            raise LimitFailure("20-second wall-time ceiling")

    def room(self, extra):
        if self.evidence_bytes + self.console_bytes + extra > MAX_OUTPUT_BYTES:
            raise LimitFailure("1 MiB retained-output ceiling")

    def emit(self, message):
        line = message + "\n"
        size = len(line.encode("utf-8"))
        self.room(size)
        self.console_lines.append(line)
        self.console_bytes += size
        print(message, flush=True)

    def begin(self, name, parameters):
        self.check_time()
        if self.current is not None:
            raise RuntimeError("Unfinished case")
        self.current = {"case": name, "parameters": parameters, "checks": {}, "diagnostics": {}}

    def check(self, name, condition, details=None):
        self.check_time()
        self.checks += 1
        passed = bool(condition)
        self.current["checks"][name] = passed
        if not passed:
            self.current["failed_predicate"] = {"name": name, "details": details}
            raise PredicateFailure(self.current["case"] + ": " + name)

    def write_current(self, status):
        self.current["status"] = status
        self.current["cumulative_native_transitions"] = self.transitions
        line = json_line(self.current)
        self.room(len(line.encode("utf-8")))
        self.log.write(line)
        self.log.flush()
        self.evidence_bytes += len(line.encode("utf-8"))
        name = self.current["case"]
        self.completed.append({"case": name, "status": status, "checks": len(self.current["checks"])})
        self.current = None
        self.emit(f"CASE {name} {status}; cumulative_transitions={self.transitions}")

    def trace(self, start, steps):
        states = [start]
        bits = []
        odd_positions = []
        product = Fraction(1)
        observed = {"states": states, "word": "", "odd_positions": odd_positions}
        self.current["observed"] = observed
        for clock in range(steps):
            self.check_time()
            if self.transitions >= MAX_TRANSITIONS:
                raise LimitFailure("2000 native-transition ceiling")
            source = states[-1]
            odd = source % 2
            bits.append(str(odd))
            if odd:
                odd_positions.append(clock)
                product *= Fraction(3 * source + 1, 3 * source)
                successor = (3 * source + 1) // 2
            else:
                successor = source // 2
            states.append(successor)
            self.transitions += 1
            observed["word"] = "".join(bits)
        odds = len(odd_positions)
        end = states[-1]
        slope = Fraction(3**odds, 2**steps)
        rho = sum(3**(odds - 1 - i) * 2**position for i, position in enumerate(odd_positions))
        offset = Fraction(rho, 2**steps)
        odd_sources = [states[i] for i in odd_positions]
        first_descent = next((i for i in range(1, len(states)) if states[i] < start), None)
        minimum = min(states)
        observed.update({
            "steps": steps, "odd_count": odds, "endpoint": end,
            "minimum": minimum, "minimum_first_time": states.index(minimum),
            "minimum_odd_source": min(odd_sources),
            "first_descent": first_descent, "correction_product": product,
            "slope": slope, "affine_numerator": rho, "affine_offset": offset,
        })
        self.native_cases += 1
        self.check("native_affine_identity", 2**steps * end == 3**odds * start + rho)
        self.check("step_product_matches_endpoint_ratio", product == Fraction(end, start) / slope)
        self.check("all_states_above_two", minimum > 2)
        return observed

    def finish(self, status, failure=None):
        if failure is not None:
            self.failures.append({"type": type(failure).__name__, "message": str(failure)})
            if self.current is not None:
                self.current["failure"] = self.failures[-1]
                self.write_current("FAIL")
        self.log.flush()
        self.log.close()
        result = {"status": status, "native_transitions": self.transitions,
                  "native_cases": self.native_cases, "checks": self.checks,
                  "records": len(self.completed)}
        if self.constants is not None:
            result["kappa76_decimal"] = self.constants["kappa76_decimal"]
            result["kappa87_decimal"] = self.constants["kappa87_decimal"]
        self.emit("RESULT " + json.dumps(result, sort_keys=True))
        summary = {
            **result,
            "scope": "Independent fixed preregistration C; no beam, seed census, or retry",
            "preregistration_commit": PREREG_COMMIT,
            "source_hashes": self.source_hashes,
            "fixed_provenance": {
                "inherited_receipt_blob": "4a65bdc6fbe353b873cb1269c5d6439dd09633cc",
                "inherited_checker_blob": "8fedb998ca087adb64ad950edf41483613990da6",
                "requested_post_run_review_work_sha256": "be7b8a30206135608d9143ccf290255566792a9342637de51d7ed0e5f9023e5e",
            },
            "limits": {"seconds": MAX_SECONDS, "native_transitions": MAX_TRANSITIONS,
                       "retained_output_bytes": MAX_OUTPUT_BYTES,
                       "expected_fixed_transitions": EXPECTED_TRANSITIONS},
            "parameters": {"n": N, "u": U, "M_A": M_A, "M_B": M_B,
                           "F_A": F_A, "F_B": F_B, "B": B, "anchor": ANCHOR,
                           "local_t_values": [0, 2]},
            "case_results": self.completed,
            "failures": self.failures,
            "constants": self.constants,
            "elapsed_seconds": time.perf_counter() - self.started,
            "jsonl_sha256": digest(LOG_PATH),
            "jsonl_bytes": self.evidence_bytes,
            "expected_console_sha256": hashlib.sha256("".join(self.console_lines).encode("utf-8")).hexdigest(),
            "expected_console_bytes": self.console_bytes,
            "console_preservation": "Platform stdout/stderr must be copied to independent-fixed-console.log",
        }
        line = json_line(summary)
        self.room(len(line.encode("utf-8")))
        with SUMMARY_PATH.open("x", encoding="utf-8", newline="\n") as handle:
            handle.write(line)
            handle.flush()
        signal.setitimer(signal.ITIMER_REAL, 0)


def run_fixed(h):
    h.begin("saved_80_60_tail", {"start": ANCHOR, "steps": 80, "expected_odds": 60,
                                  "expected_endpoint": F_B})
    tail = h.trace(ANCHOR, 80)
    c_tail = Fraction(2**80 * F_B, 3**60 * ANCHOR)
    h.check("odd_count_60", tail["odd_count"] == 60)
    h.check("endpoint_F_B", tail["endpoint"] == F_B)
    h.check("exact_tail_correction", tail["correction_product"] == c_tail)
    h.current["diagnostics"]["C_tail"] = c_tail
    h.write_current("PASS")

    family_specs = (
        ("full_family_A", 9, 2, 304, 178, 307, 13, 9, "11" + "0" + "1" * 304 + "0" * 178),
        ("full_family_B", 3, 1, 305, 176, 309, 17, 3, "1" + "0" * 3 + "1" * 305 + "0" * 176),
    )
    for name, modulus3, residue3, exponent3, exponent2, start_power, subtract, divisor, expected_word in family_specs:
        q = least_crt(modulus3, residue3, exponent3, exponent2)
        start_numerator = 2**start_power * q - subtract
        end_numerator = 3**exponent3 * q - 1
        h.begin(name, {"q": q, "q_residue": residue3, "q_modulus": modulus3,
                       "inverse_power_of_three": exponent3, "dyadic_modulus_exponent": exponent2,
                       "start_power": start_power, "start_subtract": subtract,
                       "start_divisor": divisor, "steps": N, "odds": U,
                       "expected_word": expected_word})
        h.check("least_positive_crt_range", 0 < q < modulus3 * 2**exponent2)
        h.check("ternary_congruence", q % modulus3 == residue3)
        h.check("dyadic_congruence", (3**exponent3 * q) % 2**exponent2 == 1)
        h.check("start_integral", start_numerator % divisor == 0)
        h.check("endpoint_integral", end_numerator % 2**exponent2 == 0)
        start = start_numerator // divisor
        end = end_numerator // 2**exponent2
        h.current["parameters"].update({"start": start, "expected_endpoint": end})
        observed = h.trace(start, N)
        h.check("exact_word", observed["word"] == expected_word)
        h.check("odd_count_306", observed["odd_count"] == U)
        h.check("exact_endpoint", observed["endpoint"] == end)
        h.check("least_native_source_range", 0 < start < 2**N)
        actual_root = Fraction(observed["affine_numerator"], D)
        baseline_offset = Fraction(3**U - 2**U, 2**N)
        relaxed_endpoint = THETA * start + baseline_offset
        gain = observed["affine_offset"] - baseline_offset
        a = v2(start + 1)
        b = v2(observed["states"][a])
        h.current["diagnostics"].update({"a": a, "b": b, "root": actual_root,
            "root_ratio": actual_root / start, "delta_alignment": abs(1 - actual_root / start),
            "formal_all_odds_first_offset": baseline_offset,
            "formal_all_odds_first_endpoint": relaxed_endpoint, "offset_gain": gain,
            "ordinary_ceiling": ceil_fraction(relaxed_endpoint),
            "actual_parity_ceiling": parity_ceiling(relaxed_endpoint, end % 2)})
        if name == "full_family_A":
            expected_c = 1 + (Fraction(13, 9) - 2 * Fraction(2, 3)**306) / start
            expected_root = Fraction(13 * 3**304 - 2**307, D)
            h.check("first_descent_485", observed["first_descent"] == 485)
            h.check("least_odd_source_is_entrance", observed["minimum_odd_source"] == start)
            h.check("a2_b1", (a, b) == (2, 1))
            h.check("gain_between_zero_and_one", 0 < gain < 1)
            h.check("ordinary_ceiling_absorbs_gain", ceil_fraction(relaxed_endpoint) == end)
        else:
            expected_c = 1 + (Fraction(17, 3) - 8 * Fraction(2, 3)**306) / start
            expected_root = Fraction(17 * 3**305 - 2**309, D)
            h.check("first_descent_2", observed["first_descent"] == 2)
            h.check("minimum_at_4", observed["minimum_first_time"] == 4)
            h.check("a1_b3", (a, b) == (1, 3))
            h.check("gain_between_four_and_five", 4 < gain < 5)
            h.check("ordinary_ceiling_four_below", ceil_fraction(relaxed_endpoint) == end - 4)
            h.check("parity_ceiling_four_below", parity_ceiling(relaxed_endpoint, end % 2) == end - 4)
        h.check("exact_correction_formula", observed["correction_product"] == expected_c)
        h.check("exact_root_formula", actual_root == expected_root)
        h.check("first_reset_floor_sharp", observed["correction_product"] == first_reset_floor(start, U, a, b))
        h.write_current("PASS")

    for parameter in (0, 2):
        start = 1024 * parameter + 251
        end = 6561 * parameter + 1619
        h.begin(f"local_second_reset_t{parameter}", {"t": parameter, "start": start,
                "steps": 10, "odds": 8, "expected_word": "1101101111", "expected_endpoint": end})
        observed = h.trace(start, 10)
        a = v2(start + 1)
        b = v2(observed["states"][a])
        z = observed["states"][a + b]
        ell = v2(z + 1)
        second_reset = v2(observed["states"][a + b + ell])
        floor = first_reset_floor(start, 8, a, b)
        added = Fraction(2**b, start) * (C**(-(a + ell)) - C**(-8))
        relaxed = observed["slope"] * start * floor
        gain = Fraction(end) - relaxed
        h.current["diagnostics"].update({"a": a, "b": b, "z": z, "ell": ell,
            "second_reset_length": second_reset, "first_reset_floor": floor,
            "second_reset_added_correction": added, "relaxed_endpoint": relaxed,
            "endpoint_gain": gain, "ordinary_ceiling": ceil_fraction(relaxed),
            "actual_parity_ceiling": parity_ceiling(relaxed, end % 2)})
        h.check("exact_word", observed["word"] == "1101101111")
        h.check("odd_count_8", observed["odd_count"] == 8)
        h.check("exact_endpoint", observed["endpoint"] == end)
        h.check("actual_minimum_is_start", observed["minimum"] == start)
        h.check("reset_lengths", (a, b, ell, second_reset) == (2, 1, 2, 1))
        h.check("exact_correction", observed["correction_product"] == 1 + Fraction(11045, 6561 * start))
        h.check("first_reset_floor_formula", floor == 1 + Fraction(8965, 6561 * start))
        h.check("second_reset_added_formula", added == Fraction(2080, 6561 * start))
        h.check("second_reset_floor_sharp", observed["correction_product"] == floor + added)
        h.check("endpoint_gain_65_over_32", gain == Fraction(65, 32))
        h.check("ordinary_ceiling_two_below", ceil_fraction(relaxed) == end - 2)
        h.check("parity_ceiling_two_below", parity_ceiling(relaxed, end % 2) == end - 2)
        h.write_current("PASS")

    h.begin("fixed_exact_comparisons", {"n": N, "u": U, "M_A": M_A, "M_B": M_B,
                                        "B": B, "anchor": ANCHOR, "F_B": F_B})
    prefix76 = A_B**76 * A_A**170
    prefix87 = A_B**87 * A_A**159
    kappa76 = THETA / G * (c_tail * prefix76 - 1)
    kappa87 = THETA / G * (c_tail * prefix87 - 1)
    large_source_guard = 1 - Fraction(1, 1024) / G
    upper_source = Fraction(F_B) / (THETA * c_tail)
    lower76 = upper_source / prefix76
    lower87 = upper_source / prefix87
    margins = {
        "three153_gt_two241": 3**153 - 2**241,
        "three221_gt_two349": 3**221 - 2**349,
        "theta_gt_500_501": THETA - Fraction(500, 501),
        "row_floor_lt_1023_1024": Fraction(1023, 1024) - THETA * A_B**306,
        "count75_comparison": 2**138 * M_A - (3 * A_B)**75 * B,
        "kappa76_lt_one_third": Fraction(1, 3) - kappa76,
        "kappa87_positive": kappa87,
        "kappa87_lt_kappa76": kappa76 - kappa87,
        "kappa76_gt_large_source_guard": kappa76 - large_source_guard,
    }
    intervals = {}
    for count, lower in ((76, lower76), (87, lower87)):
        intervals[str(count)] = {
            "lower_inclusive": lower, "upper_exclusive": upper_source,
            "lower_decimal": fixed_decimal(lower), "upper_decimal": fixed_decimal(upper_source),
            "additional_entrance_cap": B if count == 76 else None,
        }
    h.constants = {"theta": THETA, "g": G, "C_tail": c_tail,
        "A_A": A_A, "A_B": A_B, "prefix76": prefix76, "prefix87": prefix87,
        "kappa76": kappa76, "kappa87": kappa87,
        "kappa76_decimal": fixed_decimal(kappa76), "kappa87_decimal": fixed_decimal(kappa87),
        "large_source_root_guard": large_source_guard, "source_intervals": intervals,
        "exact_positive_margins": margins, "decimal_role": "display only"}
    h.current["diagnostics"] = h.constants
    for name, margin in margins.items():
        h.check(name, margin > 0, {"exact_margin": margin})
    h.check("expected_transition_total_1070", h.transitions == EXPECTED_TRANSITIONS)
    h.check("expected_native_case_total_5", h.native_cases == 5)
    h.write_current("PASS")


def main():
    harness = None
    try:
        harness = Harness()

        def alarm_handler(signum, frame):
            raise LimitFailure("20-second wall-time alarm")

        signal.signal(signal.SIGALRM, alarm_handler)
        signal.setitimer(signal.ITIMER_REAL, MAX_SECONDS)
        run_fixed(harness)
        harness.finish("PASS")
        return 0
    except Exception as failure:
        signal.setitimer(signal.ITIMER_REAL, 0)
        if harness is None:
            print(f"REFUSED {type(failure).__name__}: {failure}", flush=True)
        else:
            harness.finish("FAIL", failure)
        return 1


if __name__ == "__main__":
    sys.exit(main())
