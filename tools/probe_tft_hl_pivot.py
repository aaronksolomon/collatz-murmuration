#!/usr/bin/env python3
"""Audit TFT-R13 fixed-pivot compression on the primary prime row."""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import os
import shlex
import signal
import sys
import time
from contextlib import ExitStack
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import inverse_knight_unit
from tools.probe_tft_hl_depth2 import PROFILES, D, N, U, W, Z, _load_profiles
from tools.probe_tft_hl_survival import DEPTH3_TARGETS, _target_rows
from tools.probe_tft_hole_landing import cell_geometry, mass_of_mask, sha256_file

SCHEMA_VERSION = "tft-hl1p-v1"
SURVIVAL_ROOTS = Path("working_data/target-fiber-testing/TFT-hl1s-01-roots.csv")
SURVIVAL_STRATEGIES = Path("working_data/target-fiber-testing/TFT-hl1s-01-strategies.jsonl")
EXPECTED_HASHES = {
    PROFILES: "c7d5df54f9b68f40f60876be8f5557b6ba830b0663468e687d667d7a0ec54ea4",
    DEPTH3_TARGETS: "2307cee91424e88aa13dfcb19b234defd7eb0273bedb4d50a3b26ccffcb6d5ad",
    SURVIVAL_ROOTS: "7bf4c10c470f57a7fa24d79d0a5deacd19831ac7f7a2c8afa72fd88d437c46d8",
    SURVIVAL_STRATEGIES: "e4a18261e7184bb360dc03336b147084b78be5f577de90707641f4b474be2528",
}

IDEAL_FIELDS = (
    "schema_version",
    "target_label",
    "profile_index",
    "ideal_mask",
    "ideal_mass",
    "maximal_boundary_size",
    "minimal_complement_boundary_size",
    "maximal_boundary_labels",
    "minimal_complement_boundary_labels",
    "plus_maximum_depth_six",
    "minus_maximum_depth_six",
    "plus_margin_depth_six",
    "minus_margin_depth_six",
    "minimum_margin_depth_six",
    "largest_valid_depth",
    "plus_maximizing_labels_depth_six",
    "minus_maximizing_labels_depth_six",
    "is_survival_root_mask",
)
DEPTH_FIELDS = (
    "schema_version",
    "target_label",
    "depth",
    "valid_pivots",
    "best_minimum_margin",
    "best_pivot_count",
    "root_mask_valid",
)
BEST_FIELDS = (
    "schema_version",
    "target_label",
    "depth",
    "profile_index",
    "ideal_mask",
    "ideal_mass",
    "plus_margin",
    "minus_margin",
    "minimum_margin",
)


def boundary_cells(
    ideal_mask: int,
    *,
    full_mask: int,
    down_masks: tuple[int, ...],
    up_masks: tuple[int, ...],
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    maximal = tuple(
        index
        for index in range(len(down_masks))
        if ideal_mask & (1 << index) and up_masks[index] & ideal_mask == 1 << index
    )
    complement = full_mask ^ ideal_mask
    minimal_complement = tuple(
        index
        for index in range(len(down_masks))
        if complement & (1 << index) and down_masks[index] & complement == 1 << index
    )
    return maximal, minimal_complement


def boundary_maxima(
    boundary: tuple[int, ...],
    *,
    closure_masks: tuple[int, ...],
    weights: tuple[int, ...],
    max_depth: int,
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return cumulative maximum union masses and cell-subset witnesses."""
    exact_values = [0] * (max_depth + 1)
    exact_witnesses = [0] * (max_depth + 1)
    for size in range(1, min(max_depth, len(boundary)) + 1):
        for subset in itertools.combinations(boundary, size):
            query_mask = sum(1 << index for index in subset)
            closure = 0
            for index in subset:
                closure |= closure_masks[index]
            value = mass_of_mask(closure, weights)
            if value > exact_values[size] or (value == exact_values[size] and query_mask < exact_witnesses[size]):
                exact_values[size] = value
                exact_witnesses[size] = query_mask
    maxima = [0] * (max_depth + 1)
    witnesses = [0] * (max_depth + 1)
    for depth in range(1, max_depth + 1):
        maxima[depth] = maxima[depth - 1]
        witnesses[depth] = witnesses[depth - 1]
        if exact_values[depth] > maxima[depth] or (
            exact_values[depth] == maxima[depth] and exact_witnesses[depth] < witnesses[depth]
        ):
            maxima[depth] = exact_values[depth]
            witnesses[depth] = exact_witnesses[depth]
    return tuple(maxima), tuple(witnesses)


def all_cell_maxima(
    allowed_mask: int,
    *,
    closure_masks: tuple[int, ...],
    weights: tuple[int, ...],
    max_depth: int,
) -> tuple[int, ...]:
    """Small-poset reference enumeration without the boundary reduction."""
    allowed = tuple(index for index in range(len(weights)) if allowed_mask & (1 << index))
    values = [0] * (max_depth + 1)
    for size in range(1, min(max_depth, len(allowed)) + 1):
        for subset in itertools.combinations(allowed, size):
            closure = 0
            for index in subset:
                closure |= closure_masks[index]
            values[size] = max(values[size], mass_of_mask(closure, weights))
    for depth in range(1, max_depth + 1):
        values[depth] = max(values[depth], values[depth - 1])
    return tuple(values)


def _labels(mask: int, cells: tuple[int, ...]) -> str:
    labels = [cells[index] for index in range(len(cells)) if mask & (1 << index)]
    return json.dumps(labels, separators=(",", ":"))


def _root_masks() -> dict[str, int]:
    masks: dict[str, int] = {}
    with SURVIVAL_STRATEGIES.open(encoding="utf-8") as handle:
        for line in handle:
            record = json.loads(line)
            if record["strategy_role"] == "adversary_root" and int(record["depth"]) == 6:
                masks[str(record["target_label"])] = int(record["root_adversary_ideal_positive_mask"])
    if set(masks) != {"zero", "gap_alias"}:
        raise ArithmeticError("missing depth-six root response masks")
    return masks


@dataclass(frozen=True, slots=True)
class OutputPaths:
    ideals: Path
    depths: Path
    best: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (self.ideals, self.depths, self.best, self.events, self.failures)

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredStop:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """The probe reached a resource ceiling or received a stop signal."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        ideals=prefix.with_name(prefix.name + "-ideals.csv"),
        depths=prefix.with_name(prefix.name + "-depth-summary.csv"),
        best=prefix.with_name(prefix.name + "-best.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _write_atomic(path: Path, value: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = value if isinstance(value, str) else json.dumps(value, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _flush(handles: tuple[TextIO, ...]) -> None:
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())


def _jsonl(handle: TextIO, record: dict[str, object], *, durable: bool = False) -> None:
    handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
    if durable:
        _flush((handle,))


def _summary_text(state: dict[str, object], paths: OutputPaths, command: str) -> str:
    return (
        "# TFT-HL1 Fixed-Pivot Audit 01 — Operational Manifest\n\n"
        "Status: complete\n\n"
        f"Disposition: `{state['disposition']}`\n\n"
        f"Command: `{command}`\n\n"
        "Exact domain: all $22{,}610$ legal ideals on the complete prime row "
        "$(n,u,z,D)=(22,13,9,2{,}599{,}981)$; target depths zero through six.\n\n"
        f"Zero depth-six pivots: {state['zero_depth_six_pivots']}.\n\n"
        f"Matched-hole depth-six pivots: {state['gap_alias_depth_six_pivots']}.\n\n"
        "## Artifacts\n\n" + "\n".join(f"- `{path}`" for path in paths.streams()) + "\n"
    )


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    output_prefix: Path,
    max_depth: int,
    checkpoint_interval: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    output_gib: float,
    session_name: str,
    log_path: Path,
    command: str,
    deferred_stop: DeferredStop,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if max_depth < 0 or checkpoint_interval < 1 or heartbeat_seconds <= 0 or wall_seconds <= 0 or output_gib <= 0:
        raise ValueError("resource controls must be positive and depth nonnegative")
    paths = output_paths(output_prefix)
    paths.ideals.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    for path, expected in EXPECTED_HASHES.items():
        if sha256_file(path) != expected:
            raise ArithmeticError(f"pinned input hash mismatch: {path}")

    start = time.monotonic()
    last_heartbeat = start
    output_limit = int(output_gib * 1024**3)
    counters = {"ideal_target_records": 0, "depth_records": 0, "best_records": 0}
    with ExitStack() as stack:
        handles = {path: stack.enter_context(path.open("x", newline="", encoding="utf-8")) for path in paths.streams()}
        writers = {
            "ideals": csv.DictWriter(handles[paths.ideals], fieldnames=IDEAL_FIELDS),
            "depths": csv.DictWriter(handles[paths.depths], fieldnames=DEPTH_FIELDS),
            "best": csv.DictWriter(handles[paths.best], fieldnames=BEST_FIELDS),
        }
        for writer in writers.values():
            writer.writeheader()
        _jsonl(
            handles[paths.events],
            {
                "schema_version": SCHEMA_VERSION,
                "event": "start",
                "session_name": session_name,
                "log_path": str(log_path),
                "command": command,
            },
            durable=True,
        )

        def progress(stage: str, *, force: bool = False) -> None:
            nonlocal last_heartbeat
            now = time.monotonic()
            if deferred_stop.signal_name:
                raise ProbeStopped(f"received {deferred_stop.signal_name}")
            if now - start > wall_seconds:
                raise ProbeStopped("wall ceiling reached")
            if (
                force
                or now - last_heartbeat >= heartbeat_seconds
                or counters["ideal_target_records"] % checkpoint_interval == 0
            ):
                _flush(tuple(handles.values()))
                output_bytes = sum(path.stat().st_size for path in paths.streams())
                if output_bytes > output_limit:
                    raise ProbeStopped("output ceiling reached")
                _write_atomic(
                    paths.checkpoint,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "status": "running",
                        "stage": stage,
                        "elapsed_seconds": round(now - start, 6),
                        **counters,
                    },
                )
                print(
                    f"[heartbeat] stage={stage} records={counters['ideal_target_records']} "
                    f"elapsed={now - start:.1f}s output_mib={output_bytes / 1024**2:.1f}",
                    file=out,
                    flush=True,
                )
                last_heartbeat = now

        cells, weights, down_masks, up_masks, _ = cell_geometry(u=U, z=Z)
        if len(cells) != 48 or sum(weights) != W:
            raise ArithmeticError("row cell geometry failed")
        full_mask = (1 << len(cells)) - 1
        alpha = inverse_knight_unit(U, Z, D)
        kappa = 24 * (alpha - 1) * pow(2, -N, D) % D
        profile_masks, profile_masses = _load_profiles(cells=cells, cell_masses=weights, kappa=kappa)
        if len(set(profile_masks)) != len(profile_masks):
            raise ArithmeticError("profile masks are not distinct")
        target_rows = _target_rows()
        target_data = {
            label: (int(target_rows[label]["target_phase"]), int(target_rows[label]["target_deficit"]))
            for label in ("zero", "gap_alias")
        }
        root_masks = _root_masks()
        if any(mask not in set(profile_masks) for mask in root_masks.values()):
            raise ArithmeticError("a survival root response mask is not a legal ideal")
        progress("inputs", force=True)

        valid_counts = {(label, depth): 0 for label in target_data for depth in range(max_depth + 1)}
        best_scores = {(label, depth): -(10**100) for label in target_data for depth in range(max_depth + 1)}
        best_rows: dict[tuple[str, int], list[tuple[int, int, int, int, int, int]]] = {key: [] for key in best_scores}
        root_valid = {(label, depth): False for label in target_data for depth in range(max_depth + 1)}
        plus_cache: dict[tuple[int, ...], tuple[tuple[int, ...], tuple[int, ...]]] = {}
        minus_cache: dict[tuple[int, ...], tuple[tuple[int, ...], tuple[int, ...]]] = {}

        for profile_index, (ideal_mask, ideal_mass) in enumerate(zip(profile_masks, profile_masses), start=1):
            maximal, minimal_complement = boundary_cells(
                ideal_mask,
                full_mask=full_mask,
                down_masks=down_masks,
                up_masks=up_masks,
            )
            if maximal not in plus_cache:
                plus_cache[maximal] = boundary_maxima(
                    maximal,
                    closure_masks=down_masks,
                    weights=weights,
                    max_depth=max_depth,
                )
            if minimal_complement not in minus_cache:
                minus_cache[minimal_complement] = boundary_maxima(
                    minimal_complement,
                    closure_masks=up_masks,
                    weights=weights,
                    max_depth=max_depth,
                )
            plus_values, plus_witnesses = plus_cache[maximal]
            minus_values, minus_witnesses = minus_cache[minimal_complement]
            union = 0
            for index in range(len(cells)):
                if plus_witnesses[max_depth] & (1 << index):
                    union |= down_masks[index]
            if mass_of_mask(union, weights) != plus_values[max_depth]:
                raise ArithmeticError("positive maximizing subset replay failed")
            union = 0
            for index in range(len(cells)):
                if minus_witnesses[max_depth] & (1 << index):
                    union |= up_masks[index]
            if mass_of_mask(union, weights) != minus_values[max_depth]:
                raise ArithmeticError("negative maximizing subset replay failed")

            for label, (phase, deficit) in target_data.items():
                margins = [
                    min(
                        phase - plus_values[depth],
                        deficit - minus_values[depth],
                    )
                    for depth in range(max_depth + 1)
                ]
                largest_valid_depth = max(
                    (depth for depth, margin in enumerate(margins) if margin >= 0),
                    default=-1,
                )
                for depth, score in enumerate(margins):
                    if score >= 0:
                        valid_counts[(label, depth)] += 1
                    row = (
                        profile_index,
                        ideal_mask,
                        ideal_mass,
                        phase - plus_values[depth],
                        deficit - minus_values[depth],
                        score,
                    )
                    if score > best_scores[(label, depth)]:
                        best_scores[(label, depth)] = score
                        best_rows[(label, depth)] = [row]
                    elif score == best_scores[(label, depth)]:
                        best_rows[(label, depth)].append(row)
                if ideal_mask == root_masks[label]:
                    for depth, score in enumerate(margins):
                        root_valid[(label, depth)] = score >= 0
                writers["ideals"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "target_label": label,
                        "profile_index": profile_index,
                        "ideal_mask": ideal_mask,
                        "ideal_mass": ideal_mass,
                        "maximal_boundary_size": len(maximal),
                        "minimal_complement_boundary_size": len(minimal_complement),
                        "maximal_boundary_labels": json.dumps(
                            [cells[index] for index in maximal],
                            separators=(",", ":"),
                        ),
                        "minimal_complement_boundary_labels": json.dumps(
                            [cells[index] for index in minimal_complement], separators=(",", ":")
                        ),
                        "plus_maximum_depth_six": plus_values[max_depth],
                        "minus_maximum_depth_six": minus_values[max_depth],
                        "plus_margin_depth_six": phase - plus_values[max_depth],
                        "minus_margin_depth_six": deficit - minus_values[max_depth],
                        "minimum_margin_depth_six": margins[max_depth],
                        "largest_valid_depth": largest_valid_depth,
                        "plus_maximizing_labels_depth_six": _labels(plus_witnesses[max_depth], cells),
                        "minus_maximizing_labels_depth_six": _labels(minus_witnesses[max_depth], cells),
                        "is_survival_root_mask": int(ideal_mask == root_masks[label]),
                    }
                )
                counters["ideal_target_records"] += 1
                progress("ideals")

        for label in target_data:
            for depth in range(max_depth + 1):
                writers["depths"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "target_label": label,
                        "depth": depth,
                        "valid_pivots": valid_counts[(label, depth)],
                        "best_minimum_margin": best_scores[(label, depth)],
                        "best_pivot_count": len(best_rows[(label, depth)]),
                        "root_mask_valid": int(root_valid[(label, depth)]),
                    }
                )
                counters["depth_records"] += 1
                for (
                    profile_index,
                    ideal_mask,
                    ideal_mass,
                    plus_margin,
                    minus_margin,
                    score,
                ) in best_rows[(label, depth)]:
                    writers["best"].writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "target_label": label,
                            "depth": depth,
                            "profile_index": profile_index,
                            "ideal_mask": ideal_mask,
                            "ideal_mass": ideal_mass,
                            "plus_margin": plus_margin,
                            "minus_margin": minus_margin,
                            "minimum_margin": score,
                        }
                    )
                    counters["best_records"] += 1

        zero_pivots = valid_counts[("zero", max_depth)]
        alias_pivots = valid_counts[("gap_alias", max_depth)]
        if zero_pivots and alias_pivots:
            disposition = "HL-1PB"
        elif zero_pivots:
            disposition = "HL-1PZ"
        elif alias_pivots:
            disposition = "HL-1PG"
        else:
            disposition = "HL-1PN"

        _flush(tuple(handles.values()))
        elapsed = time.monotonic() - start
        state: dict[str, object] = {
            "schema_version": SCHEMA_VERSION,
            "status": "complete",
            "disposition": disposition,
            **counters,
            "zero_depth_six_pivots": zero_pivots,
            "gap_alias_depth_six_pivots": alias_pivots,
            "plus_boundary_cache_entries": len(plus_cache),
            "minus_boundary_cache_entries": len(minus_cache),
            "elapsed_seconds": round(elapsed, 6),
        }
        _jsonl(handles[paths.events], {"event": "complete", **state}, durable=True)
        _flush(tuple(handles.values()))
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths, command))
        print(
            f"[complete] disposition={disposition} zero_pivots={zero_pivots} alias_pivots={alias_pivots} "
            f"elapsed={elapsed:.1f}s",
            file=out,
            flush=True,
        )
        return state


def _record_failure(prefix: Path, error: BaseException, command: str) -> None:
    paths = output_paths(prefix)
    disposition = "HL-1PX" if isinstance(error, ProbeStopped) else "HL-1PA"
    record = {
        "schema_version": SCHEMA_VERSION,
        "event": "failure",
        "disposition": disposition,
        "error_type": type(error).__name__,
        "error": str(error),
        "command": command,
    }
    paths.failures.parent.mkdir(parents=True, exist_ok=True)
    with paths.failures.open("a", encoding="utf-8") as handle:
        _jsonl(handle, record, durable=True)
    _write_atomic(paths.checkpoint, {"status": "incomplete", **record})
    if not paths.summary.exists():
        _write_atomic(
            paths.summary,
            "# TFT-HL1 Fixed-Pivot Audit 01 — Operational Manifest\n\n"
            f"Status: incomplete\n\nDisposition: `{disposition}`\n\n"
            f"Failure: `{type(error).__name__}: {error}`\n",
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--max-depth", type=int, default=6)
    parser.add_argument("--checkpoint-interval", type=int, default=250)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=900.0)
    parser.add_argument("--output-gib", type=float, default=1.0)
    parser.add_argument("--session-name", default="tft_hl1p_01")
    parser.add_argument("--log-path", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    command = shlex.join(sys.argv)
    deferred = DeferredStop()
    previous = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    try:
        run_probe(
            output_prefix=args.output_prefix,
            max_depth=args.max_depth,
            checkpoint_interval=args.checkpoint_interval,
            heartbeat_seconds=args.heartbeat_seconds,
            wall_seconds=args.wall_seconds,
            output_gib=args.output_gib,
            session_name=args.session_name,
            log_path=args.log_path,
            command=command,
            deferred_stop=deferred,
        )
    except BaseException as error:
        _record_failure(args.output_prefix, error, command)
        print(f"[failed] error={type(error).__name__}: {error}", flush=True)
        return 1
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
