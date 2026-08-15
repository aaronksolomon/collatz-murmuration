#!/usr/bin/env python3
"""Sample high ``z=u-1`` rows for adversarial Apéry split covers."""

from __future__ import annotations

import argparse
import bisect
import json
import os
import random
import shlex
import signal
import time
from collections import Counter
from dataclasses import asdict, dataclass
from functools import lru_cache
from pathlib import Path
from typing import Any, Sequence, TextIO

try:
    from tools.probe_apery_split_cover import (
        LocalProfile,
        exact_squarefree_metrics,
        factor_denominator,
        row_denominator,
    )
except ModuleNotFoundError:
    from probe_apery_split_cover import LocalProfile, exact_squarefree_metrics, factor_denominator, row_denominator

SCHEMA_VERSION = "apery-split-sample-v1"


@dataclass(frozen=True)
class OutputPaths:
    rows: Path
    candidates: Path
    best: Path
    hits: Path
    events: Path
    checkpoint: Path
    metadata: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.rows, self.candidates, self.best, self.hits, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.metadata, self.summary)


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        rows=prefix.with_name(prefix.name + "_rows.jsonl"),
        candidates=prefix.with_name(prefix.name + "_candidates.jsonl"),
        best=prefix.with_name(prefix.name + "_best.jsonl"),
        hits=prefix.with_name(prefix.name + "_hits.jsonl"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
    )


@lru_cache(maxsize=None)
def completion_count(u: int, phase: int, height: int) -> int:
    """Count legal suffixes from ``L_phase=height`` on ``z=u-1``."""
    if phase == u:
        return int(height == 0)
    increment = 0 if phase == 0 else 1
    return sum(completion_count(u, phase + 1, next_height) for next_height in range(height + increment + 1))


def legal_profile_count(u: int) -> int:
    """Return the Catalan count, including the zero profile."""
    return completion_count(u, 0, 0)


@lru_cache(maxsize=None)
def completion_cumulative(u: int, phase: int, height: int) -> tuple[int, ...]:
    """Return cumulative suffix counts for the next legal height."""
    increment = 0 if phase == 0 else 1
    total = 0
    cumulative = []
    for next_height in range(height + increment + 1):
        total += completion_count(u, phase + 1, next_height)
        cumulative.append(total)
    return tuple(cumulative)


def random_legal_bridge(u: int, rng: random.Random) -> tuple[int, ...]:
    """Draw one legal temporal bridge uniformly from the full Catalan row."""
    bridge = [0]
    for phase in range(u):
        cumulative = completion_cumulative(u, phase, bridge[-1])
        bridge.append(bisect.bisect_right(cumulative, rng.randrange(cumulative[-1])))
    if bridge[-1] != 0:
        raise ArithmeticError("uniform bridge sampler missed the terminal boundary")
    return tuple(bridge)


def random_nonzero_bridge(u: int, rng: random.Random) -> tuple[int, ...]:
    """Draw uniformly until the unique zero bridge is avoided."""
    while True:
        bridge = random_legal_bridge(u, rng)
        if any(bridge):
            return bridge


def mutate_legal_bridge(bridge: Sequence[int], rng: random.Random) -> tuple[int, ...]:
    """Make one random single-site mutation preserving ``z=u-1`` legality."""
    u = len(bridge) - 1
    if u < 3:
        raise ValueError("mutation requires u >= 3")
    phase = rng.randrange(2, u)
    lower = max(0, int(bridge[phase + 1]) - 1)
    upper = int(bridge[phase - 1]) + 1
    options = [height for height in range(lower, upper + 1) if height != bridge[phase]]
    if not options:
        return tuple(bridge)
    mutated = list(bridge)
    mutated[phase] = rng.choice(options)
    return tuple(mutated)


def state_code(local: LocalProfile) -> str:
    if local.paired:
        return "D" if local.endpoint_zero else "O"
    if local.binary_gcd_degree > 0:
        return "B"
    if local.ternary_gcd_degree > 0:
        return "T"
    return "0"


def profile_score(local: Sequence[LocalProfile]) -> tuple[int, int, int, int]:
    """Prioritize any off event, then paired coverage and one-sided contacts."""
    states = tuple(state_code(profile) for profile in local)
    off = sum(state == "O" for state in states)
    paired = sum(state in {"D", "O"} for state in states)
    one_sided = sum(state in {"B", "T"} for state in states)
    return int(off > 0), paired, off, one_sided


def signature(local: Sequence[LocalProfile]) -> str:
    return "|".join(f"{profile.prime}:{state_code(profile)}" for profile in local)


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


def _summary(state: dict[str, Any], args: argparse.Namespace, paths: OutputPaths) -> str:
    return (
        "# High-Row Apéry Split-Cover Sampling\n\n"
        f"Status: {state['status']}.\n\n"
        f"- rows: `{args.rows}` with $z=u-1$\n"
        f"- uniform samples per row: `{args.uniform_per_row}`\n"
        f"- adversarial proposals per row: `{args.adversarial_per_row}`\n"
        f"- random seed: `{args.seed}`\n"
        f"- attempts: `{state['attempts']}`\n"
        f"- unique evaluated profiles: `{state['unique_evaluated']}`\n"
        f"- duplicate proposals: `{state['duplicate_proposals']}`\n"
        f"- candidate records: `{state['candidate_records']}`\n"
        f"- global hits: `{state['global_hits']}`\n"
        f"- current row/mode: `u={state['current_u']}`, `{state['current_mode']}`\n"
        f"- elapsed seconds: `{state['elapsed_seconds']:.3f}`\n"
        f"- row summaries: `{paths.rows}`\n"
        f"- candidates: `{paths.candidates}`\n"
        f"- best-so-far: `{paths.best}`\n"
        f"- hits: `{paths.hits}`\n"
        f"- checkpoint: `{paths.checkpoint}`\n"
        f"- combined log: `{args.log_path}`\n"
        f"- session: `{args.session_name}`\n"
        f"- status check: `screen -ls | rg {args.session_name}`\n"
        f"- command: `{args.command}`\n\n"
        "Uniform draws are exact over the legal Catalan language. Adversarial draws are score-directed legal "
        "single-site mutations and are not distributional samples. Every reported local state uses exact "
        "finite-field polynomial arithmetic on a completely factored squarefree row. No extrapolation is made.\n"
    )


def _checkpoint(state: dict[str, Any], args: argparse.Namespace, paths: OutputPaths, handles: Sequence[TextIO]) -> None:
    state["elapsed_seconds"] = time.monotonic() - float(state["started_monotonic"])
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())
    serializable = {key: value for key, value in state.items() if key != "started_monotonic"}
    _write_json_atomic(paths.checkpoint, serializable)
    paths.summary.write_text(_summary(state, args, paths), encoding="utf-8")


def _record(
    *,
    kind: str,
    mode: str,
    u: int,
    attempt: int,
    bridge: Sequence[int],
    metrics: dict[str, Any],
) -> dict[str, Any]:
    local = metrics["local"]
    return {
        "schema_version": SCHEMA_VERSION,
        "kind": kind,
        "mode": mode,
        "u": u,
        "z": u - 1,
        "n": 2 * u - 1,
        "denominator": row_denominator(u, u - 1),
        "attempt": attempt,
        "bridge": list(bridge[:-1]),
        "apery_exponents": list(metrics["exponents"]),
        "signature": signature(local),
        "score": profile_score(local),
        "pair_factor": metrics["pair_factor"],
        "diagonal_factor": metrics["diagonal_factor"],
        "off_factor": metrics["off_factor"],
        "local": [asdict(profile) | {"state": state_code(profile)} for profile in local],
    }


def _initialize(args: argparse.Namespace, paths: OutputPaths) -> dict[str, Any]:
    paths.summary.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing artifacts: {existing}")
    for path in paths.streams():
        path.touch()
    state: dict[str, Any] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "attempts": 0,
        "unique_evaluated": 0,
        "duplicate_proposals": 0,
        "candidate_records": 0,
        "best_records": 0,
        "global_hits": 0,
        "rows_completed": 0,
        "current_u": None,
        "current_mode": "initializing",
        "started_monotonic": time.monotonic(),
        "elapsed_seconds": 0.0,
    }
    _write_json_atomic(
        paths.metadata,
        {
            "schema_version": SCHEMA_VERSION,
            "created_unix": time.time(),
            "arguments": _arguments(args),
            "artifacts": {key: str(value) for key, value in asdict(paths).items()},
        },
    )
    return state


def _update_top(
    top: list[tuple[tuple[int, int, int, int], tuple[int, ...]]],
    score: tuple[int, int, int, int],
    bridge: tuple[int, ...],
    *,
    limit: int = 24,
) -> None:
    top.append((score, bridge))
    top.sort(reverse=True)
    del top[limit:]


def run_probe(args: argparse.Namespace) -> dict[str, Any]:  # noqa: C901
    """Run the streamed uniform and adversarial high-row sample."""
    rows = tuple(int(value) for value in args.rows.split(",") if value)
    if not rows or any(u < 3 for u in rows):
        raise ValueError("--rows must contain integers >= 3")
    if min(args.uniform_per_row, args.adversarial_per_row) < 0:
        raise ValueError("sample budgets must be nonnegative")
    paths = output_paths(args.output_prefix)
    state = _initialize(args, paths)
    rng = random.Random(args.seed)
    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}

    try:
        with (
            paths.rows.open("a", encoding="utf-8") as row_handle,
            paths.candidates.open("a", encoding="utf-8") as candidate_handle,
            paths.best.open("a", encoding="utf-8") as best_handle,
            paths.hits.open("a", encoding="utf-8") as hit_handle,
            paths.events.open("a", encoding="utf-8") as event_handle,
        ):
            handles = (row_handle, candidate_handle, best_handle, hit_handle, event_handle)
            _append_json(event_handle, {"event": "started", "arguments": _arguments(args), "time": time.time()})
            _checkpoint(state, args, paths, handles)
            last_heartbeat = time.monotonic()

            for u in rows:
                z = u - 1
                denominator = row_denominator(u, z)
                factors = factor_denominator(denominator)
                if any(exponent != 1 for _prime, exponent in factors):
                    raise ValueError(f"row u={u} is not squarefree")
                state["current_u"] = u
                row_started = time.monotonic()
                row_attempts = 0
                row_unique = 0
                row_duplicates = 0
                row_candidates = 0
                row_signatures: Counter[str] = Counter()
                best_score = (-1, -1, -1, -1)
                cache: dict[tuple[int, ...], tuple[tuple[int, int, int, int], dict[str, Any]]] = {}
                top: list[tuple[tuple[int, int, int, int], tuple[int, ...]]] = []

                def evaluate(bridge: tuple[int, ...], mode: str) -> tuple[tuple[int, int, int, int], dict[str, Any]]:
                    nonlocal row_attempts, row_unique, row_duplicates, row_candidates, best_score
                    state["attempts"] = int(state["attempts"]) + 1
                    row_attempts += 1
                    if bridge in cache:
                        state["duplicate_proposals"] = int(state["duplicate_proposals"]) + 1
                        row_duplicates += 1
                        return cache[bridge]
                    metrics = exact_squarefree_metrics(u, z, bridge, factors)
                    score = profile_score(metrics["local"])
                    cache[bridge] = (score, metrics)
                    state["unique_evaluated"] = int(state["unique_evaluated"]) + 1
                    row_unique += 1
                    _update_top(top, score, bridge)
                    if score > best_score:
                        best_score = score
                        state["best_records"] = int(state["best_records"]) + 1
                        _append_json(
                            best_handle,
                            _record(
                                kind="row_best",
                                mode=mode,
                                u=u,
                                attempt=int(state["attempts"]),
                                bridge=bridge,
                                metrics=metrics,
                            ),
                        )
                    if score[0]:
                        state["candidate_records"] = int(state["candidate_records"]) + 1
                        row_candidates += 1
                        row_signatures[signature(metrics["local"])] += 1
                        record = _record(
                            kind="off_saturation_candidate",
                            mode=mode,
                            u=u,
                            attempt=int(state["attempts"]),
                            bridge=bridge,
                            metrics=metrics,
                        )
                        _append_json(candidate_handle, record)
                        if metrics["global_hit"]:
                            state["global_hits"] = int(state["global_hits"]) + 1
                            state["status"] = "complete / global split-cover falsified"
                            _append_json(hit_handle, record | {"kind": "global_split_cover"})
                    return score, metrics

                def service() -> bool:
                    nonlocal last_heartbeat
                    if int(state["unique_evaluated"]) % args.checkpoint_profiles == 0:
                        _checkpoint(state, args, paths, handles)
                    now = time.monotonic()
                    if now - last_heartbeat >= args.heartbeat_seconds:
                        print(
                            f"[heartbeat] u={u} mode={state['current_mode']} attempts={state['attempts']} "
                            f"unique={state['unique_evaluated']} candidates={state['candidate_records']} "
                            f"row_best={best_score}",
                            flush=True,
                        )
                        last_heartbeat = now
                    if deferred.signal_name:
                        state["status"] = f"stopped / signal {deferred.signal_name}"
                        _checkpoint(state, args, paths, handles)
                        return True
                    if args.stop_after_attempts and int(state["attempts"]) >= args.stop_after_attempts:
                        state["status"] = "stopped / attempt cap reached"
                        _checkpoint(state, args, paths, handles)
                        return True
                    if int(state["global_hits"]) > 0:
                        _checkpoint(state, args, paths, handles)
                        return True
                    return False

                state["current_mode"] = "uniform"
                for _ in range(args.uniform_per_row):
                    evaluate(random_nonzero_bridge(u, rng), "uniform")
                    if service():
                        return state

                state["current_mode"] = "adversarial"
                current = top[0][1] if top else random_nonzero_bridge(u, rng)
                current_score, _metrics = evaluate(current, "adversarial_seed")
                for step in range(args.adversarial_per_row):
                    if step and step % args.restart_interval == 0:
                        current = rng.choice(top)[1] if top else random_nonzero_bridge(u, rng)
                        current_score, _metrics = cache[current]
                    proposed = mutate_legal_bridge(current, rng)
                    proposed_score, _metrics = evaluate(proposed, "adversarial")
                    if proposed_score >= current_score or rng.random() < args.random_acceptance:
                        current = proposed
                        current_score = proposed_score
                    if service():
                        return state

                _append_json(
                    row_handle,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "u": u,
                        "z": z,
                        "denominator": denominator,
                        "factors": factors,
                        "legal_profile_count_including_zero": legal_profile_count(u),
                        "attempts": row_attempts,
                        "unique_evaluated": row_unique,
                        "duplicate_proposals": row_duplicates,
                        "candidate_records": row_candidates,
                        "candidate_signatures": dict(row_signatures.most_common()),
                        "best_score": best_score,
                        "elapsed_seconds": time.monotonic() - row_started,
                    },
                )
                state["rows_completed"] = int(state["rows_completed"]) + 1
                _checkpoint(state, args, paths, handles)
                print(
                    f"[row] u={u} unique={row_unique} candidates={row_candidates} "
                    f"best={best_score} signatures={dict(row_signatures)}",
                    flush=True,
                )

            state["status"] = "complete / no sampled global hit"
            state["current_mode"] = "complete"
            _append_json(event_handle, {"event": "completed", "time": time.time()})
            _checkpoint(state, args, paths, handles)
            return state
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", default="26,27,28,31,35,39,40")
    parser.add_argument("--uniform-per-row", type=int, default=20_000)
    parser.add_argument("--adversarial-per-row", type=int, default=80_000)
    parser.add_argument("--restart-interval", type=int, default=1_000)
    parser.add_argument("--random-acceptance", type=float, default=0.02)
    parser.add_argument("--seed", type=int, default=20260814)
    parser.add_argument("--checkpoint-profiles", type=int, default=1_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument("--stop-after-attempts", type=int)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", default="not-launched")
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
