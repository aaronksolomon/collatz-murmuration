"""Independently verify saved ELM04 root-connected prefix certificates.

This file does not import a generator and never enumerates new roots.  It
replays only non-null saved best records and their claimed first failed edge.
Within each saved prefix it checks that its reported packet group is complete.
It does not verify ranking against unsaved roots, null-map absence, aggregate
scan counts, original ARR selection, or an entire u-period orbit.

The huge fixed-row Lambda is retained symbolically.  Exact canonical weight is
the recomputed rational Lambda-scaled weight divided by Lambda; the two rational
enclosures use the adopted 1 < Lambda < 1 + 2^-40, not a float approximation.

Usage: python -u check_root_paths.py [witnesses.json [witnesses-v2.json ...]]
The checker writes JSON lines to stdout and creates or modifies no files.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import sys
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any


N = 217976794617
U = 137528045312
Z = 80448749305
ROOT_LOW = 2**71 + 3
ROOT_HIGH = 2**74
B_STAR = Fraction(21218888209, 10)
F_REQUIRED = Fraction(145893750, 17)
LAMBDA_UPPER = Fraction(2**40 + 1, 2**40)
SOURCE_UPPER = 2**85 + 2**45
MAX_CERTIFICATE_EDGES = 2048
MAX_STATE_BITS = 4096
GROUP_FILTERS = {
    "best_by_head": (False, False),
    "best_clock30_by_head": (True, False),
    "best_clock30_phase666_by_head": (True, True),
}


class CertificateError(ValueError):
    """An explicit certificate assertion failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CertificateError(message)


def integer(value: Any, label: str) -> int:
    require(not isinstance(value, bool), f"{label}: a boolean is not an integer")
    try:
        result = int(value)
    except (TypeError, ValueError) as exc:
        raise CertificateError(f"{label}: invalid integer") from exc
    require(isinstance(value, (int, str)), f"{label}: invalid integer type")
    return result


def read_ratio(value: Any, label: str) -> Fraction:
    require(isinstance(value, list) and len(value) == 2, f"{label}: ratio pair required")
    numerator = integer(value[0], label + ".numerator")
    denominator = integer(value[1], label + ".denominator")
    require(denominator > 0, f"{label}: denominator must be positive")
    require(math.gcd(numerator, denominator) == 1, f"{label}: ratio is not reduced")
    return Fraction(numerator, denominator)


def ratio(value: Fraction) -> list[str]:
    return [str(value.numerator), str(value.denominator)]


def m(phase: int) -> int:
    # Deliberately use the odd-index-plus-zero-count form, independently of
    # the generator's floor(N*t/U) implementation.
    return phase + (Z * phase) // U


def actual_step(state: int) -> tuple[int, int]:
    require(state > 0 and state % 2 == 1, "trajectory state must be positive odd")
    value = 3 * state + 1
    exponent = 0
    while value % 2 == 0:
        value //= 2
        exponent += 1
    require(exponent >= 1, "odd successor requires a positive exponent")
    return exponent, value


def affine(word: tuple[int, ...]) -> tuple[int, int]:
    """Compute the affine numerator by its explicit sum, not recurrence."""
    if not word:
        return 0, 0
    ternary_coefficient = 3 ** (len(word) - 1)
    total = 0
    numerator = 0
    for exponent in word:
        require(exponent >= 1, "affine word contains a nonpositive exponent")
        numerator += ternary_coefficient * (1 << total)
        ternary_coefficient //= 3
        total += exponent
    return total, numerator


@dataclass(frozen=True)
class Trace:
    root: int
    word: tuple[int, ...]
    states: tuple[int, ...]
    totals: tuple[int, ...]
    heights: tuple[int, ...]
    clocks: tuple[Fraction, ...]
    inverse_scales: tuple[Fraction, ...]
    first_support: int
    head_end: int


def replay(root: int, word: tuple[int, ...], max_steps: int) -> Trace:
    require(ROOT_LOW <= root < ROOT_HIGH, "root outside certified numerical strip")
    require(root % 2 == 1 and root % 3 != 0, "root must be odd and prime to three")
    require(0 < len(word) <= max_steps <= MAX_CERTIFICATE_EDGES, "prefix exceeds verifier prerecord")
    require(Fraction(max_steps, 3) < B_STAR, "clock proof exceeds adopted lower bound")
    states = [root]
    totals = [0]
    heights = [0]
    clocks = [Fraction(0)]
    inverse_scales = [Fraction(1)]
    seen = {root}
    numerator = 0
    ternary_power = 1
    for t, prescribed in enumerate(word):
        require(isinstance(prescribed, int) and not isinstance(prescribed, bool), "invalid exponent type")
        exponent, successor = actual_step(states[-1])
        require(exponent == prescribed, f"phase {t}: prescribed exponent is not the exact valuation")
        previous_total = totals[-1]
        total = previous_total + exponent
        height = m(t + 1) - total
        require(height >= 0, f"phase {t + 1}: negative height inside saved legal prefix")
        require(successor.bit_length() <= MAX_STATE_BITS, "state-size prerecord exceeded")
        require(successor not in seen, f"phase {t + 1}: repeated integer state")
        require(successor % 3 != 0, "positive successor divisible by three")
        numerator = 3 * numerator + (1 << previous_total)
        ternary_power *= 3
        require((successor << total) == ternary_power * root + numerator,
                f"phase {t + 1}: independent affine identity failed")
        inv_scale = Fraction(1 << total, ternary_power)
        clock = Fraction(numerator, ternary_power)
        require(clock == inv_scale * successor - root, "affine and source-defined clocks disagree")
        require(clock - clocks[-1] == inverse_scales[-1] / 3, "clock increment failed")
        require(0 < inv_scale < 1, "nonroot homogeneous scale does not exceed one")
        require(0 < clock <= Fraction(t + 1, 3) < B_STAR, "exact prefix clock bound failed")
        require(successor > root >= 2**71, "canonical finite prefix violates strict root floor")
        mechanical_bit = (Z * (t + 1)) // U - (Z * t) // U
        require(height - heights[-1] == mechanical_bit - (exponent - 1), "height recurrence failed")
        states.append(successor)
        totals.append(total)
        heights.append(height)
        clocks.append(clock)
        inverse_scales.append(inv_scale)
        seen.add(successor)
    support = next((t for t, height in enumerate(heights) if height > 0), None)
    require(support is not None, "saved prefix has no first positive support")
    head_end = next((t for t, total in enumerate(totals) if total >= 34), None)
    require(head_end is not None and head_end <= 34, "exponent-34 head is missing")
    return Trace(root, word, tuple(states), tuple(totals), tuple(heights),
                 tuple(clocks), tuple(inverse_scales), support, head_end)


def verify_segment(data: Trace, start: int, end: int) -> tuple[int, int]:
    require(0 <= start <= end <= len(data.word), "segment outside the saved actual path")
    total, numerator = affine(data.word[start:end])
    require(total == data.totals[end] - data.totals[start], "segment exponent total failed")
    length = end - start
    require((data.states[end] << total) == 3**length * data.states[start] + numerator,
            "shared integer segment affine equality failed")
    exact_price = Fraction(numerator * (1 << data.totals[start]), 3**end)
    require(data.clocks[end] - data.clocks[start] == exact_price,
            "shared segment clock is not attained by its integer word")
    return total, numerator


def all_local_packets(data: Trace) -> list[dict[str, Any]]:
    # A comparison within this saved word verifies reported group completeness;
    # it neither enumerates roots nor extends the prefix.
    resets = [s for s in range(1, len(data.word))
              if data.word[s - 1] > 1 and data.word[s] == 1]
    result = []
    for s, v in zip(resets, resets[1:]):
        if s <= data.head_end + 54 or not 0 <= data.heights[s] <= 9:
            continue
        positive_start = next(t for t in range(s, v) if data.word[t] > 1)
        renewal = positive_start - s
        length = v - positive_start
        require(all(exponent == 1 for exponent in data.word[s:positive_start]), "nonmaximal renewal")
        require(all(exponent >= 2 for exponent in data.word[positive_start:v]), "incomplete positive run")
        excess = sum(data.word[positive_start:v]) - 2 * length
        total = data.totals[v] - data.totals[s]
        alpha = Fraction(3 ** (v - s), 1 << total)
        changes = sum(data.heights[j] != data.heights[j - 1] for j in range(s - 53, s + 1))
        if not (1 <= renewal <= 47 and 1 <= length <= 25 and alpha > Fraction(1, 64)
                and 2 * length + 5 * excess <= 3 * renewal + 29 and changes >= 2):
            continue
        result.append({"s": s, "v": v, "h": data.heights[s], "r": renewal,
                       "ell": length, "Q": excess, "E": total,
                       "incoming_changes": changes, "alpha": alpha})
    return result


def verify_packet(data: Trace, claimed: dict[str, Any], expected: dict[str, Any]) -> None:
    for key in ("s", "v", "h", "r", "ell", "Q", "E", "incoming_changes"):
        require(integer(claimed[key], key) == expected[key], f"packet {key} mismatch")
    s, v = expected["s"], expected["v"]
    require(integer(claimed["source"], "source") == data.states[s], "wrong actual source integer")
    require(integer(claimed["image"], "image") == data.states[v], "wrong actual reset image")
    require(read_ratio(claimed["clock"], "packet.clock") == data.clocks[s], "incorrect source clock")
    require(read_ratio(claimed["scaled_weight"], "packet.scaled_weight") == data.inverse_scales[s],
            "incorrect Lambda-scaled source weight")
    flags = {"clock_gt30": data.clocks[s] > 30,
             "phase_ge666": s >= 666,
             "clock_gt_inverse_scale": data.clocks[s] > data.inverse_scales[s]}
    for key, truth in flags.items():
        require(isinstance(claimed[key], bool) and claimed[key] is truth, f"incorrect {key} flag")
    require(s - 54 > data.head_end, "literal incoming window does not follow the same head")
    verify_segment(data, 0, data.head_end)
    verify_segment(data, data.head_end, s - 54)
    incoming_total, incoming_numerator = verify_segment(data, s - 54, s)
    ternary_modulus = 3**54
    incoming_residue = incoming_numerator * pow(1 << incoming_total, -1, ternary_modulus) % ternary_modulus
    require(0 < data.states[s] < SOURCE_UPPER < ternary_modulus, "source outside literal54 absolute range")
    require(incoming_residue == data.states[s], "literal incoming54 fingerprint does not recover source")
    total, numerator = verify_segment(data, s, v)
    require(total == expected["r"] + 2 * expected["ell"] + expected["Q"], "complete outgoing exponent formula failed")
    modulus = 1 << (total + 2)
    outgoing_residue = (3 * (1 << total) - numerator) * pow(3 ** (v - s), -1, modulus) % modulus
    require(data.states[s] % modulus == outgoing_residue, "complete next-reset cylinder failed")
    require(data.word[v] == 1 and data.states[v] % 4 == 3, "missing actual next-reset marker")
    if expected["ell"] + expected["Q"] >= 35:
        require(outgoing_residue == data.states[s], "strong complete-word capture failed")
    image_numerator = 3 ** (v - s) * (data.states[s] + 1)
    denominator = 1 << (total + 1)
    rounded_image = 2 * ((image_numerator + denominator - 1) // denominator)
    require(rounded_image == data.states[v] + 1, "actual-domain reset ceiling map failed")
    defect = data.states[v] + 1 - expected["alpha"] * (data.states[s] + 1)
    require(Fraction(1, 2) <= defect < 2, "actual block affine defect outside accepted range")
    require(data.inverse_scales[s] == expected["alpha"] * data.inverse_scales[v], "reset weight transport failed")
    if data.clocks[s] > 30:
        require(data.clocks[s] - data.clocks[s - 54] < 18, "incoming54 clock loss not below eighteen")
        require(data.clocks[s - 54] > 12 > data.clocks[data.head_end], "R6 interior ancestor clearance failed")


def verify_failure(data: Trace, failure: Any, max_steps: int) -> dict[str, Any]:
    if failure is None:
        require(len(data.word) == max_steps, "prefix stopped without a failure or the declared step limit")
        return {"status": "not reached within saved prefix", "full_period_not_evaluated": True}
    require(isinstance(failure, dict) and failure.get("kind") == "first_negative_height", "unknown failure kind")
    phase = len(data.word) + 1
    exponent, successor = actual_step(data.states[-1])
    require(successor.bit_length() <= MAX_STATE_BITS, "failed-edge state exceeds prerecord")
    total = data.totals[-1] + exponent
    height = m(phase) - total
    require(height < 0, "claimed next edge is not a negative-height failure")
    for key, actual in {"phase": phase, "state": successor, "exponent": exponent,
                        "total_exponent": total, "height": height}.items():
        require(integer(failure[key], "failure." + key) == actual, f"failure {key} mismatch")
    require(successor < data.root, "first illegal edge did not descend below this root")
    return {"status": "first negative canonical height independently verified",
            "phase": phase, "height": height, "state": str(successor),
            "genuine_canonical_completion_from_this_root": "ruled out by this forced edge",
            "full_period_not_evaluated": True}


def verify_record(item: dict[str, Any], group: str, head: int, max_steps: int,
                  cache: dict[tuple[int, tuple[int, ...]], Trace]) -> dict[str, Any]:
    root = integer(item["root"], "root")
    require(isinstance(item["exponents"], list), "record exponent list missing")
    word = tuple(item["exponents"])
    key = (root, word)
    if key not in cache:
        cache[key] = replay(root, word, max_steps)
    data = cache[key]
    require(integer(item["last_phase"], "last_phase") == len(word), "last phase mismatch")
    require(integer(item["first_support"], "first_support") == head == data.first_support, "first support mismatch")
    require(integer(item["head_end"], "head_end") == data.head_end, "first exponent-34 crossing mismatch")
    require(2 <= head <= 28 and m(head) - m(head - 1) == 2, "first support outside surviving S129 classes")
    head_total, head_numerator = verify_segment(data, 0, data.head_end)
    modulus = 1 << (head_total + 1)
    root_residue = ((1 << head_total) - head_numerator) * pow(3 ** data.head_end, -1, modulus) % modulus
    require(root % modulus == root_residue, "actual common head's root cylinder failed")
    require(data.totals[data.head_end - 1] < 34 <= head_total, "head crossing is not first")
    ell = integer(item["ell"], "ell")
    require(1 <= ell <= 25, "reported witness is outside the short-length domain")
    clock_required, late_required = GROUP_FILTERS[group]
    eligible = [p for p in all_local_packets(data)
                if p["ell"] == ell
                and (not clock_required or data.clocks[p["s"]] > 30)
                and (not late_required or p["s"] >= 666)]
    packets = item["packets"]
    require(isinstance(packets, list) and len(packets) > 0, "empty saved best record")
    require(integer(item["packet_count"], "packet_count") == len(packets), "packet-count field mismatch")
    require([integer(p["s"], "packet.s") for p in packets] == [p["s"] for p in eligible],
            "reported packet group differs from all qualifying packets on this saved prefix")
    for claimed, expected in zip(packets, eligible):
        verify_packet(data, claimed, expected)
    for previous, following in zip(eligible, eligible[1:]):
        end, start = previous["v"], following["s"]
        require(end <= start, "reported complete reset packets overlap")
        verify_segment(data, end, start)
        if end == start:
            require(data.states[end] == data.states[start] and data.heights[end] == data.heights[start],
                    "touching packet boundaries disagree")
        else:
            gap_sum = data.totals[start] - data.totals[end] - (start - end)
            require(start - end >= 2 and gap_sum >= 1, "proper shared reset gap has impossible totals")
            formal_price = (1 - Fraction(2, 3) ** (start - end)) * data.inverse_scales[end]
            require(data.clocks[start] - data.clocks[end] >= formal_price, "R8 lower gap price failed")
    weight = sum((data.inverse_scales[p["s"]] for p in eligible), Fraction())
    lower = weight / LAMBDA_UPPER
    require(read_ratio(item["scaled_weight"], "record.scaled_weight") == weight, "selected weight sum mismatch")
    require(read_ratio(item["weight_lower"], "record.weight_lower") == lower, "weight lower enclosure mismatch")
    require(read_ratio(item["weight_upper"], "record.weight_upper") == weight, "weight upper enclosure mismatch")
    require(weight < F_REQUIRED, "finite witness unexpectedly reaches the compulsory lower threshold")
    failure = verify_failure(data, item["failure"], max_steps)
    min_clock = min(data.clocks[p["s"]] for p in eligible)
    max_clock = max(data.clocks[p["s"]] for p in eligible)
    return {"group": group, "head": head, "root": str(root), "verified": True,
            "ell": ell, "packets": len(eligible), "last_legal_phase": len(word),
            "source_phases": [p["s"] for p in eligible], "head_end": data.head_end,
            "clock_floor_range": [min_clock.numerator // min_clock.denominator,
                                  max_clock.numerator // max_clock.denominator],
            "clock_gt30_count": sum(data.clocks[p["s"]] > 30 for p in eligible),
            "phase_ge666_count": sum(p["s"] >= 666 for p in eligible),
            "clock_gt_inverse_scale_count": sum(data.clocks[p["s"]] > data.inverse_scales[p["s"]] for p in eligible),
            "exact_lambda_scaled_weight": ratio(weight),
            "exact_canonical_weight_expression": "exact_lambda_scaled_weight / Lambda",
            "rational_enclosures_verified": True,
            "mass_deficit_lower_bound": ratio(F_REQUIRED - weight),
            "deficits": {"original_ARR_selection": "not asserted by a finite local stratum",
                         "local_ARR_eligibility": "verified on one actual root-connected path",
                         "P_gt30": "all" if all(data.clocks[p["s"]] > 30 for p in eligible) else "not all",
                         "s_ge666": "all" if all(p["s"] >= 666 for p in eligible) else "not all",
                         "compulsory_mass": "strictly missing, with exact positive lower deficit",
                         "full_u_period_closure": "not evaluated; never asserted"},
            "failure": failure}


def verify_file(path: Path) -> dict[str, Any]:
    raw = path.read_bytes()
    document = json.loads(raw)
    require(document["row"] == [N, U, Z] and N == U + Z and math.gcd(U, Z) == 1, "wrong fixed row")
    require(document.get("completion") == "complete", "certificate is not a completed saved run")
    lower, upper = (integer(v, "root_interval") for v in document["root_interval"])
    require(ROOT_LOW <= lower < upper <= ROOT_HIGH, "declared strip exceeds certified checker domain")
    max_steps = integer(document["max_steps"], "max_steps")
    heads = [d for d in range(2, 29) if (Z * d) // U - (Z * (d - 1)) // U == 1]
    require(document["heads"] == heads and len(heads) == 16, "sixteen-head list mismatch")
    groups = [name for name in document if name.startswith("best_")]
    require(set(groups) == set(GROUP_FILTERS), "unsupported saved best-map shape")
    cache: dict[tuple[int, tuple[int, ...]], Trace] = {}
    checked = 0
    null_entries = 0
    for group in GROUP_FILTERS:
        by_head = document[group]
        require(set(by_head) == {str(h) for h in heads}, f"{group}: incomplete head-key map")
        for head in heads:
            item = by_head[str(head)]
            if item is None:
                null_entries += 1
                continue
            require(lower <= integer(item["root"], "root") < upper, "saved root outside declared run strip")
            report = verify_record(item, group, head, max_steps, cache)
            report["event"] = "witness_verified"
            report["certificate"] = path.name
            print(json.dumps(report, separators=(",", ":")), flush=True)
            checked += 1
    require(checked > 0, "no non-null saved witness records")
    summary = {"event": "certificate_verified", "certificate": path.name,
               "sha256": hashlib.sha256(raw).hexdigest(), "verified_records": checked,
               "distinct_saved_trajectories": len(cache),
               "replayed_legal_edges": sum(len(data.word) for data in cache.values()),
               "null_entries_not_independently_audited": null_entries,
               "scope": "saved witness mathematics and within-prefix packet grouping only",
               "unverified_run_claims": ["global bestness", "null-map nonexistence", "processed_roots",
                                         "total_legal_edges", "enumeration coverage", "generating-template membership"],
               "assumed_adopted_bounds": ["0<Lambda-1<2^-40", "u*log2(Lambda)<1/4", "delta*x>B*"]}
    print(json.dumps(summary, separators=(",", ":")), flush=True)
    return summary


def main() -> None:
    if hasattr(sys, "set_int_max_str_digits"):
        sys.set_int_max_str_digits(0)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("certificates", nargs="*", type=Path)
    args = parser.parse_args()
    paths = args.certificates or [Path(__file__).with_name("witnesses.json")]
    try:
        for path in paths:
            verify_file(path)
    except (CertificateError, KeyError, TypeError, ValueError, OSError) as exc:
        print(json.dumps({"event": "verification_failed", "error": str(exc)}), file=sys.stderr, flush=True)
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
