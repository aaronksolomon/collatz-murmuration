#!/usr/bin/env python3
"""Sample small-prime local-target closure on large coprime IA rows."""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import random
import signal
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Callable, Iterable, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_eis_adversarial_intervals import random_legal_bridge
from tools.probe_ia11_endpoint_audit import flat_endpoint, ideal_from_bridge, inverse_knight_unit

SCHEMA_VERSION = 1
DEFAULT_ROWS = "127:77:5,127:74:7,127:75:23,1023:613:5,1023:610:17,1023:619:29"

PROFILE_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "prime_power",
    "sample_index",
    "ideal_size",
    "endpoint",
    "target_hit",
    "bridge_digest",
)
PAIR_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "prime_power",
    "pair_index",
    "left_target_index",
    "right_target_index",
    "meet_endpoint",
    "join_endpoint",
    "meet_target",
    "join_target",
    "left_digest",
    "right_digest",
    "meet_digest",
    "join_digest",
)
CHAIN_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "prime_power",
    "chain_index",
    "chain_seed",
    "gap_count",
    "target_count",
    "first_target_position",
    "last_target_position",
    "convexity_witness",
    "lower_position",
    "middle_position",
    "upper_position",
)


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    pairs: Path
    chains: Path
    witnesses: Path
    rows: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.profiles, self.pairs, self.chains, self.witnesses, self.rows, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class RowSpec:
    n: int
    u: int
    z: int
    prime: int
    prime_power: int
    denominator_bits: int


@dataclass(frozen=True)
class LocalContext:
    spec: RowSpec
    alpha: int
    phase_weights: tuple[int, ...]
    inverse_two_powers: tuple[int, ...]

    def endpoint(self, bridge: Sequence[int]) -> int:
        if len(bridge) != self.spec.u + 1:
            raise ValueError("bridge and row dimensions differ")
        modulus = self.spec.prime_power
        ideal_sum = sum(
            self.phase_weights[phase] * 2 * (1 - self.inverse_two_powers[int(bridge[phase])])
            for phase in range(self.spec.u)
        )
        return (1 + (self.alpha - 1) * ideal_sum) % modulus


@dataclass(frozen=True)
class GapPoset:
    gaps: tuple[int, ...]
    successors: tuple[tuple[int, ...], ...]
    indegrees: tuple[int, ...]
    endpoint_deltas: tuple[int, ...]
    phases: tuple[int, ...]


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        pairs=prefix.with_name(prefix.name + "-pairs.csv"),
        chains=prefix.with_name(prefix.name + "-chains.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        rows=prefix.with_name(prefix.name + "-rows.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def exact_prime_power(n: int, u: int, prime: int) -> tuple[int, int]:
    """Return ``(D, q^e)`` after verifying ``q^e || D``."""
    z = n - u
    if not (0 < z < u) or math.gcd(u, z) != 1:
        raise ValueError("rows require coprime 0 < z < u")
    denominator = (1 << n) - 3**u
    if denominator <= 1:
        raise ValueError("row is outside the positive-D regime")
    if prime < 5 or any(prime % divisor == 0 for divisor in range(2, math.isqrt(prime) + 1)):
        raise ValueError("local modulus base must be a prime at least five")
    if denominator % prime:
        raise ValueError(f"prime {prime} does not divide D on row ({n},{u},{z})")
    prime_power = 1
    remaining = denominator
    while remaining % prime == 0:
        remaining //= prime
        prime_power *= prime
    if denominator % prime_power or denominator % (prime_power * prime) == 0:
        raise ArithmeticError("prime-power valuation check failed")
    return denominator, prime_power


def parse_rows(value: str) -> tuple[RowSpec, ...]:
    rows = []
    seen: set[tuple[int, int, int]] = set()
    for item in value.split(","):
        try:
            n_text, u_text, prime_text = item.split(":")
            n, u, prime = int(n_text), int(u_text), int(prime_text)
        except ValueError as error:
            raise ValueError("rows must use comma-separated n:u:prime triples") from error
        key = n, u, prime
        if key in seen:
            raise ValueError("row list contains a duplicate")
        seen.add(key)
        denominator, prime_power = exact_prime_power(n, u, prime)
        rows.append(RowSpec(n, u, n - u, prime, prime_power, denominator.bit_length()))
    if not rows:
        raise ValueError("at least one row is required")
    return tuple(rows)


def local_context(spec: RowSpec) -> LocalContext:
    modulus = spec.prime_power
    alpha = inverse_knight_unit(spec.u, spec.z, modulus)
    powers = [1] * spec.u
    for exponent in range(1, spec.u):
        powers[exponent] = powers[exponent - 1] * alpha % modulus
    phase_weights = tuple(powers[phase * spec.z % spec.u] for phase in range(spec.u))
    inverse_two = pow(2, -1, modulus)
    inverse_two_powers = [1]
    for _ in range(spec.z):
        inverse_two_powers.append(inverse_two_powers[-1] * inverse_two % modulus)
    return LocalContext(spec, alpha, phase_weights, tuple(inverse_two_powers))


def bridge_digest(bridge: Sequence[int]) -> str:
    encoded = ",".join(str(int(value)) for value in bridge).encode()
    return hashlib.sha256(encoded).hexdigest()[:20]


def wilson_interval(successes: int, total: int, z_score: float = 1.959963984540054) -> tuple[float, float]:
    if total <= 0 or not 0 <= successes <= total:
        raise ValueError("Wilson interval counts are invalid")
    proportion = successes / total
    factor = z_score**2 / total
    center = (proportion + factor / 2) / (1 + factor)
    radius = z_score * math.sqrt(proportion * (1 - proportion) / total + factor / (4 * total)) / (1 + factor)
    return center - radius, center + radius


def gap_values(u: int, z: int) -> tuple[int, ...]:
    values = set()
    for p_value in range(1, z):
        for q_value in range(1, u):
            gap = u * z - p_value * u - q_value * z
            if gap <= 0:
                break
            values.add(gap)
    expected = (u - 1) * (z - 1) // 2
    if len(values) != expected:
        raise ArithmeticError("gap-poset cardinality is incorrect")
    return tuple(sorted(values))


def build_gap_poset(context: LocalContext) -> GapPoset:
    spec = context.spec
    gaps = gap_values(spec.u, spec.z)
    indices = {gap: index for index, gap in enumerate(gaps)}
    successors = []
    indegrees = []
    deltas = []
    phases = []
    inverse_z = pow(spec.z, -1, spec.u)
    modulus = spec.prime_power
    for gap in gaps:
        successors.append(tuple(indices[value] for value in (gap + spec.u, gap + spec.z) if value in indices))
        indegrees.append(sum(value in indices for value in (gap - spec.u, gap - spec.z)))
        deltas.append((context.alpha - 1) * pow(context.alpha, gap, modulus) % modulus)
        phases.append((gap % spec.u) * inverse_z % spec.u)
    return GapPoset(gaps, tuple(successors), tuple(indegrees), tuple(deltas), tuple(phases))


def _verify_witness_bridges(
    context: LocalContext,
    lower: Sequence[int],
    middle: Sequence[int],
    upper: Sequence[int],
    expected: tuple[int, int, int],
) -> None:
    ideals = [ideal_from_bridge(context.spec.u, context.spec.z, bridge) for bridge in (lower, middle, upper)]
    if not ideals[0] < ideals[1] < ideals[2]:
        raise ArithmeticError("retained order witness is not strictly nested")
    endpoints = tuple(flat_endpoint(ideal, alpha=context.alpha, modulus=context.spec.prime_power) for ideal in ideals)
    if endpoints != expected or tuple(context.endpoint(bridge) for bridge in (lower, middle, upper)) != expected:
        raise ArithmeticError("retained witness endpoint verification failed")


def sample_chain(
    context: LocalContext,
    poset: GapPoset,
    *,
    seed: int,
    service: Callable[[int], None] | None = None,
) -> tuple[dict[str, int | bool | None], dict[str, object] | None]:
    """Return one complete random maximal-chain summary and first convexity witness."""
    rng = random.Random(seed)
    indegrees = list(poset.indegrees)
    available = [index for index, degree in enumerate(indegrees) if degree == 0]
    heights = [0] * (context.spec.u + 1)
    endpoint = 1 % context.spec.prime_power
    target_positions: list[int] = []
    lower_position: int | None = None
    middle_position: int | None = None
    lower_bridge: tuple[int, ...] | None = None
    middle_bridge: tuple[int, ...] | None = None
    middle_endpoint: int | None = None
    witness: dict[str, object] | None = None
    for position in range(1, len(poset.gaps) + 1):
        choice = rng.randrange(len(available))
        cell_index = available[choice]
        available[choice] = available[-1]
        available.pop()
        heights[poset.phases[cell_index]] += 1
        endpoint = (endpoint + poset.endpoint_deltas[cell_index]) % context.spec.prime_power
        for successor in poset.successors[cell_index]:
            indegrees[successor] -= 1
            if indegrees[successor] == 0:
                available.append(successor)
        if endpoint == 0:
            target_positions.append(position)
            if lower_position is None:
                lower_position = position
                lower_bridge = tuple(heights)
            elif middle_position is not None and witness is None:
                upper_bridge = tuple(heights)
                assert lower_bridge is not None and middle_bridge is not None and middle_endpoint is not None
                _verify_witness_bridges(
                    context,
                    lower_bridge,
                    middle_bridge,
                    upper_bridge,
                    (0, middle_endpoint, 0),
                )
                witness = {
                    "predicate": "order_and_chain_convex",
                    "chain_seed": seed,
                    "lower_position": lower_position,
                    "middle_position": middle_position,
                    "upper_position": position,
                    "lower_bridge": lower_bridge,
                    "middle_bridge": middle_bridge,
                    "upper_bridge": upper_bridge,
                    "verified_endpoints": [0, middle_endpoint, 0],
                }
        elif lower_position is not None and middle_position is None:
            middle_position = position
            middle_bridge = tuple(heights)
            middle_endpoint = endpoint
        if service is not None and position % 1000 == 0:
            service(position)
    if any(degree != 0 for degree in indegrees) or available:
        raise ArithmeticError("random extension did not exhaust the gap poset")
    summary: dict[str, int | bool | None] = {
        "gap_count": len(poset.gaps),
        "target_count": len(target_positions),
        "first_target_position": target_positions[0] if target_positions else None,
        "last_target_position": target_positions[-1] if target_positions else None,
        "convexity_witness": witness is not None,
        "lower_position": witness["lower_position"] if witness else None,
        "middle_position": witness["middle_position"] if witness else None,
        "upper_position": witness["upper_position"] if witness else None,
    }
    return summary, witness


def _derive_seed(seed: int, row_index: int, mode: str, index: int = 0) -> int:
    digest = hashlib.sha256(f"{seed}:{row_index}:{mode}:{index}".encode()).digest()
    return int.from_bytes(digest[:8], "big")


def _append_json(handle: TextIO, value: dict[str, object]) -> None:
    handle.write(json.dumps(value, separators=(",", ":"), sort_keys=True) + "\n")
    handle.flush()


def _write_json_atomic(path: Path, value: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _summary_text(state: dict[str, object]) -> str:
    return "\n".join(
        [
            "# EIS High-Row Local-Target Pilot",
            "",
            f"Status: {state['status']}",
            "",
            f"- rows scheduled: `{state['rows_scheduled']}`",
            f"- rows completed: `{state['rows_completed']}`",
            f"- uniform profiles: `{state['uniform_profiles']}`",
            f"- target profiles: `{state['target_profiles']}`",
            f"- target pairs tested: `{state['pairs_tested']}`",
            f"- meet failures: `{state['meet_failures']}`",
            f"- join failures: `{state['join_failures']}`",
            f"- chains completed: `{state['chains_completed']}`",
            f"- chain states visited: `{state['chain_states']}`",
            f"- chain target states: `{state['chain_target_states']}`",
            f"- convexity witnesses: `{state['convexity_witnesses']}`",
            f"- output prefix: `{state['output_prefix']}`",
            f"- log: `{state['log_path']}`",
            f"- session: `{state['session_name']}`",
            f"- command: `{state['command']}`",
            "",
            "Uniform profiles are exact samples. Pair and chain records are discovery samples. ",
            "All retained failures are exact finite witnesses; no absence result is asserted.",
            "",
        ]
    )


def _checkpoint(state: dict[str, object], paths: OutputPaths, handles: Iterable[TextIO] = ()) -> None:
    for handle in handles:
        handle.flush()
    state["updated_unix"] = time.time()
    _write_json_atomic(paths.checkpoint, state)
    paths.summary.write_text(_summary_text(state), encoding="utf-8")


def _verified_pair_witness(
    context: LocalContext,
    *,
    predicate: str,
    left: Sequence[int],
    right: Sequence[int],
    result: Sequence[int],
) -> dict[str, object]:
    modulus = context.spec.prime_power
    ideals = [ideal_from_bridge(context.spec.u, context.spec.z, bridge) for bridge in (left, right, result)]
    endpoints = [flat_endpoint(ideal, alpha=context.alpha, modulus=modulus) for ideal in ideals]
    if endpoints[:2] != [0, 0] or endpoints[2] == 0:
        raise ArithmeticError("pair witness endpoint verification failed")
    if predicate == "meet_closed" and ideals[2] != ideals[0] & ideals[1]:
        raise ArithmeticError("meet witness ideal is incorrect")
    if predicate == "join_closed" and ideals[2] != ideals[0] | ideals[1]:
        raise ArithmeticError("join witness ideal is incorrect")
    return {
        "predicate": predicate,
        "left_bridge": tuple(left),
        "right_bridge": tuple(right),
        "result_bridge": tuple(result),
        "verified_endpoints": endpoints,
    }


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    rows: tuple[RowSpec, ...],
    output_prefix: Path,
    uniform_per_row: int,
    pair_budget: int,
    chains_per_row: int,
    checkpoint_every: int,
    heartbeat_seconds: float,
    seed: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if uniform_per_row < 1 or min(pair_budget, chains_per_row) < 0 or checkpoint_every < 1:
        raise ValueError("probe budgets are invalid")
    if heartbeat_seconds <= 0:
        raise ValueError("heartbeat interval must be positive")
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.all_paths() if path.exists() or path.with_suffix(path.suffix + ".tmp").exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing artifacts: {existing}")
    for path in paths.streams():
        path.touch()
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "rows": [asdict(row) for row in rows],
        "rows_scheduled": len(rows),
        "rows_completed": 0,
        "uniform_profiles": 0,
        "target_profiles": 0,
        "pairs_tested": 0,
        "meet_failures": 0,
        "join_failures": 0,
        "chains_completed": 0,
        "chain_states": 0,
        "chain_target_states": 0,
        "convexity_witnesses": 0,
        "current": None,
        "seed": seed,
        "output_prefix": str(output_prefix),
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": time.time(),
    }
    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    last_heartbeat = time.monotonic()
    try:
        with (
            paths.profiles.open("a", newline="", encoding="utf-8") as profile_handle,
            paths.pairs.open("a", newline="", encoding="utf-8") as pair_handle,
            paths.chains.open("a", newline="", encoding="utf-8") as chain_handle,
            paths.witnesses.open("a", encoding="utf-8") as witness_handle,
            paths.rows.open("a", encoding="utf-8") as row_handle,
            paths.events.open("a", encoding="utf-8") as event_handle,
        ):
            handles = (profile_handle, pair_handle, chain_handle, witness_handle, row_handle, event_handle)
            profile_writer = csv.DictWriter(profile_handle, fieldnames=PROFILE_FIELDS)
            pair_writer = csv.DictWriter(pair_handle, fieldnames=PAIR_FIELDS)
            chain_writer = csv.DictWriter(chain_handle, fieldnames=CHAIN_FIELDS)
            for writer in (profile_writer, pair_writer, chain_writer):
                writer.writeheader()
            _append_json(event_handle, {"event": "started", "rows": state["rows"], "time": time.time()})
            _checkpoint(state, paths, handles)

            def service(*, force: bool = False) -> None:
                nonlocal last_heartbeat
                now = time.monotonic()
                if force or now - last_heartbeat >= heartbeat_seconds:
                    print(
                        f"[heartbeat] current={state['current']} profiles={state['uniform_profiles']} "
                        f"pairs={state['pairs_tested']} chains={state['chains_completed']} "
                        f"convexity={state['convexity_witnesses']}",
                        file=out,
                        flush=True,
                    )
                    last_heartbeat = now
                if deferred.signal_name:
                    state["status"] = f"stopped / signal {deferred.signal_name}"
                    _checkpoint(state, paths, handles)
                    raise InterruptedError(state["status"])

            for row_index, spec in enumerate(rows, start=1):
                row_started = time.monotonic()
                context = local_context(spec)
                target_bridges: list[tuple[int, ...]] = []
                first_witnesses: set[str] = set()
                row_counts = {
                    "uniform_profiles": 0,
                    "target_profiles": 0,
                    "pairs_tested": 0,
                    "meet_failures": 0,
                    "join_failures": 0,
                    "chains_completed": 0,
                    "chain_states": 0,
                    "chain_target_states": 0,
                    "convexity_witnesses": 0,
                }
                uniform_rng = random.Random(_derive_seed(seed, row_index, "uniform"))
                state["current"] = {"row_index": row_index, "mode": "uniform", "sample": 0}
                for sample_index in range(1, uniform_per_row + 1):
                    bridge = random_legal_bridge(spec.u, spec.z, uniform_rng)
                    endpoint = context.endpoint(bridge)
                    target_hit = endpoint == 0
                    profile_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_index,
                            "n": spec.n,
                            "u": spec.u,
                            "z": spec.z,
                            "prime_power": spec.prime_power,
                            "sample_index": sample_index,
                            "ideal_size": sum(bridge),
                            "endpoint": endpoint,
                            "target_hit": int(target_hit),
                            "bridge_digest": bridge_digest(bridge),
                        }
                    )
                    if target_hit:
                        target_bridges.append(bridge)
                        row_counts["target_profiles"] += 1
                        state["target_profiles"] = int(state["target_profiles"]) + 1
                    row_counts["uniform_profiles"] += 1
                    state["uniform_profiles"] = int(state["uniform_profiles"]) + 1
                    if sample_index % checkpoint_every == 0:
                        state["current"] = {"row_index": row_index, "mode": "uniform", "sample": sample_index}
                        _checkpoint(state, paths, handles)
                    service()

                pair_rng = random.Random(_derive_seed(seed, row_index, "pairs"))
                pair_universe = math.comb(len(target_bridges), 2)
                if pair_universe <= pair_budget:
                    pairs: Iterable[tuple[int, int]] = itertools.combinations(range(len(target_bridges)), 2)
                    planned_pairs = pair_universe
                else:
                    pairs = (tuple(sorted(pair_rng.sample(range(len(target_bridges)), 2))) for _ in range(pair_budget))
                    planned_pairs = pair_budget
                state["current"] = {"row_index": row_index, "mode": "pairs", "pair": 0}
                for pair_index, (left_index, right_index) in enumerate(pairs, start=1):
                    left, right = target_bridges[left_index], target_bridges[right_index]
                    meet = tuple(min(a, b) for a, b in zip(left, right, strict=True))
                    join = tuple(max(a, b) for a, b in zip(left, right, strict=True))
                    meet_endpoint, join_endpoint = context.endpoint(meet), context.endpoint(join)
                    meet_target, join_target = meet_endpoint == 0, join_endpoint == 0
                    pair_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_index,
                            "n": spec.n,
                            "u": spec.u,
                            "z": spec.z,
                            "prime_power": spec.prime_power,
                            "pair_index": pair_index,
                            "left_target_index": left_index + 1,
                            "right_target_index": right_index + 1,
                            "meet_endpoint": meet_endpoint,
                            "join_endpoint": join_endpoint,
                            "meet_target": int(meet_target),
                            "join_target": int(join_target),
                            "left_digest": bridge_digest(left),
                            "right_digest": bridge_digest(right),
                            "meet_digest": bridge_digest(meet),
                            "join_digest": bridge_digest(join),
                        }
                    )
                    for predicate, passed, result in (
                        ("meet_closed", meet_target, meet),
                        ("join_closed", join_target, join),
                    ):
                        if passed:
                            continue
                        key = "meet_failures" if predicate == "meet_closed" else "join_failures"
                        row_counts[key] += 1
                        state[key] = int(state[key]) + 1
                        if predicate not in first_witnesses:
                            first_witnesses.add(predicate)
                            witness = _verified_pair_witness(
                                context, predicate=predicate, left=left, right=right, result=result
                            )
                            _append_json(
                                witness_handle,
                                {"kind": "pair_failure", "row_index": row_index, **asdict(spec), **witness},
                            )
                    row_counts["pairs_tested"] += 1
                    state["pairs_tested"] = int(state["pairs_tested"]) + 1
                    if pair_index % checkpoint_every == 0:
                        state["current"] = {"row_index": row_index, "mode": "pairs", "pair": pair_index}
                        _checkpoint(state, paths, handles)
                    service()
                if row_counts["pairs_tested"] != planned_pairs:
                    raise ArithmeticError("pair sampler completed the wrong number of pairs")

                state["current"] = {"row_index": row_index, "mode": "build_poset"}
                service(force=True)
                poset = build_gap_poset(context)
                for chain_index in range(1, chains_per_row + 1):
                    chain_seed = _derive_seed(seed, row_index, "chain", chain_index)
                    state["current"] = {
                        "row_index": row_index,
                        "mode": "chain",
                        "chain": chain_index,
                        "position": 0,
                    }

                    def chain_service(position: int) -> None:
                        state["current"] = {
                            "row_index": row_index,
                            "mode": "chain",
                            "chain": chain_index,
                            "position": position,
                            "gap_count": len(poset.gaps),
                        }
                        service()

                    chain_summary, chain_witness = sample_chain(context, poset, seed=chain_seed, service=chain_service)
                    chain_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_index,
                            "n": spec.n,
                            "u": spec.u,
                            "z": spec.z,
                            "prime_power": spec.prime_power,
                            "chain_index": chain_index,
                            "chain_seed": chain_seed,
                            **chain_summary,
                        }
                    )
                    row_counts["chains_completed"] += 1
                    row_counts["chain_states"] += int(chain_summary["gap_count"])
                    row_counts["chain_target_states"] += int(chain_summary["target_count"])
                    state["chains_completed"] = int(state["chains_completed"]) + 1
                    state["chain_states"] = int(state["chain_states"]) + int(chain_summary["gap_count"])
                    state["chain_target_states"] = int(state["chain_target_states"]) + int(
                        chain_summary["target_count"]
                    )
                    if chain_witness is not None:
                        row_counts["convexity_witnesses"] += 1
                        state["convexity_witnesses"] = int(state["convexity_witnesses"]) + 1
                        _append_json(
                            witness_handle,
                            {"kind": "chain_failure", "row_index": row_index, **asdict(spec), **chain_witness},
                        )
                    _checkpoint(state, paths, handles)
                    service()

                low, high = wilson_interval(row_counts["target_profiles"], uniform_per_row)
                row_record = {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    **asdict(spec),
                    **row_counts,
                    "target_rate": row_counts["target_profiles"] / uniform_per_row,
                    "target_calibration": 1 / spec.prime_power,
                    "wilson_low": low,
                    "wilson_high": high,
                    "target_pool_size": len(target_bridges),
                    "target_pair_universe": pair_universe,
                    "elapsed_seconds": time.monotonic() - row_started,
                }
                _append_json(row_handle, row_record)
                _append_json(event_handle, {"event": "row_complete", **row_record})
                state["rows_completed"] = int(state["rows_completed"]) + 1
                state["current"] = {"row_index": row_index, "mode": "complete"}
                _checkpoint(state, paths, handles)
                print(
                    f"[row-complete] row={row_index}/{len(rows)} n={spec.n} u={spec.u} q={spec.prime_power} "
                    f"targets={row_counts['target_profiles']} pairs={row_counts['pairs_tested']} "
                    f"chains={row_counts['chains_completed']} convexity={row_counts['convexity_witnesses']} "
                    f"elapsed={row_record['elapsed_seconds']:.3f}s",
                    file=out,
                    flush=True,
                )

            state["status"] = "complete"
            state["current"] = None
            state["completed_unix"] = time.time()
            _append_json(event_handle, {"event": "complete", "time": state["completed_unix"]})
            _checkpoint(state, paths, handles)
            print(
                f"[complete] rows={state['rows_completed']} profiles={state['uniform_profiles']} "
                f"pairs={state['pairs_tested']} chains={state['chains_completed']} "
                f"convexity={state['convexity_witnesses']}",
                file=out,
                flush=True,
            )
    except BaseException as error:
        if state["status"] == "running":
            state["status"] = "failed"
        state["error"] = f"{type(error).__name__}: {error}"
        _checkpoint(state, paths)
        raise
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
    return state


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", default=DEFAULT_ROWS)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--uniform-per-row", type=int, default=5000)
    parser.add_argument("--pair-budget", type=int, default=10000)
    parser.add_argument("--chains-per-row", type=int, default=20)
    parser.add_argument("--checkpoint-every", type=int, default=500)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--seed", type=int, default=20260818)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", required=True)
    args = parser.parse_args()
    run_probe(
        rows=parse_rows(args.rows),
        output_prefix=args.output_prefix,
        uniform_per_row=args.uniform_per_row,
        pair_budget=args.pair_budget,
        chains_per_row=args.chains_per_row,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        seed=args.seed,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )


if __name__ == "__main__":
    main()
