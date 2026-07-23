#!/usr/bin/env python3
"""Solve the reduced fiber equation on every bounded legal replacement window."""

from __future__ import annotations

import argparse
import csv
import functools
import json
import time
from collections import Counter, defaultdict
from pathlib import Path
from typing import Callable, Iterator

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.resonant_transfer import mechanical_increments, sheet_parameters  # noqa: E402
from tools.probe_rt_reduced_code_fibers import bridge_loss  # noqa: E402
from tools.probe_rt_sheet_crf_normalization import reduced_weights  # noqa: E402

CollisionCallback = Callable[[dict[str, object]], None]
ProgressCallback = Callable[[dict[str, int]], None]


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _prefix_tables(increments: tuple[int, ...], height: int) -> tuple[dict[int, tuple[int, ...]], ...]:
    """Return one legal prefix witness for every reachable indexed height."""
    tables: list[dict[int, tuple[int, ...]]] = [{0: (0,)}]
    for phase, increment in enumerate(increments):
        table: dict[int, tuple[int, ...]] = {}
        for current, path in tables[-1].items():
            for next_height in range(height + 1):
                if next_height <= current + increment:
                    table.setdefault(next_height, (*path, next_height))
        tables.append(table)
    return tuple(tables)


def _suffix_finder(increments: tuple[int, ...], height: int) -> Callable[[int, int], tuple[int, ...] | None]:
    """Return a memoized legal suffix-witness finder."""
    u0 = len(increments)

    @functools.cache
    def suffix(index: int, current: int) -> tuple[int, ...] | None:
        if index == u0:
            return (0,) if current == 0 else None
        for next_height in range(height + 1):
            if next_height > current + increments[index]:
                continue
            continuation = suffix(index + 1, next_height)
            if continuation is not None:
                return (current, *continuation)
        return None

    return suffix


def _segment_paths(
    *,
    increments: tuple[int, ...],
    left: int,
    right: int,
    previous_height: int,
    next_height: int,
    height: int,
) -> Iterator[tuple[int, ...]]:
    """Yield legal values ``K_left,...,K_right`` with fixed exterior heights."""
    path: list[int] = []

    def visit(index: int, current: int) -> Iterator[tuple[int, ...]]:
        if index == right + 1:
            if next_height <= current + increments[right]:
                yield tuple(path)
            return
        for value in range(height + 1):
            if value <= current + increments[index - 1]:
                path.append(value)
                yield from visit(index + 1, value)
                path.pop()

    yield from visit(left, previous_height)


def local_fiber_search(  # noqa: C901, PLR0913
    *,
    n0: int,
    u0: int,
    min_span: int,
    max_span: int,
    height: int = 2,
    collision_callback: CollisionCallback | None = None,
    progress_callback: ProgressCallback | None = None,
) -> tuple[tuple[dict[str, object], ...], dict[str, int]]:
    """Return all distinct fibers supported in the declared window range."""
    if not 1 <= min_span <= max_span <= u0 - 1:
        raise ValueError("invalid replacement-window span")
    params = sheet_parameters(n0, u0)
    increments = mechanical_increments(params)[:u0]
    weights = reduced_weights(n0, u0)
    d0 = (1 << n0) - 3**u0
    modulus4 = 4 * d0
    prefixes = _prefix_tables(increments, height)
    suffix = _suffix_finder(increments, height)
    seen: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
    collisions: list[dict[str, object]] = []
    statistics = {
        "windows": 0,
        "boundary_cases": 0,
        "segment_paths": 0,
        "residue_collisions": 0,
        "unique_full_fibers": 0,
    }

    for span in range(min_span, max_span + 1):
        for left in range(1, u0 - span + 1):
            right = left + span - 1
            window_paths = 0
            window_residues = 0
            window_collisions_before = len(collisions)
            for previous_height, prefix in prefixes[left - 1].items():
                for next_height in range(height + 1):
                    continuation = suffix(right + 1, next_height)
                    if continuation is None:
                        continue
                    statistics["boundary_cases"] += 1
                    buckets: defaultdict[int, list[tuple[int, tuple[int, ...]]]] = defaultdict(list)
                    for internal in _segment_paths(
                        increments=increments,
                        left=left,
                        right=right,
                        previous_height=previous_height,
                        next_height=next_height,
                        height=height,
                    ):
                        numerator4 = sum((0, 2, 3)[internal[offset]] * weights[left + offset] for offset in range(span))
                        residue = numerator4 % modulus4
                        for other_numerator4, other_internal in buckets[residue]:
                            statistics["residue_collisions"] += 1
                            left_bridge = (*prefix, *other_internal, *continuation)
                            right_bridge = (*prefix, *internal, *continuation)
                            ordered = tuple(sorted((left_bridge, right_bridge)))
                            if ordered in seen:
                                continue
                            seen.add(ordered)
                            left_loss = bridge_loss(ordered[0], weights=weights)
                            right_loss = bridge_loss(ordered[1], weights=weights)
                            quotient, remainder = divmod(right_loss - left_loss, d0)
                            if remainder:
                                raise ArithmeticError("local residue collision failed full fiber check")
                            record: dict[str, object] = {
                                "n0": n0,
                                "u0": u0,
                                "span": span,
                                "left": left,
                                "right": right,
                                "previous_height": previous_height,
                                "next_height": next_height,
                                "left_bridge": ordered[0],
                                "right_bridge": ordered[1],
                                "left_loss": left_loss,
                                "right_loss": right_loss,
                                "loss_quotient": quotient,
                            }
                            collisions.append(record)
                            if collision_callback is not None:
                                collision_callback(record)
                        buckets[residue].append((numerator4, internal))
                        statistics["segment_paths"] += 1
                        window_paths += 1
                    window_residues += len(buckets)
            statistics["windows"] += 1
            if progress_callback is not None:
                progress_callback(
                    {
                        "span": span,
                        "left": left,
                        "right": right,
                        "window_paths": window_paths,
                        "window_residues": window_residues,
                        "new_unique_fibers": len(collisions) - window_collisions_before,
                    }
                )
    statistics["unique_full_fibers"] = len(collisions)
    return tuple(collisions), statistics


def _summary_text(metadata: dict[str, object]) -> str:
    return rf"""# RT Local Fiber-Equation Windows

Date: 2026-07-22  
Status: {metadata["status"]}

- reduced row: `({metadata["n0"]},{metadata["u0"]})`
- height cap: `{metadata["height"]}`
- replacement spans: `{metadata["min_span"]}--{metadata["max_span"]}`
- windows: `{metadata["windows"]}`
- legal boundary cases: `{metadata["boundary_cases"]}`
- segment paths: `{metadata["segment_paths"]}`
- local residue collisions: `{metadata["residue_collisions"]}`
- distinct full fibers: `{metadata["unique_full_fibers"]}`
- window records: [`{Path(str(metadata["window_path"])).name}`]({Path(str(metadata["window_path"])).name})
- fiber certificates: [`{Path(str(metadata["collision_path"])).name}`]({Path(str(metadata["collision_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

For every interval $[a,b]$ of the displayed lengths and every globally
completable pair of exterior heights, this pass enumerates all legal internal
height words and hashes

```math
4\Delta_{{[a,b]}}(K)\pmod{{4D_0}}.
```

A hash collision is reconstructed with one common legal exterior and checked
against the full exact equation

```math
\Delta_0(K')-\Delta_0(K)=kD_0.
```

The search is exhaustive for fibers whose two bridges agree outside one
displayed replacement window.  It makes no claim about fibers with wider or
disconnected difference support.
"""


def run_probe(
    *,
    n0: int,
    u0: int,
    min_span: int,
    max_span: int,
    output_prefix: Path,
    session_name: str,
    command: str,
    log_path: Path,
) -> dict[str, object]:
    """Run the streaming local fiber-equation audit."""
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    window_path = output_prefix.with_name(output_prefix.name + "_windows.csv")
    collision_path = output_prefix.with_name(output_prefix.name + "_fibers.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (window_path, collision_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    metadata: dict[str, object] = {
        "status": "running",
        "n0": n0,
        "u0": u0,
        "height": 2,
        "min_span": min_span,
        "max_span": max_span,
        "windows": 0,
        "boundary_cases": 0,
        "segment_paths": 0,
        "residue_collisions": 0,
        "unique_full_fibers": 0,
        "window_path": str(window_path),
        "collision_path": str(collision_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    window_fields = (
        "span",
        "left",
        "right",
        "window_paths",
        "window_residues",
        "new_unique_fibers",
    )
    with (
        window_path.open("x", newline="", encoding="utf-8") as window_handle,
        collision_path.open("x", encoding="utf-8") as collision_handle,
    ):
        writer = csv.DictWriter(window_handle, fieldnames=window_fields)
        writer.writeheader()
        checkpoint()

        def emit_collision(record: dict[str, object]) -> None:
            collision_handle.write(json.dumps(record, separators=(",", ":")) + "\n")
            collision_handle.flush()

        def emit_progress(record: dict[str, int]) -> None:
            writer.writerow(record)
            window_handle.flush()
            print(
                f"[window] span={record['span']} interval={record['left']}:{record['right']} "
                f"paths={record['window_paths']} new_fibers={record['new_unique_fibers']}",
                flush=True,
            )

        collisions, statistics = local_fiber_search(
            n0=n0,
            u0=u0,
            min_span=min_span,
            max_span=max_span,
            collision_callback=emit_collision,
            progress_callback=emit_progress,
        )
    metadata.update(statistics)
    quotient_counts = Counter(int(record["loss_quotient"]) for record in collisions)
    metadata["loss_quotients"] = dict(
        sorted(((str(quotient), count) for quotient, count in quotient_counts.items()), key=lambda item: int(item[0]))
    )
    metadata["status"] = "complete exact local fiber-equation audit"
    checkpoint()
    print(
        f"[summary] windows={metadata['windows']} paths={metadata['segment_paths']} "
        f"fibers={metadata['unique_full_fibers']}",
        flush=True,
    )
    return metadata


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n0", type=int, required=True)
    parser.add_argument("--u0", type=int, required=True)
    parser.add_argument("--min-span", type=int, required=True)
    parser.add_argument("--max-span", type=int, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--command", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    arguments = parser.parse_args()
    run_probe(
        n0=arguments.n0,
        u0=arguments.u0,
        min_span=arguments.min_span,
        max_span=arguments.max_span,
        output_prefix=arguments.output_prefix,
        session_name=arguments.session_name,
        command=arguments.command,
        log_path=arguments.log_path,
    )


if __name__ == "__main__":
    main()
