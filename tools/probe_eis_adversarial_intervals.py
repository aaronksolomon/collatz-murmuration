#!/usr/bin/env python3
"""Sample high-row EIS-R2 intervals with uniform controls and adversarial search."""

from __future__ import annotations

import argparse
import bisect
import csv
import hashlib
import itertools
import json
import math
import os
import random
import signal
import sys
import time
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import inverse_knight_unit

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

SCHEMA_VERSION = 1
DEFAULT_BANDS = "31,47,63,95,127,191,255,383,511,767,1023,1535,2047,4095,9999,19999"
SAMPLE_FIELDS = (
    "schema_version",
    "row_index",
    "family",
    "n",
    "u",
    "z",
    "mode",
    "sample_index",
    "proposal_index",
    "accepted",
    "endpoint_equal",
    "gcd_bits",
    "gcd_ratio",
    "component_count",
    "components_checked",
    "minimum_circuit_support",
    "circuit_checked_to",
    "difference_cells",
    "difference_span",
    "maximum_height",
    "left_digest",
    "right_digest",
)


@dataclass(frozen=True)
class OutputPaths:
    samples: Path
    rows: Path
    best: Path
    witnesses: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.samples, self.rows, self.best, self.witnesses, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class RowSpec:
    family: str
    n: int
    u: int
    z: int
    denominator: int


@dataclass
class RowContext:
    spec: RowSpec
    alpha: int
    q: int
    phase_weights: tuple[int, ...]
    q_powers: list[int]

    def ensure_height(self, height: int) -> None:
        while len(self.q_powers) <= height:
            self.q_powers.append(self.q_powers[-1] * self.q % self.spec.denominator)

    def column_sum(self, phase: int, height: int) -> int:
        self.ensure_height(height)
        modulus = self.spec.denominator
        return self.phase_weights[phase] * 2 * (1 - self.q_powers[height]) % modulus

    def interval_column_sum(self, phase: int, lower: int, upper: int) -> int:
        self.ensure_height(upper)
        modulus = self.spec.denominator
        return self.phase_weights[phase] * 2 * (self.q_powers[lower] - self.q_powers[upper]) % modulus


@dataclass
class BridgeState:
    bridge: list[int]
    ideal_sum: int
    endpoint: int


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        samples=prefix.with_name(prefix.name + "-samples.csv"),
        rows=prefix.with_name(prefix.name + "-rows.jsonl"),
        best=prefix.with_name(prefix.name + "-best.jsonl"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def sample_weak_composition(rng: random.Random, *, total: int, parts: int) -> tuple[int, ...]:
    """Draw a labeled weak composition exactly uniformly by stars and bars."""
    if total < 0 or parts < 1:
        raise ValueError("weak-composition parameters are invalid")
    if parts == 1:
        return (total,)
    cuts = sorted(rng.sample(range(total + parts - 1), parts - 1))
    previous = -1
    values = []
    for cut in (*cuts, total + parts - 1):
        values.append(cut - previous - 1)
        previous = cut
    return tuple(values)


def root_legal_bridge(gap: tuple[int, ...]) -> tuple[int, ...]:
    """Return the unique coprime maximum-walk legal bridge of ``gap``."""
    if not gap or any(value < 0 for value in gap):
        raise ValueError("gap word must be nonempty and nonnegative")
    u = len(gap)
    z = sum(gap)
    if not 0 < z < u or math.gcd(u, z) != 1:
        raise ValueError("maximum-walk sampler requires a coprime 0 < z < u row")
    prefix = 0
    centered = []
    for phase, value in enumerate(gap):
        centered.append(u * prefix - phase * z)
        prefix += value
    maximum = max(centered)
    roots = [phase for phase, value in enumerate(centered) if value == maximum]
    if len(roots) != 1:
        raise ArithmeticError("coprime centered walk did not have a unique maximum")
    shift = roots[0]
    rooted = gap[shift:] + gap[:shift]
    prefix = 0
    bridge = [0]
    for phase, value in enumerate(rooted, start=1):
        prefix += value
        bridge.append((phase * z) // u - prefix)
    if bridge[-1] != 0 or any(value < 0 for value in bridge):
        raise ArithmeticError("maximum-walk root failed legal bridge reconstruction")
    return tuple(bridge)


def random_legal_bridge(u: int, z: int, rng: random.Random) -> tuple[int, ...]:
    """Draw one exact uniform legal profile on a coprime row."""
    return root_legal_bridge(sample_weak_composition(rng, total=z, parts=u))


def legal_profile_count(u: int, z: int) -> int:
    """Return the rational-Catalan legal-profile population."""
    if math.gcd(u, z) != 1:
        raise ValueError("profile count requires coprime row coordinates")
    return math.comb(u + z, u) // (u + z)


def _valid_row(n: int, u: int) -> RowSpec | None:
    z = n - u
    if not (0 < z < u) or math.gcd(u, z) != 1:
        return None
    denominator = (1 << n) - 3**u
    if denominator <= 1:
        return None
    return RowSpec("", n, u, z, denominator)


def _nearest_valid(n: int, target: int) -> RowSpec:
    for distance in range(n):
        offsets = (0,) if distance == 0 else (-distance, distance)
        for offset in offsets:
            candidate = _valid_row(n, target + offset)
            if candidate is not None:
                return candidate
    raise ValueError(f"no positive coprime row at n={n}")


def row_panel(bands: tuple[int, ...]) -> tuple[RowSpec, ...]:
    """Return deterministic diagonal, middle, and near-critical rows."""
    rows: list[RowSpec] = []
    seen: set[tuple[int, int]] = set()
    for n in bands:
        if n < 5:
            raise ValueError("row bands must be at least five")
        candidates = (
            ("diagonal", _nearest_valid(n, (n + 1) // 2)),
            ("middle", _nearest_valid(n, round(3 * n / 5))),
            ("critical", _nearest_valid(n, int((n - 1e-10) / math.log2(3)))),
        )
        for family, row in candidates:
            key = (row.n, row.u)
            if key in seen:
                continue
            seen.add(key)
            rows.append(RowSpec(family, row.n, row.u, row.z, row.denominator))
    return tuple(rows)


def row_context(spec: RowSpec) -> RowContext:
    alpha = inverse_knight_unit(spec.u, spec.z, spec.denominator)
    alpha_powers = [1] * spec.u
    for exponent in range(1, spec.u):
        alpha_powers[exponent] = alpha_powers[exponent - 1] * alpha % spec.denominator
    weights = tuple(alpha_powers[phase * spec.z % spec.u] for phase in range(spec.u))
    return RowContext(
        spec=spec,
        alpha=alpha,
        q=pow(2, -1, spec.denominator),
        phase_weights=weights,
        q_powers=[1],
    )


def bridge_state(bridge: tuple[int, ...], context: RowContext) -> BridgeState:
    if len(bridge) != context.spec.u + 1:
        raise ValueError("bridge and row dimensions differ")
    ideal_sum = sum(context.column_sum(phase, bridge[phase]) for phase in range(context.spec.u))
    ideal_sum %= context.spec.denominator
    endpoint = (1 + (context.alpha - 1) * ideal_sum) % context.spec.denominator
    return BridgeState(list(bridge), ideal_sum, endpoint)


def _mutation_bounds(bridge: list[int], phase: int, *, u: int, z: int) -> tuple[int, int]:
    increment_before = (phase * z) // u - ((phase - 1) * z) // u
    increment_after = ((phase + 1) * z) // u - (phase * z) // u
    lower = max(0, bridge[phase + 1] - increment_after)
    upper = bridge[phase - 1] + increment_before
    return lower, upper


def mutate_state(state: BridgeState, context: RowContext, rng: random.Random) -> tuple[int, int, int, int] | None:
    """Apply one random legal single-phase mutation and return rollback data."""
    phase = rng.randrange(1, context.spec.u)
    lower, upper = _mutation_bounds(state.bridge, phase, u=context.spec.u, z=context.spec.z)
    old_height = state.bridge[phase]
    choices = upper - lower
    if choices <= 0:
        return None
    choice = rng.randrange(choices)
    new_height = lower + choice
    if new_height >= old_height:
        new_height += 1
    old_sum, old_endpoint = state.ideal_sum, state.endpoint
    modulus = context.spec.denominator
    state.ideal_sum = (
        state.ideal_sum - context.column_sum(phase, old_height) + context.column_sum(phase, new_height)
    ) % modulus
    state.endpoint = (1 + (context.alpha - 1) * state.ideal_sum) % modulus
    state.bridge[phase] = new_height
    return phase, old_height, old_sum, old_endpoint


def rollback_state(state: BridgeState, rollback: tuple[int, int, int, int]) -> None:
    phase, old_height, old_sum, old_endpoint = rollback
    state.bridge[phase] = old_height
    state.ideal_sum = old_sum
    state.endpoint = old_endpoint


def pair_score(left: BridgeState, right: BridgeState, modulus: int) -> tuple[int, int]:
    residual = (left.endpoint - right.endpoint) % modulus
    divisor = math.gcd(modulus, residual)
    return int(residual == 0), divisor.bit_length()


def _union(parent: dict[int, int], left: int, right: int) -> None:
    def root(value: int) -> int:
        while parent[value] != value:
            parent[value] = parent[parent[value]]
            value = parent[value]
        return value

    left_root, right_root = root(left), root(right)
    if left_root != right_root:
        parent[right_root] = left_root


def _components(
    left: BridgeState,
    right: BridgeState,
    context: RowContext,
) -> list[dict[str, object]]:
    u, z = context.spec.u, context.spec.z
    lower = [min(a, b) for a, b in zip(left.bridge[:-1], right.bridge[:-1], strict=True)]
    upper = [max(a, b) for a, b in zip(left.bridge[:-1], right.bridge[:-1], strict=True)]
    active = [phase for phase in range(u) if lower[phase] < upper[phase]]
    parent = {phase: phase for phase in active}
    active_set = set(active)
    for phase in active:
        next_phase = (phase + 1) % u
        if next_phase not in active_set:
            continue
        residue = phase * z % u
        carry = (residue + z) // u
        if max(lower[phase] + carry, lower[next_phase]) < min(upper[phase] + carry, upper[next_phase]):
            _union(parent, phase, next_phase)

    groups: dict[int, list[int]] = defaultdict(list)
    for phase in active:
        root = phase
        while parent[root] != root:
            root = parent[root]
        groups[root].append(phase)

    components = []
    modulus = context.spec.denominator
    for phases in groups.values():
        signs = {1 if left.bridge[phase] > right.bridge[phase] else -1 for phase in phases}
        if len(signs) != 1:
            raise ArithmeticError("one skew component crossed both sides of an ideal pair")
        columns = []
        weight_sum = 0
        size = 0
        minimum: int | None = None
        maximum: int | None = None
        for phase in sorted(phases):
            lo, hi = lower[phase], upper[phase]
            residue = phase * z % u
            column_min = residue + u * lo
            column_max = residue + u * (hi - 1)
            minimum = column_min if minimum is None else min(minimum, column_min)
            maximum = column_max if maximum is None else max(maximum, column_max)
            size += hi - lo
            weight_sum += context.interval_column_sum(phase, lo, hi)
            columns.append((phase, lo, hi))
        weight = (context.alpha - 1) * weight_sum % modulus
        components.append(
            {
                "columns": columns,
                "sign": signs.pop(),
                "size": size,
                "minimum": minimum,
                "maximum": maximum,
                "span": int(maximum) - int(minimum),
                "weight": weight,
            }
        )
    components.sort(key=lambda value: (int(value["minimum"]), int(value["size"])))
    signed_sum = sum(int(component["sign"]) * int(component["weight"]) for component in components) % modulus
    if signed_sum != (left.endpoint - right.endpoint) % modulus:
        raise ArithmeticError("compressed component weights failed the EIS-R2 endpoint identity")
    return components


def find_min_signed_circuit(  # noqa: C901
    components: list[dict[str, object]],
    *,
    modulus: int,
    component_cap: int,
    support_cap: int,
) -> tuple[list[int], list[int], int]:
    """Find a least-support signed component zero-sum through support four."""
    selected = sorted(
        range(len(components)),
        key=lambda index: (
            int(components[index]["size"]),
            int(components[index]["span"]),
            int(components[index]["minimum"]),
        ),
    )[:component_cap]
    weights = [int(components[index]["weight"]) % modulus for index in selected]
    if support_cap >= 1:
        for index, weight in enumerate(weights):
            if weight == 0:
                return [selected[index]], [1], len(selected)
    if support_cap >= 2:
        seen: dict[int, int] = {}
        for right, weight in enumerate(weights):
            if weight in seen:
                left = seen[weight]
                return [selected[left], selected[right]], [1, -1], len(selected)
            negative = -weight % modulus
            if negative in seen:
                left = seen[negative]
                return [selected[left], selected[right]], [1, 1], len(selected)
            seen.setdefault(weight, right)
    by_weight: dict[int, list[int]] = defaultdict(list)
    for index, weight in enumerate(weights):
        by_weight[weight].append(index)
    if support_cap >= 3:
        for left, middle in itertools.combinations(range(len(weights)), 2):
            for middle_sign in (1, -1):
                partial = (weights[left] + middle_sign * weights[middle]) % modulus
                for right_sign, target in ((1, -partial % modulus), (-1, partial)):
                    options = by_weight.get(target % modulus, [])
                    position = bisect.bisect_right(options, middle)
                    if position < len(options):
                        right = options[position]
                        return (
                            [selected[left], selected[middle], selected[right]],
                            [1, middle_sign, right_sign],
                            len(selected),
                        )
    if support_cap >= 4:
        tails: dict[int, list[tuple[int, int, int, int]]] = defaultdict(list)
        for left, right in itertools.combinations(range(len(weights)), 2):
            for left_sign in (1, -1):
                for right_sign in (1, -1):
                    value = (left_sign * weights[left] + right_sign * weights[right]) % modulus
                    tails[value].append((left, right, left_sign, right_sign))
        for records in tails.values():
            records.sort()
        for left, middle in itertools.combinations(range(len(weights)), 2):
            for middle_sign in (1, -1):
                target = -(weights[left] + middle_sign * weights[middle]) % modulus
                records = tails.get(target, [])
                position = bisect.bisect_right(records, (middle, len(weights), 1, 1))
                if position < len(records):
                    third, fourth, third_sign, fourth_sign = records[position]
                    return (
                        [selected[left], selected[middle], selected[third], selected[fourth]],
                        [1, middle_sign, third_sign, fourth_sign],
                        len(selected),
                    )
    return [], [], len(selected)


def bridge_digest(bridge: list[int]) -> str:
    encoded = ",".join(str(value) for value in bridge).encode()
    return hashlib.sha256(encoded).hexdigest()[:20]


def analyze_pair(
    left: BridgeState,
    right: BridgeState,
    context: RowContext,
    *,
    component_cap: int,
    support_cap: int,
) -> dict[str, object]:
    components = _components(left, right, context)
    indices, signs, checked = find_min_signed_circuit(
        components,
        modulus=context.spec.denominator,
        component_cap=component_cap,
        support_cap=support_cap,
    )
    difference_cells = sum(int(component["size"]) for component in components)
    minima = [int(component["minimum"]) for component in components]
    maxima = [int(component["maximum"]) for component in components]
    residual = (left.endpoint - right.endpoint) % context.spec.denominator
    divisor = math.gcd(context.spec.denominator, residual)
    return {
        "endpoint_equal": int(residual == 0),
        "gcd": divisor,
        "gcd_bits": divisor.bit_length(),
        "gcd_ratio": divisor.bit_length() / context.spec.denominator.bit_length(),
        "component_count": len(components),
        "components_checked": checked,
        "minimum_circuit_support": len(indices),
        "circuit_component_indices": indices,
        "circuit_signs": signs,
        "circuit_checked_to": support_cap,
        "difference_cells": difference_cells,
        "difference_span": max(maxima) - min(minima) if components else 0,
        "maximum_height": max(max(left.bridge), max(right.bridge)),
        "components": components,
        "left_digest": bridge_digest(left.bridge),
        "right_digest": bridge_digest(right.bridge),
    }


def _sample_record(
    *,
    row_index: int,
    spec: RowSpec,
    mode: str,
    sample_index: int,
    proposal_index: int,
    accepted: bool,
    analysis: dict[str, object],
) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "row_index": row_index,
        "family": spec.family,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "mode": mode,
        "sample_index": sample_index,
        "proposal_index": proposal_index,
        "accepted": int(accepted),
        **{field: analysis[field] for field in SAMPLE_FIELDS if field in analysis},
    }


def _append_json(handle: TextIO, value: object) -> None:
    handle.write(json.dumps(value, separators=(",", ":")) + "\n")
    handle.flush()


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _summary_text(state: dict[str, object], paths: OutputPaths) -> str:
    return "\n".join(
        [
            "# EIS Adversarial Interval Sample",
            "",
            f"Status: {state['status']}",
            "",
            f"- rows scheduled: `{state['rows_scheduled']}`",
            f"- rows completed: `{state['rows_completed']}`",
            f"- uniform pairs: `{state['uniform_pairs']}`",
            f"- adversarial proposals: `{state['adversarial_proposals']}`",
            f"- adversarial accepts: `{state['adversarial_accepts']}`",
            f"- exact interval analyses: `{state['interval_analyses']}`",
            f"- full endpoint collisions: `{state['endpoint_collisions']}`",
            f"- sampled circuits through support four: `{state['circuit_witnesses']}`",
            f"- samples: `{paths.samples}`",
            f"- row summaries: `{paths.rows}`",
            f"- best records: `{paths.best}`",
            f"- witnesses: `{paths.witnesses}`",
            f"- events: `{paths.events}`",
            f"- checkpoint: `{paths.checkpoint}`",
            f"- log: `{state['log_path']}`",
            f"- session: `{state['session_name']}`",
            f"- command: `{state['command']}`",
            "",
            "Uniform controls are exact profile-pair samples. Adversarial records are discovery samples "
            "and do not estimate row frequencies.",
            "",
        ]
    )


def _checkpoint(state: dict[str, object], paths: OutputPaths, handles: tuple[TextIO, ...]) -> None:
    state["elapsed_seconds"] = time.monotonic() - float(state["started_monotonic"])
    for handle in handles:
        handle.flush()
    _write_json_atomic(paths.checkpoint, state)
    paths.summary.write_text(_summary_text(state, paths), encoding="utf-8")


def _full_record(
    *,
    kind: str,
    row_index: int,
    spec: RowSpec,
    mode: str,
    sample_index: int,
    proposal_index: int,
    left: BridgeState,
    right: BridgeState,
    analysis: dict[str, object],
) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "kind": kind,
        "row_index": row_index,
        "family": spec.family,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "denominator": spec.denominator,
        "mode": mode,
        "sample_index": sample_index,
        "proposal_index": proposal_index,
        "left_bridge": left.bridge,
        "right_bridge": right.bridge,
        "left_endpoint": left.endpoint,
        "right_endpoint": right.endpoint,
        **analysis,
    }


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    bands: tuple[int, ...],
    output_prefix: Path,
    uniform_per_row: int,
    adversarial_per_row: int,
    stress_at_n: int,
    stress_uniform: int,
    stress_adversarial: int,
    analysis_every: int,
    stress_analysis_every: int,
    restart_every: int,
    random_acceptance: float,
    component_cap: int,
    checkpoint_every: int,
    heartbeat_seconds: float,
    seed: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    rows = row_panel(bands)
    if min(uniform_per_row, adversarial_per_row, stress_uniform, stress_adversarial) < 0:
        raise ValueError("sample budgets must be nonnegative")
    if min(analysis_every, stress_analysis_every, restart_every, component_cap, checkpoint_every) < 1:
        raise ValueError("interval parameters must be positive")
    if not 0 <= random_acceptance <= 1 or heartbeat_seconds <= 0:
        raise ValueError("acceptance and heartbeat parameters are invalid")
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.all_paths() if path.exists() or path.with_suffix(path.suffix + ".tmp").exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing artifacts: {existing}")
    for path in paths.streams():
        path.touch()

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "bands": list(bands),
        "row_panel": [asdict(row) for row in rows],
        "rows_scheduled": len(rows),
        "rows_completed": 0,
        "current_row": None,
        "current_mode": "initializing",
        "uniform_pairs": 0,
        "adversarial_proposals": 0,
        "adversarial_accepts": 0,
        "interval_analyses": 0,
        "endpoint_collisions": 0,
        "circuit_witnesses": 0,
        "best_gcd_bits": 0,
        "started_monotonic": time.monotonic(),
        "elapsed_seconds": 0.0,
        "seed": seed,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }
    rng = random.Random(seed)
    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    last_heartbeat = time.monotonic()

    try:
        with (
            paths.samples.open("a", newline="", encoding="utf-8") as sample_handle,
            paths.rows.open("a", encoding="utf-8") as row_handle,
            paths.best.open("a", encoding="utf-8") as best_handle,
            paths.witnesses.open("a", encoding="utf-8") as witness_handle,
            paths.events.open("a", encoding="utf-8") as event_handle,
        ):
            handles = (sample_handle, row_handle, best_handle, witness_handle, event_handle)
            writer = csv.DictWriter(sample_handle, fieldnames=SAMPLE_FIELDS)
            writer.writeheader()
            _append_json(event_handle, {"event": "started", "time": time.time(), "rows": [asdict(row) for row in rows]})
            _checkpoint(state, paths, handles)

            for row_index, spec in enumerate(rows, start=1):
                row_started = time.monotonic()
                state["current_row"] = asdict(spec)
                context = row_context(spec)
                is_stress = spec.n >= stress_at_n
                uniform_budget = stress_uniform if is_stress else uniform_per_row
                adversarial_budget = stress_adversarial if is_stress else adversarial_per_row
                interval_every = stress_analysis_every if is_stress else analysis_every
                row_counts: Counter[str] = Counter()
                best_score = (-1, -1)
                best_pair: tuple[BridgeState, BridgeState] | None = None
                witness_seen: set[tuple[object, ...]] = set()

                def service() -> bool:
                    nonlocal last_heartbeat
                    now = time.monotonic()
                    if now - last_heartbeat >= heartbeat_seconds:
                        print(
                            f"[heartbeat] row={row_index}/{len(rows)} n={spec.n} u={spec.u} z={spec.z} "
                            f"mode={state['current_mode']} uniform={state['uniform_pairs']} "
                            f"proposals={state['adversarial_proposals']} analyses={state['interval_analyses']} "
                            f"best_gcd_bits={state['best_gcd_bits']}",
                            file=out,
                            flush=True,
                        )
                        last_heartbeat = now
                    if deferred.signal_name:
                        state["status"] = f"stopped / signal {deferred.signal_name}"
                        _checkpoint(state, paths, handles)
                        return True
                    return False

                def retain(
                    left: BridgeState,
                    right: BridgeState,
                    *,
                    mode: str,
                    sample_index: int,
                    proposal_index: int,
                    accepted: bool,
                    kind: str | None = None,
                    support_cap: int = 3,
                ) -> dict[str, object]:
                    analysis = analyze_pair(
                        left,
                        right,
                        context,
                        component_cap=component_cap,
                        support_cap=support_cap,
                    )
                    state["interval_analyses"] = int(state["interval_analyses"]) + 1
                    row_counts["interval_analyses"] += 1
                    writer.writerow(
                        _sample_record(
                            row_index=row_index,
                            spec=spec,
                            mode=mode,
                            sample_index=sample_index,
                            proposal_index=proposal_index,
                            accepted=accepted,
                            analysis=analysis,
                        )
                    )
                    sample_handle.flush()
                    if kind:
                        record = _full_record(
                            kind=kind,
                            row_index=row_index,
                            spec=spec,
                            mode=mode,
                            sample_index=sample_index,
                            proposal_index=proposal_index,
                            left=left,
                            right=right,
                            analysis=analysis,
                        )
                        _append_json(best_handle, record)
                    if analysis["endpoint_equal"] or analysis["minimum_circuit_support"]:
                        circuit_indices = tuple(int(value) for value in analysis["circuit_component_indices"])
                        circuit_components = tuple(
                            (
                                int(analysis["components"][index]["weight"]),
                                int(analysis["components"][index]["size"]),
                                int(analysis["components"][index]["span"]),
                            )
                            for index in circuit_indices
                        )
                        witness_key = (
                            int(analysis["endpoint_equal"]),
                            tuple(int(value) for value in analysis["circuit_signs"]),
                            circuit_components,
                        )
                    else:
                        witness_key = None
                    if witness_key is not None and witness_key not in witness_seen:
                        witness_seen.add(witness_key)
                        if analysis["endpoint_equal"]:
                            state["endpoint_collisions"] = int(state["endpoint_collisions"]) + 1
                            row_counts["endpoint_collisions"] += 1
                        if analysis["minimum_circuit_support"]:
                            state["circuit_witnesses"] = int(state["circuit_witnesses"]) + 1
                            row_counts["circuit_witnesses"] += 1
                        record = _full_record(
                            kind="endpoint_collision" if analysis["endpoint_equal"] else "sampled_circuit",
                            row_index=row_index,
                            spec=spec,
                            mode=mode,
                            sample_index=sample_index,
                            proposal_index=proposal_index,
                            left=left,
                            right=right,
                            analysis=analysis,
                        )
                        _append_json(witness_handle, record)
                    return analysis

                state["current_mode"] = "uniform-control"
                for sample_index in range(1, uniform_budget + 1):
                    left = bridge_state(random_legal_bridge(spec.u, spec.z, rng), context)
                    right = bridge_state(random_legal_bridge(spec.u, spec.z, rng), context)
                    score = pair_score(left, right, spec.denominator)
                    analysis = retain(
                        left,
                        right,
                        mode="uniform",
                        sample_index=sample_index,
                        proposal_index=0,
                        accepted=True,
                        support_cap=2,
                    )
                    state["uniform_pairs"] = int(state["uniform_pairs"]) + 1
                    row_counts["uniform_pairs"] += 1
                    if score > best_score:
                        best_score = score
                        best_pair = (
                            BridgeState(left.bridge.copy(), left.ideal_sum, left.endpoint),
                            BridgeState(right.bridge.copy(), right.ideal_sum, right.endpoint),
                        )
                        state["best_gcd_bits"] = max(int(state["best_gcd_bits"]), score[1])
                        _append_json(
                            best_handle,
                            _full_record(
                                kind="uniform_row_best",
                                row_index=row_index,
                                spec=spec,
                                mode="uniform",
                                sample_index=sample_index,
                                proposal_index=0,
                                left=left,
                                right=right,
                                analysis=analysis,
                            ),
                        )
                    if sample_index % checkpoint_every == 0:
                        _checkpoint(state, paths, handles)
                    if service():
                        return state

                if best_pair is None:
                    best_pair = (
                        bridge_state(random_legal_bridge(spec.u, spec.z, rng), context),
                        bridge_state(random_legal_bridge(spec.u, spec.z, rng), context),
                    )
                    best_score = pair_score(*best_pair, spec.denominator)
                left, right = best_pair
                current_score = best_score
                state["current_mode"] = "adversarial"
                for proposal_index in range(1, adversarial_budget + 1):
                    target = left if rng.randrange(2) == 0 else right
                    rollback = mutate_state(target, context, rng)
                    state["adversarial_proposals"] = int(state["adversarial_proposals"]) + 1
                    row_counts["adversarial_proposals"] += 1
                    accepted = False
                    if rollback is not None:
                        proposed_score = pair_score(left, right, spec.denominator)
                        accepted = proposed_score >= current_score or rng.random() < random_acceptance
                        if accepted:
                            current_score = proposed_score
                            state["adversarial_accepts"] = int(state["adversarial_accepts"]) + 1
                            row_counts["adversarial_accepts"] += 1
                        else:
                            rollback_state(target, rollback)
                    if current_score > best_score:
                        best_score = current_score
                        best_pair = (
                            BridgeState(left.bridge.copy(), left.ideal_sum, left.endpoint),
                            BridgeState(right.bridge.copy(), right.ideal_sum, right.endpoint),
                        )
                        state["best_gcd_bits"] = max(int(state["best_gcd_bits"]), best_score[1])
                        retain(
                            left,
                            right,
                            mode="adversarial",
                            sample_index=0,
                            proposal_index=proposal_index,
                            accepted=accepted,
                            kind="adversarial_row_best",
                            support_cap=4,
                        )
                    elif proposal_index % interval_every == 0:
                        retain(
                            left,
                            right,
                            mode="adversarial",
                            sample_index=0,
                            proposal_index=proposal_index,
                            accepted=accepted,
                            support_cap=3,
                        )
                    if proposal_index % restart_every == 0 and best_pair is not None:
                        if rng.random() < 0.5:
                            left = bridge_state(random_legal_bridge(spec.u, spec.z, rng), context)
                        else:
                            right = bridge_state(random_legal_bridge(spec.u, spec.z, rng), context)
                        current_score = pair_score(left, right, spec.denominator)
                    if proposal_index % checkpoint_every == 0:
                        state["current_bridges"] = [left.bridge, right.bridge]
                        state["current_score"] = list(current_score)
                        _checkpoint(state, paths, handles)
                    if service():
                        return state

                final_analysis = retain(
                    left,
                    right,
                    mode="adversarial-final",
                    sample_index=0,
                    proposal_index=adversarial_budget,
                    accepted=True,
                    kind="row_final",
                    support_cap=4,
                )
                row_record = {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    **asdict(spec),
                    "denominator_bits": spec.denominator.bit_length(),
                    "legal_profile_count": legal_profile_count(spec.u, spec.z),
                    "uniform_budget": uniform_budget,
                    "adversarial_budget": adversarial_budget,
                    "analysis_every": interval_every,
                    "best_score": best_score,
                    "counts": dict(row_counts),
                    "final": {key: value for key, value in final_analysis.items() if key != "components"},
                    "elapsed_seconds": time.monotonic() - row_started,
                }
                _append_json(row_handle, row_record)
                state["rows_completed"] = int(state["rows_completed"]) + 1
                state.pop("current_bridges", None)
                _checkpoint(state, paths, handles)
                print(
                    f"[row] {row_index}/{len(rows)} family={spec.family} n={spec.n} u={spec.u} z={spec.z} "
                    f"best={best_score} analyses={row_counts['interval_analyses']} "
                    f"circuits={row_counts['circuit_witnesses']} elapsed={time.monotonic() - row_started:.2f}s",
                    file=out,
                    flush=True,
                )

            state["status"] = "complete"
            state["current_mode"] = "complete"
            state["current_row"] = None
            state.pop("current_score", None)
            _append_json(event_handle, {"event": "completed", "time": time.time()})
            _checkpoint(state, paths, handles)
            print(
                f"[complete] rows={state['rows_completed']} uniform={state['uniform_pairs']} "
                f"proposals={state['adversarial_proposals']} analyses={state['interval_analyses']}",
                file=out,
                flush=True,
            )
            return state
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bands", default=DEFAULT_BANDS)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--uniform-per-row", type=int, default=1_000)
    parser.add_argument("--adversarial-per-row", type=int, default=100_000)
    parser.add_argument("--stress-at-n", type=int, default=4_000)
    parser.add_argument("--stress-uniform", type=int, default=2)
    parser.add_argument("--stress-adversarial", type=int, default=20_000)
    parser.add_argument("--analysis-every", type=int, default=100)
    parser.add_argument("--stress-analysis-every", type=int, default=5_000)
    parser.add_argument("--restart-every", type=int, default=10_000)
    parser.add_argument("--random-acceptance", type=float, default=0.02)
    parser.add_argument("--component-cap", type=int, default=128)
    parser.add_argument("--checkpoint-every", type=int, default=1_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--seed", type=int, default=20260817)
    parser.add_argument("--session-name", default="eis_adv_01")
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", required=True)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    bands = tuple(int(value) for value in args.bands.split(",") if value)
    run_probe(
        bands=bands,
        output_prefix=args.output_prefix,
        uniform_per_row=args.uniform_per_row,
        adversarial_per_row=args.adversarial_per_row,
        stress_at_n=args.stress_at_n,
        stress_uniform=args.stress_uniform,
        stress_adversarial=args.stress_adversarial,
        analysis_every=args.analysis_every,
        stress_analysis_every=args.stress_analysis_every,
        restart_every=args.restart_every,
        random_acceptance=args.random_acceptance,
        component_cap=args.component_cap,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        seed=args.seed,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )


if __name__ == "__main__":
    main()
