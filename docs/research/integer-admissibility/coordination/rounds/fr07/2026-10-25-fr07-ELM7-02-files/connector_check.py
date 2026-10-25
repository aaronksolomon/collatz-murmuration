#!/usr/bin/env python3
"""Independent exact checker of the single ELM7/02 R1 prescribed gap.

Preregistration Git blob: 2faf812cd8f0f2dff947aaf261d9b2b9b42de2c3.
No producer source, results, or imported research implementation is used.
Only two centers, 35 head edges, two two-edge packets, incoming54 at the
second center, and the one fixed forward gap are reconstructed.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path
import resource
import signal
import sys
import time
from fractions import Fraction


N, U, ZROW = 217976794617, 137528045312, 80448749305
ROOT = (1 << 73) - 1
PREREG = "2faf812cd8f0f2dff947aaf261d9b2b9b42de2c3"
STATE_BITS = 4096
DATA_LIMIT = (2 << 20) - 65536  # reserve space for source and launch log


class LimitReached(Exception):
    pass


class ModelControlFailure(Exception):
    pass


def interrupted(signum, frame):
    raise LimitReached("wall/CPU/termination signal %s" % signum)


def require(condition, description):
    if not condition:
        raise ModelControlFailure(description)


def valuation2(value):
    if value <= 0:
        raise ModelControlFailure("valuation requested for nonpositive input")
    return (value & -value).bit_length() - 1


def mechanical(index):
    return divmod(index * ZROW, U)


def native_step(value):
    numerator = 3 * value + 1
    exponent = valuation2(numerator)
    return numerator >> exponent, exponent


class Evidence:
    def __init__(self, directory):
        self.directory = directory
        directory.mkdir(parents=True, exist_ok=False)
        self.sizes = {}
        self.rows = {}
        self.hashes = {}

    def encoded(self, value):
        return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()

    def reserve(self, name, size, append):
        before = self.sizes.get(name, 0)
        after = before + size if append else size
        if sum(self.sizes.values()) - before + after > DATA_LIMIT:
            raise LimitReached("aggregate evidence output ceiling")
        self.sizes[name] = after

    def append(self, name, value):
        data = self.encoded(value)
        self.reserve(name, len(data), True)
        with (self.directory / name).open("ab") as output:
            output.write(data)
            output.flush()
        self.rows[name] = self.rows.get(name, 0) + 1
        self.hashes.setdefault(name, hashlib.sha256()).update(data)

    def replace(self, name, value):
        data = self.encoded(value)
        self.reserve(name, len(data), False)
        temporary = self.directory / (name + ".tmp")
        with temporary.open("wb") as output:
            output.write(data)
            output.flush()
        os.replace(temporary, self.directory / name)


def log_interval(base):
    # ln((1+r)/(1-r)), r=1/base, by independent rational summation.
    lower = sum((Fraction(2, (2 * j + 1) * base ** (2 * j + 1))
                 for j in range(128)), Fraction(0))
    upper = lower + Fraction(2 * base * base,
                             257 * (base * base - 1) * base ** 257)
    return lower, upper


def fraction_digest(value):
    digest = hashlib.sha256()
    for integer in (value.numerator, value.denominator):
        magnitude = abs(integer)
        raw = magnitude.to_bytes(max(1, (magnitude.bit_length() + 7) // 8), "big")
        digest.update(b"-" if integer < 0 else b"+")
        digest.update(len(raw).to_bytes(8, "big"))
        digest.update(raw)
    return digest.hexdigest()


def certify_scalars():
    ln2lo, ln2hi = log_interval(3)
    ln3lo, ln3hi = log_interval(2)
    slow = N * ln2lo - U * ln3hi
    shigh = N * ln2hi - U * ln3lo
    require(0 < slow < shigh < 1, "logarithmic detuning enclosure")
    delta_lo, delta_hi = slow, shigh / (1 - shigh)
    tlo, thi = ROOT * delta_lo, ROOT * delta_hi
    checks = {
        "root_band": (1 << 71) + 3 <= ROOT < (1 << 73),
        "root_odd_3mod4_three_unit": ROOT % 4 == 3 and ROOT % 3 != 0,
        "T_above_Bstar": tlo > Fraction(21218888209, 10),
        "delta_below_2minus40": delta_hi < Fraction(1, 1 << 40),
        "T_below_2pow33": thi < (1 << 33),
        "u_log2Lambda_below_quarter": 4 * U * shigh < ln2lo,
        "S129_support_valuation2": valuation2(7153 * ROOT + 1568693) == 2,
    }
    require(all(checks.values()), "fixed root/scalar/head-label certificate")
    receipt = {
        "checks": checks,
        "terms_per_log": 128,
        "T_lower_floor": tlo.numerator // tlo.denominator,
        "T_upper_ceiling": -((-thi.numerator) // thi.denominator),
        "delta_lower_sha256": fraction_digest(delta_lo),
        "delta_upper_sha256": fraction_digest(delta_hi),
        "certificate_uses_only_rational_cross_products": True,
    }
    return tlo, thi, receipt


def clock_fraction(value, index, height):
    uindex, _ = mechanical(index)
    binary_exponent = index + uindex - height
    require(binary_exponent >= 0, "negative amplitude exponent in declared local domain")
    denominator = 3 ** index
    return Fraction((value << binary_exponent) - ROOT * denominator, denominator)


def tube_status(clock, tlo, thi):
    if clock <= 0:
        return "below_or_at_zero"
    if clock < tlo:
        return "inside_certified"
    if clock >= thi:
        return "above_certified"
    return "undecided_by_registered_log_interval"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-dir", required=True)
    args = parser.parse_args()
    started = time.monotonic()
    resource.setrlimit(resource.RLIMIT_AS, (256 << 20, 256 << 20))
    resource.setrlimit(resource.RLIMIT_CPU, (30, 30))
    signal.signal(signal.SIGALRM, interrupted)
    signal.signal(signal.SIGTERM, interrupted)
    signal.signal(signal.SIGXCPU, interrupted)
    signal.alarm(30)
    evidence = Evidence(Path(args.out_dir))
    state = {"status": "initializing", "prereg_blob": PREREG,
             "root": ROOT, "native_state_bits_max": 0,
             "head_edges": 0, "packet_edges": 0,
             "incoming_edges": 0, "connector_edges": 0}
    source_bytes = Path(__file__).read_bytes()
    code_sha = hashlib.sha256(source_bytes).hexdigest()
    print(json.dumps({"event": "start", "code_sha256": code_sha,
                      "prereg_blob": PREREG, "root": ROOT}), flush=True)

    def guard_state(value):
        require(value > 0 and value % 2 == 1, "native state is not positive odd")
        bits = value.bit_length()
        state["native_state_bits_max"] = max(state["native_state_bits_max"], bits)
        if bits > STATE_BITS:
            raise LimitReached("native state exceeds 4096 bits")

    def checkpoint(phase, row):
        state["status"] = phase
        state["last_row"] = row
        evidence.replace("connector_check_checkpoint.json", state)

    result = None
    exit_code = 0
    try:
        tlo, thi, scalar_receipt = certify_scalars()
        evidence.replace("scalar_certificate.json", scalar_receipt)
        state["scalar_controls_pass"] = True

        # Exactly 35 native head edges, with the 34-edge head and its guard.
        current = ROOT
        for j in range(35):
            guard_state(current)
            require(current == 3 ** j * (1 << (73 - j)) - 1,
                    "all-one head source formula")
            following, exponent = native_step(current)
            guard_state(following)
            require(exponent == 1, "head edge is not exponent one")
            require(following == 3 ** (j + 1) * (1 << (72 - j)) - 1,
                    "all-one head target formula")
            require(following > ROOT, "nonroot head floor")
            head_clock = Fraction(1) - Fraction(2, 3) ** (j + 1)
            require(0 < head_clock < 1 < tlo, "head clock/root tube")
            row = {"edge_index": j, "state": current, "next_state": following,
                   "exponent": exponent, "next_height": mechanical(j + 1)[0],
                   "next_clock": {"numerator": head_clock.numerator,
                                  "denominator": head_clock.denominator}}
            evidence.append("head_edges.jsonl", row)
            state["head_edges"] += 1
            checkpoint("head", row)
            current = following
        state["head"] = {"k": 34, "first_crossing_total": 34,
                         "next_edge_guard": 1, "verified_edges": 35}

        # Integer rounding uses a rational threshold with a power-of-two
        # denominator; the second threshold cancels the earlier root clock.
        centers = []
        previous_index = 30000
        previous_clock = Fraction(4096)
        for number in (1, 2):
            candidates = range(previous_index + 800, previous_index + 803)
            allowed = [t for t in candidates if 0 < mechanical(t)[1] < U - ZROW]
            require(bool(allowed), "three-index flat-phase schedule")
            index = allowed[0]
            uindex, qindex = mechanical(index)
            binary = index + uindex
            apower = 3 ** index
            if number == 1:
                threshold_numerator = apower * (ROOT + 4100)
            else:
                prior = centers[-1]
                threshold_numerator = ((prior["source"] * 3 ** (index - prior["index"]))
                                       << prior["amplitude_binary_exponent"])
                threshold_numerator += 4 * apower
            denominator = 1 << binary
            lower_integer = threshold_numerator // denominator + 1
            source = min(lower_integer + (residue - lower_integer) % 96
                         for residue in (59, 91))
            preceding = max(residue + 96 * ((source - 1 - residue) // 96)
                            for residue in (59, 91))
            require(preceding * denominator <= threshold_numerator < source * denominator,
                    "least allowed source rounding")
            require(source % 32 == 27 and source % 3 != 0, "source residue/unit")
            guard_state(source)
            pclock = Fraction(source * denominator - ROOT * apower, apower)
            require(4 < pclock - previous_clock < 68, "source clock increments")
            require(0 < pclock < tlo, "source root tube")
            require(source > ROOT, "source floor")
            center = {"number": number, "index": index, "U": uindex, "q": qindex,
                      "source": source, "height": 0, "mod96": source % 96,
                      "mod128": source % 128,
                      "amplitude_binary_exponent": binary,
                      "clock_integer_floor": pclock.numerator // pclock.denominator,
                      "clock_definition": "source*2^(index+U)/3^index-root",
                      "minimal_rounding_pass": True}
            centers.append(center)
            evidence.append("source_centers.jsonl", center)
            value, height, packet_total = source, 0, 0
            for offset, expected in enumerate((1, 2)):
                next_value, exponent = native_step(value)
                guard_state(next_value)
                require(exponent == expected, "native packet exponent")
                height += mechanical(index + offset + 1)[0] - mechanical(index + offset)[0] + 1 - exponent
                packet_total += exponent
                require(height == 0, "flat packet height")
                require(next_value > ROOT, "packet floor")
                pc = clock_fraction(next_value, index + offset + 1, height)
                require(0 < pc < tlo, "packet root tube")
                row = {"center": number, "edge_index": index + offset,
                       "state": value, "next_state": next_value, "exponent": exponent,
                       "next_height": height, "packet_cumulative_exponent": packet_total}
                evidence.append("packet_edges.jsonl", row)
                state["packet_edges"] += 1
                checkpoint("packets", row)
                value = next_value
            require(value == (9 * source + 5) // 8 and value % 4 == 3,
                    "true packet image/reset marker")
            center["image"] = value
            center["image_index"] = index + 2
            previous_index, previous_clock = index, pclock
        state["sources"] = centers

        # Prescribed incoming54 at center 2 only; inverse rule uses the
        # least exact admissible integer predecessor, not a stored word.
        value = centers[1]["source"]
        index = centers[1]["index"]
        height = 0
        incoming_total = 0
        incoming_clock_at_source = clock_fraction(value, index, height)
        for depth in range(1, 55):
            choice = None
            for exponent in range(2, 8):
                numerator = (value << exponent) - 1
                if numerator % 3 == 0:
                    previous = numerator // 3
                    if previous > 0 and previous % 2 == 1 and previous % 3 != 0:
                        choice = (exponent, previous)
                        break
            require(choice is not None, "least native predecessor exists")
            exponent, previous = choice
            guard_state(previous)
            target_check, valuation = native_step(previous)
            require(target_check == value and valuation == exponent, "incoming exact valuation")
            prior_index = index - 1
            height += exponent - 1 - (mechanical(index)[0] - mechanical(prior_index)[0])
            require(0 <= height <= mechanical(prior_index)[0], "incoming canonical heights")
            require(previous > value > ROOT, "incoming state floor/growth")
            incoming_total += exponent
            pc = clock_fraction(previous, prior_index, height)
            require(0 < pc < incoming_clock_at_source < tlo, "incoming clocks/root tube")
            require(incoming_clock_at_source - pc < 1, "incoming clock decrease below one")
            row = {"depth": depth, "edge_index": prior_index, "state": previous,
                   "next_state": value, "exponent": exponent, "height": height,
                   "cumulative_incoming_exponent": incoming_total,
                   "positive_odd_three_unit": True, "floor_and_tube_pass": True}
            evidence.append("incoming54.jsonl", row)
            state["incoming_edges"] += 1
            checkpoint("incoming54", row)
            value, index = previous, prior_index

        a, y = centers[0]["image_index"], centers[0]["image"]
        b, target, target_height = index, value, height
        g = b - a
        ua, ub = mechanical(a)[0], mechanical(b)[0]
        exponent_total = g + ub - ua - target_height
        ba = a + ua
        bb = b + ub - target_height
        require(744 <= g <= 746, "registered connector length")
        require(exponent_total >= g and 0 <= target_height <= 185, "endpoint exponent/height")
        require(bb - ba == exponent_total, "endpoint multiplier exponent")
        power3g = 3 ** g
        target_price_numerator = (target << exponent_total) - power3g * y
        power3b = 3 ** b
        delta_price_numerator = target_price_numerator << ba
        require(2 * power3b < delta_price_numerator < 68 * power3b,
                "prescribed clock increment strictly between two and 68")
        prescribed = {"a": a, "b": b, "g": g, "E": exponent_total,
                      "Y": y, "Z": target, "L_a": 0, "L_b": target_height,
                      "U_a": ua, "U_b": ub,
                      "target_normalized_price_numerator": target_price_numerator,
                      "target_normalized_price_denominator_power3": g,
                      "deltaP_interval": [2, 68],
                      "boundary_controls_pass": True}
        state["prescribed"] = prescribed
        state["model_controls_pass"] = True
        evidence.replace("prescribed_connector.json", prescribed)

        # Native connector: full fixed horizon, never stopped by a failed
        # necessary condition. Affine numerators use C_next=3*C+2^p.
        current, cumulative, affine = y, 0, 0
        first = {key: None for key in (
            "negative_height", "state_at_or_below_root", "prefix_clock_exceeds_endpoint",
            "residual_minimum_failure", "insufficient_exponent_budget",
            "global_clock_tube_failure")}
        previous_minimum = None
        previous_p = None
        previous_e = None
        q4_fourth_exponent = None
        monotonic_checks = 0
        equivalence_checks = 0

        def observe(depth, last_exponent):
            nonlocal previous_minimum, previous_p, previous_e
            nonlocal monotonic_checks, equivalence_checks
            remaining = g - depth
            remainder_exponent = exponent_total - cumulative
            power3remaining = 3 ** remaining
            current_height = mechanical(a + depth)[0] - ua - (cumulative - depth)
            budget_ok = remainder_exponent >= remaining
            prefix_numerator = affine * power3remaining
            minimum_numerator = prefix_numerator + (1 << cumulative) * (power3remaining - (1 << remaining))
            if previous_minimum is not None:
                require(minimum_numerator >= previous_minimum, "optimistic residual monotonicity")
                # Common denominator 3^g: independently check the exact increment.
                increment = (1 << previous_p) * ((1 << previous_e) - 2) * (power3remaining - (1 << remaining))
                require(minimum_numerator - previous_minimum == increment,
                        "exact residual-minimum increment identity")
                monotonic_checks += 1
            residual_failure = None
            if budget_ok:
                residual_numerator = (target << remainder_exponent) - power3remaining * current
                residual_failure = residual_numerator < power3remaining - (1 << remaining)
                require(residual_failure == (minimum_numerator > target_price_numerator),
                        "two exact residual tests disagree")
                equivalence_checks += 1
            clock = clock_fraction(current, a + depth, current_height)
            tube = tube_status(clock, tlo, thi)
            require(tube != "undecided_by_registered_log_interval", "registered log precision cannot decide tube")
            flags = {
                "negative_height": current_height < 0,
                "state_at_or_below_root": current <= ROOT,
                "prefix_clock_exceeds_endpoint": prefix_numerator > target_price_numerator,
                "residual_minimum_failure": residual_failure,
                "insufficient_exponent_budget": not budget_ok,
                "global_clock_tube_failure": tube != "inside_certified",
            }
            row = {"depth": depth, "absolute_index": a + depth, "state": current,
                   "last_exponent": last_exponent, "cumulative_exponent": cumulative,
                   "canonical_height": current_height,
                   "remaining_edges": remaining, "remaining_exponent": remainder_exponent,
                   "affine_numerator": affine,
                   "optimistic_minimum_numerator_over_3powg": minimum_numerator,
                   "global_clock_tube": tube, "flags": flags}
            for key, flag in flags.items():
                if flag is True and first[key] is None:
                    first[key] = {"depth": depth, "absolute_index": a + depth,
                                  "state": current, "height": current_height,
                                  "cumulative_exponent": cumulative,
                                  "last_exponent": last_exponent}
            evidence.append("connector_rows.jsonl", row)
            state["first_failures"] = first
            checkpoint("connector", row)
            previous_minimum = minimum_numerator
            previous_p = cumulative
            return row

        observe(0, None)
        for depth in range(1, g + 1):
            following, exponent = native_step(current)
            guard_state(following)
            affine = 3 * affine + (1 << cumulative)
            cumulative += exponent
            current = following
            require((current << cumulative) == 3 ** depth * y + affine,
                    "native affine identity")
            previous_e = exponent
            state["connector_edges"] += 1
            observe(depth, exponent)
            if depth == 2:
                q4_fourth_exponent = exponent

        final_equal = current == target and cumulative == exponent_total
        no_guard_failure = all(value is None for value in first.values())
        q4_bad = centers[0]["source"] % 128 == 59
        q4_matches = (q4_bad and first["negative_height"] is not None
                      and first["state_at_or_below_root"] is not None
                      and first["negative_height"]["depth"] == 2
                      and first["state_at_or_below_root"]["depth"] == 2)
        require((q4_fourth_exponent >= 3) == q4_bad, "direct fourth-edge/Q4 congruence")
        result = {
            "status": "complete",
            "outcome": "ATTAINED_SINGLETON" if final_equal and no_guard_failure else "REJECTED_SINGLETON",
            "prereg_blob": PREREG, "code_sha256": code_sha,
            "independent_implementation": True, "producer_read_before_execution": False,
            "root": ROOT, "row": [N, U, ZROW], "head": state["head"],
            "sources": centers, "prescribed": prescribed,
            "model_controls_pass": True, "first_failures": first,
            "final": {"state": current, "cumulative_exponent": cumulative,
                      "state_equals_Z": current == target,
                      "exponent_equals_E": cumulative == exponent_total,
                      "endpoint_and_exponent_equal": final_equal},
            "q4": {"first_source_mod128": centers[0]["source"] % 128,
                    "fourth_source_edge_exponent": q4_fourth_exponent,
                    "fails_candidate_Q4": q4_bad,
                    "first_height_and_floor_failure_matches_Q4": q4_matches,
                    "interpretation": "absorb same fourth-edge failure into O72-Q4" if q4_matches
                                      else "no claim beyond this prescribed singleton"},
            "checks": {"monotonicity_and_increment": monotonic_checks,
                       "residual_equivalence_with_permitted_budget": equivalence_checks},
            "counts": {key: state[key] for key in ("head_edges", "packet_edges", "incoming_edges", "connector_edges")},
            "native_state_bits_max": state["native_state_bits_max"],
        }
    except ModelControlFailure as error:
        exit_code = 1
        result = {"status": "failed", "outcome": "MODEL_CONTROL_FAILURE",
                  "reason": str(error), "code_sha256": code_sha, "prereg_blob": PREREG,
                  "partial_state": state}
    except (LimitReached, MemoryError) as error:
        exit_code = 2
        result = {"status": "partial", "outcome": "INCOMPLETE_LIMIT/ERROR",
                  "reason": type(error).__name__ + ": " + str(error),
                  "code_sha256": code_sha, "prereg_blob": PREREG, "partial_state": state}
    except Exception as error:
        exit_code = 3
        result = {"status": "error", "outcome": "INCOMPLETE_LIMIT/ERROR",
                  "reason": type(error).__name__ + ": " + str(error),
                  "code_sha256": code_sha, "prereg_blob": PREREG, "partial_state": state}
    finally:
        signal.alarm(0)
        if result is not None:
            result["elapsed_seconds"] = time.monotonic() - started
            result["peak_resident_kib"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
            result["evidence_rows"] = evidence.rows
            result["evidence_stream_sha256"] = {name: digest.hexdigest() for name, digest in evidence.hashes.items()}
            result["evidence_bytes_before_summary"] = sum(evidence.sizes.values())
            evidence.replace("connector_check_summary.json", result)
            state["status"] = result["status"]
            state["outcome"] = result["outcome"]
            evidence.replace("connector_check_checkpoint.json", state)
            print(json.dumps({"event": "finish", "status": result["status"],
                              "outcome": result["outcome"], "exit_code": exit_code,
                              "elapsed_seconds": result["elapsed_seconds"],
                              "evidence_bytes": sum(evidence.sizes.values())}), flush=True)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
