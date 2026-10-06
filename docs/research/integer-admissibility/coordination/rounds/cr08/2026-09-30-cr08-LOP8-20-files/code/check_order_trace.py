"""Independent saved-data verifier for the bounded E1 order/trace pilot.

Imports no generator implementation. The run manifest owns the experimental
selection rules; this checker replays recorded trajectories, rational controls,
factor counts and the exact selection/phase/lift rules before issuing a receipt.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from fractions import Fraction
from math import gcd
from pathlib import Path
from typing import Any

Json = dict[str, Any]
PROTOCOL = "E1/R0"
INPUT_SHA256 = "febeabae5951dfe282349c14ec0cbc34d6270231cc2d56cac85cc6617b35d3d3"


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def valuation(value: int, prime: int = 3) -> int:
    require(value != 0, "valuation at zero is undefined")
    value = abs(value)
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def rational_valuation(value: Fraction, prime: int = 3) -> int:
    return valuation(value.numerator, prime) - valuation(value.denominator, prime)


def necklace(gaps: list[int] | tuple[int, ...]) -> tuple[int, ...]:
    word = tuple(gaps)
    require(bool(word), "empty gap word")
    return min(word[t:] + word[:t] for t in range(len(word)))


def cyclic_counts(gaps: list[int], depth: int) -> Counter[tuple[int, ...]]:
    return Counter(tuple(gaps[(j + t) % len(gaps)] for t in range(depth)) for j in range(len(gaps)))


def zero_run(gaps: list[int]) -> int:
    require(any(gaps), "zero run requires at least one positive gap")
    best, current = 0, 0
    for gap in gaps * 2:
        current = current + 1 if gap == 0 else 0
        best = max(best, current)
    return best


def zero_runs(gaps: list[int]) -> list[int]:
    positions = [i for i, gap in enumerate(gaps) if gap > 0]
    require(bool(positions), "missing positive gap")
    return sorted((positions[(i + 1) % len(positions)] - pos - 1) % len(gaps) for i, pos in enumerate(positions))


def exact_word(gaps: list[int]) -> Json:
    """Reconstruct by rational affine composition, independent of prefix code."""
    u, z = len(gaps), sum(gaps)
    require(all(isinstance(g, int) and g >= 0 for g in gaps), "invalid gap")
    require(0 < z < u and gcd(u, z) == 1, "ineligible row")
    n, determinant = u + z, 2 ** (u + z) - 3**u
    require(determinant > 1, "nonpositive row determinant")
    scale, translation = Fraction(1), Fraction(0)
    exponent = 0
    exponents, numerators, constants = [0], [0], [1]
    centers: dict[int, int] = {}
    for j, gap in enumerate(gaps, 1):
        divisor = 2 ** (gap + 1)
        scale, translation = 3 * scale / divisor, (3 * translation + 1) / divisor
        exponent += gap + 1
        offset = translation * 2**exponent
        require(offset.denominator == 1, "nonintegral affine numerator")
        exponents.append(exponent)
        numerators.append(int(offset))
        constants.append(int(offset) + 2**exponent)
        center = (translation + 1) / scale
        if center.denominator == 1:
            centers[j] = int(center)
    root = translation / (1 - scale)
    modulus = 2 ** (n + 1)
    residue = ((2**n - numerators[-1]) * pow(3**u, -1, modulus)) % modulus
    require(residue > 0 and residue % 2 == 1, "invalid least cylinder root")
    partials = [sum(gaps[:j]) for j in range(u)]
    root_phase = max(range(u), key=lambda j: u * partials[j] - z * j)
    rotated = gaps[root_phase:] + gaps[:root_phase]
    heights = [z * j // u - sum(rotated[:j]) for j in range(u + 1)]
    require(min(heights) >= 0 and heights[-1] == 0, "invalid bridge coordinates")
    return {
        "u": u,
        "z": z,
        "n": n,
        "D": determinant,
        "rho": numerators[-1],
        "e": residue,
        "Q": modulus,
        "prefix_E": exponents,
        "prefix_B": numerators,
        "prefix_C": constants,
        "sensitive_indices": list(centers),
        "centers": centers,
        "rational_root": root,
        "bridge_root": root_phase,
        "bridge_heights": heights,
        "bridge_height": max(heights),
        "max_zero_run": zero_run(gaps),
    }


def integer_states(start: int, gaps: list[int]) -> list[int]:
    require(start > 0 and start % 2 == 1, "nonpositive or even entrance")
    states = [start]
    for phase, gap in enumerate(gaps):
        numerator = 3 * states[-1] + 1
        exponent = valuation(numerator, 2)
        require(exponent == gap + 1, f"wrong exact odd step at phase {phase}")
        states.append(numerator // 2**exponent)
    return states


def rational_states(start: Fraction, gaps: list[int]) -> list[Fraction]:
    states = [start]
    for gap in gaps:
        states.append((3 * states[-1] + 1) / 2 ** (gap + 1))
    require(states[-1] == start, "rational profile does not close")
    for state in states:
        require(state > 0 and gcd(state.denominator, 6) == 1, "invalid rational control")
        require(state.numerator % 2 == 1, "rational control is not odd 2-adically")
    return states


def trace_metrics(states: list[int] | list[Fraction], gaps: list[int], word: Json) -> Json:
    values = [Fraction(state) for state in states]
    nu = [rational_valuation(state + 1) for state in values]
    repairs, surcharges = [], []
    for t, gap in enumerate(gaps):
        if gap == 0:
            require(nu[t + 1] == nu[t] + 1, "zero-gap valuation law failed")
            repairs.append(0)
            surcharges.append(0)
        else:
            clip = valuation(2**gap - 1)
            repairs.append(1 + nu[t] - min(nu[t + 1], clip))
            surcharges.append(max(0, nu[t + 1] - clip))
            require(repairs[-1] >= 0, "negative repair")
    require(sum(repairs) == len(gaps) + nu[0] - nu[-1] + sum(surcharges), "boundary balance failed")
    pins = []
    for j in range(1, len(gaps) + 1):
        if j in word["centers"]:
            center = word["centers"][j]
            require(nu[j] == j + rational_valuation(values[0] + center), "sensitive trace failed")
            depth = nu[j] - j
            require(depth >= 0, "negative tail depth")
            modulus = 3**depth
            require((values[0].numerator + center * values[0].denominator) % modulus == 0, "tail root failed")
            pins.append({"j": j, "c": center, "depth": depth, "residue": -center % modulus})
        else:
            require(nu[j] == valuation(word["prefix_C"][j]) < j, "forced trace failed")
    for i, left in enumerate(pins):
        for right in pins[i + 1 :]:
            require(
                (left["residue"] - right["residue"]) % 3 ** min(left["depth"], right["depth"]) == 0,
                "incompatible actual tails",
            )
    return {
        "nu": nu,
        "kappa": repairs,
        "surcharge_by_edge": surcharges,
        "repair_sum": sum(repairs),
        "surcharge_H": sum(surcharges),
        "endpoint_nu_start_minus_end": nu[0] - nu[-1],
        "pins": pins,
    }


def encoded(value: Fraction) -> list[int]:
    return [value.numerator, value.denominator]


def validate_trace(record: Json, gaps: list[int], word: Json, *, integer: bool) -> None:
    if integer:
        states = integer_states(record["start"], gaps)
        expected: Json = {
            "states": states,
            "start": states[0],
            "end": states[-1],
            "entry_bits": states[0].bit_length(),
            "max_state": max(states),
            "max_state_bits": max(states).bit_length(),
            "min_state": min(states),
            "observed_strict_B": max(states) + 1,
            "closure_residual": (states[-1] - states[0]) * 2 ** word["n"],
        }
        require(states[0] % word["Q"] == word["e"], "root cylinder mismatch")
    else:
        states = rational_states(word["rational_root"], gaps)
        expected = {
            "states": [encoded(state) for state in states],
            "start": encoded(states[0]),
            "end": encoded(states[-1]),
            "max_state": encoded(max(states)),
            "min_state": encoded(min(states)),
            "all_states_integral": all(state.denominator == 1 for state in states),
            "closure_residual": [0, 1],
        }
    require((states[-1] - states[0]) * 2 ** word["n"] == word["rho"] - word["D"] * states[0], "closure identity failed")
    trace = trace_metrics(states, gaps, word)
    pins = trace.pop("pins")
    expected.update(trace)
    expected["nu_histogram"] = [
        {"value": value, "count": count} for value, count in sorted(Counter(trace["nu"][:-1]).items())
    ]
    expected["kappa_histogram"] = [
        {"value": value, "count": count} for value, count in sorted(Counter(trace["kappa"]).items())
    ]
    expected["m_at_positive_gaps"] = [valuation(2**gap - 1) if gap else None for gap in gaps]
    expected["boundary_corrected_repair_sum"] = trace["repair_sum"] - trace["endpoint_nu_start_minus_end"]
    expected["same_root_tail"] = {
        "pins": pins,
        "compatible": True,
        "deepest_depth": max((pin["depth"] for pin in pins), default=0),
        "informative_pin_count": sum(pin["depth"] > 0 for pin in pins),
        "unique_pins": len({(pin["depth"], pin["residue"]) for pin in pins}),
    }
    if all(gap % 2 == 1 for gap in gaps if gap > 0):
        require(trace["surcharge_H"] == 0, "odd-gap grammar has nonzero surcharge")
        runs = zero_runs(gaps)
        valuation_histogram = Counter(value for length in runs for value in range(length + 1))
        repair_histogram = Counter(length + 1 for length in runs)
        repair_histogram[0] += sum(runs)
        if integer:
            require(gaps[-1] > 0 and trace["nu"][-1] == 0, "lex-rooted odd-gap endpoint failed")
            longest, entrance = max(runs), trace["nu"][0]
            valuation_histogram.subtract(range(longest + 1))
            valuation_histogram.update(range(entrance, entrance + longest + 1))
            repair_histogram[longest + 1] -= 1
            repair_histogram[entrance + longest + 1] += 1
        require(+valuation_histogram == Counter(trace["nu"][:-1]), "odd-gap valuation null control failed")
        require(+repair_histogram == Counter(trace["kappa"]), "odd-gap repair null control failed")
    differing_keys = sorted(k for k in set(record) | set(expected) if record.get(k) != expected.get(k))
    require(record == expected, f"trace metrics mismatch; differing keys: {differing_keys}")


def validate_word(record: Json) -> Json:
    gaps = record["gaps"]
    require(list(necklace(gaps)) == gaps, "experimental phase is not lexicographic minimum")
    require(len(gaps) in (11, 23), "wrong word length")
    calculated = exact_word(gaps)
    for field in ("u", "z", "n", "D", "rho", "e", "Q", "prefix_E", "prefix_B", "prefix_C", "sensitive_indices"):
        require(record[field] == calculated[field], f"word field mismatch: {field}")
    counts = {
        str(k): [{"factor": list(factor), "count": count} for factor, count in sorted(cyclic_counts(gaps, k).items())]
        for k in range(1, len(gaps) + 1)
    }
    require(record["factor_counts"] == counts, "cyclic factor multiset mismatch")
    require(
        record["factor_diversity"] == [len(counts[str(k)]) for k in range(1, len(gaps) + 1)],
        "factor complexity spectrum mismatch",
    )
    require(
        record["forced_indices"] == [j for j in range(1, len(gaps) + 1) if j not in calculated["centers"]],
        "forced sites mismatch",
    )
    require(record["max_cyclic_zero_run"] == calculated["max_zero_run"], "maximum zero run mismatch")
    require(record["cyclic_zero_run_multiset"] == zero_runs(gaps), "full zero-run multiset mismatch")
    require(record["all_positive_gaps_odd"] == all(gap % 2 == 1 for gap in gaps if gap), "positive-gap parity mismatch")
    require(
        record["canonical_bridge"]
        == {
            "root_rotation_index": calculated["bridge_root"],
            "height": calculated["bridge_height"],
            "heights": calculated["bridge_heights"],
        },
        "bridge covariate mismatch",
    )
    return calculated


def source_selection(source_path: Path) -> list[Json]:
    require(hashlib.sha256(source_path.read_bytes()).hexdigest() == INPUT_SHA256, "prior input hash mismatch")
    strata: dict[tuple[int, int, int, bool], list[Json]] = defaultdict(list)
    with source_path.open() as stream:
        for line in stream:
            group = json.loads(line)
            if group["kind"] != "trajectory_window":
                continue
            observed = group["variants"]["observed"]
            gaps = group["word"]["gaps"]
            word = exact_word(gaps)
            sensitive = any(any(g > 0 and g % 2 == 1 for g in gaps[:j]) for j in word["sensitive_indices"])
            require(
                sensitive == bool(group["word"]["sensitive_after_odd_positive_gap_indices"]),
                "old source sensitivity mismatch",
            )
            bits = observed["start"].bit_length()
            require(bits == observed["entry_bits"], "old source bit length mismatch")
            bucket = next((limit for limit in (20, 40, 80) if bits <= limit), 81)
            stratum = (len(gaps), sum(gaps), bucket, sensitive)
            record = {
                "source_group_index": group["group_index"],
                "source": group["source"],
                "source_gaps": gaps,
                "observed_start": observed["start"],
                "observed_entry_bits": bits,
                "prior_sensitive_after_odd": sensitive,
                "selection_stratum": list(stratum),
                "selection_hash": hashlib.sha256(f"{PROTOCOL}:{group['group_index']}".encode()).hexdigest(),
                "necklace": list(necklace(gaps)),
            }
            strata[stratum].append(record)
    for records in strata.values():
        records.sort(key=lambda item: item["selection_hash"], reverse=True)
    chosen: list[Json] = []
    seen = set()
    while len(chosen) < 64 and any(strata.values()):
        for key in sorted(strata):
            while strata[key]:
                record = strata[key].pop()
                candidate = tuple(record["necklace"])
                if candidate not in seen:
                    seen.add(candidate)
                    chosen.append(record)
                    break
            if len(chosen) == 64:
                break
    return chosen


def root_roles(word: Json, anchor: int) -> tuple[Json, dict[int, list[str]]]:
    lower, upper = 2 ** (anchor.bit_length() - 1), 2 ** anchor.bit_length()
    residue, modulus = word["e"], word["Q"]
    first_index = max(0, -((residue - lower) // modulus))
    last_index = (upper - 1 - residue) // modulus
    count = max(0, last_index - first_index + 1)
    nearest = None
    roles = {residue: ["least"]}
    if count:
        anchor_index = (anchor - residue) // modulus
        indices = {max(first_index, min(last_index, index)) for index in (anchor_index, anchor_index + 1)}
        nearest = min((residue + modulus * index for index in indices), key=lambda root: (abs(root - anchor), root))
        roles.setdefault(nearest, []).append("matched")
    return {
        "lower_inclusive": lower,
        "upper_exclusive": upper,
        "count": count,
        "nearest_root": nearest,
    }, roles


def validate_variant(variant: Json, selection: Json, counts: Counter[str]) -> None:
    record, anchor = variant["word"], selection["observed_start"]
    word = validate_word(record)
    expected_bin, expected_roles = root_roles(word, anchor)
    require(variant["entry_bin"] == expected_bin, "matched entrance selection mismatch")
    actual_roles = {}
    for path in variant["integer_paths"]:
        root = path["metrics"]["start"]
        require(root not in actual_roles, "duplicate computed integer root")
        actual_roles[root] = path["roles"]
        validate_trace(path["metrics"], record["gaps"], word, integer=True)
        counts["integer_paths"] += 1
        counts["integer_transitions"] += len(record["gaps"])
    require(actual_roles == expected_roles, "least/matched root roles mismatch")
    validate_trace(variant["rational"], record["gaps"], word, integer=False)
    counts["rational_profiles"] += 1
    counts["rational_transitions"] += len(record["gaps"])
    counts["experimental_words"] += 1


def validate_group(group: Json, selection: Json, panel_index: int, counts: Counter[str]) -> None:
    require(group["schema_version"] == 1 and group["protocol"] == PROTOCOL, "group schema mismatch")
    require(group["group_index"] == panel_index, "group order mismatch")
    require(group["selection"] == selection, "saved source selection mismatch")
    variants = group["variants"]
    require(1 <= len(variants) <= 8, "word count outside protocol")
    require(variants[0]["kind"] == "baseline" and variants[0]["match_depth"] == 0, "missing baseline")
    require(variants[0]["word"]["gaps"] == selection["necklace"], "baseline is not original necklace")
    seen = set()
    for index, variant in enumerate(variants):
        require(variant["variant_id"] == index, "variant index mismatch")
        candidate = tuple(variant["word"]["gaps"])
        require(candidate not in seen, "rotational duplicate variant")
        seen.add(candidate)
        if index:
            depth = variant["match_depth"]
            require(variant["kind"] == "surrogate" and depth in (2, 3), "invalid surrogate type")
            require(
                cyclic_counts(list(candidate), depth) == cyclic_counts(selection["source_gaps"], depth),
                "surrogate changed required factor multiset",
            )
        validate_variant(variant, selection, counts)
    for depth, quota in ((2, 4), (3, 3)):
        report = group["generation"][str(depth)]
        accepted = sum(variant["match_depth"] == depth for variant in variants)
        require(accepted == report["accepted"] <= quota, "surrogate quota mismatch")
        require(accepted <= report["attempts"] <= 256, "attempt budget mismatch")
        require(
            accepted == quota or report["attempts"] == 256, "surrogate phase stopped before quota or attempt ceiling"
        )
        require(report["duplicates"] == report["attempts"] - accepted, "duplicate accounting mismatch")
        require(report["no_alternatives_found"] == (accepted == 0), "finite-null marker mismatch")
        require(report["quota"] == quota, "recorded quota mismatch")
        require(
            report["rng_seed"]
            == int(hashlib.sha256(f"20260930:{selection['source_group_index']}:{depth}".encode()).hexdigest(), 16),
            "surrogate RNG seed mismatch",
        )
        counts["euler_attempts"] += report["attempts"]
    require(
        [variant["match_depth"] for variant in variants] == sorted(variant["match_depth"] for variant in variants),
        "surrogate stage order changed",
    )
    counts["groups"] += 1


def role(variant: Json, name: str) -> Json | None:
    choices = [path["metrics"] for path in variant["integer_paths"] if name in path["roles"]]
    require(len(choices) <= 1, "duplicate path role")
    return choices[0] if choices else None


def differences(left: Json, right: Json) -> Json:
    nu_changed = Counter(left["nu"][:-1]) != Counter(right["nu"][:-1])
    repair_changed = Counter(left["kappa"]) != Counter(right["kappa"])
    return {
        "nu_histogram_changed": nu_changed,
        "repair_histogram_changed": repair_changed,
        "trace_histogram_changed": nu_changed or repair_changed,
        "right_minus_left_H": right["surcharge_H"] - left["surcharge_H"],
        "right_minus_left_endpoint": right["endpoint_nu_start_minus_end"] - left["endpoint_nu_start_minus_end"],
        "right_minus_left_repair_sum": right["repair_sum"] - left["repair_sum"],
        "right_minus_left_effective_depth": right["same_root_tail"]["deepest_depth"]
        - left["same_root_tail"]["deepest_depth"],
        "ordered_nu_changed": left["nu"] != right["nu"],
        "ordered_repair_changed": left["kappa"] != right["kappa"],
    }


def expected_pair(baseline: Json, alternative: Json) -> Json:
    left_word, right_word = baseline["word"], alternative["word"]
    left, right = role(baseline, "matched"), role(alternative, "matched")
    depth = alternative["match_depth"]
    require(
        cyclic_counts(left_word["gaps"], depth) == cyclic_counts(right_word["gaps"], depth), "pair factors do not match"
    )
    changed_depths = [
        k
        for k in range(1, len(left_word["gaps"]) + 1)
        if len(cyclic_counts(left_word["gaps"], k)) != len(cyclic_counts(right_word["gaps"], k))
    ]
    same_run = zero_run(left_word["gaps"]) == zero_run(right_word["gaps"])
    same_runs = zero_runs(left_word["gaps"]) == zero_runs(right_word["gaps"])
    same_height = left_word["canonical_bridge"]["height"] == right_word["canonical_bridge"]["height"]
    both_odd = all(gap % 2 == 1 for gap in left_word["gaps"] + right_word["gaps"] if gap)
    rational_diff = differences(baseline["rational"], alternative["rational"])
    result: Json = {
        "baseline_variant_id": 0,
        "alternative_variant_id": alternative["variant_id"],
        "match_depth": depth,
        "declared_factors_preserved": True,
        "longer_diversity_changed": any(k > depth for k in changed_depths),
        "changed_diversity_depths": changed_depths,
        "rational": rational_diff,
        "matched_available": left is not None and right is not None,
        "same_max_cyclic_zero_run": same_run,
        "same_mechanical_height": same_height,
        "same_full_zero_run_multiset": same_runs,
        "both_all_positive_gaps_odd": both_odd,
        "strict_matched_controls": False,
        "strict_plus_height": False,
        "strict_plus_ratio": False,
        "strict_plus_height_and_ratio": False,
        "strict_plus_full_zero_runs": False,
        "max_state_ratio_at_most_9_8": None,
        "matched": None,
        "certificate_priority": None,
    }
    if left is not None and right is not None:
        ratio = Fraction(max(left["max_state"], right["max_state"]), min(left["max_state"], right["max_state"]))
        same_bits = left["max_state"].bit_length() == right["max_state"].bit_length()
        same_boundary = left["endpoint_nu_start_minus_end"] == right["endpoint_nu_start_minus_end"]
        strict = same_bits and same_boundary and same_run
        changed = differences(left, right)
        near_ratio = ratio <= Fraction(9, 8)
        result.update(
            {
                "same_max_state_bits": same_bits,
                "same_endpoint_term": same_boundary,
                "max_state_ratio": encoded(ratio),
                "max_state_ratio_at_most_9_8": near_ratio,
                "strict_matched_controls": strict,
                "strict_plus_height": strict and same_height,
                "strict_plus_ratio": strict and near_ratio,
                "strict_plus_height_and_ratio": strict and same_height and near_ratio,
                "strict_plus_full_zero_runs": strict and same_runs,
                "matched": changed,
            }
        )
        if strict and changed["trace_histogram_changed"]:
            result["certificate_priority"] = 0 if same_height else 1
        if both_odd and same_runs and same_boundary:
            require(not changed["trace_histogram_changed"], "odd-gap matched pair violates grammar null")
    if result["certificate_priority"] is None and rational_diff["trace_histogram_changed"]:
        result["certificate_priority"] = 2
    if both_odd and same_runs:
        require(not rational_diff["trace_histogram_changed"], "odd-gap rational pair violates grammar null")
    return result


def group_statistics(group: Json, counts: Counter[str]) -> list[Json]:
    variants = group["variants"]
    pairs = [expected_pair(variants[0], variant) for variant in variants[1:]]
    require(group["pairs"] == pairs, "pair comparison record mismatch")
    within = []
    for variant in variants:
        least, matched = role(variant, "least"), role(variant, "matched")
        require(least is not None, "least role missing")
        if matched is not None:
            within.append(
                {
                    "variant_id": variant["variant_id"],
                    "distinct_roots": least["start"] != matched["start"],
                    "difference": differences(least, matched),
                }
            )
    require(group["within_word"] == within, "within-word comparison mismatch")
    counts["groups_without_alternatives"] += len(variants) == 1
    counts["k2_quota_unfilled_groups"] += sum(v["match_depth"] == 2 for v in variants) < 4
    counts["k3_quota_unfilled_groups"] += sum(v["match_depth"] == 3 for v in variants) < 3
    for variant in variants:
        available = role(variant, "matched") is not None
        counts["matched_words"] += available
        counts["unmatched_words"] += not available
    for item in within:
        counts["within_word_distinct_pairs"] += item["distinct_roots"]
        counts["within_word_histogram_changes"] += (
            item["distinct_roots"] and item["difference"]["trace_histogram_changed"]
        )
    certificates = []
    for pair in pairs:
        counts["pairs"] += 1
        counts["rational_histogram_changed_pairs"] += pair["rational"]["trace_histogram_changed"]
        counts["rational_H_changed_pairs"] += pair["rational"]["right_minus_left_H"] != 0
        counts["longer_diversity_changed_pairs"] += pair["longer_diversity_changed"]
        for flag in (
            "matched_available",
            "strict_matched_controls",
            "strict_plus_height",
            "strict_plus_ratio",
            "strict_plus_height_and_ratio",
            "strict_plus_full_zero_runs",
        ):
            counts[flag + "_pairs"] += pair[flag]
            if pair["matched"] is not None:
                counts[flag + "_histogram_changes"] += pair[flag] and pair["matched"]["trace_histogram_changed"]
                counts[flag + "_H_changes"] += pair[flag] and pair["matched"]["right_minus_left_H"] != 0
        counts["same_full_zero_runs_rational_histogram_changes"] += (
            pair["same_full_zero_run_multiset"] and pair["rational"]["trace_histogram_changed"]
        )
        counts["both_all_positive_gaps_odd_pairs"] += pair["both_all_positive_gaps_odd"]
        if pair["certificate_priority"] is not None:
            rank = [
                pair["certificate_priority"],
                group["selection"]["source_group_index"],
                pair["alternative_variant_id"],
            ]
            certificates.append(
                {
                    "rank": rank,
                    "group_index": group["group_index"],
                    "selection": group["selection"],
                    "pair": pair,
                    "baseline": variants[0],
                    "alternative": variants[pair["alternative_variant_id"]],
                }
            )
    return certificates


def check_full(data_dir: Path, input_file: Path) -> Json:
    selected = source_selection(input_file)
    selection_record = json.loads((data_dir / "selected.json").read_text())
    require(
        selection_record
        == {"schema_version": 1, "protocol": PROTOCOL, "input_sha256": INPUT_SHA256, "selections": selected},
        "selected input artifact mismatch",
    )
    counts: Counter[str] = Counter({"selected_groups": len(selected)})
    candidates = []
    groups_path = data_dir / "groups.jsonl"
    with groups_path.open() as stream:
        for index, line in enumerate(stream):
            require(index < len(selected), "unselected extra group")
            group = json.loads(line)
            validate_group(group, selected[index], index, counts)
            candidates.extend(group_statistics(group, counts))
            if (index + 1) % 8 == 0:
                print(
                    json.dumps({"checker_groups_replayed": index + 1, "integer_paths": counts["integer_paths"]}),
                    flush=True,
                )
    require(counts["groups"] == len(selected) <= 64, "completed group coverage mismatch")
    for counter, limit in (
        ("experimental_words", 512),
        ("integer_paths", 1024),
        ("integer_transitions", 23552),
        ("euler_attempts", 32768),
        ("rational_profiles", 512),
    ):
        require(counts[counter] <= limit, f"resource ceiling exceeded: {counter}")
    summary = json.loads((data_dir / "summary.json").read_text())
    require(summary["status"] == "completed", "full validation requires completed data")
    differences = [
        (key, summary["counts"].get(key), counts[key])
        for key in set(counts) | set(summary["counts"])
        if summary["counts"].get(key, 0) != counts[key]
    ]
    require(Counter(summary["counts"]) == counts, f"aggregate counts differ: {differences}")
    records_hash = hashlib.sha256(groups_path.read_bytes()).hexdigest()
    require(summary["groups_sha256"] == records_hash, "group stream hash mismatch")
    require(
        summary["config"]["input_sha256"] == INPUT_SHA256 and summary["config"]["protocol"] == PROTOCOL,
        "summary provenance mismatch",
    )
    require(0 < summary["config"]["seconds"] <= 120, "wall budget mismatch")
    require(summary["config"]["memory_bytes"] == 512 * 1024**2, "memory budget mismatch")
    chosen = sorted(candidates, key=lambda item: item["rank"])[:3]
    certificate_record = json.loads((data_dir / "certificates.json").read_text())
    require(
        certificate_record == {"schema_version": 1, "protocol": PROTOCOL, "certificates": chosen},
        "certificate ranking/content mismatch",
    )
    require(summary["certificate_ranks"] == [item["rank"] for item in chosen], "certificate-rank summary mismatch")
    return {
        "status": "passed",
        "mode": "full_saved_data",
        "counts": dict(counts),
        "records_sha256": records_hash,
        "input_sha256": INPUT_SHA256,
        "generator_sha256": summary["config"]["script_sha256"],
        "certificate_ranks": [item["rank"] for item in chosen],
        "scope": (
            "Independent saved-data exact replay and selection/metric/certificate verification; "
            "no new sampling or cycle-exclusion claim."
        ),
    }


def check_certificates(path: Path) -> Json:
    content = json.loads(path.read_text())
    require(content["schema_version"] == 1 and content["protocol"] == PROTOCOL, "certificate schema mismatch")
    certificates = content["certificates"]
    require(len(certificates) <= 3, "too many certificates")
    counts: Counter[str] = Counter()
    ranks = []
    for item in certificates:
        selection = item["selection"]
        require(
            list(necklace(selection["source_gaps"])) == selection["necklace"], "certificate source necklace mismatch"
        )
        require(
            selection["observed_start"].bit_length() == selection["observed_entry_bits"],
            "certificate source scale mismatch",
        )
        integer_states(selection["observed_start"], selection["source_gaps"])
        baseline, alternative = item["baseline"], item["alternative"]
        require(baseline["kind"] == "baseline" and baseline["match_depth"] == 0, "certificate baseline type")
        require(
            alternative["kind"] == "surrogate"
            and alternative["match_depth"] in (2, 3)
            and 1 <= alternative["variant_id"] <= 7,
            "certificate surrogate type",
        )
        require(
            baseline["variant_id"] == 0 and baseline["word"]["gaps"] == selection["necklace"],
            "certificate baseline mismatch",
        )
        require(baseline["word"]["gaps"] != alternative["word"]["gaps"], "certificate repeats baseline")
        validate_variant(baseline, selection, counts)
        validate_variant(alternative, selection, counts)
        pair = expected_pair(baseline, alternative)
        require(item["pair"] == pair, "certificate pair mismatch")
        expected_rank = [pair["certificate_priority"], selection["source_group_index"], alternative["variant_id"]]
        require(item["rank"] == expected_rank and expected_rank[0] is not None, "certificate rank mismatch")
        ranks.append(expected_rank)
    require(ranks == sorted(ranks), "certificate order mismatch")
    return {
        "status": "passed",
        "mode": "standalone_certificates",
        "counts": dict(counts),
        "certificate_count": len(certificates),
        "certificate_ranks": ranks,
        "certificates_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "scope": (
            "Exact certificate replay without local research data; "
            "does not independently establish full-panel selection or global rank optimality."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--data-dir", type=Path)
    modes.add_argument("--certificates", type=Path)
    parser.add_argument("--input-file", type=Path)
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()
    require(not args.receipt.exists(), "preserve existing validation receipt")
    if args.data_dir is not None:
        require(args.input_file is not None, "full replay requires prior source input")
        result = check_full(args.data_dir, args.input_file)
    else:
        require(args.input_file is None, "standalone mode does not use a source file")
        result = check_certificates(args.certificates)
    result["checker_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    args.receipt.parent.mkdir(parents=True, exist_ok=True)
    with args.receipt.open("x") as stream:
        json.dump(result, stream, sort_keys=True, indent=2)
        stream.write("\n")
    print(json.dumps(result, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
