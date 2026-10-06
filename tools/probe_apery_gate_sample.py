#!/usr/bin/env python3
"""Uniformly sample one large row with an exact prime-local gate."""

from __future__ import annotations

import argparse
import json
import os
import random
import shlex
import signal
import time
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Sequence, TextIO

try:
    from tools.probe_apery_split_cover import (
        LocalProfile,
        classify_profile,
        exact_squarefree_metrics,
        factor_denominator,
        row_denominator,
    )
    from tools.probe_apery_split_sample import legal_profile_count, random_nonzero_bridge, state_code
except ModuleNotFoundError:
    from probe_apery_split_cover import (
        LocalProfile,
        classify_profile,
        exact_squarefree_metrics,
        factor_denominator,
        row_denominator,
    )
    from probe_apery_split_sample import legal_profile_count, random_nonzero_bridge, state_code

SCHEMA_VERSION = "apery-gate-sample-v1"


@dataclass(frozen=True)
class OutputPaths:
    followups: Path
    best: Path
    hits: Path
    events: Path
    checkpoint: Path
    metadata: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.followups, self.best, self.hits, self.events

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
        followups=prefix.with_name(prefix.name + "_followups.jsonl"),
        best=prefix.with_name(prefix.name + "_best.jsonl"),
        hits=prefix.with_name(prefix.name + "_hits.jsonl"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
    )


def full_signature(local: Sequence[LocalProfile]) -> str:
    return "|".join(f"{profile.prime}:{state_code(profile)}" for profile in local)


def coverage_score(local: Sequence[LocalProfile]) -> tuple[int, int, int]:
    states = tuple(state_code(profile) for profile in local)
    paired = sum(state in {"D", "O"} for state in states)
    off = sum(state == "O" for state in states)
    one_sided = sum(state in {"B", "T"} for state in states)
    return paired, off, one_sided


def gate_profile(
    *,
    u: int,
    bridge: Sequence[int],
    gate_prime: int,
) -> tuple[str, LocalProfile]:
    """Return the exact state at the designated squarefree gate prime."""
    _exponents, local = classify_profile(u, u - 1, bridge, ((gate_prime, 1),))
    return state_code(local[0]), local[0]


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
        "# Large-Row Gated Apéry Sample\n\n"
        f"Status: {state['status']}.\n\n"
        f"- row: `u={args.u}`, `z={args.u - 1}`\n"
        f"- denominator: `{state['denominator']}`\n"
        f"- exact factors: `{state['factors']}`\n"
        f"- legal profile count including zero: `{state['legal_profile_count']}`\n"
        f"- uniform sample target: `{args.samples}`\n"
        f"- uniform samples completed: `{state['samples_completed']}`\n"
        f"- gate prime: `{args.gate_prime}`\n"
        f"- gate-state counts: `{json.dumps(state['gate_state_counts'], sort_keys=True)}`\n"
        f"- full followups after gate pairing: `{state['full_followups']}`\n"
        f"- full signatures: `{json.dumps(state['full_signatures'], sort_keys=True)}`\n"
        f"- best coverage score: `{state['best_score']}`\n"
        f"- global hits: `{state['global_hits']}`\n"
        f"- elapsed seconds: `{state['elapsed_seconds']:.3f}`\n"
        f"- random seed: `{args.seed}`\n"
        f"- followup ledger: `{paths.followups}`\n"
        f"- best ledger: `{paths.best}`\n"
        f"- hit ledger: `{paths.hits}`\n"
        f"- checkpoint: `{paths.checkpoint}`\n"
        f"- combined log: `{args.log_path}`\n"
        f"- session: `{args.session_name}`\n"
        f"- status check: `screen -ls | rg {args.session_name}`\n"
        f"- command: `{args.command}`\n\n"
        "Profiles are independent exact uniform draws from the nonzero legal Catalan language. Every profile "
        "is classified at the gate prime. A full all-prime classification is performed exactly whenever the "
        "gate is paired (`D` or `O`), which is necessary for a global witness. Thus no global witness inside "
        "the sampled profiles is discarded by the gate. No extrapolation beyond the sampled domain is made.\n"
    )


def _checkpoint(state: dict[str, Any], args: argparse.Namespace, paths: OutputPaths, handles: Sequence[TextIO]) -> None:
    state["elapsed_seconds"] = time.monotonic() - float(state["started_monotonic"])
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())
    serializable = {key: value for key, value in state.items() if key != "started_monotonic"}
    _write_json_atomic(paths.checkpoint, serializable)
    paths.summary.write_text(_summary(state, args, paths), encoding="utf-8")


def _followup_record(
    *,
    sample_index: int,
    u: int,
    bridge: Sequence[int],
    gate_state: str,
    metrics: dict[str, Any],
) -> dict[str, Any]:
    local = metrics["local"]
    return {
        "schema_version": SCHEMA_VERSION,
        "sample_index": sample_index,
        "u": u,
        "z": u - 1,
        "bridge": list(bridge[:-1]),
        "gate_state": gate_state,
        "signature": full_signature(local),
        "coverage_score": coverage_score(local),
        "pair_factor": metrics["pair_factor"],
        "diagonal_factor": metrics["diagonal_factor"],
        "off_factor": metrics["off_factor"],
        "local": [asdict(profile) | {"state": state_code(profile)} for profile in local],
    }


def _validated_factors(args: argparse.Namespace) -> tuple[int, tuple[tuple[int, int], ...]]:
    if args.u < 3 or args.samples < 1 or args.checkpoint_samples < 1 or args.heartbeat_seconds <= 0:
        raise ValueError("invalid row, sample, checkpoint, or heartbeat argument")
    denominator = row_denominator(args.u, args.u - 1)
    factors = tuple(factor_denominator(denominator))
    if any(exponent != 1 for _prime, exponent in factors):
        raise ValueError("gated sampler requires a squarefree row")
    if (args.gate_prime, 1) not in factors:
        raise ValueError("gate prime is not a squarefree factor of D")
    return denominator, factors


def _process_followup(
    *,
    args: argparse.Namespace,
    sample_index: int,
    bridge: Sequence[int],
    gate_state: str,
    factors: Sequence[tuple[int, int]],
    state: dict[str, Any],
    full_signatures: Counter[str],
    followup_handle: TextIO,
    best_handle: TextIO,
    hit_handle: TextIO,
) -> None:
    metrics = exact_squarefree_metrics(args.u, args.u - 1, bridge, factors)
    state["full_followups"] = int(state["full_followups"]) + 1
    signature = full_signature(metrics["local"])
    full_signatures[signature] += 1
    state["full_signatures"] = dict(full_signatures.most_common())
    record = _followup_record(
        sample_index=sample_index,
        u=args.u,
        bridge=bridge,
        gate_state=gate_state,
        metrics=metrics,
    )
    _append_json(followup_handle, record)
    score = list(coverage_score(metrics["local"]))
    if score > list(state["best_score"]):
        state["best_score"] = score
        state["best_records"] = int(state["best_records"]) + 1
        _append_json(best_handle, record | {"kind": "best"})
    if metrics["global_hit"]:
        state["global_hits"] = int(state["global_hits"]) + 1
        state["status"] = "complete / global split-cover falsified"
        _append_json(hit_handle, record | {"kind": "global_split_cover"})


def run_probe(args: argparse.Namespace) -> dict[str, Any]:
    """Run the exact uniform gate-followup sample."""
    denominator, factors = _validated_factors(args)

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
        "denominator": denominator,
        "factors": factors,
        "legal_profile_count": legal_profile_count(args.u),
        "samples_completed": 0,
        "gate_state_counts": {},
        "full_followups": 0,
        "full_signatures": {},
        "best_score": [-1, -1, -1],
        "best_records": 0,
        "global_hits": 0,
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

    rng = random.Random(args.seed)
    gate_counts: Counter[str] = Counter()
    full_signatures: Counter[str] = Counter()
    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}

    try:
        with (
            paths.followups.open("a", encoding="utf-8") as followup_handle,
            paths.best.open("a", encoding="utf-8") as best_handle,
            paths.hits.open("a", encoding="utf-8") as hit_handle,
            paths.events.open("a", encoding="utf-8") as event_handle,
        ):
            handles = (followup_handle, best_handle, hit_handle, event_handle)
            _append_json(event_handle, {"event": "started", "arguments": _arguments(args), "time": time.time()})
            _checkpoint(state, args, paths, handles)
            last_heartbeat = time.monotonic()

            for sample_index in range(1, args.samples + 1):
                bridge = random_nonzero_bridge(args.u, rng)
                gate_state, _gate_local = gate_profile(u=args.u, bridge=bridge, gate_prime=args.gate_prime)
                gate_counts[gate_state] += 1
                state["samples_completed"] = sample_index
                state["gate_state_counts"] = dict(sorted(gate_counts.items()))

                if gate_state in {"D", "O"}:
                    _process_followup(
                        args=args,
                        sample_index=sample_index,
                        bridge=bridge,
                        gate_state=gate_state,
                        factors=factors,
                        state=state,
                        full_signatures=full_signatures,
                        followup_handle=followup_handle,
                        best_handle=best_handle,
                        hit_handle=hit_handle,
                    )

                if sample_index % args.checkpoint_samples == 0:
                    _checkpoint(state, args, paths, handles)
                now = time.monotonic()
                if now - last_heartbeat >= args.heartbeat_seconds:
                    print(
                        f"[heartbeat] u={args.u} samples={sample_index}/{args.samples} "
                        f"gate={dict(gate_counts)} followups={state['full_followups']} "
                        f"best={state['best_score']} hits={state['global_hits']}",
                        flush=True,
                    )
                    last_heartbeat = now
                if deferred.signal_name:
                    state["status"] = f"stopped / signal {deferred.signal_name}"
                    _append_json(event_handle, {"event": "signal", "signal": deferred.signal_name})
                    _checkpoint(state, args, paths, handles)
                    return state
                if int(state["global_hits"]) > 0:
                    _checkpoint(state, args, paths, handles)
                    return state

            state["status"] = "complete / no sampled global hit"
            _append_json(event_handle, {"event": "completed", "time": time.time()})
            _checkpoint(state, args, paths, handles)
            print(
                f"[complete] samples={state['samples_completed']} gate={state['gate_state_counts']} "
                f"followups={state['full_followups']} best={state['best_score']} hits={state['global_hits']}",
                flush=True,
            )
            return state
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--u", type=int, default=191)
    parser.add_argument("--gate-prime", type=int, default=5)
    parser.add_argument("--samples", type=int, default=20_000)
    parser.add_argument("--seed", type=int, default=20260814)
    parser.add_argument("--checkpoint-samples", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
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
