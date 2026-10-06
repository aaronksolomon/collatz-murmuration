#!/usr/bin/env python3
"""Search legal Apéry profiles for a global off-diagonal split cover.

The initial adversarial family is ``z = u - 1``.  On squarefree rows the
target

    H_pair^Ap(L) = D  and  H_diag^Ap(L) < D

is decided exactly by finite-field polynomial gcds at every prime divisor of
``D``.  Completed rows, local saturation witnesses, best-so-far profiles,
events, and checkpoints stream durably so an interrupted run remains usable.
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
from typing import Sequence, TextIO

import sympy as sp

try:
    from tools.probe_aps_valuation_geometry import iter_legal_bridges
    from tools.probe_oac_variational_bottom_shapes import legal_gap_word, lower_mechanical_increments
except ModuleNotFoundError:
    from probe_aps_valuation_geometry import iter_legal_bridges
    from probe_oac_variational_bottom_shapes import legal_gap_word, lower_mechanical_increments

SCHEMA_VERSION = "apery-split-cover-v1"


@dataclass(frozen=True)
class OutputPaths:
    """Durable artifacts belonging to one run prefix."""

    rows: Path
    saturations: Path
    best: Path
    hits: Path
    events: Path
    checkpoint: Path
    metadata: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.rows, self.saturations, self.best, self.hits, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.metadata, self.summary)


@dataclass(frozen=True)
class LocalProfile:
    """Exact mod-p profile at one squarefree row prime."""

    prime: int
    exponent: int
    endpoint_zero: bool
    binary_gcd_degree: int
    ternary_gcd_degree: int
    ramification: str

    @property
    def paired(self) -> bool:
        return self.binary_gcd_degree > 0 and self.ternary_gcd_degree > 0

    @property
    def off_saturated(self) -> bool:
        return self.paired and not self.endpoint_zero


@dataclass
class DeferredSignal:
    """Record a termination signal until the current profile is durable."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


def output_paths(prefix: Path) -> OutputPaths:
    """Return the artifact paths for ``prefix``."""
    return OutputPaths(
        rows=prefix.with_name(prefix.name + "_rows.jsonl"),
        saturations=prefix.with_name(prefix.name + "_saturations.jsonl"),
        best=prefix.with_name(prefix.name + "_best.jsonl"),
        hits=prefix.with_name(prefix.name + "_hits.jsonl"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
    )


def row_denominator(u: int, z: int) -> int:
    """Return the positive-row denominator ``2^(u+z)-3^u``."""
    if u < 2 or not 0 < z < u:
        raise ValueError("row coordinates require u >= 2 and 0 < z < u")
    return (1 << (u + z)) - 3**u


def factor_denominator(denominator: int) -> tuple[tuple[int, int], ...]:
    """Factor a positive denominator exactly and verify reconstruction."""
    if denominator <= 1:
        raise ValueError("denominator must exceed one")
    factors = tuple(sorted((int(p), int(e)) for p, e in sp.factorint(denominator).items()))
    if math.prod(p**e for p, e in factors) != denominator:
        raise ArithmeticError("factorization failed to reconstruct denominator")
    return factors


def apery_exponents(u: int, z: int, bridge: Sequence[int]) -> tuple[int, ...]:
    """Convert a temporal legal bridge to its canonical Apéry exponents."""
    values = tuple(int(value) for value in bridge)
    increments = lower_mechanical_increments(u, z)
    legal_gap_word(values, increments)
    if len(values) != u + 1:
        raise ValueError("bridge must have length u + 1")
    exponents = [0] * u
    for phase, height in enumerate(values[:-1]):
        residue = (phase * z) % u
        exponents[residue] = residue + u * height
    return tuple(exponents)


def _trim(coefficients: list[int]) -> list[int]:
    while len(coefficients) > 1 and coefficients[-1] == 0:
        coefficients.pop()
    return coefficients


def _poly_remainder(dividend: list[int], divisor: list[int], prime: int) -> list[int]:
    """Return a little-endian polynomial remainder over ``F_prime``."""
    remainder = _trim([coefficient % prime for coefficient in dividend])
    divisor = _trim([coefficient % prime for coefficient in divisor])
    if divisor == [0]:
        raise ZeroDivisionError("polynomial division by zero")
    divisor_degree = len(divisor) - 1
    inverse_lead = pow(divisor[-1], -1, prime)
    while remainder != [0] and len(remainder) - 1 >= divisor_degree:
        shift = len(remainder) - len(divisor)
        scale = remainder[-1] * inverse_lead % prime
        for index, coefficient in enumerate(divisor):
            remainder[index + shift] = (remainder[index + shift] - scale * coefficient) % prime
        _trim(remainder)
    return remainder


def polynomial_gcd_degree(left: Sequence[int], right: Sequence[int], prime: int) -> int:
    """Return the degree of the monic gcd over ``F_prime``."""
    a = _trim([coefficient % prime for coefficient in left])
    b = _trim([coefficient % prime for coefficient in right])
    while b != [0]:
        a, b = b, _poly_remainder(a, b, prime)
    if a == [0]:
        raise ArithmeticError("gcd(0, 0) is undefined")
    return len(a) - 1


def _apery_remainder(exponents: Sequence[int], *, degree: int, binomial_constant: int, prime: int) -> list[int]:
    """Reduce ``sum(Y^a)`` modulo ``Y^degree-binomial_constant`` over ``F_p``."""
    coefficients = [0] * degree
    for exponent in exponents:
        quotient, residue = divmod(exponent, degree)
        coefficients[residue] = (coefficients[residue] + pow(binomial_constant, quotient, prime)) % prime
    return _trim(coefficients)


def _extended_gcd(left: int, right: int) -> tuple[int, int, int]:
    if right == 0:
        return left, 1, 0
    common, x1, y1 = _extended_gcd(right, left % right)
    return common, y1, x1 - (left // right) * y1


def common_root(u: int, z: int, modulus: int) -> int:
    """Return the unique common root of ``2Y^u-1`` and ``3Y^z-2``."""
    common, r, s = _extended_gcd(u, z)
    if common != 1 or math.gcd(modulus, 6) != 1:
        raise ValueError("common root requires coprime row exponents and modulus coprime to six")
    binary_value = pow(2, -1, modulus)
    ternary_value = 2 * pow(3, -1, modulus) % modulus
    return pow(binary_value, r, modulus) * pow(ternary_value, s, modulus) % modulus


def classify_profile(
    u: int,
    z: int,
    bridge: Sequence[int],
    factors: Sequence[tuple[int, int]],
) -> tuple[tuple[int, ...], tuple[LocalProfile, ...]]:
    """Classify one legal profile at every row prime modulo ``p``."""
    exponents = apery_exponents(u, z, bridge)
    profiles: list[LocalProfile] = []
    for prime, exponent in factors:
        inverse_two = pow(2, -1, prime)
        two_thirds = 2 * pow(3, -1, prime) % prime
        binary_remainder = _apery_remainder(exponents, degree=u, binomial_constant=inverse_two, prime=prime)
        ternary_remainder = _apery_remainder(exponents, degree=z, binomial_constant=two_thirds, prime=prime)
        binary = [(-inverse_two) % prime] + [0] * (u - 1) + [1]
        ternary = [(-two_thirds) % prime] + [0] * (z - 1) + [1]
        alpha = common_root(u, z, prime)
        endpoint = sum(pow(alpha, power, prime) for power in exponents) % prime
        wild = []
        if u % prime == 0:
            wild.append("p_divides_u")
        if z % prime == 0:
            wild.append("p_divides_z")
        profiles.append(
            LocalProfile(
                prime=prime,
                exponent=exponent,
                endpoint_zero=endpoint == 0,
                binary_gcd_degree=polynomial_gcd_degree(binary_remainder, binary, prime),
                ternary_gcd_degree=polynomial_gcd_degree(ternary_remainder, ternary, prime),
                ramification=";".join(wild) if wild else "tame",
            )
        )
    return exponents, tuple(profiles)


def exact_squarefree_metrics(
    u: int,
    z: int,
    bridge: Sequence[int],
    factors: Sequence[tuple[int, int]],
) -> dict[str, object]:
    """Return exact target metrics for a profile on a squarefree row."""
    if any(exponent != 1 for _prime, exponent in factors):
        raise ValueError("v1 probe metrics require a squarefree row")
    exponents, local = classify_profile(u, z, bridge, factors)
    denominator = row_denominator(u, z)
    pair_factor = math.prod(profile.prime for profile in local if profile.paired)
    diagonal_factor = math.prod(profile.prime for profile in local if profile.endpoint_zero)
    if pair_factor % diagonal_factor:
        raise ArithmeticError("diagonal factor must divide paired factor")
    return {
        "exponents": exponents,
        "local": local,
        "pair_factor": pair_factor,
        "diagonal_factor": diagonal_factor,
        "off_factor": pair_factor // diagonal_factor,
        "global_hit": pair_factor == denominator and diagonal_factor < denominator,
        "paired_primes": sum(profile.paired for profile in local),
        "off_saturated_primes": sum(profile.off_saturated for profile in local),
    }


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _append_json(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, sort_keys=True) + "\n")
    handle.flush()
    os.fsync(handle.fileno())


def _event(handle: TextIO, event: str, **payload: object) -> None:
    _append_json(handle, {"schema_version": SCHEMA_VERSION, "event": event, "time": time.time(), **payload})


def _arguments(args: argparse.Namespace) -> dict[str, object]:
    return {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}


def _summary_text(state: dict[str, object], args: argparse.Namespace, paths: OutputPaths) -> str:
    return (
        "# Apéry Global Split-Cover Probe\n\n"
        f"Status: {state['status']}.\n\n"
        f"- exact family: `z=u-1`, `{args.min_u} <= u <= {args.max_u}`\n"
        "- row policy: exact squarefree denominators only; any nonsquarefree row is recorded and skipped\n"
        f"- completed rows: `{state['rows_completed']}`\n"
        f"- skipped nonsquarefree rows: `{state['rows_skipped_nonsquarefree']}`\n"
        f"- nonzero legal profiles checked: `{state['profiles_checked']}`\n"
        f"- local off-saturation records: `{state['saturation_records']}`\n"
        f"- best-so-far records: `{state['best_records']}`\n"
        f"- global split-cover hits: `{state['global_hits']}`\n"
        f"- current row/profile: `u={state['current_u']}`, `index={state['current_profile_index']}`\n"
        f"- elapsed seconds: `{state['elapsed_seconds']:.3f}`\n"
        f"- rows: `{paths.rows}`\n"
        f"- local saturations: `{paths.saturations}`\n"
        f"- best records: `{paths.best}`\n"
        f"- global hits: `{paths.hits}`\n"
        f"- checkpoint: `{paths.checkpoint}`\n"
        f"- events: `{paths.events}`\n"
        f"- metadata: `{paths.metadata}`\n"
        f"- detached session: `{args.session_name}`\n"
        f"- launch script: `{args.launch_script}`\n"
        f"- combined log: `{args.log_path}`\n"
        f"- status check: `screen -ls | rg {args.session_name}`\n"
        f"- command: `{args.command}`\n\n"
        "Each tested row is completely factored. On its squarefree modulus, polynomial gcds over every "
        "displayed prime field decide the capped paired-resultant and distinguished endpoint factors exactly. "
        "The probe stops on the first legal profile with full paired coverage and a defective endpoint. No claim "
        "is made for skipped rows or beyond the stated finite domain.\n"
    )


def _checkpoint(
    state: dict[str, object], args: argparse.Namespace, paths: OutputPaths, handles: Sequence[TextIO]
) -> None:
    state["elapsed_seconds"] = (
        float(state["prior_elapsed_seconds"]) + time.monotonic() - float(state["started_monotonic"])
    )
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())
    serializable = {key: value for key, value in state.items() if key != "started_monotonic"}
    _write_json_atomic(paths.checkpoint, serializable)
    paths.summary.write_text(_summary_text(state, args, paths), encoding="utf-8")


def _new_state(args: argparse.Namespace) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "min_u": args.min_u,
        "max_u": args.max_u,
        "current_u": args.min_u,
        "current_profile_index": 0,
        "rows_completed": 0,
        "rows_skipped_nonsquarefree": 0,
        "profiles_checked": 0,
        "saturation_records": 0,
        "best_records": 0,
        "global_hits": 0,
        "global_best_score": [-1, -1],
        "prior_elapsed_seconds": 0.0,
        "elapsed_seconds": 0.0,
        "started_monotonic": time.monotonic(),
    }


def _resume_state(args: argparse.Namespace, paths: OutputPaths) -> dict[str, object]:
    state = json.loads(paths.checkpoint.read_text(encoding="utf-8"))
    if state.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("checkpoint schema does not match this probe")
    if (state.get("min_u"), state.get("max_u")) != (args.min_u, args.max_u):
        raise ValueError("resume configuration does not match checkpoint domain")
    state["prior_elapsed_seconds"] = float(state["elapsed_seconds"])
    state["started_monotonic"] = time.monotonic()
    state["status"] = "running / resumed"
    return state


def _initialize(args: argparse.Namespace, paths: OutputPaths) -> dict[str, object]:
    paths.summary.parent.mkdir(parents=True, exist_ok=True)
    if args.resume:
        if not paths.checkpoint.exists():
            raise FileNotFoundError("resume requested without a checkpoint")
        return _resume_state(args, paths)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing artifacts: {existing}")
    for path in paths.streams():
        path.touch()
    state = _new_state(args)
    metadata = {
        "schema_version": SCHEMA_VERSION,
        "created_unix": time.time(),
        "arguments": _arguments(args),
        "criterion": "H_pair^Ap(L)=D and H_diag^Ap(L)<D",
        "arithmetic": "exact factorization and finite-field polynomial gcds on squarefree D",
        "artifacts": {key: str(value) for key, value in asdict(paths).items()},
    }
    _write_json_atomic(paths.metadata, metadata)
    return state


def _local_dict(profile: LocalProfile) -> dict[str, object]:
    return asdict(profile) | {"paired": profile.paired, "off_saturated": profile.off_saturated}


def _profile_record(
    *,
    kind: str,
    u: int,
    z: int,
    denominator: int,
    profile_index: int,
    bridge: Sequence[int],
    metrics: dict[str, object],
) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "kind": kind,
        "u": u,
        "z": z,
        "n": u + z,
        "denominator": denominator,
        "profile_index": profile_index,
        "bridge": list(bridge[:-1]),
        "apery_exponents": list(metrics["exponents"]),
        "pair_factor": metrics["pair_factor"],
        "diagonal_factor": metrics["diagonal_factor"],
        "off_factor": metrics["off_factor"],
        "paired_primes": metrics["paired_primes"],
        "off_saturated_primes": metrics["off_saturated_primes"],
        "local": [_local_dict(profile) for profile in metrics["local"]],
    }


def run_probe(args: argparse.Namespace) -> dict[str, object]:  # noqa: C901
    """Run or resume the exact streamed search."""
    if args.min_u < 3 or args.max_u < args.min_u:
        raise ValueError("require 3 <= min_u <= max_u")
    if args.checkpoint_profiles < 1 or args.heartbeat_seconds <= 0:
        raise ValueError("checkpoint interval and heartbeat must be positive")

    paths = output_paths(args.output_prefix)
    state = _initialize(args, paths)
    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    mode = "a"
    try:
        with (
            paths.rows.open(mode, encoding="utf-8") as rows_handle,
            paths.saturations.open(mode, encoding="utf-8") as saturation_handle,
            paths.best.open(mode, encoding="utf-8") as best_handle,
            paths.hits.open(mode, encoding="utf-8") as hit_handle,
            paths.events.open(mode, encoding="utf-8") as event_handle,
        ):
            handles = (rows_handle, saturation_handle, best_handle, hit_handle, event_handle)
            _event(event_handle, "resumed" if args.resume else "started", arguments=_arguments(args))
            _checkpoint(state, args, paths, handles)
            last_heartbeat = time.monotonic()
            first_u = int(state["current_u"])
            resume_index = int(state["current_profile_index"])

            for u in range(first_u, args.max_u + 1):
                z = u - 1
                denominator = row_denominator(u, z)
                factors = factor_denominator(denominator)
                state["current_u"] = u
                row_started = time.monotonic()
                if any(exponent != 1 for _prime, exponent in factors):
                    _append_json(
                        rows_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "u": u,
                            "z": z,
                            "denominator": denominator,
                            "factors": factors,
                            "status": "skipped_nonsquarefree",
                        },
                    )
                    state["rows_skipped_nonsquarefree"] = int(state["rows_skipped_nonsquarefree"]) + 1
                    state["rows_completed"] = int(state["rows_completed"]) + 1
                    state["current_profile_index"] = 0
                    resume_index = 0
                    _checkpoint(state, args, paths, handles)
                    continue

                row_profiles = 0
                row_saturations = 0
                row_best = [-1, -1]
                expected_profiles = math.comb(2 * u - 2, u - 1) // u
                for profile_index, bridge in enumerate(iter_legal_bridges(u, z), start=1):
                    if u == first_u and profile_index <= resume_index:
                        continue
                    state["current_profile_index"] = profile_index
                    if not any(bridge):
                        continue
                    metrics = exact_squarefree_metrics(u, z, bridge, factors)
                    state["profiles_checked"] = int(state["profiles_checked"]) + 1
                    row_profiles += 1
                    score = [int(metrics["paired_primes"]), int(metrics["off_saturated_primes"])]

                    if score > row_best:
                        row_best = score
                    if score > list(state["global_best_score"]):
                        state["global_best_score"] = score
                        state["best_records"] = int(state["best_records"]) + 1
                        _append_json(
                            best_handle,
                            _profile_record(
                                kind="global_best",
                                u=u,
                                z=z,
                                denominator=denominator,
                                profile_index=profile_index,
                                bridge=bridge,
                                metrics=metrics,
                            ),
                        )

                    for local in metrics["local"]:
                        if local.off_saturated:
                            row_saturations += 1
                            state["saturation_records"] = int(state["saturation_records"]) + 1
                            record = _profile_record(
                                kind="local_off_saturation",
                                u=u,
                                z=z,
                                denominator=denominator,
                                profile_index=profile_index,
                                bridge=bridge,
                                metrics=metrics,
                            )
                            record["saturated_prime"] = local.prime
                            record["ramification"] = local.ramification
                            _append_json(saturation_handle, record)

                    if metrics["global_hit"]:
                        state["global_hits"] = int(state["global_hits"]) + 1
                        state["status"] = "complete / global split-cover falsified"
                        hit = _profile_record(
                            kind="global_split_cover",
                            u=u,
                            z=z,
                            denominator=denominator,
                            profile_index=profile_index,
                            bridge=bridge,
                            metrics=metrics,
                        )
                        _append_json(hit_handle, hit)
                        _event(event_handle, "global_hit", **hit)
                        _checkpoint(state, args, paths, handles)
                        print(
                            f"[hit] u={u} z={z} profile={profile_index} D={denominator} "
                            f"Hpair={metrics['pair_factor']} Hdiag={metrics['diagonal_factor']}",
                            flush=True,
                        )
                        return state

                    if int(state["profiles_checked"]) % args.checkpoint_profiles == 0:
                        _checkpoint(state, args, paths, handles)
                    now = time.monotonic()
                    if now - last_heartbeat >= args.heartbeat_seconds:
                        print(
                            f"[heartbeat] u={u} profile={profile_index}/{expected_profiles} "
                            f"total={state['profiles_checked']} saturations={state['saturation_records']} "
                            f"best={state['global_best_score']}",
                            flush=True,
                        )
                        last_heartbeat = now
                    if args.stop_after_profiles and int(state["profiles_checked"]) >= args.stop_after_profiles:
                        state["status"] = "stopped / profile cap reached"
                        _event(event_handle, "profile_cap", profiles_checked=state["profiles_checked"])
                        _checkpoint(state, args, paths, handles)
                        return state
                    if deferred.signal_name:
                        state["status"] = f"stopped / signal {deferred.signal_name}"
                        _event(event_handle, "signal", signal=deferred.signal_name)
                        _checkpoint(state, args, paths, handles)
                        return state

                if row_profiles + (1 if u != first_u or resume_index == 0 else resume_index) < expected_profiles - 1:
                    raise ArithmeticError("legal-profile enumeration ended early")
                _append_json(
                    rows_handle,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "u": u,
                        "z": z,
                        "n": u + z,
                        "denominator": denominator,
                        "factors": factors,
                        "profiles_checked_this_process": row_profiles,
                        "expected_profiles_including_zero": expected_profiles,
                        "local_saturation_records_this_process": row_saturations,
                        "row_best_score_this_process": row_best,
                        "elapsed_seconds_this_process": time.monotonic() - row_started,
                        "status": "complete",
                    },
                )
                state["rows_completed"] = int(state["rows_completed"]) + 1
                state["current_u"] = u + 1
                state["current_profile_index"] = 0
                resume_index = 0
                _checkpoint(state, args, paths, handles)
                print(
                    f"[row] u={u} profiles={row_profiles} saturations={row_saturations} best={row_best}",
                    flush=True,
                )

            state["status"] = "complete / no global split-cover hit"
            _event(event_handle, "completed", profiles_checked=state["profiles_checked"])
            _checkpoint(state, args, paths, handles)
            print(
                f"[complete] rows={state['rows_completed']} profiles={state['profiles_checked']} "
                f"hits={state['global_hits']}",
                flush=True,
            )
            return state
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--min-u", type=int, default=3)
    parser.add_argument("--max-u", type=int, default=16)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-profiles", type=int, default=500)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--stop-after-profiles", type=int)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--session-name", default="not-launched")
    parser.add_argument("--launch-script", type=Path, default=Path("not-launched"))
    parser.add_argument("--log-path", type=Path, default=Path("not-launched"))
    parser.add_argument("--command", default="")
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not args.command:
        args.command = " ".join(shlex.quote(part) for part in os.sys.argv)
    run_probe(args)


if __name__ == "__main__":
    main()
