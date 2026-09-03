#!/usr/bin/env python3
"""Fast-fail exact audit of IA14.2 boundary-completion lattices."""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import shlex
import signal
import sys
import time
from collections import defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia14_hc0_reference import rho_by_definition
from tools.probe_ut_charged_bridge import (
    legal_bridges,
    rooted_numerator,
    translation_numerator,
    word_from_bridge,
)

SCHEMA_VERSION = "ia14.2-ar0a-v1"
DEFAULT_ROWS = "5:3,7:4,8:5,9:5,11:6"

PROFILE_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "profile_index",
    "bridge",
    "word",
    "positions",
    "support",
    "rho",
    "rho_mod_D",
)
FIBER_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "b",
    "c",
    "fiber_index",
    "support",
    "prefix",
    "suffix",
    "fiber_size",
    "variable_coordinates",
    "p_minus",
    "p_plus",
    "rho_minus",
    "rho_plus",
    "jet_state",
    "state_in_range",
    "saturated",
    "envelope_hard",
    "target_hits",
    "decoder_word_exists",
    "decoder_legal",
    "decoder_same_carrier",
    "unit_edges_checked",
    "lattice_pairs_checked",
)
PAIR_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "b",
    "c",
    "boundary_modulus",
    "saturated",
    "fibers",
    "profiles",
    "hard_fibers",
    "ambiguous_hard_fibers",
    "target_hits",
    "maximum_fiber_size",
    "maximum_variable_coordinates",
    "envelope_excludes_all",
    "reconstructive_all",
    "exclusion_before_reconstruction",
)
ROW_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "expected_profiles",
    "profiles",
    "boundary_pairs",
    "saturated_pairs",
    "fibers",
    "hard_fibers",
    "target_hits",
    "exclusion_before_reconstruction_pairs",
    "status",
)


@dataclass(frozen=True)
class RowSpec:
    n: int
    u: int
    z: int
    denominator: int
    expected_profiles: int


@dataclass(frozen=True)
class CarrierKey:
    support: tuple[int, ...]
    prefix: tuple[int, ...]
    suffix: tuple[int, ...]


@dataclass(frozen=True)
class Profile:
    index: int
    bridge: tuple[int, ...]
    word: tuple[int, ...]
    positions: tuple[int, ...]
    support: tuple[int, ...]
    numerator: int


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    fibers: Path
    pairs: Path
    rows: Path
    failures: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.profiles,
            self.fibers,
            self.pairs,
            self.rows,
            self.failures,
            self.events,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Internal cooperative-stop marker."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        fibers=prefix.with_name(prefix.name + "-fibers.csv"),
        pairs=prefix.with_name(prefix.name + "-pairs.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def parse_rows(value: str) -> tuple[RowSpec, ...]:
    rows: list[RowSpec] = []
    seen: set[tuple[int, int]] = set()
    for item in value.split(","):
        try:
            n_text, u_text = item.split(":")
            n, u = int(n_text), int(u_text)
        except ValueError as error:
            raise ValueError("rows must use comma-separated n:u pairs") from error
        if (n, u) in seen:
            raise ValueError("row list contains a duplicate")
        seen.add((n, u))
        z = n - u
        if not 0 < z < u or math.gcd(u, z) != 1:
            raise ValueError("rows require coprime 0 < z < u")
        denominator = (1 << n) - 3**u
        if denominator <= 1:
            raise ValueError("rows require D > 1")
        population, remainder = divmod(math.comb(n, u), n)
        if remainder:
            raise ArithmeticError("legal population formula is not integral")
        rows.append(RowSpec(n, u, z, denominator, population))
    if not rows:
        raise ValueError("at least one row is required")
    return tuple(rows)


def one_positions(word: Sequence[int]) -> tuple[int, ...]:
    bits = tuple(int(bit) for bit in word)
    if any(bit not in (0, 1) for bit in bits):
        raise ValueError("word bits must be zero or one")
    return tuple(index for index, bit in enumerate(bits) if bit)


def mechanical_positions(u: int, z: int) -> tuple[int, ...]:
    return tuple(t + (t * z) // u for t in range(u))


def numerator_from_positions(positions: Sequence[int], *, u: int) -> int:
    if len(positions) != u:
        raise ValueError("one-position vector has the wrong length")
    return sum((1 << position) * 3 ** (u - 1 - t) for t, position in enumerate(positions))


def carrier_key(profile: Profile, *, b: int, c: int) -> CarrierKey:
    if not 1 <= b <= len(profile.word):
        raise ValueError("prefix length is outside the word")
    if not 1 <= c <= len(profile.positions):
        raise ValueError("suffix one-count is outside the word")
    suffix_start = profile.positions[len(profile.positions) - c]
    return CarrierKey(
        support=profile.support,
        prefix=profile.word[:b],
        suffix=profile.word[suffix_start:],
    )


def _merge_fixed(fixed: dict[int, int], index: int, value: int) -> bool:
    previous = fixed.get(index)
    if previous is not None and previous != value:
        return False
    fixed[index] = value
    return True


def constrained_completions(  # noqa: C901
    spec: RowSpec,
    key: CarrierKey,
    *,
    b: int,
    c: int,
) -> tuple[tuple[int, ...], ...]:
    """Construct a boundary fiber from XRS-R31 position constraints only."""
    if len(key.prefix) != b or sum(key.suffix) != c or not key.suffix or key.suffix[0] != 1:
        raise ValueError("carrier prefix or suffix is inconsistent")
    prefix_positions = one_positions(key.prefix)
    suffix_start = spec.n - len(key.suffix)
    suffix_positions = tuple(suffix_start + position for position in one_positions(key.suffix))
    if len(suffix_positions) != c:
        raise ValueError("carrier suffix has the wrong one-count")

    prefix_weight = len(prefix_positions)
    suffix_index = spec.u - c
    support = frozenset(key.support)
    mechanical = mechanical_positions(spec.u, spec.z)
    fixed: dict[int, int] = {}
    for t, position in enumerate(prefix_positions):
        if not _merge_fixed(fixed, t, position):
            return ()
    for t, position in enumerate(suffix_positions, start=suffix_index):
        if not _merge_fixed(fixed, t, position):
            return ()
    for t, position in enumerate(mechanical):
        if t not in support and not _merge_fixed(fixed, t, position):
            return ()

    completions: list[tuple[int, ...]] = []
    partial: list[int] = []

    def visit(t: int) -> None:
        if t == spec.u:
            completions.append(tuple(partial))
            return
        lower = partial[-1] + 1 if partial else 0
        upper = spec.n - 1
        if t < prefix_weight:
            upper = min(upper, b - 1)
        else:
            lower = max(lower, b)
        if t < suffix_index:
            upper = min(upper, suffix_start - 1)
        else:
            lower = max(lower, suffix_start)
        upper = min(upper, mechanical[t] - (1 if t in support else 0))
        candidates: Sequence[int]
        if t in fixed:
            candidates = (fixed[t],)
        else:
            candidates = range(lower, upper + 1)
        for position in candidates:
            if not lower <= position <= upper:
                continue
            partial.append(position)
            visit(t + 1)
            partial.pop()

    visit(0)
    return tuple(completions)


def jet_state(key: CarrierKey, *, b: int, c: int) -> int:
    modulus_two = 1 << b
    modulus_three = 3**c
    prefix_weight = sum(key.prefix)
    prefix_state = (-pow(3, -prefix_weight, modulus_two) * rho_by_definition(key.prefix)) % modulus_two
    suffix_state = (pow(2, -len(key.suffix), modulus_three) * rho_by_definition(key.suffix)) % modulus_three
    multiplier = ((suffix_state - prefix_state) * pow(modulus_two, -1, modulus_three)) % modulus_three
    return (prefix_state + modulus_two * multiplier) % (modulus_two * modulus_three)


def decode_numerator(numerator: int, *, n: int, u: int) -> tuple[int, ...] | None:
    if numerator < 0:
        return None
    remaining = numerator
    ones = u
    word: list[int] = []
    for _ in range(n):
        bit = remaining & 1
        word.append(bit)
        if bit == 0:
            remaining //= 2
            continue
        if ones == 0:
            return None
        reduced = remaining - 3 ** (ones - 1)
        if reduced < 0 or reduced % 2:
            return None
        remaining = reduced // 2
        ones -= 1
    if remaining != 0 or ones != 0:
        return None
    return tuple(word)


def _fiber_record(  # noqa: C901
    spec: RowSpec,
    profiles: Sequence[Profile],
    all_profiles_by_word: dict[tuple[int, ...], Profile],
    key: CarrierKey,
    *,
    row_index: int,
    b: int,
    c: int,
    fiber_index: int,
    mechanical_numerator: int,
) -> tuple[dict[str, object], dict[str, int]]:
    enumerated = {profile.positions for profile in profiles}
    generated = set(constrained_completions(spec, key, b=b, c=c))
    if generated != enumerated:
        raise ArithmeticError("independent boundary-completion fiber mismatch")
    if not generated:
        raise ArithmeticError("carrier image has an empty completion fiber")

    p_minus = tuple(min(position[t] for position in generated) for t in range(spec.u))
    p_plus = tuple(max(position[t] for position in generated) for t in range(spec.u))
    if p_minus not in generated or p_plus not in generated:
        raise ArithmeticError("coordinatewise extrema are not in the completion fiber")

    lattice_pairs = 0
    for left in generated:
        for right in generated:
            meet = tuple(min(a, b_) for a, b_ in zip(left, right, strict=True))
            join = tuple(max(a, b_) for a, b_ in zip(left, right, strict=True))
            if meet not in generated or join not in generated:
                raise ArithmeticError("completion fiber is not closed under meet and join")
            lattice_pairs += 1

    unit_edges = 0
    for positions in generated:
        if positions == p_minus:
            continue
        t = next(index for index, value in enumerate(positions) if value > p_minus[index])
        lowered = list(positions)
        lowered[t] -= 1
        lowered_tuple = tuple(lowered)
        if lowered_tuple not in generated:
            raise ArithmeticError("completion fiber failed the canonical decrement")
        observed_delta = numerator_from_positions(lowered_tuple, u=spec.u) - numerator_from_positions(
            positions, u=spec.u
        )
        expected_delta = -(1 << (positions[t] - 1)) * 3 ** (spec.u - 1 - t)
        if observed_delta != expected_delta or math.gcd(abs(observed_delta), spec.denominator) != 1:
            raise ArithmeticError("unit endpoint-edge audit failed")
        unit_edges += 1

    rho_minus = numerator_from_positions(p_minus, u=spec.u)
    rho_plus = numerator_from_positions(p_plus, u=spec.u)
    for profile in profiles:
        if numerator_from_positions(profile.positions, u=spec.u) != profile.numerator:
            raise ArithmeticError("profile one-position numerator mismatch")
        if not rho_minus <= profile.numerator <= rho_plus:
            raise ArithmeticError("completion numerator lies outside its extrema")

    x = jet_state(key, b=b, c=c)
    boundary_modulus = (1 << b) * 3**c
    saturated = boundary_modulus * spec.denominator > mechanical_numerator
    target = x * spec.denominator
    state_in_range = 1 <= x and target <= mechanical_numerator
    envelope_hard = saturated and state_in_range and rho_minus <= target <= rho_plus
    target_profiles = tuple(profile for profile in profiles if profile.numerator == target) if saturated else ()
    if len(target_profiles) > 1:
        raise ArithmeticError("saturated completion fiber contains multiple targets")
    for profile in target_profiles:
        if profile.numerator % spec.denominator:
            raise ArithmeticError("target-hit numerator is not divisible by D")
        if profile.numerator // spec.denominator != x:
            raise ArithmeticError("target-hit quotient disagrees with the CRT state")

    decoded = decode_numerator(target, n=spec.n, u=spec.u) if saturated and state_in_range else None
    decoded_profile = all_profiles_by_word.get(decoded) if decoded is not None else None
    decoder_same_carrier = decoded_profile is not None and carrier_key(decoded_profile, b=b, c=c) == key
    if decoder_same_carrier != bool(target_profiles):
        raise ArithmeticError("numerator decoder and exact target content disagree")
    if target_profiles and decoded != target_profiles[0].word:
        raise ArithmeticError("numerator decoder returned the wrong target word")
    if saturated and not envelope_hard and target_profiles:
        raise ArithmeticError("completion envelope rejected an attained target")

    variable_coordinates = sum(left < right for left, right in zip(p_minus, p_plus, strict=True))
    record = {
        "schema_version": SCHEMA_VERSION,
        "row_index": row_index,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "b": b,
        "c": c,
        "fiber_index": fiber_index,
        "support": json.dumps(key.support, separators=(",", ":")),
        "prefix": "".join(map(str, key.prefix)),
        "suffix": "".join(map(str, key.suffix)),
        "fiber_size": len(generated),
        "variable_coordinates": variable_coordinates,
        "p_minus": json.dumps(p_minus, separators=(",", ":")),
        "p_plus": json.dumps(p_plus, separators=(",", ":")),
        "rho_minus": rho_minus,
        "rho_plus": rho_plus,
        "jet_state": x,
        "state_in_range": int(state_in_range),
        "saturated": int(saturated),
        "envelope_hard": int(envelope_hard),
        "target_hits": len(target_profiles),
        "decoder_word_exists": int(decoded is not None),
        "decoder_legal": int(decoded_profile is not None),
        "decoder_same_carrier": int(decoder_same_carrier),
        "unit_edges_checked": unit_edges,
        "lattice_pairs_checked": lattice_pairs,
    }
    counters = {
        "unit_edges": unit_edges,
        "lattice_pairs": lattice_pairs,
        "target_hits": len(target_profiles),
        "hard": int(envelope_hard),
        "ambiguous_hard": int(envelope_hard and len(generated) > 1),
        "fiber_size": len(generated),
        "variable_coordinates": variable_coordinates,
    }
    return record, counters


def _durable_flush(handle: TextIO) -> None:
    handle.flush()
    os.fsync(handle.fileno())


def _write_jsonl(handle: TextIO, record: dict[str, object]) -> None:
    handle.write(json.dumps(record, sort_keys=True) + "\n")
    _durable_flush(handle)


def _write_atomic(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        handle.write(text)
        _durable_flush(handle)
    temporary.replace(path)


def _summary_text(
    state: dict[str, object],
    rows: Sequence[RowSpec],
    paths: OutputPaths,
    *,
    session_name: str,
    command: str,
    log_path: Path,
) -> str:
    domain = ", ".join(f"({row.n},{row.u},{row.z})" for row in rows)
    return f"""# IA14.2 AR-0a Boundary-Lattice Spike — Operational Manifest

Status: {state["status"]}

Exact domain: {domain}

- schema: `{SCHEMA_VERSION}`
- session: `{session_name}`
- command: `{command}`
- status check: `screen -ls | rg {session_name}`
- log: `{log_path}`
- completed rows: {state["rows_completed"]}/{len(rows)}
- accepted profiles: {state["profiles"]}
- completed boundary pairs: {state["pairs"]}
- completed carrier fibers: {state["fibers"]}
- saturated pairs: {state["saturated_pairs"]}
- envelope-exclusion-before-reconstruction pairs: {state["early_pairs"]}
- hard carrier fibers: {state["hard_fibers"]}
- exact target hits: {state["target_hits"]}
- lattice pair checks: {state["lattice_pairs"]}
- unit endpoint-edge checks: {state["unit_edges"]}
- current stage: {state["current_stage"]}
- current row: {state["current_row"]}
- current boundary pair: {state["current_pair"]}
- current fiber: {state["current_fiber"]}
- stopped by: {state["stopped_by"]}
- failure: {state["failure"]}

Artifacts: `{paths.profiles}`, `{paths.fibers}`, `{paths.pairs}`,
`{paths.rows}`, `{paths.failures}`, `{paths.events}`, `{paths.checkpoint}`.

This manifest records an AR-0a support-completion oracle audit only. It does
not independently recompute phase-cover labels, open AR-1, or establish a
row-scale transition.
"""


def _persist(
    state: dict[str, object],
    rows: Sequence[RowSpec],
    paths: OutputPaths,
    handles: Sequence[TextIO],
    *,
    session_name: str,
    command: str,
    log_path: Path,
) -> None:
    for handle in handles:
        _durable_flush(handle)
    state["updated_unix"] = time.time()
    _write_atomic(paths.checkpoint, json.dumps(state, indent=2, sort_keys=True) + "\n")
    _write_atomic(
        paths.summary,
        _summary_text(
            state,
            rows,
            paths,
            session_name=session_name,
            command=command,
            log_path=log_path,
        ),
    )


def run_probe(  # noqa: C901, PLR0915
    *,
    rows: Sequence[RowSpec],
    output_prefix: Path,
    fiber_checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if fiber_checkpoint_every < 1 or heartbeat_seconds <= 0 or wall_seconds <= 0:
        raise ValueError("checkpoint and time controls must be positive")
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    if existing := [path for path in paths.all_paths() if path.exists()]:
        raise FileExistsError(f"refusing to overwrite {existing[0]}")

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "rows_total": len(rows),
        "rows_completed": 0,
        "profiles": 0,
        "pairs": 0,
        "fibers": 0,
        "saturated_pairs": 0,
        "early_pairs": 0,
        "hard_fibers": 0,
        "target_hits": 0,
        "lattice_pairs": 0,
        "unit_edges": 0,
        "current_stage": "opening",
        "current_row": None,
        "current_pair": None,
        "current_fiber": None,
        "stopped_by": None,
        "failure": None,
        "started_unix": time.time(),
        "updated_unix": time.time(),
    }
    context: dict[str, object] = {}
    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    start = time.monotonic()
    last_heartbeat = start

    handles = [path.open("x", newline="", encoding="utf-8") for path in paths.streams()]
    profiles_handle, fibers_handle, pairs_handle, rows_handle, failures_handle, events_handle = handles
    profile_writer = csv.DictWriter(profiles_handle, fieldnames=PROFILE_FIELDS)
    fiber_writer = csv.DictWriter(fibers_handle, fieldnames=FIBER_FIELDS)
    pair_writer = csv.DictWriter(pairs_handle, fieldnames=PAIR_FIELDS)
    row_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
    for writer in (profile_writer, fiber_writer, pair_writer, row_writer):
        writer.writeheader()
    for handle in handles:
        _durable_flush(handle)

    def persist() -> None:
        _persist(
            state,
            rows,
            paths,
            handles,
            session_name=session_name,
            command=command,
            log_path=log_path,
        )

    def stop_if_requested() -> None:
        if deferred.signal_name:
            state["stopped_by"] = deferred.signal_name
            raise ProbeStopped
        if time.monotonic() - start >= wall_seconds:
            state["stopped_by"] = "wall_seconds"
            raise ProbeStopped

    def heartbeat(*, force: bool = False) -> None:
        nonlocal last_heartbeat
        now = time.monotonic()
        if force or now - last_heartbeat >= heartbeat_seconds:
            persist()
            print(
                f"[heartbeat] stage={state['current_stage']} row={state['current_row']} "
                f"pair={state['current_pair']} fibers={state['fibers']} "
                f"elapsed={now - start:.2f}s",
                file=out,
                flush=True,
            )
            last_heartbeat = now

    try:
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "start",
                "rows": [asdict(row) for row in rows],
                "session": session_name,
                "command": command,
            },
        )
        persist()
        for row_index, spec in enumerate(rows, start=1):
            stop_if_requested()
            context = {"row_index": row_index, **asdict(spec)}
            state["current_row"] = context
            state["current_stage"] = "profiles"
            state["current_pair"] = None
            state["current_fiber"] = None
            _write_jsonl(events_handle, {"schema_version": SCHEMA_VERSION, "event": "row_start", **context})

            row_profiles: list[Profile] = []
            words: dict[tuple[int, ...], Profile] = {}
            mechanical = rooted_numerator((0,) * (spec.u + 1), u=spec.u, z=spec.z)
            for profile_index, bridge in enumerate(legal_bridges(spec.u, spec.z), start=1):
                stop_if_requested()
                word = word_from_bridge(bridge, u=spec.u, z=spec.z)
                positions = one_positions(word)
                support = tuple(t for t, height in enumerate(bridge[:-1]) if height > 0)
                numerator = rooted_numerator(bridge, u=spec.u, z=spec.z)
                expected_positions = tuple(
                    mechanical_position - bridge[t]
                    for t, mechanical_position in enumerate(mechanical_positions(spec.u, spec.z))
                )
                if positions != expected_positions:
                    raise ArithmeticError("bridge and word one-positions disagree")
                if numerator != rho_by_definition(word) or numerator != translation_numerator(word):
                    raise ArithmeticError("independent profile numerator mismatch")
                profile = Profile(profile_index, bridge, word, positions, support, numerator)
                if word in words:
                    raise ArithmeticError("legal enumeration produced a duplicate word")
                words[word] = profile
                row_profiles.append(profile)
                profile_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "denominator": spec.denominator,
                        "profile_index": profile_index,
                        "bridge": json.dumps(bridge, separators=(",", ":")),
                        "word": "".join(map(str, word)),
                        "positions": json.dumps(positions, separators=(",", ":")),
                        "support": json.dumps(support, separators=(",", ":")),
                        "rho": numerator,
                        "rho_mod_D": numerator % spec.denominator,
                    }
                )
                state["profiles"] = int(state["profiles"]) + 1
                context = {**context, "profile_index": profile_index, "bridge": bridge, "word": word}
                persist()
                heartbeat()
            if len(row_profiles) != spec.expected_profiles:
                raise ArithmeticError("legal population audit failed")

            row_pairs = row_saturated = row_fibers = row_hard = row_hits = row_early = 0
            for b in range(1, spec.n + 1):
                for c in range(1, spec.u + 1):
                    stop_if_requested()
                    state["current_stage"] = "fibers"
                    state["current_pair"] = {"b": b, "c": c}
                    context = {"row_index": row_index, **asdict(spec), "b": b, "c": c}
                    grouped: dict[CarrierKey, list[Profile]] = defaultdict(list)
                    for profile in row_profiles:
                        grouped[carrier_key(profile, b=b, c=c)].append(profile)

                    boundary_modulus = (1 << b) * 3**c
                    saturated = boundary_modulus * spec.denominator > mechanical
                    pair_hard = pair_ambiguous_hard = pair_hits = 0
                    maximum_fiber = maximum_variable = 0
                    for fiber_index, (key, fiber_profiles) in enumerate(
                        sorted(
                            grouped.items(),
                            key=lambda item: (item[0].support, item[0].prefix, item[0].suffix),
                        ),
                        start=1,
                    ):
                        stop_if_requested()
                        state["current_fiber"] = fiber_index
                        context = {
                            "row_index": row_index,
                            **asdict(spec),
                            "b": b,
                            "c": c,
                            "fiber_index": fiber_index,
                            "support": key.support,
                            "prefix": key.prefix,
                            "suffix": key.suffix,
                        }
                        record, counters = _fiber_record(
                            spec,
                            fiber_profiles,
                            words,
                            key,
                            row_index=row_index,
                            b=b,
                            c=c,
                            fiber_index=fiber_index,
                            mechanical_numerator=mechanical,
                        )
                        fiber_writer.writerow(record)
                        pair_hard += counters["hard"]
                        pair_ambiguous_hard += counters["ambiguous_hard"]
                        pair_hits += counters["target_hits"]
                        maximum_fiber = max(maximum_fiber, counters["fiber_size"])
                        maximum_variable = max(maximum_variable, counters["variable_coordinates"])
                        state["fibers"] = int(state["fibers"]) + 1
                        state["hard_fibers"] = int(state["hard_fibers"]) + counters["hard"]
                        state["target_hits"] = int(state["target_hits"]) + counters["target_hits"]
                        state["lattice_pairs"] = int(state["lattice_pairs"]) + counters["lattice_pairs"]
                        state["unit_edges"] = int(state["unit_edges"]) + counters["unit_edges"]
                        row_fibers += 1
                        if int(state["fibers"]) % fiber_checkpoint_every == 0:
                            heartbeat(force=True)
                        else:
                            heartbeat()

                    pair_profiles = sum(len(items) for items in grouped.values())
                    if pair_profiles != spec.expected_profiles:
                        raise ArithmeticError("carrier partition does not cover the legal row")
                    envelope_excludes_all = saturated and pair_hard == 0
                    reconstructive_all = maximum_fiber == 1
                    early = envelope_excludes_all and not reconstructive_all
                    pair_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_index,
                            "n": spec.n,
                            "u": spec.u,
                            "z": spec.z,
                            "b": b,
                            "c": c,
                            "boundary_modulus": boundary_modulus,
                            "saturated": int(saturated),
                            "fibers": len(grouped),
                            "profiles": pair_profiles,
                            "hard_fibers": pair_hard,
                            "ambiguous_hard_fibers": pair_ambiguous_hard,
                            "target_hits": pair_hits,
                            "maximum_fiber_size": maximum_fiber,
                            "maximum_variable_coordinates": maximum_variable,
                            "envelope_excludes_all": int(envelope_excludes_all),
                            "reconstructive_all": int(reconstructive_all),
                            "exclusion_before_reconstruction": int(early),
                        }
                    )
                    state["pairs"] = int(state["pairs"]) + 1
                    state["saturated_pairs"] = int(state["saturated_pairs"]) + int(saturated)
                    state["early_pairs"] = int(state["early_pairs"]) + int(early)
                    row_pairs += 1
                    row_saturated += int(saturated)
                    row_hard += pair_hard
                    row_hits += pair_hits
                    row_early += int(early)
                    state["current_fiber"] = None
                    persist()
                    print(
                        f"[pair_complete] row={row_index}/{len(rows)} n={spec.n} u={spec.u} "
                        f"b={b} c={c} fibers={len(grouped)} saturated={int(saturated)} "
                        f"hard={pair_hard} early={int(early)}",
                        file=out,
                        flush=True,
                    )

            if row_pairs != spec.n * spec.u:
                raise ArithmeticError("row boundary-pair count mismatch")
            row_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "expected_profiles": spec.expected_profiles,
                    "profiles": len(row_profiles),
                    "boundary_pairs": row_pairs,
                    "saturated_pairs": row_saturated,
                    "fibers": row_fibers,
                    "hard_fibers": row_hard,
                    "target_hits": row_hits,
                    "exclusion_before_reconstruction_pairs": row_early,
                    "status": "complete",
                }
            )
            state["rows_completed"] = int(state["rows_completed"]) + 1
            state["current_stage"] = "row_complete"
            state["current_pair"] = None
            state["current_fiber"] = None
            _write_jsonl(
                events_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "row_complete",
                    "row_index": row_index,
                    "profiles": len(row_profiles),
                    "pairs": row_pairs,
                    "fibers": row_fibers,
                    "hard_fibers": row_hard,
                    "target_hits": row_hits,
                    "early_pairs": row_early,
                    **asdict(spec),
                },
            )
            persist()
            print(
                f"[row_complete] row={row_index}/{len(rows)} n={spec.n} u={spec.u} "
                f"profiles={len(row_profiles)} pairs={row_pairs} fibers={row_fibers}",
                file=out,
                flush=True,
            )

        state["status"] = "complete"
        state["current_stage"] = "complete"
        state["current_row"] = None
        state["current_pair"] = None
        state["current_fiber"] = None
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "complete",
                "rows_completed": state["rows_completed"],
                "profiles": state["profiles"],
                "pairs": state["pairs"],
                "fibers": state["fibers"],
            },
        )
        persist()
        print(
            f"[complete] rows={state['rows_completed']} profiles={state['profiles']} "
            f"pairs={state['pairs']} fibers={state['fibers']} elapsed={time.monotonic() - start:.2f}s",
            file=out,
            flush=True,
        )
        return state
    except ProbeStopped:
        state["status"] = "partial"
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "stopped",
                "stopped_by": state["stopped_by"],
                "context": context,
            },
        )
        persist()
        print(f"[stopped] by={state['stopped_by']} context={context}", file=out, flush=True)
        return state
    except Exception as error:
        state["status"] = "failed"
        state["failure"] = f"{type(error).__name__}: {error}"
        _write_jsonl(
            failures_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "kind": type(error).__name__,
                "message": str(error),
                "context": context,
            },
        )
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "failed",
                "failure": state["failure"],
                "context": context,
            },
        )
        persist()
        raise
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
        for handle in handles:
            handle.close()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", default=DEFAULT_ROWS)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--fiber-checkpoint-every", type=int, default=10)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=120.0)
    parser.add_argument("--session-name", default="ia142_ar0a_01")
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    state = run_probe(
        rows=parse_rows(args.rows),
        output_prefix=args.output_prefix,
        fiber_checkpoint_every=args.fiber_checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command or shlex.join(sys.argv),
    )
    return 0 if state["status"] in {"complete", "partial"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
