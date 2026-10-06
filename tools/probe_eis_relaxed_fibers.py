#!/usr/bin/env python3
"""Census generalized EIS critical fibers at determinant and nearby moduli."""

from __future__ import annotations

import argparse
import csv
import json
import math
import signal
import sys
import time
from collections import Counter
from dataclasses import dataclass
from itertools import chain, combinations
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_eis_critical_types import (
    DEFAULT_ROWS,
    critical_type,
    numerator_from_positions,
    satisfies_probe_hypotheses,
    word_from_positions,
)

SCHEMA_VERSION = 1

ZERO_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "D",
    "M",
    "offset",
    "is_determinant",
    "word_index",
    "word",
    "rho",
    "sigma",
    "k",
    "critical_type",
)
TRIPLE_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "D",
    "M",
    "offset",
    "is_determinant",
    "sigma",
    "k",
    "residue",
    "multiplicity",
    "falling_factorial_3",
    "witness_indices",
    "witness_words",
    "witness_numerators",
)
MODULUS_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "D",
    "M",
    "offset",
    "is_determinant",
    "threshold_h",
    "total_words",
    "processed_words",
    "critical_type_count",
    "distinct_fibers",
    "double_fibers",
    "triple_fibers",
    "max_fiber",
    "critcol_3",
    "zero_count",
    "zero_max_type",
    "zero_trigger_types",
    "determinant_nonzero_trigger",
    "control_zero_trigger",
    "control_all_target_trigger",
    "elapsed_seconds",
)


@dataclass(frozen=True)
class OutputPaths:
    zero: Path
    triples: Path
    moduli: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.zero, self.triples, self.moduli, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


def output_paths(prefix: Path) -> OutputPaths:
    """Return the durable paths for a relaxed-fiber prefix."""
    return OutputPaths(
        zero=prefix.with_name(prefix.name + "-zero.csv"),
        triples=prefix.with_name(prefix.name + "-triples.csv"),
        moduli=prefix.with_name(prefix.name + "-moduli.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def nearby_moduli(n: int, u: int, flank_count: int = 2) -> tuple[int, ...]:
    """Return determinant plus its nearest admissible same-bit controls."""
    if flank_count <= 0:
        raise ValueError("flank_count must be positive")
    z = n - u
    determinant = 2**n - 3**u
    if determinant <= 1:
        raise ValueError("require a positive determinant greater than one")
    bit_length = determinant.bit_length()

    def admissible(modulus: int) -> bool:
        return (
            modulus > 1
            and modulus.bit_length() == bit_length
            and math.gcd(modulus, 6) == 1
            and modulus > 2 ** (z + 2)
            and modulus * modulus > 2 ** (2 * n - z + 2)
        )

    lower: list[int] = []
    candidate = determinant - 2
    while len(lower) < flank_count:
        if admissible(candidate):
            lower.append(candidate)
        candidate -= 2
    upper: list[int] = []
    candidate = determinant + 2
    while len(upper) < flank_count:
        if admissible(candidate):
            upper.append(candidate)
        candidate += 2
    return tuple(sorted(lower) + [determinant] + upper)


def unrank_combination(n: int, u: int, rank: int) -> tuple[int, ...]:
    """Recover the zero-based lexicographic combination at ``rank``."""
    if not 0 <= rank < math.comb(n, u):
        raise ValueError("combination rank is outside the row")
    positions: list[int] = []
    start = 0
    remaining = u
    while remaining:
        for candidate in range(start, n):
            tail_count = math.comb(n - candidate - 1, remaining - 1)
            if rank < tail_count:
                positions.append(candidate)
                start = candidate + 1
                remaining -= 1
                break
            rank -= tail_count
    return tuple(positions)


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _event(handle: TextIO, event: str, **payload: object) -> None:
    handle.write(json.dumps({"event": event, "time": time.time(), **payload}, sort_keys=True) + "\n")
    handle.flush()


def _checkpoint(
    path: Path,
    *,
    status: str,
    rows: Sequence[tuple[int, int]],
    completed_moduli: int,
    total_evaluations: int,
    current: dict[str, object] | None,
    command: str,
    session_name: str,
) -> None:
    _write_json_atomic(
        path,
        {
            "schema_version": SCHEMA_VERSION,
            "status": status,
            "rows": [list(row) for row in rows],
            "completed_moduli": completed_moduli,
            "total_evaluations": total_evaluations,
            "current_modulus": current,
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def _summary_text(
    *,
    status: str,
    rows: Sequence[tuple[int, int]],
    completed_moduli: int,
    total_evaluations: int,
    determinant_nonzero: int,
    control_zero: int,
    control_all_target: int,
    command: str,
    session_name: str,
    paths: OutputPaths,
) -> str:
    domain = ", ".join(f"({n},{u})" for n, u in rows)
    return f"""# EIS Relaxed-Modulus Fiber Probe Operational Manifest

Status: {status}

- Exact rows $(n,u)$: {domain}
- Completed moduli: {completed_moduli} / {5 * len(rows)}
- Exact modulus-word evaluations: {total_evaluations}
- Determinant/nonzero triggered moduli: {determinant_nonzero}
- Control/zero triggered moduli: {control_zero}
- Control/all-target triggered moduli: {control_all_target}
- Session: `{session_name}`
- Command: `{command}`
- Zero-target records: `{paths.zero}`
- Triple-fiber records: `{paths.triples}`
- Modulus summaries: `{paths.moduli}`
- Event stream: `{paths.events}`
- Terminal checkpoint: `{paths.checkpoint}`

The panel is finite. General-residue and control-modulus triggers do not
contradict the determinant-zero list-two conjecture.
"""


def _pack_type_residue(sigma: int, k: int, n: int, modulus: int, residue: int) -> int:
    return (sigma * (n + 1) + k) * modulus + residue


def _unpack_type_residue(key: int, n: int, modulus: int) -> tuple[int, int, int]:
    type_code, residue = divmod(key, modulus)
    sigma, k = divmod(type_code, n + 1)
    return sigma, k, residue


def _triple_record(
    *,
    n: int,
    u: int,
    determinant: int,
    modulus: int,
    threshold: int,
    key: int,
    state: list[int],
) -> dict[str, object]:
    sigma, k, residue = _unpack_type_residue(key, n, modulus)
    indices = state[1:4]
    words: list[str] = []
    numerators: list[int] = []
    for word_index in indices:
        positions = unrank_combination(n, u, word_index - 1)
        check_sigma, check_k, _ = critical_type(positions, n, threshold)
        numerator = numerator_from_positions(positions, u)
        if (check_sigma, check_k, numerator % modulus) != (sigma, k, residue):
            raise ArithmeticError("recovered triple witness failed exact replay")
        words.append(word_from_positions(positions, n))
        numerators.append(numerator)
    multiplicity = state[0]
    return {
        "schema_version": SCHEMA_VERSION,
        "n": n,
        "u": u,
        "z": n - u,
        "D": determinant,
        "M": modulus,
        "offset": modulus - determinant,
        "is_determinant": int(modulus == determinant),
        "sigma": sigma,
        "k": k,
        "residue": residue,
        "multiplicity": multiplicity,
        "falling_factorial_3": multiplicity * (multiplicity - 1) * (multiplicity - 2),
        "witness_indices": ";".join(map(str, indices)),
        "witness_words": ";".join(words),
        "witness_numerators": ";".join(map(str, numerators)),
    }


def run_probe(  # noqa: C901 - streamed orchestration keeps one durable checkpoint state
    *,
    rows: Sequence[tuple[int, int]],
    output_prefix: Path,
    checkpoint_evaluations: int,
    heartbeat_seconds: float,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the exact determinant/control all-target fiber census."""
    if checkpoint_evaluations <= 0 or heartbeat_seconds <= 0:
        raise ValueError("checkpoint_evaluations and heartbeat_seconds must be positive")
    normalized_rows = tuple((int(n), int(u)) for n, u in rows)
    if not normalized_rows or any(not satisfies_probe_hypotheses(*row) for row in normalized_rows):
        raise ValueError("all rows must satisfy the exact EIS critical hypotheses")
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing output: {existing[0]}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    completed_moduli = 0
    total_evaluations = 0
    determinant_nonzero = 0
    control_zero = 0
    control_all_target = 0
    current_checkpoint: dict[str, object] | None = None
    status = "running"
    started = time.monotonic()

    with (
        paths.zero.open("x", newline="", encoding="utf-8") as zero_handle,
        paths.triples.open("x", newline="", encoding="utf-8") as triple_handle,
        paths.moduli.open("x", newline="", encoding="utf-8") as modulus_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
    ):
        zero_writer = csv.DictWriter(zero_handle, fieldnames=ZERO_FIELDS)
        triple_writer = csv.DictWriter(triple_handle, fieldnames=TRIPLE_FIELDS)
        modulus_writer = csv.DictWriter(modulus_handle, fieldnames=MODULUS_FIELDS)
        zero_writer.writeheader()
        triple_writer.writeheader()
        modulus_writer.writeheader()
        zero_handle.flush()
        triple_handle.flush()
        modulus_handle.flush()
        _event(event_handle, "start", rows=normalized_rows, command=command, session_name=session_name)
        _checkpoint(
            paths.checkpoint,
            status=status,
            rows=normalized_rows,
            completed_moduli=0,
            total_evaluations=0,
            current=None,
            command=command,
            session_name=session_name,
        )

        try:
            for n, u in normalized_rows:
                z = n - u
                determinant = 2**n - 3**u
                total_words = math.comb(n, u)
                for modulus in nearby_moduli(n, u):
                    modulus_started = time.monotonic()
                    threshold = n + u - (modulus.bit_length() - 1)
                    singletons: dict[int, int] = {}
                    multiples: dict[int, list[int]] = {}
                    type_codes: set[int] = set()
                    zero_type_counts: Counter[int] = Counter()
                    zero_count = 0
                    max_fiber = 1
                    triple_fibers_live = 0
                    last_report = time.monotonic()
                    _event(
                        event_handle,
                        "modulus_start",
                        n=n,
                        u=u,
                        D=determinant,
                        M=modulus,
                        offset=modulus - determinant,
                        total_words=total_words,
                    )
                    print(
                        f"[modulus-start] n={n} u={u} M={modulus} offset={modulus - determinant} words={total_words}",
                        file=out,
                        flush=True,
                    )

                    for word_index, positions in enumerate(combinations(range(n), u), start=1):
                        sigma, k, _ = critical_type(positions, n, threshold)
                        type_code = sigma * (n + 1) + k
                        type_codes.add(type_code)
                        numerator = numerator_from_positions(positions, u)
                        residue = numerator % modulus
                        key = type_code * modulus + residue
                        if key in multiples:
                            state = multiples[key]
                            state[0] += 1
                            if len(state) < 4:
                                state.append(word_index)
                            max_fiber = max(max_fiber, state[0])
                            if state[0] == 3:
                                triple_fibers_live += 1
                                _event(
                                    event_handle,
                                    "triple_crossing",
                                    n=n,
                                    u=u,
                                    M=modulus,
                                    sigma=sigma,
                                    k=k,
                                    residue=residue,
                                    third_word_index=word_index,
                                )
                        elif key in singletons:
                            first_index = singletons.pop(key)
                            multiples[key] = [2, first_index, word_index]
                            max_fiber = max(max_fiber, 2)
                        else:
                            singletons[key] = word_index

                        if residue == 0:
                            zero_count += 1
                            zero_type_counts[type_code] += 1
                            zero_writer.writerow(
                                {
                                    "schema_version": SCHEMA_VERSION,
                                    "n": n,
                                    "u": u,
                                    "z": z,
                                    "D": determinant,
                                    "M": modulus,
                                    "offset": modulus - determinant,
                                    "is_determinant": int(modulus == determinant),
                                    "word_index": word_index,
                                    "word": word_from_positions(positions, n),
                                    "rho": numerator,
                                    "sigma": sigma,
                                    "k": k,
                                    "critical_type": f"{sigma}:{k}",
                                }
                            )
                            zero_handle.flush()
                            _event(
                                event_handle,
                                "zero_target",
                                n=n,
                                u=u,
                                M=modulus,
                                word_index=word_index,
                                critical_type=f"{sigma}:{k}",
                            )

                        total_evaluations += 1
                        now = time.monotonic()
                        if word_index % checkpoint_evaluations == 0 or now - last_report >= heartbeat_seconds:
                            current_checkpoint = {
                                "n": n,
                                "u": u,
                                "D": determinant,
                                "M": modulus,
                                "offset": modulus - determinant,
                                "processed_words": word_index,
                                "total_words": total_words,
                                "distinct_fibers": len(singletons) + len(multiples),
                                "double_fibers": len(multiples),
                                "triple_fibers": triple_fibers_live,
                                "max_fiber": max_fiber,
                                "zero_count": zero_count,
                            }
                            _checkpoint(
                                paths.checkpoint,
                                status=status,
                                rows=normalized_rows,
                                completed_moduli=completed_moduli,
                                total_evaluations=total_evaluations,
                                current=current_checkpoint,
                                command=command,
                                session_name=session_name,
                            )
                            _event(
                                event_handle,
                                "progress",
                                n=n,
                                u=u,
                                M=modulus,
                                processed_words=word_index,
                                total_words=total_words,
                                triple_fibers=triple_fibers_live,
                                max_fiber=max_fiber,
                            )
                            print(
                                f"[progress] n={n} u={u} M={modulus} "
                                f"words={word_index}/{total_words} "
                                f"triples={triple_fibers_live} max={max_fiber}",
                                file=out,
                                flush=True,
                            )
                            last_report = now

                    if len(singletons) + sum(state[0] for state in multiples.values()) != total_words:
                        raise ArithmeticError("fiber multiplicities do not cover the row")
                    if len(type_codes) > z + 1:
                        raise ArithmeticError("critical-type count exceeds z+1")
                    if any(
                        _unpack_type_residue(key, n, modulus)[0] not in {threshold, threshold + 1}
                        for key in chain(singletons, multiples)
                    ):
                        raise ArithmeticError("critical weighted depth is outside {h,h+1}")

                    triple_items = [(key, state) for key, state in multiples.items() if state[0] >= 3]
                    for key, state in sorted(triple_items):
                        triple_writer.writerow(
                            _triple_record(
                                n=n,
                                u=u,
                                determinant=determinant,
                                modulus=modulus,
                                threshold=threshold,
                                key=key,
                                state=state,
                            )
                        )
                    triple_handle.flush()

                    double_fibers = len(multiples)
                    triple_fibers = len(triple_items)
                    critcol_3 = sum(state[0] * (state[0] - 1) * (state[0] - 2) for state in multiples.values())
                    zero_max_type = max(zero_type_counts.values(), default=0)
                    zero_trigger_types = sum(count >= 3 for count in zero_type_counts.values())
                    determinant_nonzero_flag = modulus == determinant and any(
                        _unpack_type_residue(key, n, modulus)[2] != 0 for key, _ in triple_items
                    )
                    control_zero_flag = modulus != determinant and zero_trigger_types > 0
                    control_all_target_flag = modulus != determinant and triple_fibers > 0
                    determinant_nonzero += int(determinant_nonzero_flag)
                    control_zero += int(control_zero_flag)
                    control_all_target += int(control_all_target_flag)
                    modulus_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "n": n,
                            "u": u,
                            "z": z,
                            "D": determinant,
                            "M": modulus,
                            "offset": modulus - determinant,
                            "is_determinant": int(modulus == determinant),
                            "threshold_h": threshold,
                            "total_words": total_words,
                            "processed_words": total_words,
                            "critical_type_count": len(type_codes),
                            "distinct_fibers": len(singletons) + len(multiples),
                            "double_fibers": double_fibers,
                            "triple_fibers": triple_fibers,
                            "max_fiber": max_fiber,
                            "critcol_3": critcol_3,
                            "zero_count": zero_count,
                            "zero_max_type": zero_max_type,
                            "zero_trigger_types": zero_trigger_types,
                            "determinant_nonzero_trigger": int(determinant_nonzero_flag),
                            "control_zero_trigger": int(control_zero_flag),
                            "control_all_target_trigger": int(control_all_target_flag),
                            "elapsed_seconds": f"{time.monotonic() - modulus_started:.9f}",
                        }
                    )
                    modulus_handle.flush()
                    completed_moduli += 1
                    current_checkpoint = None
                    _checkpoint(
                        paths.checkpoint,
                        status=status,
                        rows=normalized_rows,
                        completed_moduli=completed_moduli,
                        total_evaluations=total_evaluations,
                        current=None,
                        command=command,
                        session_name=session_name,
                    )
                    _event(
                        event_handle,
                        "modulus_complete",
                        n=n,
                        u=u,
                        M=modulus,
                        triple_fibers=triple_fibers,
                        max_fiber=max_fiber,
                        zero_count=zero_count,
                    )
                    print(
                        f"[modulus-complete] n={n} u={u} M={modulus} "
                        f"triples={triple_fibers} max={max_fiber} zeros={zero_count}",
                        file=out,
                        flush=True,
                    )
            status = "complete"
        except BaseException as error:
            status = "interrupted" if isinstance(error, KeyboardInterrupt) else "failed"
            _event(event_handle, status, error=repr(error))
            _checkpoint(
                paths.checkpoint,
                status=status,
                rows=normalized_rows,
                completed_moduli=completed_moduli,
                total_evaluations=total_evaluations,
                current=current_checkpoint,
                command=command,
                session_name=session_name,
            )
            paths.summary.write_text(
                _summary_text(
                    status=status,
                    rows=normalized_rows,
                    completed_moduli=completed_moduli,
                    total_evaluations=total_evaluations,
                    determinant_nonzero=determinant_nonzero,
                    control_zero=control_zero,
                    control_all_target=control_all_target,
                    command=command,
                    session_name=session_name,
                    paths=paths,
                ),
                encoding="utf-8",
            )
            raise

        _event(
            event_handle,
            "complete",
            completed_moduli=completed_moduli,
            total_evaluations=total_evaluations,
        )
        _checkpoint(
            paths.checkpoint,
            status=status,
            rows=normalized_rows,
            completed_moduli=completed_moduli,
            total_evaluations=total_evaluations,
            current=None,
            command=command,
            session_name=session_name,
        )

    paths.summary.write_text(
        _summary_text(
            status=status,
            rows=normalized_rows,
            completed_moduli=completed_moduli,
            total_evaluations=total_evaluations,
            determinant_nonzero=determinant_nonzero,
            control_zero=control_zero,
            control_all_target=control_all_target,
            command=command,
            session_name=session_name,
            paths=paths,
        ),
        encoding="utf-8",
    )
    print(
        f"[complete] moduli={completed_moduli} evaluations={total_evaluations} "
        f"determinant_nonzero={determinant_nonzero} control_zero={control_zero} "
        f"control_all={control_all_target}",
        file=out,
        flush=True,
    )
    return {
        "status": status,
        "completed_moduli": completed_moduli,
        "total_evaluations": total_evaluations,
        "determinant_nonzero": determinant_nonzero,
        "control_zero": control_zero,
        "control_all_target": control_all_target,
        "elapsed_seconds": time.monotonic() - started,
    }


def parse_rows(value: str) -> tuple[tuple[int, int], ...]:
    """Parse comma-separated ``n:u`` pairs."""
    try:
        raw_rows = tuple(tuple(int(part) for part in item.split(":")) for item in value.split(","))
    except ValueError as error:
        raise argparse.ArgumentTypeError("rows must be comma-separated n:u pairs") from error
    if not raw_rows or any(len(row) != 2 for row in raw_rows):
        raise argparse.ArgumentTypeError("rows must be comma-separated n:u pairs")
    return tuple((row[0], row[1]) for row in raw_rows)


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=parse_rows, default=DEFAULT_ROWS)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-evaluations", type=int, default=10_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", default="eis_relax_01")
    parser.add_argument("--command", default="")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the relaxed-fiber command."""
    arguments = build_parser().parse_args(argv)

    def interrupt(_signum: int, _frame: object) -> None:
        raise KeyboardInterrupt

    signal.signal(signal.SIGTERM, interrupt)
    signal.signal(signal.SIGINT, interrupt)
    run_probe(
        rows=arguments.rows,
        output_prefix=arguments.output_prefix,
        checkpoint_evaluations=arguments.checkpoint_evaluations,
        heartbeat_seconds=arguments.heartbeat_seconds,
        session_name=arguments.session_name,
        command=arguments.command,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
