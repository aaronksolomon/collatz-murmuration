#!/usr/bin/env python3
"""Construct a legal ``z=u-1`` profile with selected distinct O-primes.

For every selected row prime, choose one nontrivial irreducible factor of
``U_u`` and one of ``U_(u-1)``.  A Lukasiewicz-path dynamic program then
forces the two corresponding twisted sums to vanish over the product of the
selected finite fields.  The first reconstructed path that is off-diagonal
at every selected prime is written as an exact witness.

The dynamic program stores, for every residue state, only the least reachable
path height.  Reachable residue sets are nested in the height coordinate, so
this threshold representation is exact and uses one byte per product state
per path layer rather than one dense array per height.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import shlex
import signal
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Callable, Iterator, Sequence, TextIO

import numpy as np
import sympy as sp

try:
    from tools.probe_apery_split_cover import exact_squarefree_metrics, factor_denominator, row_denominator
except ModuleNotFoundError:
    from probe_apery_split_cover import exact_squarefree_metrics, factor_denominator, row_denominator

SCHEMA_VERSION = "cca-multi-off-v1"
UNREACHABLE = np.uint8(255)


@dataclass(frozen=True)
class FactorTarget:
    """One selected binary/ternary irreducible-factor pair over ``F_p``."""

    prime: int
    binary_factor: tuple[int, ...]
    ternary_factor: tuple[int, ...]

    @property
    def binary_degree(self) -> int:
        return len(self.binary_factor) - 1

    @property
    def ternary_degree(self) -> int:
        return len(self.ternary_factor) - 1

    @property
    def degree_cost(self) -> int:
        return self.binary_degree + self.ternary_degree


@dataclass(frozen=True)
class OutputPaths:
    """Durable artifacts belonging to a run prefix."""

    events: Path
    candidates: Path
    hits: Path
    checkpoint: Path
    metadata: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.events, self.candidates, self.hits

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.metadata, self.summary)


@dataclass
class DeferredSignal:
    """Defer termination until the current height transition is durable."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


ProgressCallback = Callable[[dict[str, int]], bool]


def output_paths(prefix: Path) -> OutputPaths:
    """Return all artifact paths for ``prefix``."""
    return OutputPaths(
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        candidates=prefix.with_name(prefix.name + "_candidates.jsonl"),
        hits=prefix.with_name(prefix.name + "_hits.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
    )


def _canonical_factor(poly: sp.Poly, prime: int) -> tuple[int, ...]:
    """Return a monic factor's coefficients little-endian modulo ``prime``."""
    coefficients = tuple(int(coefficient) % prime for coefficient in reversed(poly.all_coeffs()))
    if not coefficients or coefficients[-1] != 1:
        raise ArithmeticError("finite-field factor is not monic")
    return coefficients


def nontrivial_irreducible_factors(length: int, prime: int) -> tuple[tuple[int, ...], ...]:
    """Factor ``U_length=(X^length-1)/(X-1)`` and remove the root ``X=1``."""
    if length < 2 or prime < 2 or not sp.isprime(prime):
        raise ValueError("length must be at least two and prime must be prime")
    x = sp.symbols("x")
    geometric_sum = sp.Poly(sum(x**power for power in range(length)), x, modulus=prime)
    _unit, factors = sp.factor_list(geometric_sum, modulus=prime)
    x_minus_one = ((-1) % prime, 1)
    distinct = {
        _canonical_factor(factor, prime)
        for factor, _multiplicity in factors
        if _canonical_factor(factor, prime) != x_minus_one
    }
    return tuple(sorted(distinct, key=lambda factor: (len(factor), factor)))


def minimum_factor_target(u: int, prime: int) -> FactorTarget:
    """Return the lexicographically first minimum-degree factor pair at ``prime``."""
    binary = nontrivial_irreducible_factors(u, prime)
    ternary = nontrivial_irreducible_factors(u - 1, prime)
    if not binary or not ternary:
        raise ValueError(f"prime {prime} has no nontrivial off-root factor pair on u={u}")
    return FactorTarget(prime=prime, binary_factor=binary[0], ternary_factor=ternary[0])


def product_shape(targets: Sequence[FactorTarget]) -> tuple[int, ...]:
    """Return the additive-coordinate shape of the finite-field product."""
    return tuple(target.prime for target in targets for _ in range(target.binary_degree + target.ternary_degree))


def _x_powers(factor: Sequence[int], prime: int, maximum_power: int) -> tuple[tuple[int, ...], ...]:
    """Return ``1,X,...`` in ``F_p[X]/(factor)`` as coefficient vectors."""
    degree = len(factor) - 1
    if degree < 1 or factor[-1] % prime != 1:
        raise ValueError("factor must be monic and nonconstant")
    current = [1] + [0] * (degree - 1)
    powers = [tuple(current)]
    for _ in range(maximum_power):
        leading = current[-1]
        current = [(-leading * factor[0]) % prime] + [
            (current[index - 1] - leading * factor[index]) % prime for index in range(1, degree)
        ]
        powers.append(tuple(current))
    return tuple(powers)


def term_vectors(u: int, targets: Sequence[FactorTarget]) -> tuple[tuple[tuple[int, ...], ...], ...]:
    """Return the residue translation for every legal pair ``(r,h_r)``."""
    power_tables = [
        (
            _x_powers(target.binary_factor, target.prime, u - 1),
            _x_powers(target.ternary_factor, target.prime, u - 1),
        )
        for target in targets
    ]
    layers: list[tuple[tuple[int, ...], ...]] = []
    for r in range(u):
        height_terms: list[tuple[int, ...]] = []
        for height in range(u - r):
            coordinates: list[int] = []
            for target, (binary_powers, ternary_powers) in zip(targets, power_tables, strict=True):
                prime = target.prime
                scalar = pow(3, r, prime) * pow(2, 2 * u - 2 - 2 * r - height, prime) % prime
                coordinates.extend(scalar * value % prime for value in binary_powers[r])
                coordinates.extend(scalar * value % prime for value in ternary_powers[r + height])
            height_terms.append(tuple(coordinates))
        layers.append(tuple(height_terms))
    return tuple(layers)


def _flat_index(coordinates: Sequence[int], shape: Sequence[int]) -> int:
    index = 0
    for coordinate, modulus in zip(coordinates, shape, strict=True):
        index = index * modulus + coordinate
    return index


def _subtract(
    coordinates: Sequence[int],
    translation: Sequence[int],
    shape: Sequence[int],
) -> tuple[int, ...]:
    return tuple(
        (coordinate - increment) % modulus
        for coordinate, increment, modulus in zip(coordinates, translation, shape, strict=True)
    )


def build_reachability(
    u: int,
    shape: Sequence[int],
    terms: Sequence[Sequence[Sequence[int]]],
    progress: ProgressCallback | None = None,
) -> list[np.ndarray]:
    """Build exact minimum-height reachability arrays for all preterminal layers."""
    if u < 3:
        raise ValueError("u must be at least three")
    state_count = math.prod(shape)
    threshold = np.full(state_count, UNREACHABLE, dtype=np.uint8)
    threshold[0] = 0
    history = [threshold]
    axes = tuple(range(len(shape)))

    for r in range(u - 1):
        maximum_height = u - 1 - r
        next_threshold = np.full(state_count, UNREACHABLE, dtype=np.uint8)
        reached = 0
        for height in range(maximum_height + 1):
            reachable = (threshold <= height).reshape(shape)
            shifted = np.roll(reachable, shift=terms[r][height], axis=axes).reshape(-1)
            unseen = next_threshold == UNREACHABLE
            np.logical_and(shifted, unseen, out=shifted)
            new_count = int(np.count_nonzero(shifted))
            if new_count:
                next_threshold[shifted] = max(0, height - 1)
                reached += new_count
            if progress is not None and progress(
                {
                    "layer": r,
                    "height": height,
                    "maximum_height": maximum_height,
                    "new_states": new_count,
                    "next_states": reached,
                    "product_states": state_count,
                }
            ):
                raise InterruptedError("probe termination requested")
        threshold = next_threshold
        history.append(threshold)
    return history


def iter_synchronized_heights(
    u: int,
    shape: Sequence[int],
    terms: Sequence[Sequence[Sequence[int]]],
    history: Sequence[np.ndarray],
) -> Iterator[tuple[int, ...]]:
    """Reconstruct paths whose selected binary and ternary sums all vanish."""
    zero = (0,) * len(shape)
    preterminal = _subtract(zero, terms[u - 1][0], shape)
    if history[u - 1][_flat_index(preterminal, shape)] > 0:
        return

    heights = [0] * u

    def descend(r: int, state: tuple[int, ...], next_height: int) -> Iterator[tuple[int, ...]]:
        if r < 0:
            if state == zero:
                yield tuple(heights)
            return
        maximum_height = u - 1 - r
        candidates: Sequence[int] = (0,) if r == 0 else range(min(maximum_height, next_height + 1) + 1)
        for height in candidates:
            predecessor = _subtract(state, terms[r][height], shape)
            if history[r][_flat_index(predecessor, shape)] <= height:
                heights[r] = height
                yield from descend(r - 1, predecessor, height)

    yield from descend(u - 2, preterminal, 0)


def heights_to_bridge(heights: Sequence[int]) -> tuple[int, ...]:
    """Convert Knight-ordered ``h_r`` into the temporal bridge ``L_t``."""
    u = len(heights)
    bridge = [0] * (u + 1)
    for r, height in enumerate(heights):
        bridge[u - r] = int(height)
    return tuple(bridge)


def scalar_lift(u: int, heights: Sequence[int]) -> int:
    """Return the exact CCA scalar lift ``B_u(L)``."""
    return sum(3**r * 2 ** (2 * u - 2 - 2 * r - int(height)) for r, height in enumerate(heights))


def _target_dict(target: FactorTarget) -> dict[str, Any]:
    return {
        "prime": target.prime,
        "binary_factor_little_endian": list(target.binary_factor),
        "ternary_factor_little_endian": list(target.ternary_factor),
        "binary_degree": target.binary_degree,
        "ternary_degree": target.ternary_degree,
        "degree_cost": target.degree_cost,
    }


def _write_json_atomic(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _append_json(handle: TextIO, payload: dict[str, Any]) -> None:
    handle.write(json.dumps(payload, sort_keys=True) + "\n")
    handle.flush()
    os.fsync(handle.fileno())


def _arguments(args: argparse.Namespace) -> dict[str, Any]:
    return {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}


def _summary_text(state: dict[str, Any], args: argparse.Namespace, paths: OutputPaths) -> str:
    return (
        "# CCA Multi-Off-Prime Construction Probe\n\n"
        f"Status: {state['status']}.\n\n"
        f"- exact row: `u={state['u']}`, `z={state['u'] - 1}`\n"
        f"- denominator: `{state['denominator']}`\n"
        f"- complete factorization: `{state['row_factors']}`\n"
        f"- selected primes: `{state['selected_primes']}`\n"
        f"- selected factor targets: `{state['targets']}`\n"
        f"- additive product states: `{state['product_states']}`\n"
        f"- completed DP layers: `{state['layers_completed']}/{state['u'] - 1}`\n"
        f"- current layer/height: `{state['current_layer']}/{state['current_height']}`\n"
        f"- reconstructed synchronized candidates: `{state['candidates_checked']}`\n"
        f"- exact multi-O hits: `{state['hits']}`\n"
        f"- elapsed seconds: `{state['elapsed_seconds']:.3f}`\n"
        f"- candidates: `{paths.candidates}`\n"
        f"- hits: `{paths.hits}`\n"
        f"- events: `{paths.events}`\n"
        f"- checkpoint: `{paths.checkpoint}`\n"
        f"- metadata: `{paths.metadata}`\n"
        f"- detached session: `{args.session_name}`\n"
        f"- launch script: `{args.launch_script}`\n"
        f"- combined log: `{args.log_path}`\n"
        f"- status check: `screen -ls | rg {args.session_name}`\n"
        f"- command: `{args.command}`\n\n"
        "The DP is exact for the displayed selected irreducible-factor pairs. A hit is accepted only after "
        "the reconstructed legal profile is independently classified by exact finite-field polynomial gcds "
        "at every prime factor of the squarefree denominator. A no-hit outcome applies only to the selected "
        "factor pairs, not to unselected factor combinations or other rows.\n"
    )


def _checkpoint(state: dict[str, Any], args: argparse.Namespace, paths: OutputPaths) -> None:
    state["elapsed_seconds"] = time.monotonic() - float(state["started_monotonic"])
    serializable = {key: value for key, value in state.items() if key != "started_monotonic"}
    _write_json_atomic(paths.checkpoint, serializable)
    paths.summary.write_text(_summary_text(state, args, paths), encoding="utf-8")


def _candidate_record(
    *,
    args: argparse.Namespace,
    factors: Sequence[tuple[int, int]],
    targets: Sequence[FactorTarget],
    heights: Sequence[int],
    candidate_index: int,
) -> dict[str, Any]:
    bridge = heights_to_bridge(heights)
    metrics = exact_squarefree_metrics(args.u, args.u - 1, bridge, factors)
    selected = set(args.primes)
    selected_local = [profile for profile in metrics["local"] if profile.prime in selected]
    if len(selected_local) != len(selected):
        raise ArithmeticError("selected prime disappeared from exact row classification")
    return {
        "schema_version": SCHEMA_VERSION,
        "kind": "multi_off" if all(profile.off_saturated for profile in selected_local) else "factor_sync_only",
        "candidate_index": candidate_index,
        "u": args.u,
        "z": args.u - 1,
        "n": 2 * args.u - 1,
        "denominator": row_denominator(args.u, args.u - 1),
        "row_factors": [list(factor) for factor in factors],
        "targets": [_target_dict(target) for target in targets],
        "heights": list(heights),
        "bridge": list(bridge),
        "scalar_lift": scalar_lift(args.u, heights),
        "apery_exponents": list(metrics["exponents"]),
        "pair_factor": metrics["pair_factor"],
        "diagonal_factor": metrics["diagonal_factor"],
        "off_factor": metrics["off_factor"],
        "selected_all_off": all(profile.off_saturated for profile in selected_local),
        "local": [
            asdict(profile) | {"paired": profile.paired, "off_saturated": profile.off_saturated}
            for profile in metrics["local"]
        ],
    }


def run_probe(args: argparse.Namespace) -> dict[str, Any]:  # noqa: C901
    """Run the streamed selected-factor construction probe."""
    if args.u < 3 or len(args.primes) < 2 or len(set(args.primes)) != len(args.primes):
        raise ValueError("require u >= 3 and at least two distinct selected primes")
    if args.max_candidates < 1 or args.heartbeat_seconds <= 0:
        raise ValueError("candidate cap and heartbeat interval must be positive")

    denominator = row_denominator(args.u, args.u - 1)
    factors = factor_denominator(denominator)
    if any(exponent != 1 for _prime, exponent in factors):
        raise ValueError("the CCA v1 construction probe requires a squarefree denominator")
    row_primes = {prime for prime, _exponent in factors}
    if not set(args.primes) <= row_primes:
        raise ValueError(f"selected primes {args.primes} must divide D; row primes are {sorted(row_primes)}")

    targets = tuple(minimum_factor_target(args.u, prime) for prime in args.primes)
    shape = product_shape(targets)
    product_states = math.prod(shape)
    estimated_mib = args.u * product_states / (1024 * 1024)
    if product_states > args.max_product_states:
        raise ValueError(f"selected product has {product_states} states, exceeding cap {args.max_product_states}")
    if estimated_mib > args.max_history_mib:
        raise ValueError(
            f"reachability history needs about {estimated_mib:.1f} MiB, exceeding cap {args.max_history_mib}"
        )

    paths = output_paths(args.output_prefix)
    paths.summary.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing artifacts: {existing}")
    for path in paths.streams():
        path.touch()

    state: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "u": args.u,
        "denominator": denominator,
        "row_factors": [list(factor) for factor in factors],
        "selected_primes": list(args.primes),
        "targets": [_target_dict(target) for target in targets],
        "product_shape": list(shape),
        "product_states": product_states,
        "estimated_history_mib": estimated_mib,
        "layers_completed": 0,
        "current_layer": 0,
        "current_height": 0,
        "current_next_states": 0,
        "transitions_completed": 0,
        "candidates_checked": 0,
        "hits": 0,
        "elapsed_seconds": 0.0,
        "started_monotonic": time.monotonic(),
    }
    metadata = {
        "schema_version": SCHEMA_VERSION,
        "created_unix": time.time(),
        "arguments": _arguments(args),
        "criterion": "selected nontrivial binary and ternary factors vanish, then exact selected-prime O verification",
        "arithmetic": "exact finite-field factorization, threshold-compressed Lukasiewicz DP, exact gcd verification",
        "artifacts": {key: str(value) for key, value in asdict(paths).items()},
    }
    _write_json_atomic(paths.metadata, metadata)

    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    last_heartbeat = time.monotonic()
    try:
        with (
            paths.events.open("a", encoding="utf-8") as event_handle,
            paths.candidates.open("a", encoding="utf-8") as candidate_handle,
            paths.hits.open("a", encoding="utf-8") as hit_handle,
        ):
            _append_json(
                event_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "started",
                    "time": time.time(),
                    "arguments": _arguments(args),
                    "targets": state["targets"],
                },
            )
            _checkpoint(state, args, paths)

            def progress(payload: dict[str, int]) -> bool:
                nonlocal last_heartbeat
                state["current_layer"] = payload["layer"]
                state["current_height"] = payload["height"]
                state["current_next_states"] = payload["next_states"]
                state["transitions_completed"] = int(state["transitions_completed"]) + 1
                if payload["height"] == payload["maximum_height"]:
                    state["layers_completed"] = payload["layer"] + 1
                    _append_json(
                        event_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "event": "layer_complete",
                            "time": time.time(),
                            **payload,
                        },
                    )
                _checkpoint(state, args, paths)
                now = time.monotonic()
                if now - last_heartbeat >= args.heartbeat_seconds:
                    print(
                        f"[heartbeat] layer={payload['layer']}/{args.u - 2} "
                        f"height={payload['height']}/{payload['maximum_height']} "
                        f"states={payload['next_states']}/{product_states}",
                        flush=True,
                    )
                    last_heartbeat = now
                return deferred.signal_name is not None

            terms = term_vectors(args.u, targets)
            try:
                history = build_reachability(args.u, shape, terms, progress)
            except InterruptedError:
                state["status"] = f"stopped / signal {deferred.signal_name or 'requested'}"
                _append_json(
                    event_handle,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "event": "signal",
                        "time": time.time(),
                        "signal": deferred.signal_name,
                    },
                )
                _checkpoint(state, args, paths)
                return state

            synchronized = iter_synchronized_heights(args.u, shape, terms, history)
            for candidate_index, heights in enumerate(synchronized, start=1):
                record = _candidate_record(
                    args=args,
                    factors=factors,
                    targets=targets,
                    heights=heights,
                    candidate_index=candidate_index,
                )
                state["candidates_checked"] = candidate_index
                _append_json(candidate_handle, record)
                if record["selected_all_off"]:
                    state["hits"] = int(state["hits"]) + 1
                    state["status"] = "complete / exact multi-O witness found"
                    _append_json(hit_handle, record)
                    _append_json(
                        event_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "event": "hit",
                            "time": time.time(),
                            "candidate_index": candidate_index,
                            "off_factor": record["off_factor"],
                        },
                    )
                    _checkpoint(state, args, paths)
                    print(
                        f"[hit] u={args.u} primes={args.primes} candidate={candidate_index} "
                        f"off_factor={record['off_factor']}",
                        flush=True,
                    )
                    return state
                if candidate_index >= args.max_candidates:
                    break
                if deferred.signal_name:
                    state["status"] = f"stopped / signal {deferred.signal_name}"
                    _checkpoint(state, args, paths)
                    return state

            state["status"] = (
                "complete / synchronized paths found but candidate cap had no multi-O witness"
                if state["candidates_checked"]
                else "complete / no path for selected factor product"
            )
            _append_json(
                event_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "completed",
                    "time": time.time(),
                    "status": state["status"],
                    "candidates_checked": state["candidates_checked"],
                },
            )
            _checkpoint(state, args, paths)
            print(f"[complete] status={state['status']} candidates={state['candidates_checked']}", flush=True)
            return state
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)


def _parse_primes(value: str) -> tuple[int, ...]:
    primes = tuple(int(item.strip()) for item in value.split(",") if item.strip())
    if not primes:
        raise argparse.ArgumentTypeError("provide a comma-separated prime list")
    return primes


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--u", type=int, required=True)
    parser.add_argument("--primes", type=_parse_primes, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--max-product-states", type=int, default=20_000_000)
    parser.add_argument("--max-history-mib", type=float, default=768.0)
    parser.add_argument("--max-candidates", type=int, default=1000)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", default="not-launched")
    parser.add_argument("--launch-script", type=Path, default=Path("not-launched"))
    parser.add_argument("--log-path", type=Path, default=Path("not-launched"))
    parser.add_argument("--command", default="")
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if not args.command:
        args.command = " ".join(shlex.quote(part) for part in os.sys.argv)
    run_probe(args)


if __name__ == "__main__":
    main()
