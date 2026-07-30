#!/usr/bin/env python3
"""Targeted exact Green-order falsification sampler on the frozen row ``(31, 19)``.

The sampler draws labeled weak compositions uniformly by stars and bars.  The
coprime cycle-lemma maximum maps every draw to its unique legal phase-zero
bridge, so accepted distinct bridges form a uniform sample without replacement
from the rational-Catalan language.  Profiles are grouped by their exact
fixed-height obstruction residue.  Every newly exposed neutral pair is checked
by the exact integral response recurrence and written before sampling resumes.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import random
import signal
import sys
import time
from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402
from tools.probe_ctf_closure_atoms import character, fixed_source, is_legal_bridge  # noqa: E402
from tools.probe_ctf_exchange_incidence import exchange_response  # noqa: E402
from tools.probe_ctf_global_scale_wall import response_numerators  # noqa: E402
from tools.probe_ctf_root_phase_transport import root_from_gap  # noqa: E402

SCHEMA_VERSION = "ctf-green-targeted-sampler-v1"

PINNED_N = 31
PINNED_U = 19
PINNED_Z = 12
PINNED_DENOMINATOR = 985_222_181
PINNED_WEAK_COMPOSITIONS = 86_493_225
PINNED_LEGAL_PROFILES = 4_552_275
PINNED_SEED = 20_260_730
PINNED_PROFILE_LIMIT = 1_000_000
PINNED_PAIR_LIMIT = 250

PROFILE_FIELDS = (
    "schema_version",
    "profile_id",
    "draw_count",
    "n",
    "u",
    "z",
    "denominator",
    "root_shift",
    "bridge",
    "native_height",
    "fixed_height",
    "fixed_residue",
)

PAIR_FIELDS = (
    "schema_version",
    "pair_id",
    "n",
    "u",
    "z",
    "denominator",
    "fixed_height",
    "fixed_residue",
    "left_profile_id",
    "right_profile_id",
    "left_draw_count",
    "right_draw_count",
    "left_bridge",
    "right_bridge",
    "left_fixed_source",
    "right_fixed_source",
    "delta_fixed_source",
    "character_difference",
    "character_quotient",
    "character_remainder",
    "integral_response",
    "response_numerators",
    "response_character_quotient",
    "integral_response_valid",
    "numerator_identity_valid",
    "recurrence_valid",
    "response_sign_pattern",
    "green_order_valid",
    "zero_coordinates",
    "positive_coordinates",
    "negative_coordinates",
    "source_support",
    "response_support",
    "response_min_abs",
    "response_max_abs",
    "condition_ratio_numerator",
    "condition_ratio_denominator",
    "response_l1",
    "response_linf",
)


@dataclass(frozen=True)
class RowMath:
    """Exact arithmetic and cardinalities for one coprime positive-D row."""

    n: int
    u: int
    z: int
    denominator: int
    weak_compositions: int
    legal_profiles: int
    increments: tuple[int, ...]
    weights: tuple[int, ...]


@dataclass(frozen=True)
class StoredProfile:
    """Compact in-memory witness sufficient to reconstruct a sampled profile."""

    profile_id: int
    draw_count: int
    bridge_bytes: bytes

    @property
    def bridge(self) -> tuple[int, ...]:
        """Decode the compact bridge."""
        return tuple(self.bridge_bytes)


@dataclass(frozen=True)
class OutputPaths:
    """Every durable artifact written by one sampler run."""

    profiles: Path
    pairs: Path
    falsifiers: Path
    events: Path
    failures: Path
    checkpoint: Path
    metadata: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        """Return paths in deterministic preflight order."""
        return (
            self.profiles,
            self.pairs,
            self.falsifiers,
            self.events,
            self.failures,
            self.checkpoint,
            self.metadata,
            self.summary,
        )


@dataclass
class DeferredSignal:
    """Defer termination until the current sample and its pairs are durable."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        """Remember only the first requested signal."""
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


def row_math(n: int, u: int) -> RowMath:
    """Construct and validate exact rational-Catalan row arithmetic."""
    if n <= 0 or not 0 < u < n:
        raise ValueError("row requires 0 < u < n")
    z = n - u
    denominator = (1 << n) - 3**u
    if denominator <= 1:
        raise ValueError("Green sampling requires a positive denominator greater than one")
    if math.gcd(u, z) != 1:
        raise ValueError("cycle-lemma rooting requires gcd(u, z) = 1")
    weak_compositions = math.comb(n - 1, u - 1)
    quotient, remainder = divmod(weak_compositions, u)
    if remainder:
        raise ArithmeticError("weak-composition count is not divisible by the cyclic orbit size")
    legal_profiles = math.comb(n, u) // n
    if quotient != legal_profiles:
        raise ArithmeticError("rational-Catalan count identities disagree")
    return RowMath(
        n=n,
        u=u,
        z=z,
        denominator=denominator,
        weak_compositions=weak_compositions,
        legal_profiles=legal_profiles,
        increments=mechanical_increments(u, z),
        weights=mechanical_weights(u, z),
    )


def sample_weak_composition(
    rng: random.Random,
    *,
    total: int,
    parts: int,
) -> tuple[int, ...]:
    """Draw one labeled weak composition uniformly by random separators."""
    if total < 0 or parts < 1:
        raise ValueError("weak-composition parameters are invalid")
    if parts == 1:
        return (total,)
    cuts = sorted(rng.sample(range(total + parts - 1), parts - 1))
    previous = -1
    values: list[int] = []
    for cut in (*cuts, total + parts - 1):
        values.append(cut - previous - 1)
        previous = cut
    return tuple(values)


def root_legal_bridge(gap: Sequence[int]) -> tuple[int, tuple[int, ...], tuple[int, ...]]:
    """Map a weak composition to its unique coprime legal phase-zero bridge."""
    values = tuple(int(value) for value in gap)
    shift, rooted_gap, bridge = root_from_gap(values)
    increments = mechanical_increments(len(values), sum(values))
    if not is_legal_bridge(bridge, increments):
        raise ArithmeticError("cycle-lemma root did not reconstruct a legal bridge")
    return shift, rooted_gap, bridge


def fixed_profile_data(
    bridge: Sequence[int],
    *,
    row: RowMath,
) -> tuple[tuple[int, ...], int]:
    """Return the source and obstruction residue at the common height ``H=z``."""
    values = tuple(int(value) for value in bridge)
    source = fixed_source(values, homogeneous_height=row.z)
    residue = character(source, row.weights) % row.denominator
    return source, residue


def recurrence_valid(
    *,
    increments: Sequence[int],
    source_difference: Sequence[int],
    response: Sequence[int],
) -> bool:
    """Check every cyclic equation ``2^(a_t+1)y_(t+1)-3y_t=delta_v_t``."""
    period = len(increments)
    return (
        period > 0
        and len(source_difference) == period
        and len(response) == period
        and all(
            (1 << (increments[phase] + 1)) * response[(phase + 1) % period] - 3 * response[phase]
            == source_difference[phase]
            for phase in range(period)
        )
    )


def pair_metrics(  # noqa: PLR0914
    *,
    pair_id: int,
    row: RowMath,
    residue: int,
    left: StoredProfile,
    right: StoredProfile,
) -> dict[str, object]:
    """Compute and independently validate the complete exact neutral-pair witness."""
    left_bridge = left.bridge
    right_bridge = right.bridge
    left_source, left_residue = fixed_profile_data(left_bridge, row=row)
    right_source, right_residue = fixed_profile_data(right_bridge, row=row)
    if left_residue != residue or right_residue != residue:
        raise ArithmeticError("stored profile was assigned to the wrong residue bucket")
    delta = tuple(second - first for first, second in zip(left_source, right_source, strict=True))
    character_difference = character(delta, row.weights)
    character_quotient, character_remainder = divmod(character_difference, row.denominator)
    response = exchange_response(
        increments=row.increments,
        source_difference=delta,
        weights=row.weights,
        denominator=row.denominator,
    )
    numerators = response_numerators(row.increments, delta)
    numerator_valid = numerators == tuple(row.denominator * value for value in response)
    cyclic_valid = recurrence_valid(
        increments=row.increments,
        source_difference=delta,
        response=response,
    )
    quotient_valid = character_remainder == 0 and response[0] == character_quotient
    positive = tuple(index for index, value in enumerate(response) if value > 0)
    negative = tuple(index for index, value in enumerate(response) if value < 0)
    zero = tuple(index for index, value in enumerate(response) if value == 0)
    green_valid = (bool(positive) and not negative and not zero) or (bool(negative) and not positive and not zero)
    absolute = tuple(abs(value) for value in response)
    minimum = min(absolute, default=0)
    maximum = max(absolute, default=0)
    condition_ratio = Fraction(maximum, minimum) if minimum else None
    source_support = tuple(index for index, value in enumerate(delta) if value)
    response_support = tuple(index for index, value in enumerate(response) if value)
    sign_pattern = "".join("+" if value > 0 else "-" if value < 0 else "0" for value in response)
    return {
        "schema_version": SCHEMA_VERSION,
        "pair_id": pair_id,
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "denominator": row.denominator,
        "fixed_height": row.z,
        "fixed_residue": residue,
        "left_profile_id": left.profile_id,
        "right_profile_id": right.profile_id,
        "left_draw_count": left.draw_count,
        "right_draw_count": right.draw_count,
        "left_bridge": _json(left_bridge),
        "right_bridge": _json(right_bridge),
        "left_fixed_source": _json(left_source),
        "right_fixed_source": _json(right_source),
        "delta_fixed_source": _json(delta),
        "character_difference": character_difference,
        "character_quotient": character_quotient,
        "character_remainder": character_remainder,
        "integral_response": _json(response),
        "response_numerators": _json(numerators),
        "response_character_quotient": response[0],
        "integral_response_valid": int(quotient_valid),
        "numerator_identity_valid": int(numerator_valid),
        "recurrence_valid": int(cyclic_valid),
        "response_sign_pattern": sign_pattern,
        "green_order_valid": int(green_valid),
        "zero_coordinates": _json(zero),
        "positive_coordinates": _json(positive),
        "negative_coordinates": _json(negative),
        "source_support": _json(source_support),
        "response_support": _json(response_support),
        "response_min_abs": minimum,
        "response_max_abs": maximum,
        "condition_ratio_numerator": "" if condition_ratio is None else condition_ratio.numerator,
        "condition_ratio_denominator": "" if condition_ratio is None else condition_ratio.denominator,
        "response_l1": sum(absolute),
        "response_linf": maximum,
    }


def birthday_expected_pairs(profiles: int, denominator: int) -> float:
    """Return the uniform-residue birthday baseline for unordered pairs."""
    if profiles < 0 or denominator <= 0:
        raise ValueError("birthday parameters are invalid")
    return profiles * (profiles - 1) / (2 * denominator)


def birthday_profiles_for_expected_pairs(pairs: int, denominator: int) -> float:
    """Return the real profile count at which the baseline reaches ``pairs``."""
    if pairs < 0 or denominator <= 0:
        raise ValueError("birthday parameters are invalid")
    return (1 + math.sqrt(1 + 8 * pairs * denominator)) / 2


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def _paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "_profiles.csv"),
        pairs=prefix.with_name(prefix.name + "_pairs.csv"),
        falsifiers=prefix.with_name(prefix.name + "_falsifiers.jsonl"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        failures=prefix.with_name(prefix.name + "_failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
    )


def _flush(*handles: object, sync: bool = False) -> None:
    for handle in handles:
        handle.flush()
        if sync:
            os.fsync(handle.fileno())


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        _flush(handle, sync=True)
    temporary.replace(path)


def _write_text_atomic(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(text)
        _flush(handle, sync=True)
    temporary.replace(path)


def _summary(metadata: dict[str, object]) -> str:
    target_baseline = float(metadata["target_profile_birthday_expected_pairs"])
    current_baseline = float(metadata["current_birthday_expected_pairs"])
    return rf"""# CTF Targeted Green-Order Sampler

Status: {metadata["status"]}

## Frozen scope

- row: $n={metadata["n"]}$, $u={metadata["u"]}$, $z={metadata["z"]}$
- denominator: $D={metadata["denominator"]}$
- common fixed height: $H=z={metadata["fixed_height"]}$
- weak compositions: {metadata["weak_compositions"]}
- legal profiles, including the zero bridge: {metadata["legal_profile_population"]}
- seed: `{metadata["seed"]}`
- stopping rule: first Green falsifier; otherwise
  {metadata["max_neutral_pairs"]} neutral pairs or
  {metadata["max_distinct_profiles"]} distinct profiles

## Current result

- draws consumed: {metadata["draw_count"]}
- distinct profiles: {metadata["distinct_profiles"]}
- zero profiles rejected: {metadata["zero_profiles_rejected"]}
- duplicate rooted profiles: {metadata["duplicate_profiles"]}
- residue buckets represented: {metadata["residue_buckets"]}
- repeated residue buckets: {metadata["repeated_residue_buckets"]}
- neutral pairs checked: {metadata["neutral_pairs"]}
- Green-order-valid pairs: {metadata["green_valid_pairs"]}
- Green falsifiers: {metadata["green_falsifiers"]}
- validation failures: {metadata["validation_failures"]}
- current uniform-residue birthday expectation:
  {current_baseline:.9f} unordered pairs

## Birthday baseline

The neutral-pair baseline treats fixed-height residues as independent uniform
draws in $\mathbb Z/D\mathbb Z$.  At the profile cap it predicts
{target_baseline:.9f} unordered pairs.  Its real-valued profile count for an
expectation of {metadata["max_neutral_pairs"]} pairs is
{float(metadata["birthday_profiles_for_pair_target"]):.3f}.  This is a
comparison baseline only; the sampler measures the actual residue map.

## Artifacts

- profiles: `{metadata["profiles_path"]}`
- neutral pairs: `{metadata["pairs_path"]}`
- falsifiers: `{metadata["falsifiers_path"]}`
- events: `{metadata["events_path"]}`
- failures: `{metadata["failures_path"]}`
- checkpoint: `{metadata["checkpoint_path"]}`
- metadata: `{metadata["metadata_path"]}`
- process log: `{metadata["log_path"]}`

## Reproducibility boundary

Weak compositions are drawn exactly uniformly by random separators and rooted
at the unique coprime cycle-lemma maximum.  The checkpoint stores the complete
Python RNG state as well as the seed, Python version, and consumed draw count.
No claim is made outside this one finite row, common height, seed, and stopping
rule.
"""


def _checkpoint_payload(
    metadata: dict[str, object],
    *,
    rng: random.Random,
) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "status": metadata["status"],
        "seed": metadata["seed"],
        "python_version": metadata["python_version"],
        "draw_count": metadata["draw_count"],
        "distinct_profiles": metadata["distinct_profiles"],
        "zero_profiles_rejected": metadata["zero_profiles_rejected"],
        "duplicate_profiles": metadata["duplicate_profiles"],
        "neutral_pairs": metadata["neutral_pairs"],
        "green_falsifiers": metadata["green_falsifiers"],
        "random_state": rng.getstate(),
    }


def run_probe(  # noqa: C901, PLR0912, PLR0915
    *,
    output_prefix: Path,
    n: int = PINNED_N,
    u: int = PINNED_U,
    seed: int = PINNED_SEED,
    max_distinct_profiles: int = PINNED_PROFILE_LIMIT,
    max_neutral_pairs: int = PINNED_PAIR_LIMIT,
    checkpoint_every: int = 1_000,
    progress_seconds: float = 2.0,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the bounded sampler and return its final metadata."""
    if max_distinct_profiles < 1 or max_neutral_pairs < 1 or checkpoint_every < 1:
        raise ValueError("profile, pair, and checkpoint limits must be positive")
    if not 0 < progress_seconds <= 3:
        raise ValueError("progress_seconds must lie in (0, 3]")
    row = row_math(n, u)
    if max_distinct_profiles > row.legal_profiles - 1:
        raise ValueError("distinct-profile limit exceeds the positive finite legal language")
    if (n, u) == (PINNED_N, PINNED_U) and (
        row.z != PINNED_Z
        or row.denominator != PINNED_DENOMINATOR
        or row.weak_compositions != PINNED_WEAK_COMPOSITIONS
        or row.legal_profiles != PINNED_LEGAL_PROFILES
    ):
        raise ArithmeticError("production row disagrees with pinned exact arithmetic")

    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = _paths(output_prefix)
    for path in paths.all_paths():
        if path.exists() or path.with_suffix(path.suffix + ".tmp").exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    rng = random.Random(seed)
    seen: set[bytes] = set()
    buckets: dict[int, StoredProfile | list[StoredProfile]] = {}
    bucket_sizes: Counter[int] = Counter()
    stop_signal = DeferredSignal()
    previous_handlers = {
        signal.SIGHUP: signal.getsignal(signal.SIGHUP),
        signal.SIGINT: signal.getsignal(signal.SIGINT),
        signal.SIGTERM: signal.getsignal(signal.SIGTERM),
    }
    for signum in previous_handlers:
        signal.signal(signum, stop_signal.request)

    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "denominator": row.denominator,
        "fixed_height": row.z,
        "weak_compositions": row.weak_compositions,
        "legal_profile_population": row.legal_profiles,
        "production_parameters_match": (
            (row.n, row.u, seed, max_distinct_profiles, max_neutral_pairs)
            == (PINNED_N, PINNED_U, PINNED_SEED, PINNED_PROFILE_LIMIT, PINNED_PAIR_LIMIT)
        ),
        "seed": seed,
        "python_version": sys.version,
        "sampling_method": "uniform stars-and-bars weak composition; unique coprime maximum root",
        "max_distinct_profiles": max_distinct_profiles,
        "max_neutral_pairs": max_neutral_pairs,
        "checkpoint_every": checkpoint_every,
        "progress_seconds": progress_seconds,
        "draw_count": 0,
        "distinct_profiles": 0,
        "zero_profiles_rejected": 0,
        "duplicate_profiles": 0,
        "residue_buckets": 0,
        "repeated_residue_buckets": 0,
        "maximum_residue_bucket_size": 0,
        "neutral_pairs": 0,
        "green_valid_pairs": 0,
        "green_falsifiers": 0,
        "validation_failures": 0,
        "response_sign_histogram": {},
        "minimum_response_margin": None,
        "maximum_condition_ratio_numerator": 0,
        "maximum_condition_ratio_denominator": 1,
        "current_birthday_expected_pairs": 0.0,
        "target_profile_birthday_expected_pairs": birthday_expected_pairs(
            max_distinct_profiles,
            row.denominator,
        ),
        "birthday_profiles_for_pair_target": birthday_profiles_for_expected_pairs(
            max_neutral_pairs,
            row.denominator,
        ),
        "profiles_path": str(paths.profiles),
        "pairs_path": str(paths.pairs),
        "falsifiers_path": str(paths.falsifiers),
        "events_path": str(paths.events),
        "failures_path": str(paths.failures),
        "checkpoint_path": str(paths.checkpoint),
        "metadata_path": str(paths.metadata),
        "summary_path": str(paths.summary),
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": started,
    }
    sign_histogram: Counter[str] = Counter()

    def refresh_metadata() -> None:
        profiles = int(metadata["distinct_profiles"])
        metadata["elapsed_seconds"] = time.time() - started
        metadata["residue_buckets"] = len(buckets)
        metadata["repeated_residue_buckets"] = sum(size >= 2 for size in bucket_sizes.values())
        metadata["maximum_residue_bucket_size"] = max(bucket_sizes.values(), default=0)
        metadata["response_sign_histogram"] = dict(sorted(sign_histogram.items()))
        metadata["current_birthday_expected_pairs"] = birthday_expected_pairs(
            profiles,
            row.denominator,
        )

    with (
        paths.profiles.open("x", newline="", encoding="utf-8") as profiles_handle,
        paths.pairs.open("x", newline="", encoding="utf-8") as pairs_handle,
        paths.falsifiers.open("x", encoding="utf-8") as falsifiers_handle,
        paths.events.open("x", encoding="utf-8") as events_handle,
        paths.failures.open("x", encoding="utf-8") as failures_handle,
    ):
        profile_writer = csv.DictWriter(profiles_handle, fieldnames=PROFILE_FIELDS)
        pair_writer = csv.DictWriter(pairs_handle, fieldnames=PAIR_FIELDS)
        profile_writer.writeheader()
        pair_writer.writeheader()
        _flush(profiles_handle, pairs_handle, falsifiers_handle, events_handle, failures_handle, sync=True)

        def checkpoint(*, event: str) -> None:
            refresh_metadata()
            event_payload = {
                "event": event,
                "elapsed_seconds": metadata["elapsed_seconds"],
                "draw_count": metadata["draw_count"],
                "distinct_profiles": metadata["distinct_profiles"],
                "neutral_pairs": metadata["neutral_pairs"],
                "green_falsifiers": metadata["green_falsifiers"],
            }
            events_handle.write(_json(event_payload) + "\n")
            _flush(
                profiles_handle,
                pairs_handle,
                falsifiers_handle,
                events_handle,
                failures_handle,
                sync=True,
            )
            _write_json_atomic(paths.checkpoint, _checkpoint_payload(metadata, rng=rng))
            _write_json_atomic(paths.metadata, metadata)
            _write_text_atomic(paths.summary, _summary(metadata))

        checkpoint(event="started")
        print(
            f"[start] row=({row.n},{row.u}) z={row.z} D={row.denominator} "
            f"seed={seed} profile_cap={max_distinct_profiles} pair_cap={max_neutral_pairs}",
            flush=True,
        )
        last_progress = time.monotonic()
        next_checkpoint = checkpoint_every
        stop_reason = ""
        try:
            while True:
                metadata["draw_count"] = int(metadata["draw_count"]) + 1
                gap = sample_weak_composition(rng, total=row.z, parts=row.u)
                root_shift, _rooted_gap, bridge = root_legal_bridge(gap)
                bridge_bytes = bytes(bridge)
                if not any(bridge_bytes):
                    metadata["zero_profiles_rejected"] = int(metadata["zero_profiles_rejected"]) + 1
                elif bridge_bytes in seen:
                    metadata["duplicate_profiles"] = int(metadata["duplicate_profiles"]) + 1
                else:
                    seen.add(bridge_bytes)
                    profile_id = int(metadata["distinct_profiles"]) + 1
                    draw_count = int(metadata["draw_count"])
                    source, residue = fixed_profile_data(bridge, row=row)
                    profile = StoredProfile(
                        profile_id=profile_id,
                        draw_count=draw_count,
                        bridge_bytes=bridge_bytes,
                    )
                    profile_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "profile_id": profile_id,
                            "draw_count": draw_count,
                            "n": row.n,
                            "u": row.u,
                            "z": row.z,
                            "denominator": row.denominator,
                            "root_shift": root_shift,
                            "bridge": _json(bridge),
                            "native_height": max(bridge),
                            "fixed_height": row.z,
                            "fixed_residue": residue,
                        }
                    )
                    profiles_handle.flush()
                    metadata["distinct_profiles"] = profile_id

                    existing = buckets.get(residue)
                    if existing is None:
                        buckets[residue] = profile
                        bucket_sizes[residue] = 1
                    else:
                        peers = existing if isinstance(existing, list) else [existing]
                        if not isinstance(existing, list):
                            buckets[residue] = peers
                        for peer in peers:
                            pair_id = int(metadata["neutral_pairs"]) + 1
                            metrics = pair_metrics(
                                pair_id=pair_id,
                                row=row,
                                residue=residue,
                                left=peer,
                                right=profile,
                            )
                            pair_writer.writerow(metrics)
                            pairs_handle.flush()
                            metadata["neutral_pairs"] = pair_id
                            valid_arithmetic = (
                                metrics["integral_response_valid"] == 1
                                and metrics["numerator_identity_valid"] == 1
                                and metrics["recurrence_valid"] == 1
                            )
                            if not valid_arithmetic:
                                metadata["validation_failures"] = int(metadata["validation_failures"]) + 1
                                failure = {
                                    "event": "pair_validation_failure",
                                    "pair": metrics,
                                }
                                failures_handle.write(_json(failure) + "\n")
                                _flush(pairs_handle, failures_handle, sync=True)
                                stop_reason = "validation failure"
                                break
                            pattern = str(metrics["response_sign_pattern"])
                            sign_histogram[pattern] += 1
                            if metrics["green_order_valid"] == 1:
                                metadata["green_valid_pairs"] = int(metadata["green_valid_pairs"]) + 1
                            else:
                                metadata["green_falsifiers"] = int(metadata["green_falsifiers"]) + 1
                                falsifiers_handle.write(_json(metrics) + "\n")
                                _flush(pairs_handle, falsifiers_handle, sync=True)
                                stop_reason = "first Green-order falsifier"
                                break
                            margin = int(metrics["response_min_abs"])
                            current_margin = metadata["minimum_response_margin"]
                            if current_margin is None or margin < int(current_margin):
                                metadata["minimum_response_margin"] = margin
                            ratio_numerator = int(metrics["condition_ratio_numerator"])
                            ratio_denominator = int(metrics["condition_ratio_denominator"])
                            previous_numerator = int(metadata["maximum_condition_ratio_numerator"])
                            previous_denominator = int(metadata["maximum_condition_ratio_denominator"])
                            if (
                                ratio_denominator > 0
                                and ratio_numerator * previous_denominator > previous_numerator * ratio_denominator
                            ):
                                metadata["maximum_condition_ratio_numerator"] = ratio_numerator
                                metadata["maximum_condition_ratio_denominator"] = ratio_denominator
                            if pair_id >= max_neutral_pairs:
                                stop_reason = "neutral-pair cap reached"
                                break
                        peers.append(profile)
                        bucket_sizes[residue] = len(peers)

                    # Keep the source live through all pair checks; this catches
                    # accidental disagreement between the stored bridge and row.
                    if character(source, row.weights) % row.denominator != residue:
                        raise ArithmeticError("accepted profile residue changed after insertion")

                    if stop_reason:
                        break
                    if profile_id >= max_distinct_profiles:
                        stop_reason = "distinct-profile cap reached"
                        break

                if stop_signal.signal_name is not None:
                    stop_reason = f"stopped by {stop_signal.signal_name}"
                    break
                if int(metadata["distinct_profiles"]) >= next_checkpoint:
                    checkpoint(event="periodic_checkpoint")
                    next_checkpoint += checkpoint_every
                now = time.monotonic()
                if now - last_progress >= progress_seconds:
                    print(
                        f"[heartbeat] elapsed={time.time() - started:.1f}s "
                        f"draws={metadata['draw_count']} profiles={metadata['distinct_profiles']} "
                        f"duplicates={metadata['duplicate_profiles']} pairs={metadata['neutral_pairs']}",
                        flush=True,
                    )
                    last_progress = now

            if stop_reason == "validation failure":
                metadata["status"] = "failed / validation error"
            elif stop_reason.startswith("stopped by"):
                metadata["status"] = f"stopped / partial ({stop_reason})"
            elif stop_reason == "first Green-order falsifier":
                metadata["status"] = "complete / falsified"
            else:
                metadata["status"] = "complete / bounded no falsifier"
            metadata["stop_reason"] = stop_reason
            checkpoint(event="stopped")
        except BaseException as error:
            metadata["status"] = "failed / exception"
            metadata["stop_reason"] = type(error).__name__
            metadata["validation_failures"] = int(metadata["validation_failures"]) + 1
            failures_handle.write(
                _json(
                    {
                        "event": "unhandled_exception",
                        "type": type(error).__name__,
                        "message": str(error),
                        "draw_count": metadata["draw_count"],
                        "distinct_profiles": metadata["distinct_profiles"],
                        "neutral_pairs": metadata["neutral_pairs"],
                    }
                )
                + "\n"
            )
            checkpoint(event="failed")
            raise
        finally:
            for signum, handler in previous_handlers.items():
                signal.signal(signum, handler)

    print(
        f"[complete] status={metadata['status']} draws={metadata['draw_count']} "
        f"profiles={metadata['distinct_profiles']} pairs={metadata['neutral_pairs']} "
        f"falsifiers={metadata['green_falsifiers']} elapsed={metadata['elapsed_seconds']:.1f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=1_000)
    parser.add_argument("--progress-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", required=True)
    return parser


def main() -> None:
    args = _parser().parse_args()
    run_probe(
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )


if __name__ == "__main__":
    main()
