#!/usr/bin/env python3
"""Exact last-hard frontier and covariant planted-target calibration."""

from __future__ import annotations

import argparse
import csv
import hashlib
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
from tools.probe_ia142_ar0a import CarrierKey, RowSpec, one_positions, parse_rows
from tools.probe_ut_charged_bridge import word_from_bridge

SCHEMA_VERSION = "ia14.2-ar0b-v1"
DEFAULT_ROWS = "5:3,7:4,8:5,9:5,11:6,12:7,13:7,13:8,15:8,16:9,17:9,17:10"
EXPECTED_HASHES = {
    "words": "e69d0ed00664a745baa58d47312e58bd6063407caa26fac0164d72f9004501b3",
    "rows": "8f31ad3c1c944364826f334f27f656d23bcb9205b1277f3d2da436bb9faf4c71",
}
PLANT_NAMES = ("low", "middle", "high")
PATH_NAMES = ("suffix", "prefix", "balanced")

TARGET_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "chart_offset",
    "chart_kind",
    "chart_maximum_numerator",
    "target_name",
    "target_kind",
    "plant_rank",
    "plant_profile_index",
    "plant_word",
    "plant_canonical_numerator",
    "root_multiplier",
    "target_residue",
    "exact_target_profiles",
)
PAIR_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "chart_offset",
    "chart_kind",
    "target_name",
    "target_kind",
    "target_residue",
    "b",
    "c",
    "boundary_modulus",
    "boundary_budget_bits",
    "saturated",
    "fibers",
    "profiles",
    "target_bearing_fibers",
    "exact_target_profiles",
    "envelope_hard_fibers",
    "false_hard_fibers",
    "resolved",
    "reconstructive_all",
    "maximum_fiber_size",
    "maximum_variable_coordinates",
    "resolved_before_reconstruction",
    "witness_id",
)
FRONTIER_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "chart_offset",
    "chart_kind",
    "target_name",
    "target_kind",
    "target_residue",
    "path",
    "path_length",
    "resolved_index",
    "resolved_b",
    "resolved_c",
    "resolved_modulus",
    "resolved_budget_bits",
    "resolved_maximum_fiber_size",
    "resolved_maximum_variable_coordinates",
    "reconstruction_index",
    "reconstruction_b",
    "reconstruction_c",
    "reconstruction_modulus",
    "reconstruction_budget_bits",
    "window_steps",
    "window_budget_bits",
    "resolution_before_reconstruction",
    "last_false_hard_index",
    "last_false_hard_b",
    "last_false_hard_c",
    "last_false_hard_witness_id",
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
    "charts",
    "targets",
    "target_pair_records",
    "frontier_records",
    "false_hard_witnesses",
    "zero_target_hits",
    "status",
)


@dataclass(frozen=True)
class InputPaths:
    words: Path
    rows: Path


@dataclass(frozen=True)
class OutputPaths:
    targets: Path
    pairs: Path
    frontiers: Path
    rows: Path
    witnesses: Path
    failures: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.targets,
            self.pairs,
            self.frontiers,
            self.rows,
            self.witnesses,
            self.failures,
            self.events,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class CanonicalProfile:
    index: int
    bridge: tuple[int, ...]
    word: tuple[int, ...]
    support: tuple[int, ...]
    numerator: int


@dataclass(frozen=True)
class ChartProfile:
    source: CanonicalProfile
    word: tuple[int, ...]
    positions: tuple[int, ...]
    numerator: int


@dataclass(frozen=True)
class TargetSpec:
    name: str
    kind: str
    residue: int
    plant_rank: int | None
    plant: CanonicalProfile | None
    root_multiplier: int


@dataclass(frozen=True)
class FiberInfo:
    key: CarrierKey
    profiles: tuple[ChartProfile, ...]
    rho_minus: int
    rho_plus: int
    p_minus: tuple[int, ...]
    p_plus: tuple[int, ...]
    variable_coordinates: int


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Internal cooperative-stop marker."""


def input_paths(prefix: Path) -> InputPaths:
    return InputPaths(
        words=prefix.with_name(prefix.name + "-words.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
    )


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        pairs=prefix.with_name(prefix.name + "-pairs.csv"),
        frontiers=prefix.with_name(prefix.name + "-frontiers.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def rotate_word(word: Sequence[int], offset: int) -> tuple[int, ...]:
    bits = tuple(word)
    offset %= len(bits)
    return bits[offset:] + bits[:offset]


def root_multipliers(word: Sequence[int], denominator: int) -> tuple[int, ...]:
    inverse_two = pow(2, -1, denominator)
    multiplier = 1
    values = []
    for bit in word:
        values.append(multiplier)
        multiplier = multiplier * (3 if bit else 1) * inverse_two % denominator
    if multiplier != 1:
        raise ArithmeticError("root multiplier orbit did not close")
    return tuple(values)


def chart_offsets(n: int) -> tuple[int, ...]:
    return 0, n // 2, n - 1


def plant_ranks(population: int) -> tuple[int, ...]:
    if population < 1:
        raise ValueError("plant population must be positive")
    return 0, (population - 1) // 2, population - 1


def boundary_paths(n: int, u: int) -> dict[str, tuple[tuple[int, int], ...]]:
    suffix = tuple((1, c) for c in range(1, u + 1))
    prefix = tuple((b, 1) for b in range(1, n + 1))
    balanced = [(1, 1)]
    b = c = 1
    log_three = math.log2(3)
    while b < n or c < u:
        if b == n:
            c += 1
        elif c == u:
            b += 1
        else:
            prefix_error = abs((b + 1) - c * log_three)
            suffix_error = abs(b - (c + 1) * log_three)
            if prefix_error <= suffix_error:
                b += 1
            else:
                c += 1
        balanced.append((b, c))
    return {"suffix": suffix, "prefix": prefix, "balanced": tuple(balanced)}


def carrier_key(profile: ChartProfile, *, b: int, c: int) -> CarrierKey:
    suffix_start = profile.positions[len(profile.positions) - c]
    return CarrierKey(
        support=profile.source.support,
        prefix=profile.word[:b],
        suffix=profile.word[suffix_start:],
    )


def target_jet_state(
    key: CarrierKey,
    *,
    target_residue: int,
    n: int,
    u: int,
    b: int,
    c: int,
) -> int:
    modulus_two = 1 << b
    modulus_three = 3**c
    prefix_weight = sum(key.prefix)
    prefix_state = (
        pow(3, -u, modulus_two) * target_residue - pow(3, -prefix_weight, modulus_two) * rho_by_definition(key.prefix)
    ) % modulus_two
    suffix_state = (
        pow(2, -len(key.suffix), modulus_three) * rho_by_definition(key.suffix)
        - pow(2, -n, modulus_three) * target_residue
    ) % modulus_three
    multiplier = ((suffix_state - prefix_state) * pow(modulus_two, -1, modulus_three)) % modulus_three
    return (prefix_state + modulus_two * multiplier) % (modulus_two * modulus_three)


def _fiber_info(key: CarrierKey, profiles: Sequence[ChartProfile]) -> FiberInfo:
    if not profiles:
        raise ArithmeticError("empty enumerated carrier fiber")
    positions = tuple(profile.positions for profile in profiles)
    p_minus = tuple(min(vector[t] for vector in positions) for t in range(len(positions[0])))
    p_plus = tuple(max(vector[t] for vector in positions) for t in range(len(positions[0])))
    numerators = tuple(profile.numerator for profile in profiles)
    return FiberInfo(
        key=key,
        profiles=tuple(profiles),
        rho_minus=min(numerators),
        rho_plus=max(numerators),
        p_minus=p_minus,
        p_plus=p_plus,
        variable_coordinates=sum(left < right for left, right in zip(p_minus, p_plus, strict=True)),
    )


def _chart_profiles(profiles: Sequence[CanonicalProfile], spec: RowSpec, offset: int) -> tuple[ChartProfile, ...]:
    chart = []
    for profile in profiles:
        word = rotate_word(profile.word, offset)
        numerator = rho_by_definition(word)
        multipliers = root_multipliers(profile.word, spec.denominator)
        expected_residue = multipliers[offset] * (profile.numerator % spec.denominator) % spec.denominator
        if numerator % spec.denominator != expected_residue:
            raise ArithmeticError("covariant root target identity failed")
        chart.append(ChartProfile(profile, word, one_positions(word), numerator))
    return tuple(chart)


def _targets(profiles: Sequence[CanonicalProfile], spec: RowSpec, offset: int) -> tuple[TargetSpec, ...]:
    ordered = sorted(profiles, key=lambda profile: (profile.numerator, profile.word))
    targets = [TargetSpec("zero", "zero", 0, None, None, 1)]
    for name, rank in zip(PLANT_NAMES, plant_ranks(len(ordered)), strict=True):
        plant = ordered[rank]
        multiplier = root_multipliers(plant.word, spec.denominator)[offset]
        residue = multiplier * (plant.numerator % spec.denominator) % spec.denominator
        direct = rho_by_definition(rotate_word(plant.word, offset)) % spec.denominator
        if residue != direct:
            raise ArithmeticError("planted target transport failed")
        targets.append(TargetSpec(name, "planted", residue, rank, plant, multiplier))
    return tuple(targets)


def load_profiles(  # noqa: C901
    *,
    inputs: InputPaths,
    rows: Sequence[RowSpec],
    expected_hashes: dict[str, str] | None,
) -> dict[tuple[int, int], tuple[CanonicalProfile, ...]]:
    if expected_hashes is not None:
        for name, path in (("words", inputs.words), ("rows", inputs.rows)):
            if sha256_file(path) != expected_hashes[name]:
                raise ArithmeticError(f"HC-0 {name} input hash mismatch")

    wanted = {(row.n, row.u): row for row in rows}
    certified: dict[tuple[int, int], dict[str, str]] = {}
    with inputs.rows.open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            key = int(record["n"]), int(record["u"])
            if key in wanted:
                certified[key] = record
    if set(certified) != set(wanted):
        raise ArithmeticError("HC-0 row input does not cover the requested panel")
    for key, spec in wanted.items():
        record = certified[key]
        if (
            record["status"] != "complete"
            or int(record["denominator"]) != spec.denominator
            or int(record["profiles"]) != spec.expected_profiles
            or int(record["expected_profiles"]) != spec.expected_profiles
        ):
            raise ArithmeticError("HC-0 row certification mismatch")

    loaded: dict[tuple[int, int], list[CanonicalProfile]] = defaultdict(list)
    with inputs.words.open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            key = int(record["n"]), int(record["u"])
            spec = wanted.get(key)
            if spec is None:
                continue
            word = tuple(int(bit) for bit in record["word"])
            bridge = tuple(json.loads(record["bridge"]))
            support = tuple(index for index, height in enumerate(bridge[:-1]) if height > 0)
            numerator = int(record["rho"])
            if (
                len(word) != spec.n
                or sum(word) != spec.u
                or word[0] != 1
                or len(bridge) != spec.u + 1
                or word_from_bridge(bridge, u=spec.u, z=spec.z) != word
                or rho_by_definition(word) != numerator
                or numerator % spec.denominator != int(record["rho_mod_D"])
                or len(support) != int(record["support"])
            ):
                raise ArithmeticError("HC-0 word record failed reconciliation")
            loaded[key].append(
                CanonicalProfile(
                    index=int(record["profile_index"]),
                    bridge=bridge,
                    word=word,
                    support=support,
                    numerator=numerator,
                )
            )

    result = {}
    for key, spec in wanted.items():
        profiles = tuple(sorted(loaded[key], key=lambda profile: profile.index))
        if len(profiles) != spec.expected_profiles or len({profile.word for profile in profiles}) != len(profiles):
            raise ArithmeticError("HC-0 profile population mismatch")
        result[key] = profiles
    return result


def _stable_key(key: CarrierKey) -> str:
    return json.dumps(
        {
            "support": key.support,
            "prefix": "".join(map(str, key.prefix)),
            "suffix": "".join(map(str, key.suffix)),
        },
        separators=(",", ":"),
        sort_keys=True,
    )


def evaluate_target_pair(
    *,
    spec: RowSpec,
    offset: int,
    target: TargetSpec,
    b: int,
    c: int,
    fibers: Sequence[FiberInfo],
    chart_maximum: int,
) -> tuple[dict[str, object], dict[str, object] | None]:
    modulus = (1 << b) * 3**c
    saturated = modulus * spec.denominator > chart_maximum
    maximum_fiber = max(len(fiber.profiles) for fiber in fibers)
    maximum_variable = max(fiber.variable_coordinates for fiber in fibers)
    target_bearing = exact_profiles = hard = false_hard = 0
    adversary: tuple[tuple[object, ...], dict[str, object]] | None = None

    for fiber_index, fiber in enumerate(fibers, start=1):
        state = target_jet_state(
            fiber.key,
            target_residue=target.residue,
            n=spec.n,
            u=spec.u,
            b=b,
            c=c,
        )
        target_numerator = target.residue + state * spec.denominator
        hits = tuple(profile for profile in fiber.profiles if profile.numerator % spec.denominator == target.residue)
        target_bearing += int(bool(hits))
        exact_profiles += len(hits)
        envelope_hard = saturated and fiber.rho_minus <= target_numerator <= fiber.rho_plus
        if hits and saturated:
            for profile in hits:
                quotient = (profile.numerator - target.residue) // spec.denominator
                if quotient != state:
                    raise ArithmeticError("exact target quotient disagrees with saturated CRT state")
            if not envelope_hard:
                raise ArithmeticError("exact target carrier lies outside its enumerated envelope")
        hard += int(envelope_hard)
        is_false_hard = envelope_hard and not hits
        false_hard += int(is_false_hard)
        if not is_false_hard:
            continue
        nearest = min(
            fiber.profiles,
            key=lambda profile: (abs(profile.numerator - target_numerator), profile.numerator, profile.word),
        )
        gap = abs(nearest.numerator - target_numerator)
        slack = min(target_numerator - fiber.rho_minus, fiber.rho_plus - target_numerator)
        key_text = _stable_key(fiber.key)
        witness = {
            "schema_version": SCHEMA_VERSION,
            "n": spec.n,
            "u": spec.u,
            "z": spec.z,
            "denominator": spec.denominator,
            "chart_offset": offset,
            "target_name": target.name,
            "target_kind": target.kind,
            "target_residue": target.residue,
            "b": b,
            "c": c,
            "fiber_index": fiber_index,
            "support": fiber.key.support,
            "prefix": "".join(map(str, fiber.key.prefix)),
            "suffix": "".join(map(str, fiber.key.suffix)),
            "fiber_size": len(fiber.profiles),
            "variable_coordinates": fiber.variable_coordinates,
            "p_minus": fiber.p_minus,
            "p_plus": fiber.p_plus,
            "rho_minus": fiber.rho_minus,
            "rho_plus": fiber.rho_plus,
            "jet_state": state,
            "target_numerator": target_numerator,
            "envelope_slack": slack,
            "exact_gap": gap,
            "nearest_profile_index": nearest.source.index,
            "nearest_word": "".join(map(str, nearest.word)),
            "nearest_numerator": nearest.numerator,
            "carrier_key": key_text,
        }
        score: tuple[object, ...] = (
            len(fiber.profiles),
            fiber.variable_coordinates,
            slack,
            key_text,
        )
        if adversary is None or score > adversary[0]:
            adversary = score, witness

    if target.kind == "zero" and exact_profiles:
        raise ArithmeticError("certified zero-free HC-0 row contains a zero target hit")
    resolved = saturated and false_hard == 0
    record = {
        "schema_version": SCHEMA_VERSION,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "chart_offset": offset,
        "chart_kind": "canonical" if offset == 0 else "rooted_control",
        "target_name": target.name,
        "target_kind": target.kind,
        "target_residue": target.residue,
        "b": b,
        "c": c,
        "boundary_modulus": modulus,
        "boundary_budget_bits": math.log2(modulus),
        "saturated": int(saturated),
        "fibers": len(fibers),
        "profiles": sum(len(fiber.profiles) for fiber in fibers),
        "target_bearing_fibers": target_bearing,
        "exact_target_profiles": exact_profiles,
        "envelope_hard_fibers": hard,
        "false_hard_fibers": false_hard,
        "resolved": int(resolved),
        "reconstructive_all": int(maximum_fiber == 1),
        "maximum_fiber_size": maximum_fiber,
        "maximum_variable_coordinates": maximum_variable,
        "resolved_before_reconstruction": int(resolved and maximum_fiber > 1),
        "witness_id": "",
    }
    return record, adversary[1] if adversary is not None else None


def summarize_frontier(
    *,
    spec: RowSpec,
    offset: int,
    target: TargetSpec,
    path_name: str,
    path: Sequence[tuple[int, int]],
    pair_records: dict[tuple[int, int], dict[str, object]],
) -> dict[str, object]:
    for index, pair in enumerate(path):
        if int(pair_records[pair]["resolved"]):
            resolved = index, pair_records[pair]
            break
    else:
        resolved = None
    reconstruction = next(
        (
            (index, pair_records[pair])
            for index, pair in enumerate(path)
            if int(pair_records[pair]["reconstructive_all"])
        ),
        None,
    )
    last_false = None
    if resolved is not None:
        for index, pair in enumerate(path[: resolved[0]]):
            record = pair_records[pair]
            if int(record["saturated"]) and int(record["false_hard_fibers"]) > 0:
                last_false = index, record

    resolved_index, resolved_record = resolved if resolved is not None else (None, None)
    reconstruction_index, reconstruction_record = reconstruction if reconstruction is not None else (None, None)
    window_steps = (
        reconstruction_index - resolved_index
        if resolved_index is not None and reconstruction_index is not None
        else None
    )
    window_budget = (
        float(reconstruction_record["boundary_budget_bits"]) - float(resolved_record["boundary_budget_bits"])
        if resolved_record is not None and reconstruction_record is not None
        else None
    )
    return {
        "schema_version": SCHEMA_VERSION,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "chart_offset": offset,
        "chart_kind": "canonical" if offset == 0 else "rooted_control",
        "target_name": target.name,
        "target_kind": target.kind,
        "target_residue": target.residue,
        "path": path_name,
        "path_length": len(path),
        "resolved_index": "" if resolved_index is None else resolved_index,
        "resolved_b": "" if resolved_record is None else resolved_record["b"],
        "resolved_c": "" if resolved_record is None else resolved_record["c"],
        "resolved_modulus": "" if resolved_record is None else resolved_record["boundary_modulus"],
        "resolved_budget_bits": "" if resolved_record is None else resolved_record["boundary_budget_bits"],
        "resolved_maximum_fiber_size": ("" if resolved_record is None else resolved_record["maximum_fiber_size"]),
        "resolved_maximum_variable_coordinates": (
            "" if resolved_record is None else resolved_record["maximum_variable_coordinates"]
        ),
        "reconstruction_index": "" if reconstruction_index is None else reconstruction_index,
        "reconstruction_b": "" if reconstruction_record is None else reconstruction_record["b"],
        "reconstruction_c": "" if reconstruction_record is None else reconstruction_record["c"],
        "reconstruction_modulus": ("" if reconstruction_record is None else reconstruction_record["boundary_modulus"]),
        "reconstruction_budget_bits": (
            "" if reconstruction_record is None else reconstruction_record["boundary_budget_bits"]
        ),
        "window_steps": "" if window_steps is None else window_steps,
        "window_budget_bits": "" if window_budget is None else window_budget,
        "resolution_before_reconstruction": int(window_steps is not None and window_steps > 0),
        "last_false_hard_index": "" if last_false is None else last_false[0],
        "last_false_hard_b": "" if last_false is None else last_false[1]["b"],
        "last_false_hard_c": "" if last_false is None else last_false[1]["c"],
        "last_false_hard_witness_id": "" if last_false is None else last_false[1]["witness_id"],
    }


def _durable_flush(handle: TextIO) -> None:
    handle.flush()
    os.fsync(handle.fileno())


def _write_atomic(path: Path, text: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        handle.write(text)
        _durable_flush(handle)
    temporary.replace(path)


def _write_jsonl(handle: TextIO, record: dict[str, object], *, durable: bool = False) -> None:
    handle.write(json.dumps(record, sort_keys=True) + "\n")
    if durable:
        _durable_flush(handle)


def _summary_text(
    state: dict[str, object],
    rows: Sequence[RowSpec],
    paths: OutputPaths,
    *,
    phase_name: str,
    input_prefix: Path,
    session_name: str,
    command: str,
    log_path: Path,
) -> str:
    domain = ", ".join(f"({row.n},{row.u},{row.z})" for row in rows)
    return f"""# IA14.2 {phase_name} — Operational Manifest

Status: {state["status"]}

Exact domain: {domain}

- schema: `{SCHEMA_VERSION}`
- input prefix: `{input_prefix}`
- session: `{session_name}`
- command: `{command}`
- status check: `screen -ls | rg {session_name}`
- log: `{log_path}`
- completed rows: {state["rows_completed"]}/{len(rows)}
- accepted canonical profiles: {state["profiles"]}
- completed root charts: {state["charts"]}
- target records: {state["targets"]}
- completed target/pair records: {state["pair_records"]}
- completed frontier records: {state["frontiers"]}
- false-hard witnesses: {state["witnesses"]}
- canonical zero early-resolution frontiers: {state["canonical_zero_early_frontiers"]}
- canonical planted early-resolution frontiers: {state["canonical_plant_early_frontiers"]}
- rooted zero early-resolution frontiers: {state["rooted_zero_early_frontiers"]}
- rooted planted early-resolution frontiers: {state["rooted_plant_early_frontiers"]}
- current stage: {state["current_stage"]}
- current row: {state["current_row"]}
- current chart: {state["current_chart"]}
- current pair: {state["current_pair"]}
- stopped by: {state["stopped_by"]}
- failure: {state["failure"]}

Artifacts: `{paths.targets}`, `{paths.pairs}`, `{paths.frontiers}`,
`{paths.rows}`, `{paths.witnesses}`, `{paths.failures}`, `{paths.events}`,
`{paths.checkpoint}`.

This manifest records an exact `{phase_name}` finite frontier run. Canonical
chart frontiers are theorem-facing; noncanonical root charts are enumerated
covariant controls. It does not establish an all-row scale transition.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    rows: Sequence[RowSpec],
    input_prefix: Path,
    output_prefix: Path,
    pair_checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    phase_name: str = "AR-0b Last-Hard Control Spike",
    expected_hashes: dict[str, str] | None = EXPECTED_HASHES,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if pair_checkpoint_every < 1 or heartbeat_seconds <= 0 or wall_seconds <= 0:
        raise ValueError("checkpoint and time controls must be positive")
    inputs = input_paths(input_prefix)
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
        "charts": 0,
        "targets": 0,
        "pair_records": 0,
        "frontiers": 0,
        "witnesses": 0,
        "canonical_zero_early_frontiers": 0,
        "canonical_plant_early_frontiers": 0,
        "rooted_zero_early_frontiers": 0,
        "rooted_plant_early_frontiers": 0,
        "current_stage": "opening",
        "current_row": None,
        "current_chart": None,
        "current_pair": None,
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
    (
        targets_handle,
        pairs_handle,
        frontiers_handle,
        rows_handle,
        witnesses_handle,
        failures_handle,
        events_handle,
    ) = handles
    target_writer = csv.DictWriter(targets_handle, fieldnames=TARGET_FIELDS)
    pair_writer = csv.DictWriter(pairs_handle, fieldnames=PAIR_FIELDS)
    frontier_writer = csv.DictWriter(frontiers_handle, fieldnames=FRONTIER_FIELDS)
    row_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
    for writer in (target_writer, pair_writer, frontier_writer, row_writer):
        writer.writeheader()
    for handle in handles:
        _durable_flush(handle)

    def persist() -> None:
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
                phase_name=phase_name,
                input_prefix=input_prefix,
                session_name=session_name,
                command=command,
                log_path=log_path,
            ),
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
                f"chart={state['current_chart']} pair={state['current_pair']} "
                f"records={state['pair_records']} elapsed={now - start:.2f}s",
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
                "input_hashes": expected_hashes,
                "session": session_name,
                "command": command,
            },
            durable=True,
        )
        persist()
        state["current_stage"] = "input_audit"
        profiles_by_row = load_profiles(inputs=inputs, rows=rows, expected_hashes=expected_hashes)
        state["profiles"] = sum(len(profiles) for profiles in profiles_by_row.values())
        persist()

        for row_index, spec in enumerate(rows, start=1):
            stop_if_requested()
            profiles = profiles_by_row[(spec.n, spec.u)]
            state["current_row"] = {"row_index": row_index, **asdict(spec)}
            row_pair_records = row_frontiers = row_witnesses = row_targets = 0
            row_zero_hits = sum(profile.numerator % spec.denominator == 0 for profile in profiles)
            if row_zero_hits:
                raise ArithmeticError("HC-0 input contains a canonical zero target hit")
            paths_by_name = boundary_paths(spec.n, spec.u)
            _write_jsonl(
                events_handle,
                {"schema_version": SCHEMA_VERSION, "event": "row_start", "row_index": row_index, **asdict(spec)},
                durable=True,
            )

            for offset in chart_offsets(spec.n):
                stop_if_requested()
                state["current_stage"] = "chart"
                state["current_chart"] = offset
                chart = _chart_profiles(profiles, spec, offset)
                chart_maximum = max(profile.numerator for profile in chart)
                targets = _targets(profiles, spec, offset)
                target_records: dict[str, dict[tuple[int, int], dict[str, object]]] = {
                    target.name: {} for target in targets
                }

                for target in targets:
                    exact_target_profiles = sum(
                        profile.numerator % spec.denominator == target.residue for profile in chart
                    )
                    if target.kind == "planted" and exact_target_profiles < 1:
                        raise ArithmeticError("covariant planted target is absent from its root chart")
                    target_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_index,
                            "n": spec.n,
                            "u": spec.u,
                            "z": spec.z,
                            "chart_offset": offset,
                            "chart_kind": "canonical" if offset == 0 else "rooted_control",
                            "chart_maximum_numerator": chart_maximum,
                            "target_name": target.name,
                            "target_kind": target.kind,
                            "plant_rank": "" if target.plant_rank is None else target.plant_rank,
                            "plant_profile_index": "" if target.plant is None else target.plant.index,
                            "plant_word": "" if target.plant is None else "".join(map(str, target.plant.word)),
                            "plant_canonical_numerator": "" if target.plant is None else target.plant.numerator,
                            "root_multiplier": target.root_multiplier,
                            "target_residue": target.residue,
                            "exact_target_profiles": exact_target_profiles,
                        }
                    )
                    state["targets"] = int(state["targets"]) + 1
                    row_targets += 1

                for b in range(1, spec.n + 1):
                    for c in range(1, spec.u + 1):
                        stop_if_requested()
                        state["current_stage"] = "target_pairs"
                        state["current_pair"] = {"b": b, "c": c}
                        context = {
                            "row_index": row_index,
                            **asdict(spec),
                            "chart_offset": offset,
                            "b": b,
                            "c": c,
                        }
                        grouped: dict[CarrierKey, list[ChartProfile]] = defaultdict(list)
                        for profile in chart:
                            grouped[carrier_key(profile, b=b, c=c)].append(profile)
                        fibers = tuple(
                            _fiber_info(key, fiber_profiles)
                            for key, fiber_profiles in sorted(
                                grouped.items(),
                                key=lambda item: (item[0].support, item[0].prefix, item[0].suffix),
                            )
                        )
                        if sum(len(fiber.profiles) for fiber in fibers) != spec.expected_profiles:
                            raise ArithmeticError("chart carrier partition does not cover the row")

                        for target in targets:
                            record, witness = evaluate_target_pair(
                                spec=spec,
                                offset=offset,
                                target=target,
                                b=b,
                                c=c,
                                fibers=fibers,
                                chart_maximum=chart_maximum,
                            )
                            record["row_index"] = row_index
                            witness_id = ""
                            if witness is not None:
                                witness_id = f"r{row_index}-j{offset}-{target.name}-b{b}-c{c}"
                                witness["witness_id"] = witness_id
                                witness["row_index"] = row_index
                                _write_jsonl(witnesses_handle, witness)
                                state["witnesses"] = int(state["witnesses"]) + 1
                                row_witnesses += 1
                            record["witness_id"] = witness_id
                            pair_writer.writerow(record)
                            target_records[target.name][(b, c)] = record
                            state["pair_records"] = int(state["pair_records"]) + 1
                            row_pair_records += 1
                            if int(state["pair_records"]) % pair_checkpoint_every == 0:
                                heartbeat(force=True)
                            else:
                                heartbeat()

                state["current_stage"] = "frontiers"
                state["current_pair"] = None
                for target in targets:
                    for path_name in PATH_NAMES:
                        frontier = summarize_frontier(
                            spec=spec,
                            offset=offset,
                            target=target,
                            path_name=path_name,
                            path=paths_by_name[path_name],
                            pair_records=target_records[target.name],
                        )
                        frontier["row_index"] = row_index
                        frontier_writer.writerow(frontier)
                        state["frontiers"] = int(state["frontiers"]) + 1
                        row_frontiers += 1
                        if int(frontier["resolution_before_reconstruction"]):
                            chart_kind = "canonical" if offset == 0 else "rooted"
                            target_kind = "zero" if target.kind == "zero" else "plant"
                            counter = f"{chart_kind}_{target_kind}_early_frontiers"
                            state[counter] = int(state[counter]) + 1
                state["charts"] = int(state["charts"]) + 1
                persist()
                print(
                    f"[chart_complete] row={row_index}/{len(rows)} n={spec.n} u={spec.u} "
                    f"offset={offset} targets={len(targets)} records={spec.n * spec.u * len(targets)}",
                    file=out,
                    flush=True,
                )

            row_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "expected_profiles": spec.expected_profiles,
                    "profiles": len(profiles),
                    "charts": len(chart_offsets(spec.n)),
                    "targets": row_targets,
                    "target_pair_records": row_pair_records,
                    "frontier_records": row_frontiers,
                    "false_hard_witnesses": row_witnesses,
                    "zero_target_hits": row_zero_hits,
                    "status": "complete",
                }
            )
            state["rows_completed"] = int(state["rows_completed"]) + 1
            state["current_stage"] = "row_complete"
            state["current_chart"] = None
            state["current_pair"] = None
            _write_jsonl(
                events_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "row_complete",
                    "row_index": row_index,
                    "profiles": len(profiles),
                    "pair_records": row_pair_records,
                    "frontiers": row_frontiers,
                    "witnesses": row_witnesses,
                    **asdict(spec),
                },
                durable=True,
            )
            persist()
            print(
                f"[row_complete] row={row_index}/{len(rows)} n={spec.n} u={spec.u} "
                f"profiles={len(profiles)} pair_records={row_pair_records} frontiers={row_frontiers}",
                file=out,
                flush=True,
            )

        state["status"] = "complete"
        state["current_stage"] = "complete"
        state["current_row"] = None
        state["current_chart"] = None
        state["current_pair"] = None
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "complete",
                "rows_completed": state["rows_completed"],
                "pair_records": state["pair_records"],
                "frontiers": state["frontiers"],
            },
            durable=True,
        )
        persist()
        print(
            f"[complete] rows={state['rows_completed']} profiles={state['profiles']} "
            f"records={state['pair_records']} frontiers={state['frontiers']} "
            f"elapsed={time.monotonic() - start:.2f}s",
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
            durable=True,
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
            durable=True,
        )
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "failed",
                "failure": state["failure"],
                "context": context,
            },
            durable=True,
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
    parser.add_argument("--input-prefix", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--pair-checkpoint-every", type=int, default=25)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=180.0)
    parser.add_argument("--session-name", default="ia142_ar0b_01")
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command")
    parser.add_argument("--phase-name", default="AR-0b Last-Hard Control Spike")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    state = run_probe(
        rows=parse_rows(args.rows),
        input_prefix=args.input_prefix,
        output_prefix=args.output_prefix,
        pair_checkpoint_every=args.pair_checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command or shlex.join(sys.argv),
        phase_name=args.phase_name,
    )
    return 0 if state["status"] in {"complete", "partial"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
