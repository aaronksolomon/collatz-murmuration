#!/usr/bin/env python3
"""Bounded CR08 E1 ordering/trace experiment; see the matching run.md.

This is a discovery assay on finite integer trajectories and rational controls,
not a test asserting that any supplied word is an integer cycle. Outputs are
preserved on failure or deadline, and existing output files are never replaced.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import random
import resource
import sys
import time
import traceback
from collections import Counter, defaultdict
from datetime import datetime, timezone
from fractions import Fraction
from math import gcd
from pathlib import Path
from typing import Any

Json = dict[str, Any]
INPUT_SHA256 = "febeabae5951dfe282349c14ec0cbc34d6270231cc2d56cac85cc6617b35d3d3"
MAX_GROUPS = 64
MAX_SECONDS = 120
MEMORY_BYTES = 512 * 1024 * 1024


class IdentityError(ValueError):
    """A required exact identity or frozen-protocol invariant failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise IdentityError(message)


def valuation(value: int, prime: int) -> int:
    if value <= 0:
        raise ValueError("valuation requires a strictly positive integer")
    answer = 0
    while value % prime == 0:
        value //= prime
        answer += 1
    return answer


def fraction_valuation(value: Fraction, prime: int) -> int:
    return valuation(value.numerator, prime) - valuation(value.denominator, prime)


def encode_fraction(value: Fraction) -> list[int]:
    return [value.numerator, value.denominator]


def factor_counts(gaps: list[int], depth: int) -> list[Json]:
    size = len(gaps)
    counts = Counter(tuple(gaps[(i + j) % size] for j in range(depth)) for i in range(size))
    return [{"factor": list(key), "count": count} for key, count in sorted(counts.items())]


def lex_necklace(gaps: list[int]) -> tuple[int, ...]:
    return min(tuple(gaps[j:] + gaps[:j]) for j in range(len(gaps)))


def canonical_bridge(gaps: list[int]) -> Json:
    u, z = len(gaps), sum(gaps)
    prefix = 0
    walk = []
    for j, gap in enumerate(gaps):
        walk.append(u * prefix - z * j)
        prefix += gap
    root = max(range(u), key=walk.__getitem__)
    require(walk.count(walk[root]) == 1, "nonunique coprime maximum-walk root")
    rotated = gaps[root:] + gaps[:root]
    prefix = 0
    heights = [0]
    for j, gap in enumerate(rotated, 1):
        prefix += gap
        heights.append(z * j // u - prefix)
    require(heights[-1] == 0 and min(heights) >= 0, "invalid canonical bridge")
    return {"root_rotation_index": root, "height": max(heights), "heights": heights}


def word_data(gaps: list[int]) -> Json:
    u, z = len(gaps), sum(gaps)
    require(u in (11, 23) and 0 < z < u and gcd(u, z) == 1, "ineligible word")
    require(all(isinstance(gap, int) and gap >= 0 for gap in gaps), "invalid gap")
    exponents, offsets = [0], [0]
    for gap in gaps:
        offsets.append(3 * offsets[-1] + (1 << exponents[-1]))
        exponents.append(exponents[-1] + gap + 1)
    n, rho = exponents[-1], offsets[-1]
    denominator = (1 << n) - 3**u
    require(denominator > 1, "nonpositive-excess row")
    modulus = 1 << (n + 1)
    residue = (((1 << n) - rho) * pow(3**u, -1, modulus)) % modulus
    require(0 < residue < modulus and residue % 2 == 1, "invalid cylinder root")
    constants = [b + (1 << e) for b, e in zip(offsets, exponents, strict=True)]
    return {
        "u": u,
        "z": z,
        "n": n,
        "D": denominator,
        "rho": rho,
        "e": residue,
        "Q": modulus,
        "gaps": gaps,
        "prefix_E": exponents,
        "prefix_B": offsets,
        "prefix_C": constants,
        "sensitive_indices": [j for j in range(1, u + 1) if constants[j] % 3**j == 0],
        "forced_indices": [j for j in range(1, u + 1) if constants[j] % 3**j != 0],
        "factor_counts": {str(k): factor_counts(gaps, k) for k in range(1, u + 1)},
        "factor_diversity": [len(factor_counts(gaps, k)) for k in range(1, u + 1)],
        "max_cyclic_zero_run": max_zero_run(gaps),
        "cyclic_zero_run_multiset": zero_run_multiset(gaps),
        "all_positive_gaps_odd": all(gap % 2 == 1 for gap in gaps if gap > 0),
        "canonical_bridge": canonical_bridge(gaps),
    }


def checked_tail_pins(word: Json, root: Fraction, states: list[Fraction], nu: list[int]) -> list[Json]:
    pins = []
    for j, state in enumerate(states):
        e, b, c = word["prefix_E"][j], word["prefix_B"][j], word["prefix_C"][j]
        require((1 << e) * state == 3**j * root + b, "prefix affine identity")
        if j == 0:
            continue
        if j in word["sensitive_indices"]:
            source_constant = c // 3**j
            require(nu[j] == j + fraction_valuation(root + source_constant, 3), "sensitive valuation")
            depth = nu[j] - j
            require(depth >= 0, "negative sensitive tail depth")
            modulus = 3**depth
            residue = (-source_constant) % modulus
            require((root.numerator - residue * root.denominator) % modulus == 0, "root misses tail pin")
            pins.append({"j": j, "c": source_constant, "depth": depth, "residue": residue})
        else:
            require(nu[j] == valuation(c, 3) < j, "forced valuation")
    for i, left in enumerate(pins):
        for right in pins[i + 1 :]:
            require(
                (left["residue"] - right["residue"]) % 3 ** min(left["depth"], right["depth"]) == 0,
                "incompatible same-root pins",
            )
    return pins


def exact_trace(word: Json, root: Fraction, *, integer: bool) -> Json:
    """Check every recurrence, valuation identity, tail pin and open balance."""
    gaps, size = word["gaps"], word["u"]
    states = [root]
    for gap in gaps:
        require(fraction_valuation(states[-1], 2) == 0, "state is not 2-adically odd")
        numerator = 3 * states[-1] + 1
        require(fraction_valuation(numerator, 2) == gap + 1, "incorrect exact gap")
        states.append(numerator / (1 << (gap + 1)))
    require(fraction_valuation(states[-1], 2) == 0, "endpoint is not 2-adically odd")
    require(all(state > 0 for state in states), "nonpositive state")
    require(all(gcd(state.denominator, 6) == 1 for state in states), "nonunit rational denominator")
    if integer:
        require(all(state.denominator == 1 for state in states), "nonintegral integer path")
    else:
        require(states[-1] == states[0], "rational profile does not close")
    nu = [fraction_valuation(state + 1, 3) for state in states]
    require(min(nu) >= 0, "negative ternary valuation")
    pins = checked_tail_pins(word, root, states, nu)
    kappa, surcharge, m_values = [], [], []
    for j, gap in enumerate(gaps):
        if gap == 0:
            require(nu[j + 1] == nu[j] + 1, "zero-gap valuation law")
            kappa.append(0)
            surcharge.append(0)
            m_values.append(None)
        else:
            m = valuation((1 << gap) - 1, 3)
            repair = 1 + nu[j] - min(nu[j + 1], m)
            require(repair >= 0, "negative repair")
            kappa.append(repair)
            surcharge.append(max(nu[j + 1] - m, 0))
            m_values.append(m)
    endpoint = nu[0] - nu[-1]
    require(sum(kappa) == size + endpoint + sum(surcharge), "open repair identity")
    require((states[-1] - root) * (1 << word["n"]) == word["rho"] - word["D"] * root, "closure residual identity")
    result: Json = {
        "nu": nu,
        "kappa": kappa,
        "m_at_positive_gaps": m_values,
        "surcharge_by_edge": surcharge,
        "surcharge_H": sum(surcharge),
        "repair_sum": sum(kappa),
        "endpoint_nu_start_minus_end": endpoint,
        "boundary_corrected_repair_sum": sum(kappa) - endpoint,
        "same_root_tail": {
            "pins": pins,
            "compatible": True,
            "deepest_depth": max((pin["depth"] for pin in pins), default=0),
            "informative_pin_count": sum(pin["depth"] > 0 for pin in pins),
            "unique_pins": len({(pin["depth"], pin["residue"]) for pin in pins}),
        },
        "nu_histogram": histogram(nu[:-1]),
        "kappa_histogram": histogram(kappa),
    }
    if integer:
        values = [state.numerator for state in states]
        result.update(
            {
                "states": values,
                "start": values[0],
                "end": values[-1],
                "entry_bits": values[0].bit_length(),
                "max_state": max(values),
                "max_state_bits": max(values).bit_length(),
                "min_state": min(values),
                "observed_strict_B": max(values) + 1,
                "closure_residual": (values[-1] - values[0]) << word["n"],
            }
        )
    else:
        result.update(
            {
                "states": [encode_fraction(state) for state in states],
                "start": encode_fraction(root),
                "end": encode_fraction(states[-1]),
                "max_state": encode_fraction(max(states)),
                "min_state": encode_fraction(min(states)),
                "all_states_integral": all(state.denominator == 1 for state in states),
                "closure_residual": [0, 1],
            }
        )
    return result


def atomic_json(path: Path, value: Json) -> None:
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def max_zero_run(gaps: list[int]) -> int:
    best = current = 0
    for gap in gaps + gaps:
        current = current + 1 if gap == 0 else 0
        best = max(best, current)
    return min(best, len(gaps))


def zero_run_multiset(gaps: list[int]) -> list[int]:
    positive = [j for j, gap in enumerate(gaps) if gap > 0]
    require(bool(positive), "cyclic run multiset requires a positive gap")
    return sorted((positive[(i + 1) % len(positive)] - j - 1) % len(gaps) for i, j in enumerate(positive))


def histogram(values: list[int]) -> list[Json]:
    return [{"value": value, "count": count} for value, count in sorted(Counter(values).items())]


def bit_bucket(bits: int) -> int:
    for ceiling in (20, 40, 80):
        if bits <= ceiling:
            return ceiling
    return 81


def select_sources(input_file: Path, recorder: Recorder) -> list[Json]:
    """Selection uses only previously recorded fields, not new outcomes."""
    strata: dict[tuple[int, int, int, bool], list[Json]] = defaultdict(list)
    digest = hashlib.sha256()
    with input_file.open("rb") as stream:
        for line_index, line in enumerate(stream):
            digest.update(line)
            record = json.loads(line)
            if record["kind"] != "trajectory_window":
                continue
            observed, word = record["variants"]["observed"], record["word"]
            bits = observed["entry_bits"]
            bucket = bit_bucket(bits)
            prior = bool(word["sensitive_after_odd_positive_gap_indices"])
            stratum = (word["u"], word["z"], bucket, prior)
            group_id = record["group_index"]
            candidate = {
                "source_group_index": group_id,
                "source": record["source"],
                "source_gaps": word["gaps"],
                "observed_start": observed["start"],
                "observed_entry_bits": bits,
                "prior_sensitive_after_odd": prior,
                "selection_stratum": list(stratum),
                "selection_hash": hashlib.sha256(f"E1/R0:{group_id}".encode()).hexdigest(),
                "necklace": list(lex_necklace(word["gaps"])),
            }
            strata[stratum].append(candidate)
            if line_index % 32 == 0:
                recorder.check()
    actual_hash = digest.hexdigest()
    require(actual_hash == INPUT_SHA256, "source TP/R1 input hash mismatch")
    for candidates in strata.values():
        candidates.sort(key=lambda candidate: candidate["selection_hash"])
    return round_robin_sources(strata)


def round_robin_sources(strata: dict[tuple[int, int, int, bool], list[Json]]) -> list[Json]:
    offsets = dict.fromkeys(strata, 0)
    selected: list[Json] = []
    seen: set[tuple[int, ...]] = set()
    while len(selected) < MAX_GROUPS:
        added = False
        for stratum in sorted(strata):
            candidates = strata[stratum]
            while offsets[stratum] < len(candidates):
                candidate = candidates[offsets[stratum]]
                offsets[stratum] += 1
                necklace = tuple(candidate["necklace"])
                if necklace in seen:
                    continue
                selected.append(candidate)
                seen.add(necklace)
                added = True
                break
            if len(selected) == MAX_GROUPS:
                break
        if not added:
            break
    return selected


def shuffled_euler_word(gaps: list[int], depth: int, rng: random.Random) -> list[int]:
    adjacency: dict[tuple[int, ...], list[tuple[int, ...]]] = defaultdict(list)
    size = len(gaps)
    for j in range(size):
        edge = tuple(gaps[(j + k) % size] for k in range(depth))
        adjacency[edge[:-1]].append(edge[1:])
    for vertex in sorted(adjacency):
        # Starting order is frozen independently of source rotation.
        adjacency[vertex].sort()
        rng.shuffle(adjacency[vertex])
    stack = [min(adjacency)]
    circuit: list[tuple[int, ...]] = []
    while stack:
        vertex = stack[-1]
        if adjacency[vertex]:
            stack.append(adjacency[vertex].pop())
        else:
            circuit.append(stack.pop())
    circuit.reverse()
    require(len(circuit) == size + 1 and circuit[0] == circuit[-1], "incomplete Euler tour")
    word = [vertex[0] for vertex in circuit[:-1]]
    require(factor_counts(word, depth) == factor_counts(gaps, depth), "Euler factor multiplicities changed")
    return list(lex_necklace(word))


def generate_words(selection: Json, recorder: Recorder) -> tuple[list[tuple[list[int], int]], Json]:
    baseline = selection["necklace"]
    words = [(baseline, 0)]
    seen = {tuple(baseline)}
    report: Json = {}
    for depth, quota in ((2, 4), (3, 3)):
        seed_text = f"20260930:{selection['source_group_index']}:{depth}"
        seed = int(hashlib.sha256(seed_text.encode()).hexdigest(), 16)
        rng = random.Random(seed)
        counts = {
            "attempts": 0,
            "duplicates": 0,
            "accepted": 0,
            "no_alternatives_found": True,
            "quota": quota,
            "rng_seed": seed,
        }
        report[str(depth)] = counts
        for _ in range(256):
            recorder.check()
            candidate = shuffled_euler_word(baseline, depth, rng)
            counts["attempts"] += 1
            recorder.counts["euler_attempts"] += 1
            signature = tuple(candidate)
            if signature in seen:
                counts["duplicates"] += 1
                continue
            seen.add(signature)
            counts["accepted"] += 1
            counts["no_alternatives_found"] = False
            words.append((candidate, depth))
            recorder.active["accepted_words"] = [{"gaps": word, "match_depth": k} for word, k in words]
            recorder.active["generation"] = report
            if counts["accepted"] == quota:
                break
    return words, report


def root_bin(word: Json, observed_start: int, bits: int) -> Json:
    lower, upper = 1 << (bits - 1), 1 << bits
    residue, modulus = word["e"], word["Q"]
    first_index = max(0, (lower - residue + modulus - 1) // modulus)
    last_index = (upper - 1 - residue) // modulus
    count = max(0, last_index - first_index + 1)
    nearest = None
    if count:
        quotient = (observed_start - residue) // modulus
        choices = {min(max(q, first_index), last_index) for q in (quotient, quotient + 1)}
        nearest = min((residue + modulus * q for q in choices), key=lambda root: (abs(root - observed_start), root))
        require(lower <= nearest < upper, "nearest root misses bit bin")
    return {"lower_inclusive": lower, "upper_exclusive": upper, "count": count, "nearest_root": nearest}


def make_variant(gaps: list[int], depth: int, index: int, selection: Json, recorder: Recorder) -> Json:
    recorder.check()
    word = word_data(gaps)
    entry = root_bin(word, selection["observed_start"], selection["observed_entry_bits"])
    roots: dict[int, list[str]] = {word["e"]: ["least"]}
    if entry["nearest_root"] is not None:
        roots.setdefault(entry["nearest_root"], []).append("matched")
    paths = []
    for root, roles in roots.items():
        recorder.check()
        paths.append({"roles": roles, "metrics": exact_trace(word, Fraction(root), integer=True)})
        recorder.counts["integer_paths"] += 1
        recorder.counts["integer_transitions"] += word["u"]
    rational = exact_trace(word, Fraction(word["rho"], word["D"]), integer=False)
    recorder.counts["rational_profiles"] += 1
    recorder.counts["rational_transitions"] += word["u"]
    recorder.counts["experimental_words"] += 1
    return {
        "variant_id": index,
        "kind": "baseline" if index == 0 else "surrogate",
        "match_depth": depth,
        "word": word,
        "entry_bin": entry,
        "integer_paths": paths,
        "rational": rational,
    }


def role_metrics(variant: Json, role: str) -> Json | None:
    return next((path["metrics"] for path in variant["integer_paths"] if role in path["roles"]), None)


def trace_difference(left: Json, right: Json) -> Json:
    return {
        "nu_histogram_changed": left["nu_histogram"] != right["nu_histogram"],
        "repair_histogram_changed": left["kappa_histogram"] != right["kappa_histogram"],
        "trace_histogram_changed": (
            left["nu_histogram"] != right["nu_histogram"] or left["kappa_histogram"] != right["kappa_histogram"]
        ),
        "right_minus_left_H": right["surcharge_H"] - left["surcharge_H"],
        "right_minus_left_endpoint": right["endpoint_nu_start_minus_end"] - left["endpoint_nu_start_minus_end"],
        "right_minus_left_repair_sum": right["repair_sum"] - left["repair_sum"],
        "right_minus_left_effective_depth": right["same_root_tail"]["deepest_depth"]
        - left["same_root_tail"]["deepest_depth"],
        "ordered_nu_changed": left["nu"] != right["nu"],
        "ordered_repair_changed": left["kappa"] != right["kappa"],
    }


def compare_variants(baseline: Json, alternative: Json) -> Json:
    left_word, right_word = baseline["word"], alternative["word"]
    depth = alternative["match_depth"]
    require(
        left_word["factor_counts"][str(depth)] == right_word["factor_counts"][str(depth)], "declared factors differ"
    )
    require(left_word["factor_counts"]["2"] == right_word["factor_counts"]["2"], "bigram mismatch")
    rational_diff = trace_difference(baseline["rational"], alternative["rational"])
    left, right = role_metrics(baseline, "matched"), role_metrics(alternative, "matched")
    same_zero = left_word["max_cyclic_zero_run"] == right_word["max_cyclic_zero_run"]
    same_runs = left_word["cyclic_zero_run_multiset"] == right_word["cyclic_zero_run_multiset"]
    same_height = left_word["canonical_bridge"]["height"] == right_word["canonical_bridge"]["height"]
    pair: Json = {
        "baseline_variant_id": 0,
        "alternative_variant_id": alternative["variant_id"],
        "match_depth": depth,
        "declared_factors_preserved": True,
        "longer_diversity_changed": any(
            left_word["factor_diversity"][k - 1] != right_word["factor_diversity"][k - 1]
            for k in range(depth + 1, left_word["u"] + 1)
        ),
        "changed_diversity_depths": [
            k
            for k in range(1, left_word["u"] + 1)
            if left_word["factor_diversity"][k - 1] != right_word["factor_diversity"][k - 1]
        ],
        "rational": rational_diff,
        "matched_available": left is not None and right is not None,
        "same_max_cyclic_zero_run": same_zero,
        "same_mechanical_height": same_height,
        "same_full_zero_run_multiset": same_runs,
        "both_all_positive_gaps_odd": left_word["all_positive_gaps_odd"] and right_word["all_positive_gaps_odd"],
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
        same_bits = left["max_state_bits"] == right["max_state_bits"]
        same_boundary = left["endpoint_nu_start_minus_end"] == right["endpoint_nu_start_minus_end"]
        ratio = Fraction(max(left["max_state"], right["max_state"]), min(left["max_state"], right["max_state"]))
        near_ratio = ratio <= Fraction(9, 8)
        strict = same_bits and same_boundary and same_zero
        difference = trace_difference(left, right)
        pair.update(
            {
                "same_max_state_bits": same_bits,
                "same_endpoint_term": same_boundary,
                "max_state_ratio": encode_fraction(ratio),
                "max_state_ratio_at_most_9_8": near_ratio,
                "strict_matched_controls": strict,
                "strict_plus_height": strict and same_height,
                "strict_plus_ratio": strict and near_ratio,
                "strict_plus_height_and_ratio": strict and same_height and near_ratio,
                "strict_plus_full_zero_runs": strict and same_runs,
                "matched": difference,
            }
        )
        if strict and difference["trace_histogram_changed"]:
            pair["certificate_priority"] = 0 if same_height else 1
    if pair["certificate_priority"] is None and rational_diff["trace_histogram_changed"]:
        pair["certificate_priority"] = 2
    return pair


class Recorder:
    def __init__(self, output_dir: Path, seconds: int, input_file: Path, memory_guard: Json) -> None:
        output_dir.mkdir(parents=True, exist_ok=True)
        for name in (
            "groups.jsonl",
            "selected.json",
            "summary.json",
            "status.json",
            "certificates.json",
            "failure.json",
            "partial-group.json",
        ):
            require(not (output_dir / name).exists(), f"preserving existing output {name}")
        self.output_dir = output_dir
        self.stream = (output_dir / "groups.jsonl").open("x", encoding="utf-8")
        self.started = time.monotonic()
        self.last_progress = self.started
        self.seconds = seconds
        self.counts: Counter[str] = Counter()
        self.active: Json = {"phase": "source_selection"}
        self.certificates: list[tuple[tuple[int, int, int], Json]] = []
        self.config = {
            "protocol": "E1/R0",
            "schema_version": 1,
            "seconds": seconds,
            "input_file": str(input_file),
            "input_sha256": INPUT_SHA256,
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "started_utc": utc_now(),
            "python": sys.version,
            "memory_bytes": MEMORY_BYTES,
            "memory_guard": memory_guard,
        }
        self.checkpoint("running")

    def check(self) -> None:
        now = time.monotonic()
        if now - self.started >= self.seconds:
            raise TimeoutError("E1/R0 wall budget reached")
        peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        peak_bytes = int(peak if sys.platform == "darwin" else peak * 1024)
        if peak_bytes > MEMORY_BYTES:
            raise MemoryError("E1/R0 observed resident-memory ceiling reached")
        if now - self.last_progress >= 2:
            self.checkpoint("running")

    def snapshot(self, status: str) -> Json:
        return {
            "status": status,
            "updated_utc": utc_now(),
            "elapsed_seconds": round(time.monotonic() - self.started, 6),
            "counts": dict(self.counts),
            "active_context": self.active,
            "config": self.config,
        }

    def checkpoint(self, status: str) -> None:
        self.stream.flush()
        snapshot = self.snapshot(status)
        atomic_json(self.output_dir / "status.json", snapshot)
        print(json.dumps({key: snapshot[key] for key in ("status", "elapsed_seconds", "counts")}), flush=True)
        self.last_progress = time.monotonic()

    def record_group(self, group: Json) -> None:
        self.stream.write(json.dumps(group, sort_keys=True, separators=(",", ":")) + "\n")
        self.stream.flush()
        self.counts["groups"] += 1
        self.counts["groups_without_alternatives"] += len(group["variants"]) == 1
        self.counts["k2_quota_unfilled_groups"] += group["generation"]["2"]["accepted"] < 4
        self.counts["k3_quota_unfilled_groups"] += group["generation"]["3"]["accepted"] < 3
        for variant in group["variants"]:
            self.counts["matched_words"] += variant["entry_bin"]["count"] > 0
            self.counts["unmatched_words"] += variant["entry_bin"]["count"] == 0
        for within in group["within_word"]:
            self.counts["within_word_distinct_pairs"] += within["distinct_roots"]
            self.counts["within_word_histogram_changes"] += (
                within["distinct_roots"] and within["difference"]["trace_histogram_changed"]
            )
        for pair in group["pairs"]:
            self.counts["pairs"] += 1
            self.counts["rational_histogram_changed_pairs"] += pair["rational"]["trace_histogram_changed"]
            self.counts["longer_diversity_changed_pairs"] += pair["longer_diversity_changed"]
            for flag in (
                "matched_available",
                "strict_matched_controls",
                "strict_plus_height",
                "strict_plus_ratio",
                "strict_plus_height_and_ratio",
                "strict_plus_full_zero_runs",
            ):
                self.counts[flag + "_pairs"] += pair[flag]
                if pair["matched"] is not None:
                    self.counts[flag + "_histogram_changes"] += (
                        pair[flag] and pair["matched"]["trace_histogram_changed"]
                    )
                    self.counts[flag + "_H_changes"] += pair[flag] and pair["matched"]["right_minus_left_H"] != 0
            self.counts["rational_H_changed_pairs"] += pair["rational"]["right_minus_left_H"] != 0
            self.counts["same_full_zero_runs_rational_histogram_changes"] += (
                pair["same_full_zero_run_multiset"] and pair["rational"]["trace_histogram_changed"]
            )
            self.counts["both_all_positive_gaps_odd_pairs"] += pair["both_all_positive_gaps_odd"]
            priority = pair["certificate_priority"]
            if priority is not None:
                rank = (priority, group["selection"]["source_group_index"], pair["alternative_variant_id"])
                certificate = {
                    "rank": list(rank),
                    "group_index": group["group_index"],
                    "selection": group["selection"],
                    "pair": pair,
                    "baseline": group["variants"][0],
                    "alternative": group["variants"][pair["alternative_variant_id"]],
                }
                self.certificates.append((rank, certificate))
                self.certificates.sort(key=lambda item: item[0])
                self.certificates = self.certificates[:3]
        self.checkpoint("running")

    def finish(self, status: str, error: str | None = None) -> None:
        self.checkpoint(status)
        summary = self.snapshot(status)
        summary["certificate_ranks"] = [list(rank) for rank, _ in self.certificates]
        summary["groups_sha256"] = hashlib.sha256((self.output_dir / "groups.jsonl").read_bytes()).hexdigest()
        summary["scope"] = "Discovery assay only; no forced cycle traces or new exclusion certified."
        if error is not None:
            summary["error"] = error
            atomic_json(self.output_dir / "failure.json", {"error": error, "active_context": self.active})
            atomic_json(self.output_dir / "partial-group.json", self.active)
        atomic_json(self.output_dir / "summary.json", summary)
        atomic_json(
            self.output_dir / "certificates.json",
            {
                "schema_version": 1,
                "protocol": "E1/R0",
                "certificates": [certificate for _, certificate in self.certificates],
            },
        )
        self.stream.close()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-file", required=True, type=Path)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--seconds", type=int, default=120)
    args = parser.parse_args()
    if not 1 <= args.seconds <= MAX_SECONDS:
        parser.error("--seconds must be between 1 and 120")
    memory_guard: Json = {"observed_rss_ceiling": MEMORY_BYTES, "rlimit_data_applied": False}
    _, hard = resource.getrlimit(resource.RLIMIT_DATA)
    try:
        resource.setrlimit(
            resource.RLIMIT_DATA, (min(MEMORY_BYTES, hard) if hard != resource.RLIM_INFINITY else MEMORY_BYTES, hard)
        )
        memory_guard["rlimit_data_applied"] = True
    except (ValueError, OSError) as error:
        memory_guard["os_limit_warning"] = f"{type(error).__name__}: {error}"
        print(f"OS data limit unavailable; retaining observed RSS guard: {error}", file=sys.stderr, flush=True)
    recorder = Recorder(args.output_dir, args.seconds, args.input_file, memory_guard)
    try:
        selected = select_sources(args.input_file, recorder)
        atomic_json(
            args.output_dir / "selected.json",
            {"schema_version": 1, "protocol": "E1/R0", "input_sha256": INPUT_SHA256, "selections": selected},
        )
        recorder.counts["selected_groups"] = len(selected)
        for group_index, selection in enumerate(selected):
            recorder.check()
            recorder.active = {"phase": "generation", "group_index": group_index, "selection": selection}
            words, generation = generate_words(selection, recorder)
            group: Json = {
                "schema_version": 1,
                "protocol": "E1/R0",
                "group_index": group_index,
                "selection": selection,
                "generation": generation,
                "variants": [],
                "pairs": [],
                "within_word": [],
            }
            recorder.active = group
            for variant_index, (gaps, depth) in enumerate(words):
                variant = make_variant(gaps, depth, variant_index, selection, recorder)
                group["variants"].append(variant)
                least, matched = role_metrics(variant, "least"), role_metrics(variant, "matched")
                require(least is not None, "least path is missing")
                if matched is not None:
                    group["within_word"].append(
                        {
                            "variant_id": variant_index,
                            "distinct_roots": least["start"] != matched["start"],
                            "difference": trace_difference(least, matched),
                        }
                    )
                if variant_index:
                    group["pairs"].append(compare_variants(group["variants"][0], variant))
            recorder.record_group(group)
        require(
            recorder.counts["groups"] <= 64
            and recorder.counts["experimental_words"] <= 512
            and recorder.counts["integer_paths"] <= 1024
            and recorder.counts["integer_transitions"] <= 23552
            and recorder.counts["euler_attempts"] <= 32768,
            "protocol resource counts exceeded",
        )
        recorder.active = {"phase": "terminal"}
        recorder.finish("completed")
        return 0
    except (TimeoutError, KeyboardInterrupt) as error:
        recorder.finish("partial", f"{type(error).__name__}: {error}")
        return 2
    except Exception as error:
        recorder.finish("failed", f"{type(error).__name__}: {error}")
        traceback.print_exc()
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
