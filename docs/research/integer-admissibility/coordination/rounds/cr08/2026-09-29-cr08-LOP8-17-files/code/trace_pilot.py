#!/usr/bin/env python3
"""Bounded CR08 open-trajectory trace pilot; exact integer arithmetic only.

Root-owned run.md supplies authorization and scientific preregistration. This
script does not assert that an open trajectory, a legal bridge, or a cylinder
lift is a cycle. Bridge canonicalization changes only the reported bridge
coordinates: every trajectory metric keeps its chronological starting state.

Outputs are attempts.jsonl (including rejected/incomplete windows),
word-groups.jsonl (retained words, their controls, and an adversarial control),
status.json (atomic checkpoint), and summary.json (terminal, possibly partial).
An identity error stops execution and additionally writes failure.json. Existing
outputs are never overwritten on startup. The default and maximum wall budget
are 90 seconds; a time-limited partial run exits 2, a failed run exits 1.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import random
import sys
import time
import traceback
from collections import Counter
from datetime import datetime, timezone
from math import gcd
from pathlib import Path
from typing import Any, TextIO

RNG_SEED = 20260929
SEED_BITS = (20, 40, 80)
SEEDS_PER_COHORT = 128
MAX_STEPS = 64
WINDOW_LENGTHS = (11, 23)
WINDOW_STRIDE = 8
MAX_GROUPS = 9999
MAX_SECONDS = 90
Json = dict[str, Any]


class IdentityError(ValueError):
    """An exact mathematical or data-consistency identity failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise IdentityError(message)


def valuation(value: int, prime: int) -> int:
    if value <= 0 or prime < 2:
        raise ValueError("valuation requires a positive integer and prime >= 2")
    result = 0
    while value % prime == 0:
        value //= prime
        result += 1
    return result


def odd_step(start: int) -> tuple[int, int]:
    require(start > 0 and start % 2 == 1, f"invalid odd state {start}")
    value = 3 * start + 1
    exponent = (value & -value).bit_length() - 1
    require(exponent >= 1, "odd accelerated step has no mandatory halving")
    return value >> exponent, exponent - 1


def sampled_path(start: int) -> tuple[list[int], list[int]]:
    states = [start]
    gaps: list[int] = []
    for _ in range(MAX_STEPS):
        if states[-1] == 1:
            break
        state, gap = odd_step(states[-1])
        states.append(state)
        gaps.append(gap)
    return states, gaps


def path_for_word(start: int, gaps: list[int]) -> list[int]:
    states = [start]
    for index, expected in enumerate(gaps):
        state, actual = odd_step(states[-1])
        require(
            actual == expected,
            f"word mismatch at {index}: start={start}, {actual=} != {expected=}",
        )
        states.append(state)
    return states


def bridge_coordinates(gaps: list[int]) -> Json:
    """Rotate the word at max(u*prefix_gap_sum-z*j), never the actual path."""
    u, z = len(gaps), sum(gaps)
    centered = [0]
    prefix = 0
    for index, gap in enumerate(gaps):
        prefix += gap
        centered.append(u * prefix - z * (index + 1))
    require(centered[-1] == 0, "centered walk does not close")
    peak = max(centered[:-1])
    roots = [j for j, value in enumerate(centered[:-1]) if value == peak]
    require(len(roots) == 1, "coprime word lacks a unique maximum-walk root")
    root = roots[0]
    rotated = gaps[root:] + gaps[:root]
    heights = [0]
    prefix = 0
    for j, gap in enumerate(rotated, 1):
        prefix += gap
        heights.append(z * j // u - prefix)
    require(min(heights) >= 0 and heights[-1] == 0, "illegal canonical heights")
    for j, gap in enumerate(rotated):
        a = z * (j + 1) // u - z * j // u
        require(
            heights[j + 1] <= heights[j] + a and gap == a + heights[j] - heights[j + 1],
            "canonical bridge gap identity failed",
        )
    return {
        "root_rotation_index": root,
        "height": max(heights),
        "heights": heights,
        "trajectory_rotated": False,
    }


def word_data(gaps: list[int]) -> Json:
    u, z = len(gaps), sum(gaps)
    require(u > 0 and 0 < z < u and gcd(u, z) == 1, "ineligible row")
    require(all(gap >= 0 for gap in gaps), "negative gap")
    exponents, offsets = [0], [0]
    for gap in gaps:
        offsets.append(3 * offsets[-1] + (1 << exponents[-1]))
        exponents.append(exponents[-1] + gap + 1)
    n, rho = exponents[-1], offsets[-1]
    denominator = (1 << n) - 3**u
    require(denominator > 1, "nonpositive-excess row")
    modulus = 1 << (n + 1)
    residue = (((1 << n) - rho) * pow(3**u, -1, modulus)) % modulus
    require(0 < residue < modulus and residue % 2 == 1, "bad cylinder residue")
    constants = [offset + (1 << exponent) for exponent, offset in zip(exponents, offsets)]
    sensitive = [j for j in range(1, u + 1) if constants[j] % 3**j == 0]
    odd_positive = [j for j, gap in enumerate(gaps) if gap > 0 and gap % 2 == 1]
    sensitive_after = [j for j in sensitive if any(t < j for t in odd_positive)]
    return {
        "u": u,
        "z": z,
        "n": n,
        "gaps": gaps,
        "D": denominator,
        "rho": rho,
        "Q": modulus,
        "e": residue,
        "prefix_E": exponents,
        "prefix_B": offsets,
        "prefix_C": constants,
        "sensitive_indices": sensitive,
        "sensitive_after_odd_positive_gap_indices": sensitive_after,
        "odd_positive_gap_indices": odd_positive,
        "canonical_bridge": bridge_coordinates(gaps),
    }


def tail_pin(word: Json, j: int, depth: int) -> Json:
    require(j >= 1 and j in word["sensitive_indices"], "tail pin site is not sensitive")
    require(depth >= 0, "negative tail depth")
    constant = word["prefix_C"][j] // 3**j
    return {"j": j, "c": constant, "depth": depth, "residue": (-constant) % 3**depth}


def tail_pin_summary(pins: list[Json]) -> Json:
    deduplicated: dict[tuple[int, int], Json] = {}
    for pin in pins:
        key = (pin["depth"], pin["residue"])
        entry = deduplicated.setdefault(key, {"depth": key[0], "residue": key[1], "indices": []})
        entry["indices"].append(pin["j"])
    unique = list(deduplicated.values())
    return {
        "pin_count": len(pins),
        "informative_pin_count": sum(pin["depth"] > 0 for pin in pins),
        "depth_sum": sum(pin["depth"] for pin in pins),
        "deepest_depth": max((pin["depth"] for pin in pins), default=0),
        "deduplicated_pin_count": len(unique),
        "deduplicated_informative_pin_count": sum(pin["depth"] > 0 for pin in unique),
        "deduplicated_depth_sum": sum(pin["depth"] for pin in unique),
        "deduplicated_pins": unique,
    }


def tail_pin_conflicts(pins: list[Json]) -> list[Json]:
    conflicts = []
    for left_index, left in enumerate(pins):
        for right in pins[left_index + 1 :]:
            depth = min(left["depth"], right["depth"])
            modulus = 3**depth
            left_residue, right_residue = left["residue"] % modulus, right["residue"] % modulus
            if left_residue != right_residue:
                conflicts.append(
                    {
                        "left_j": left["j"],
                        "right_j": right["j"],
                        "common_depth": depth,
                        "common_modulus": modulus,
                        "left_residue_mod_common": left_residue,
                        "right_residue_mod_common": right_residue,
                    }
                )
    return conflicts


def actual_tail_diagnostic(word: Json, start: int, nu: list[int]) -> Json:
    pins = [tail_pin(word, j, nu[j] - j) for j in word["sensitive_indices"]]
    for pin in pins:
        require((start - pin["residue"]) % 3 ** pin["depth"] == 0, "actual root misses tail ball")
    require(not tail_pin_conflicts(pins), "actual same-root tail balls are incompatible")
    return {"pins": pins, "compatible": True, **tail_pin_summary(pins)}


def synthetic_tail_envelope(word: Json, variants: dict[str, Json]) -> Json:
    """Combine marginal observed depths as a deliberately unforced control."""
    pins = []
    for j in word["sensitive_indices"]:
        depth = max(metrics["nu"][j] - j for metrics in variants.values())
        pins.append(
            {
                **tail_pin(word, j, depth),
                "attaining_variants": [label for label, metrics in variants.items() if metrics["nu"][j] - j == depth],
            }
        )
    conflicts = tail_pin_conflicts(pins)
    first = None
    if conflicts:
        by_site = {pin["j"]: pin for pin in pins}
        first = {
            **conflicts[0],
            "left_pin": by_site[conflicts[0]["left_j"]],
            "right_pin": by_site[conflicts[0]["right_j"]],
        }
    return {
        "label": "synthetic-envelope-not-forced",
        "constituent_roots": {label: metrics["start"] for label, metrics in variants.items()},
        "pins": pins,
        "envelope_compatible": not conflicts,
        "incompatible_pair_count": len(conflicts),
        "incompatible_pairs": conflicts,
        "first_incompatible_pair": first,
        **tail_pin_summary(pins),
    }


def path_metrics(word: Json, start: int, *, include_states: bool = False) -> Json:
    gaps = word["gaps"]
    states = path_for_word(start, gaps)
    nu = [valuation(state + 1, 3) for state in states]
    sensitive = set(word["sensitive_indices"])
    u, n, rho = word["u"], word["n"], word["rho"]
    require(start % word["Q"] == word["e"], "root is outside exact cylinder")
    for j, state in enumerate(states):
        power = 3**j
        exponent, offset, constant = (word["prefix_E"][j], word["prefix_B"][j], word["prefix_C"][j])
        require((state << exponent) == power * start + offset, f"affine identity at {j}")
        require(
            ((state + 1) << exponent) == power * start + constant,
            f"affine valuation identity at {j}",
        )
        if j == 0:
            continue
        if j in sensitive:
            expected = j + valuation(start + constant // power, 3)
        else:
            expected = valuation(constant, 3)
            require(expected < j, f"forced valuation lacks strict bound at {j}")
        require(nu[j] == expected, f"root-sensitivity identity at {j}")

    kappa = [0] * u
    surcharges = [0] * u
    m_values: list[int | None] = [None] * u
    forced_repairs, sensitive_repairs = [], []
    clipped_sensitive_targets = []
    for t, gap in enumerate(gaps):
        if gap == 0:
            require(nu[t + 1] == nu[t] + 1, f"zero-gap valuation law at {t}")
            continue
        m = valuation((1 << gap) - 1, 3)
        m_values[t] = m
        kappa[t] = 1 + nu[t] - min(nu[t + 1], m)
        surcharges[t] = max(nu[t + 1] - m, 0)
        require(kappa[t] >= 0, f"negative local repair at {t}")
        require(
            kappa[t] == 1 + nu[t] - nu[t + 1] + surcharges[t],
            f"local repair identity at {t}",
        )
        source_sensitive = t == 0 or t in sensitive
        target_sensitive = t + 1 in sensitive
        # A sensitive target has nu[t+1] >= t+1. Clipping at m <= t+1
        # therefore makes its contribution fixed, despite root sensitivity.
        clipped = target_sensitive and m <= t + 1
        if clipped:
            clipped_sensitive_targets.append(t)
        if source_sensitive or (target_sensitive and not clipped):
            sensitive_repairs.append(t)
        else:
            forced_repairs.append(t)
    endpoint = nu[0] - nu[-1]
    repair_sum, surcharge_sum = sum(kappa), sum(surcharges)
    require(repair_sum == u + endpoint + surcharge_sum, "open repair telescoping law")
    residual = (states[-1] - states[0]) << n
    closure_rhs = rho - word["D"] * start
    require(residual == closure_rhs, "closure-defect identity")
    result: Json = {
        "start": start,
        "end": states[-1],
        "max_state": max(states),
        "observed_strict_B": max(states) + 1,
        "min_state": min(states),
        "unique_states_including_endpoint": len(set(states)),
        "unique_preterminal_states": len(set(states[:-1])),
        "entry_bits": start.bit_length(),
        "closure_residual": residual,
        "closure_rhs": closure_rhs,
        "nu": nu,
        "m_at_positive_gaps": m_values,
        "kappa": kappa,
        "repair_sum": repair_sum,
        "surcharge_by_edge": surcharges,
        "surcharge_H": surcharge_sum,
        "endpoint_nu_start_minus_end": endpoint,
        "forced_repair_indices": forced_repairs,
        "potentially_sensitive_repair_indices": sensitive_repairs,
        "clipped_sensitive_target_repair_indices": clipped_sensitive_targets,
        "forced_repair_sum": sum(kappa[t] for t in forced_repairs),
        "potentially_sensitive_repair_sum": sum(kappa[t] for t in sensitive_repairs),
        "same_root_tail": actual_tail_diagnostic(word, start, nu),
    }
    require(
        result["forced_repair_sum"] + result["potentially_sensitive_repair_sum"] == repair_sum,
        "repair partition identity",
    )
    if include_states:
        result["states"] = states
    return result


def entry_bin(word: Json, bits: int) -> Json:
    lower, upper = 1 << (bits - 1), 1 << bits
    residue, modulus = word["e"], word["Q"]
    first_multiplier = max(0, (lower - residue + modulus - 1) // modulus)
    first = residue + first_multiplier * modulus
    count = 0 if first >= upper else (upper - 1 - first) // modulus + 1
    if count:
        require(lower <= first < upper, "bad first entry-bin root")
        require(first + count * modulus >= upper, "entry-bin count too small")
        require(first + (count - 1) * modulus < upper, "entry-bin count too large")
    return {"count": count, "least_root": first if count else None}


def compare_lifts(word: Json, left: Json, right: Json) -> Json:
    differences = [b - a for a, b in zip(left["kappa"], right["kappa"])]
    changed = [t for t, value in enumerate(differences) if value]
    after = [t for t in changed if any(j < t for j in word["odd_positive_gap_indices"])]
    # A forced repair really is constant across the cylinder, not merely
    # observed to agree for the sampled roots.
    for t in left["forced_repair_indices"]:
        require(differences[t] == 0, f"a declared forced repair changed at {t}")
    return {
        "left_start": left["start"],
        "right_start": right["start"],
        "right_minus_left_kappa": differences,
        "changed_repair_indices": changed,
        "changed_after_prior_odd_positive_gap_indices": after,
        "right_minus_left_repair_sum": right["repair_sum"] - left["repair_sum"],
        "right_minus_left_surcharge_H": right["surcharge_H"] - left["surcharge_H"],
        "right_minus_left_endpoint": (right["endpoint_nu_start_minus_end"] - left["endpoint_nu_start_minus_end"]),
    }


def trajectory_group(source: Json, observed_states: list[int], gaps: list[int], rng: random.Random) -> Json:
    word = word_data(gaps)
    observed = path_metrics(word, observed_states[0])
    require(observed["end"] == observed_states[-1], "observed-window endpoint mismatch")
    require(path_for_word(observed_states[0], gaps) == observed_states, "observed-window path mismatch")
    least = path_metrics(word, word["e"])
    next_lift = path_metrics(word, word["e"] + word["Q"])
    shuffled_gaps = gaps.copy()
    rng.shuffle(shuffled_gaps)
    shuffled_word = word_data(shuffled_gaps)
    require(sorted(shuffled_gaps) == sorted(gaps), "shuffle changed gap multiset")
    shuffled_least = path_metrics(shuffled_word, shuffled_word["e"])
    shuffled_next = path_metrics(shuffled_word, shuffled_word["e"] + shuffled_word["Q"])
    variants = {
        "observed": {"word": "original", **observed},
        "least_lift": {"word": "original", **least},
        "next_lift": {"word": "original", **next_lift},
        "shuffled_least_lift": {"word": "shuffled", **shuffled_least},
        "shuffled_next_lift": {"word": "shuffled", **shuffled_next},
    }
    bits = observed["entry_bits"]
    original_bin, shuffled_bin = entry_bin(word, bits), entry_bin(shuffled_word, bits)
    require(original_bin["count"] > 0, "observed root missing from its entry bin")
    if shuffled_bin["count"]:
        matched_root = shuffled_bin["least_root"]
        if matched_root == shuffled_least["start"]:
            matched_label = "shuffled_least_lift"
        elif matched_root == shuffled_next["start"]:
            matched_label = "shuffled_next_lift"
        else:
            matched_label = "shuffled_entry_bin_least"
            variants[matched_label] = {"word": "shuffled", **path_metrics(shuffled_word, matched_root)}
        shuffled_bin["metrics_variant"] = matched_label
        require(variants[matched_label]["entry_bits"] == bits, "entry-bin scale mismatch")
    return {
        "kind": "trajectory_window",
        "source": source,
        "word": word,
        "shuffled_word": shuffled_word,
        "shuffle_changed_word": shuffled_gaps != gaps,
        "entry_bin": {
            "bits": bits,
            "lower_inclusive": 1 << (bits - 1),
            "upper_exclusive": 1 << bits,
            "original": original_bin,
            "shuffled": shuffled_bin,
            "matching_policy": "same bit-length bin, not a uniform paired-root sample",
        },
        "variants": variants,
        "synthetic_tail_envelope": synthetic_tail_envelope(
            word, {"observed": observed, "least_lift": least, "next_lift": next_lift}
        ),
        "pairs": {
            "observed_to_least": compare_lifts(word, observed, least),
            "least_to_next": compare_lifts(word, least, next_lift),
            "shuffled_least_to_next": compare_lifts(shuffled_word, shuffled_least, shuffled_next),
        },
    }


def adversarial_group() -> Json:
    gaps = [3, 4, 1] + [0] * 8
    word = word_data(gaps)
    require(word["prefix_C"][2] == 9 * 59, "adversarial prefix constant changed")
    require(2 in word["sensitive_after_odd_positive_gap_indices"], "late sensitive control missing")
    variants: Json = {}
    for depth in range(7):
        ternary_modulus = 3 ** (depth + 1)
        target = 3**depth - 59
        multiplier = ((target - word["e"]) * pow(word["Q"], -1, ternary_modulus)) % ternary_modulus
        start = word["e"] + word["Q"] * multiplier
        metrics = path_metrics(word, start, include_states=True)
        require(valuation(start + 59, 3) == depth, "CRT depth not exact")
        require(metrics["nu"][2] == 2 + depth, "late sensitive valuation not exact")
        require(metrics["kappa"][2] == 3 + depth, "late repair control not exact")
        variants[f"depth_{depth}"] = {
            "word": "original",
            "target_depth": depth,
            "ternary_modulus": ternary_modulus,
            "target_root_residue": target % ternary_modulus,
            **metrics,
        }
    return {
        "kind": "adversarial_crt",
        "source": {"cohort": "deterministic_control", "window_start": 0},
        "word": word,
        "variants": variants,
        "pairs": {
            f"depth_{depth}_to_{depth + 1}": compare_lifts(
                word, variants[f"depth_{depth}"], variants[f"depth_{depth + 1}"]
            )
            for depth in range(6)
        },
    }


def seed_cohorts(rng: random.Random) -> list[tuple[int, int, int]]:
    result = []
    for bits in SEED_BITS:
        seen: set[int] = set()
        while len(seen) < SEEDS_PER_COHORT:
            start = (1 << (bits - 1)) | rng.getrandbits(bits - 1) | 1
            if start in seen:
                continue
            seen.add(start)
            require(start.bit_length() == bits and start != 1, "bad seed cohort member")
            result.append((bits, len(seen) - 1, start))
    return result


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def dump_line(stream: TextIO, value: Json) -> None:
    stream.write(json.dumps(value, separators=(",", ":"), sort_keys=True) + "\n")


def atomic_json(path: Path, value: Json) -> None:
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


class Recorder:
    def __init__(self, output_dir: Path, seconds: int) -> None:
        output_dir.mkdir(parents=True, exist_ok=True)
        names = ("attempts.jsonl", "word-groups.jsonl", "status.json", "summary.json", "failure.json")
        for name in names:
            if (output_dir / name).exists():
                raise FileExistsError(f"preserving existing output: {output_dir / name}")
        self.output_dir = output_dir
        self.attempts_file = (output_dir / "attempts.jsonl").open("x", encoding="utf-8")
        self.groups_file = (output_dir / "word-groups.jsonl").open("x", encoding="utf-8")
        self.seconds = seconds
        self.started = time.monotonic()
        self.last_checkpoint = self.started
        self.last_groups = 0
        self.last_attempts = 0
        self.active: Json = {"phase": "initialization"}
        self.counts: Counter[str] = Counter()
        self.attempt_strata: dict[str, Counter[str]] = {}
        self.metric_strata: Json = {}
        self.examples: Json = {
            "retained": [],
            "observed_late_sensitive": [],
            "least_next_late_changed": [],
            "adversarial": [],
            "synthetic_envelope_conflicts": [],
        }
        self.config: Json = {
            "schema_version": 1,
            "rng_seed": RNG_SEED,
            "seed_bits": SEED_BITS,
            "seeds_per_cohort": SEEDS_PER_COHORT,
            "maximum_accelerated_steps": MAX_STEPS,
            "window_lengths": WINDOW_LENGTHS,
            "window_stride": WINDOW_STRIDE,
            "maximum_groups": MAX_GROUPS,
            "seconds": seconds,
            "started_utc": utc_now(),
            "python": sys.version,
            "platform": platform.platform(),
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "observation_policy": (
                "384 distinct-within-bit-cohort odd seeds; stop at 1 or 64 steps; "
                "scheduled windows start 0,8,... up to 64-u; incomplete windows recorded; "
                "retain 0<z<u, gcd(u,z)=1, 2^(u+z)-3^u>1"
            ),
            "controls_policy": (
                "same-word least and next cylinder lifts; one shuffled gap multiset with "
                "least and next lifts; exact entry-bin cylinder counts and least shuffled "
                "root in observed entry-bit bin where present; controls are not uniform samples"
            ),
            "sensitivity_policy": (
                "sites j>=1 sensitive iff 3^j divides C_j; after-odd means an odd positive "
                "gap at edge t<j; repair classification allows fixed clipping at target; "
                "potential sensitivity does not assert an observed paired-lift difference"
            ),
            "tail_policy": (
                "same-root ternary balls are threshold demands, not exact-valuation annuli; "
                "all actual pins must be pairwise compatible; sitewise maximum depths across "
                "observed/least/next roots form a synthetic-envelope-not-forced control; "
                "observed_strict_B=max(path states)+1 is a data-derived path bound"
            ),
        }
        self.checkpoint(force=True)

    def timed_out(self) -> bool:
        return time.monotonic() - self.started >= self.seconds

    def snapshot(self, status: str) -> Json:
        return {
            "status": status,
            "updated_utc": utc_now(),
            "elapsed_seconds": round(time.monotonic() - self.started, 6),
            "counts": dict(self.counts),
            "active_context": self.active,
            "config": self.config,
        }

    def checkpoint(self, *, force: bool = False, status: str = "running") -> None:
        now = time.monotonic()
        due = (
            self.counts["groups"] - self.last_groups >= 32
            or self.counts["attempts"] - self.last_attempts >= 128
            or now - self.last_checkpoint >= 2
        )
        if not (force or due):
            return
        self.attempts_file.flush()
        self.groups_file.flush()
        snapshot = self.snapshot(status)
        atomic_json(self.output_dir / "status.json", snapshot)
        print(json.dumps({key: snapshot[key] for key in ("status", "elapsed_seconds", "counts")}), flush=True)
        self.last_checkpoint = now
        self.last_groups = self.counts["groups"]
        self.last_attempts = self.counts["attempts"]

    def attempt(self, record: Json) -> None:
        record["attempt_index"] = self.counts["attempts"]
        self.counts["attempts"] += 1
        key = f"seed_bits={record['seed_bits']},u={record['u']}"
        stratum = self.attempt_strata.setdefault(key, Counter())
        stratum["attempted"] += 1
        stratum[record["disposition"]] += 1
        self.counts["attempts_" + record["disposition"]] += 1
        if record["disposition"] != "incomplete":
            stratum["complete_windows"] += 1
        for reason in record.get("rejection_reasons", []):
            stratum["reason_" + reason] += 1
        dump_line(self.attempts_file, record)

    def add_metrics(self, key: str, word: Json, metrics: Json) -> None:
        row = self.metric_strata.setdefault(
            key,
            {
                "count": 0,
                "repair_sum": 0,
                "surcharge_H_sum": 0,
                "endpoint_sum": 0,
                "forced_repair_sum": 0,
                "potentially_sensitive_repair_sum": 0,
                "sensitive_sites_sum": 0,
                "sensitive_after_odd_gap_sites_sum": 0,
                "with_sensitive_after_odd_gap": 0,
                "entry_bits_histogram": {},
                "bridge_height_histogram": {},
                "endpoint_histogram": {},
                "tail_informative_pin_count_sum": 0,
                "tail_depth_sum": 0,
                "tail_deepest_depth_sum": 0,
                "tail_deduplicated_informative_pin_count_sum": 0,
            },
        )
        row["count"] += 1
        row["repair_sum"] += metrics["repair_sum"]
        row["surcharge_H_sum"] += metrics["surcharge_H"]
        row["endpoint_sum"] += metrics["endpoint_nu_start_minus_end"]
        row["forced_repair_sum"] += metrics["forced_repair_sum"]
        row["potentially_sensitive_repair_sum"] += metrics["potentially_sensitive_repair_sum"]
        row["sensitive_sites_sum"] += len(word["sensitive_indices"])
        after_count = len(word["sensitive_after_odd_positive_gap_indices"])
        row["sensitive_after_odd_gap_sites_sum"] += after_count
        row["with_sensitive_after_odd_gap"] += int(after_count > 0)
        tail = metrics["same_root_tail"]
        row["tail_informative_pin_count_sum"] += tail["informative_pin_count"]
        row["tail_depth_sum"] += tail["depth_sum"]
        row["tail_deepest_depth_sum"] += tail["deepest_depth"]
        row["tail_deduplicated_informative_pin_count_sum"] += tail["deduplicated_informative_pin_count"]
        for name, value in (
            ("entry_bits_histogram", metrics["entry_bits"]),
            ("bridge_height_histogram", word["canonical_bridge"]["height"]),
            ("endpoint_histogram", metrics["endpoint_nu_start_minus_end"]),
        ):
            histogram = row[name]
            histogram[str(value)] = histogram.get(str(value), 0) + 1

    def group(self, record: Json) -> None:
        require(self.counts["groups"] < MAX_GROUPS, "group ceiling exceeded")
        record["schema_version"] = 1
        record["group_index"] = self.counts["groups"]
        self.counts["groups"] += 1
        self.counts[record["kind"] + "_groups"] += 1
        if record["kind"] == "adversarial_crt":
            self.examples["adversarial"] = [
                {
                    "depth": variant["target_depth"],
                    "start": variant["start"],
                    "nu_2": variant["nu"][2],
                    "kappa_2": variant["kappa"][2],
                    "repair_sum": variant["repair_sum"],
                    "surcharge_H": variant["surcharge_H"],
                    "endpoint": variant["endpoint_nu_start_minus_end"],
                }
                for variant in record["variants"].values()
            ]
        else:
            self.summarize_trajectory_group(record)
        dump_line(self.groups_file, record)
        self.checkpoint()

    def summarize_trajectory_group(self, record: Json) -> None:
        source, word = record["source"], record["word"]
        stratum = f"seed_bits={source['seed_bits']},u={word['u']}"
        self.attempt_strata[stratum]["retained"] += 1
        for label, metrics in record["variants"].items():
            variant_word = word if metrics["word"] == "original" else record["shuffled_word"]
            self.add_metrics(f"{stratum},variant={label}", variant_word, metrics)
        self.counts["shuffled_entry_bin_available"] += int(record["entry_bin"]["shuffled"]["count"] > 0)
        self.counts["shuffle_changed_word"] += int(record["shuffle_changed_word"])
        pair = record["pairs"]["least_to_next"]
        self.counts["least_next_repair_changed"] += int(bool(pair["changed_repair_indices"]))
        self.counts["least_next_late_repair_changed"] += int(bool(pair["changed_after_prior_odd_positive_gap_indices"]))
        self.summarize_tail_envelope(record, stratum)
        example = {
            "group_index": record["group_index"],
            "source": source,
            "gaps": word["gaps"],
            "height": word["canonical_bridge"]["height"],
            "sensitive_indices": word["sensitive_indices"],
            "sensitive_after_odd_positive_gap_indices": word["sensitive_after_odd_positive_gap_indices"],
            "observed": record["variants"]["observed"],
            "least_to_next": pair,
            "entry_bin": record["entry_bin"],
        }
        for category, qualifies in (
            ("retained", True),
            ("observed_late_sensitive", bool(word["sensitive_after_odd_positive_gap_indices"])),
            ("least_next_late_changed", bool(pair["changed_after_prior_odd_positive_gap_indices"])),
        ):
            if qualifies and len(self.examples[category]) < 3:
                self.examples[category].append(example)

    def summarize_tail_envelope(self, record: Json, stratum: str) -> None:
        envelope = record["synthetic_tail_envelope"]
        incompatible = not envelope["envelope_compatible"]
        self.counts["synthetic_envelopes"] += 1
        self.counts["synthetic_envelope_conflicts"] += int(incompatible)
        self.counts["synthetic_envelope_incompatible_pairs"] += envelope["incompatible_pair_count"]
        self.attempt_strata[stratum]["synthetic_envelope_conflicts"] += int(incompatible)
        examples = self.examples["synthetic_envelope_conflicts"]
        if incompatible and len(examples) < 2:
            examples.append(
                {
                    "group_index": record["group_index"],
                    "source": record["source"],
                    "gaps": record["word"]["gaps"],
                    "label": envelope["label"],
                    "constituent_roots": envelope["constituent_roots"],
                    "first_incompatible_pair": envelope["first_incompatible_pair"],
                }
            )

    def finish(self, status: str, error: BaseException | None = None) -> None:
        self.checkpoint(force=True, status=status)
        summary = {
            **self.snapshot(status),
            "attempt_strata": {key: dict(value) for key, value in self.attempt_strata.items()},
            "metric_strata": self.metric_strata,
            "examples": self.examples,
            "scope": (
                "Finite open trajectory/cylinder experiment; overlapping windows are dependent; "
                "least lifts and selected entry-bin roots are not uniform samples; "
                "no orbit closure, least-period, nonexistence or universal trace claim."
            ),
        }
        if error is not None:
            failure = {
                **self.snapshot(status),
                "error_type": type(error).__name__,
                "error": str(error),
                "traceback": traceback.format_exc(),
            }
            atomic_json(self.output_dir / "failure.json", failure)
            summary["failure"] = {"type": type(error).__name__, "message": str(error)}
        atomic_json(self.output_dir / "summary.json", summary)
        self.attempts_file.close()
        self.groups_file.close()


def window_attempt(source: Json, all_gaps: list[int]) -> Json:
    u, window_start = source["u"], source["window_start"]
    attempt = {**source, "available_steps": len(all_gaps)}
    if window_start + u > len(all_gaps):
        return {**attempt, "disposition": "incomplete"}
    gaps = all_gaps[window_start : window_start + u]
    z = sum(gaps)
    denominator = (1 << (u + z)) - 3**u
    reasons = []
    if not 0 < z < u:
        reasons.append("z_outside_open_unit_row")
    if gcd(u, z) != 1:
        reasons.append("row_not_coprime")
    if denominator <= 1:
        reasons.append("D_not_above_one")
    return {
        **attempt,
        "gaps": gaps,
        "z": z,
        "D": denominator,
        "disposition": "rejected" if reasons else "eligible",
        "rejection_reasons": reasons,
    }


def run_pilot(recorder: Recorder) -> str:
    rng = random.Random(RNG_SEED)
    seeds = seed_cohorts(rng)
    recorder.active = {"phase": "adversarial_control"}
    if recorder.timed_out():
        return "partial_time_limit"
    recorder.group(adversarial_group())
    for bits, seed_index, seed_start in seeds:
        if recorder.timed_out():
            return "partial_time_limit"
        recorder.active = {"phase": "seed", "seed_bits": bits, "seed_index": seed_index, "seed_start": seed_start}
        states, all_gaps = sampled_path(seed_start)
        recorder.counts["seeds_started"] += 1
        recorder.counts["seeds_reached_one"] += int(states[-1] == 1)
        for u in WINDOW_LENGTHS:
            for window_start in range(0, MAX_STEPS - u + 1, WINDOW_STRIDE):
                if recorder.timed_out():
                    return "partial_time_limit"
                source = {
                    "cohort": f"random_odd_{bits}_bits",
                    "seed_bits": bits,
                    "seed_index": seed_index,
                    "seed_start": seed_start,
                    "window_start": window_start,
                    "u": u,
                }
                recorder.active = {"phase": "window", **source}
                # Record the eligible attempt before evaluating identities, so a
                # failed group still has a durable source/window reconstruction.
                attempt = window_attempt(source, all_gaps)
                recorder.attempt(attempt)
                if attempt["disposition"] != "eligible":
                    recorder.checkpoint()
                    continue
                if recorder.counts["groups"] >= MAX_GROUPS:
                    return "partial_group_limit"
                group = trajectory_group(source, states[window_start : window_start + u + 1], attempt["gaps"], rng)
                recorder.group(group)
        recorder.counts["seeds_completed"] += 1
        recorder.checkpoint()
    expected = len(seeds) * sum(len(range(0, MAX_STEPS - u + 1, WINDOW_STRIDE)) for u in WINDOW_LENGTHS)
    require(recorder.counts["attempts"] == expected, "scheduled-window coverage mismatch")
    require(
        recorder.counts["trajectory_window_groups"] == recorder.counts["attempts_eligible"], "eligible/group mismatch"
    )
    return "completed"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--seconds", type=int, default=MAX_SECONDS)
    args = parser.parse_args()
    if not 1 <= args.seconds <= MAX_SECONDS:
        parser.error(f"--seconds must be between 1 and {MAX_SECONDS}")
    recorder = Recorder(args.output_dir, args.seconds)
    try:
        status = run_pilot(recorder)
    except KeyboardInterrupt as error:
        recorder.finish("interrupted", error)
        return 130
    except Exception as error:
        recorder.finish("failed", error)
        print(f"pilot failed: {type(error).__name__}: {error}", file=sys.stderr, flush=True)
        return 1
    if status == "completed":
        recorder.active = {"phase": "terminal"}
    recorder.finish(status)
    return 0 if status == "completed" else 2


if __name__ == "__main__":
    raise SystemExit(main())
