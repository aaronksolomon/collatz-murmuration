#!/usr/bin/env python3
"""Exact, resumable full-D verification for two SDP low-area families.

The probe checks every legal rooted singleton on coprime positive rows through
the requested ``u`` bound and the three-cell family from SDP-R18f.19.  All
arithmetic is integral.  Completed row/profile aggregates stream to JSONL;
full-D hits stream separately before the next unit is considered.
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import signal
import sys
import time
from collections.abc import Callable, Iterator, Sequence
from dataclasses import asdict, dataclass
from math import gcd
from pathlib import Path
from typing import TextIO

SCHEMA_VERSION = "sdp-low-area-full-d-v1"

PRODUCTION_ONE_CELL_MAX_U = 488
PRODUCTION_ONE_CELL_ROWS = 30_112
PRODUCTION_ONE_CELL_PROFILES = 7_741_675
PRODUCTION_FAMILY_MIN_U = 8
PRODUCTION_FAMILY_MAX_U = 494
PRODUCTION_FAMILY_PROFILES = 487

NONTERMINAL_RESULTANT_CUTOFF_U = 489
TERMINAL_EDGE_CUTOFF_U = 189
THREE_CELL_RESULTANT_CUTOFF_U = 495


@dataclass(frozen=True)
class OutputPaths:
    """Durable artifacts belonging to one output prefix."""

    records: Path
    hits: Path
    events: Path
    checkpoint: Path
    metadata: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        """Return every output path in deterministic order."""
        return (
            self.records,
            self.hits,
            self.events,
            self.checkpoint,
            self.metadata,
            self.summary,
        )


@dataclass(frozen=True)
class UnitResult:
    """Exact aggregate for one completed row or family profile."""

    phase: str
    u: int
    z: int
    n: int
    denominator: int
    profiles_checked: int
    full_d_hits: int
    minimum_abs_residue: int
    closest_positions: tuple[int, ...]
    closest_numerator: int
    closest_remainder: int

    @property
    def key(self) -> tuple[str, int, int]:
        """Return the deterministic resume key for this unit."""
        return self.phase, self.u, self.z


@dataclass
class DeferredSignal:
    """Record a signal so the current small exact unit can finish durably."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        """Remember only the first termination signal."""
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


def output_paths(prefix: Path) -> OutputPaths:
    """Construct all output paths from one run prefix."""
    return OutputPaths(
        records=prefix.with_name(prefix.name + "_records.jsonl"),
        hits=prefix.with_name(prefix.name + "_hits.jsonl"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
    )


def row_denominator(u: int, z: int) -> int:
    """Return ``D = 2^(u+z) - 3^u`` after validating row coordinates."""
    if u < 1 or not 0 < z < u:
        raise ValueError("row coordinates require u >= 1 and 0 < z < u")
    return (1 << (u + z)) - 3**u


def analytic_cutoff_certificate() -> dict[str, object]:
    """Return exact-integer certificates for the three analytic cutoffs.

    The nonterminal singleton and three-cell comparisons are raised to the
    twentieth power, eliminating both square roots and the exponent ``13.3``.
    Their comparison ratios increase after the stated starting rows.

    For the terminal singleton edge, ``3^70 < 2^111`` gives
    ``log_2(3) < 111/70``.  Splitting ``u`` into its 70 residue classes reduces
    the infinite tail to the exact base checks ``189 <= u <= 258``; advancing
    by 70 raises the lower-bound exponent by 290 and improves the comparison.
    """

    def resultant_comparison(u: int, extra_power_three: int) -> bool:
        return 3 ** (10 * u) > (10**60 * 3**extra_power_three * 2 ** (10 * u) * (2 * u) ** 266)

    nonterminal_start = NONTERMINAL_RESULTANT_CUTOFF_U
    three_cell_start = THREE_CELL_RESULTANT_CUTOFF_U
    terminal_start = TERMINAL_EDGE_CUTOFF_U
    terminal_residue_bases = tuple(range(terminal_start, terminal_start + 70))

    certificate: dict[str, object] = {
        "nonterminal_singleton_cutoff_u": nonterminal_start,
        "nonterminal_singleton_start_holds": resultant_comparison(nonterminal_start, 10),
        "nonterminal_singleton_previous_fails": not resultant_comparison(nonterminal_start - 1, 10),
        "nonterminal_singleton_tail_monotone": (
            3**10 * nonterminal_start**266 > 2**10 * (nonterminal_start + 1) ** 266
        ),
        "terminal_singleton_cutoff_u": terminal_start,
        "terminal_singleton_previous_fails": not (
            3 ** (10 * (29 * (terminal_start - 1) // 70 + 1)) > 2000**10 * (2 * (terminal_start - 1)) ** 133
        ),
        "terminal_log_bound": 3**70 < 2**111,
        "terminal_residue_base_checks": all(
            3 ** (10 * (29 * u // 70 + 1)) > 2000**10 * (2 * u) ** 133 for u in terminal_residue_bases
        ),
        "terminal_residue_tail_monotone": (3**290 * terminal_start**133 > (terminal_start + 70) ** 133),
        "three_cell_cutoff_u": three_cell_start,
        "three_cell_start_holds": resultant_comparison(three_cell_start, 30),
        "three_cell_previous_fails": not resultant_comparison(three_cell_start - 1, 30),
        "three_cell_tail_monotone": (3**10 * three_cell_start**266 > 2**10 * (three_cell_start + 1) ** 266),
    }
    boolean_values = (value for value in certificate.values() if isinstance(value, bool))
    if not all(boolean_values):
        raise ArithmeticError("an analytic cutoff certificate failed")
    return certificate


def is_coprime_positive_row(u: int, z: int) -> bool:
    """Return whether ``(n=u+z, u)`` is coprime and has positive ``D``."""
    return u >= 1 and 0 < z < u and gcd(u, z) == 1 and row_denominator(u, z) > 0


def coprime_positive_rows(max_u: int) -> Iterator[tuple[int, int, int]]:
    """Yield ``(u, z, D)`` for every requested coprime positive row."""
    if max_u < 2:
        raise ValueError("max_u must be at least two")
    for u in range(2, max_u + 1):
        for z in range(1, u):
            if gcd(u, z) != 1:
                continue
            denominator = row_denominator(u, z)
            if denominator > 0:
                yield u, z, denominator


def mechanical_increments(u: int, z: int) -> tuple[int, ...]:
    """Return the lower-mechanical binary increments for one row."""
    row_denominator(u, z)
    return tuple(((phase + 1) * z) // u - (phase * z) // u for phase in range(u))


def legal_one_cell_positions(u: int, z: int) -> tuple[int, ...]:
    """Return all ``p`` for which the rooted singleton ``L=e_p`` is legal."""
    increments = mechanical_increments(u, z)
    positions = tuple(p for p in range(1, u) if increments[p - 1] == 1)
    if len(positions) != z - 1:
        raise ArithmeticError("singleton legality count disagrees with the mechanical word")
    return positions


def mechanical_weights(u: int, z: int, powers_three: Sequence[int] | None = None) -> tuple[int, ...]:
    """Return exact rooted mechanical numerator weights ``omega_t``."""
    row_denominator(u, z)
    if powers_three is None:
        powers_three = tuple(3**exponent for exponent in range(u))
    if len(powers_three) < u:
        raise ValueError("powers_three does not cover this row")
    return tuple((1 << (phase + (phase * z) // u)) * powers_three[u - 1 - phase] for phase in range(u))


def rooted_numerator(u: int, z: int, heights: Sequence[int]) -> int:
    """Evaluate the exact rooted numerator for a declared legal bridge."""
    if len(heights) != u + 1 or heights[0] != 0 or heights[-1] != 0:
        raise ValueError("bridge must have length u + 1 and zero endpoints")
    if any(height < 0 for height in heights):
        raise ValueError("bridge heights must be nonnegative")
    increments = mechanical_increments(u, z)
    if any(increments[t] + heights[t] - heights[t + 1] < 0 for t in range(u)):
        raise ValueError("bridge violates rooted local legality")

    numerator = 0
    for phase, weight in enumerate(mechanical_weights(u, z)):
        quotient, remainder = divmod(weight, 1 << heights[phase])
        if remainder:
            raise ArithmeticError("legal bridge height did not divide its mechanical weight")
        numerator += quotient
    return numerator


def _closer(
    *,
    distance: int,
    positions: tuple[int, ...],
    best_distance: int | None,
    best_positions: tuple[int, ...],
) -> bool:
    return best_distance is None or (distance, positions) < (best_distance, best_positions)


def evaluate_one_cell_row(
    u: int,
    z: int,
    *,
    denominator: int | None = None,
    powers_three: Sequence[int] | None = None,
    on_hit: Callable[[dict[str, object]], None] | None = None,
    on_profile: Callable[[int], None] | None = None,
) -> UnitResult:
    """Check every legal singleton on one coprime positive row."""
    exact_denominator = row_denominator(u, z)
    if denominator is not None and denominator != exact_denominator:
        raise ValueError("supplied denominator does not match the row")
    if gcd(u, z) != 1 or exact_denominator <= 0:
        raise ValueError("singleton scan requires a coprime positive row")

    weights = mechanical_weights(u, z, powers_three)
    mechanical_numerator = sum(weights)
    positions = legal_one_cell_positions(u, z)
    hits = 0
    best_distance: int | None = None
    best_positions: tuple[int, ...] = ()
    best_numerator = 0
    best_remainder = 0

    for ordinal, position in enumerate(positions, start=1):
        numerator = mechanical_numerator - weights[position] // 2
        remainder = numerator % exact_denominator
        distance = min(remainder, exact_denominator - remainder)
        profile_positions = (position,)
        if _closer(
            distance=distance,
            positions=profile_positions,
            best_distance=best_distance,
            best_positions=best_positions,
        ):
            best_distance = distance
            best_positions = profile_positions
            best_numerator = numerator
            best_remainder = remainder
        if remainder == 0:
            hits += 1
            if on_hit is not None:
                on_hit(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "phase": "one_cell",
                        "u": u,
                        "z": z,
                        "n": u + z,
                        "denominator": exact_denominator,
                        "positions": profile_positions,
                        "numerator": numerator,
                        "remainder": remainder,
                    }
                )
        if on_profile is not None:
            on_profile(ordinal)

    if best_distance is None:
        raise ArithmeticError("coprime positive row unexpectedly had no legal singletons")
    return UnitResult(
        phase="one_cell",
        u=u,
        z=z,
        n=u + z,
        denominator=exact_denominator,
        profiles_checked=len(positions),
        full_d_hits=hits,
        minimum_abs_residue=best_distance,
        closest_positions=best_positions,
        closest_numerator=best_numerator,
        closest_remainder=best_remainder,
    )


def evaluate_three_cell_family(
    u: int,
    *,
    powers_three: Sequence[int] | None = None,
    on_hit: Callable[[dict[str, object]], None] | None = None,
) -> UnitResult:
    """Check the SDP-R18f.19 profile ``z=u-1, L_2=L_3=L_4=1``."""
    if u < 8:
        raise ValueError("the SDP-R18f.19 family starts at u=8")
    z = u - 1
    denominator = row_denominator(u, z)
    weights = mechanical_weights(u, z, powers_three)
    mechanical_numerator = sum(weights)
    positions = (2, 3, 4)
    numerator = mechanical_numerator - sum(weights[position] // 2 for position in positions)
    remainder = numerator % denominator
    distance = min(remainder, denominator - remainder)
    hits = int(remainder == 0)
    if hits and on_hit is not None:
        on_hit(
            {
                "schema_version": SCHEMA_VERSION,
                "phase": "three_cell_family",
                "u": u,
                "z": z,
                "n": u + z,
                "denominator": denominator,
                "positions": positions,
                "numerator": numerator,
                "remainder": remainder,
            }
        )
    return UnitResult(
        phase="three_cell_family",
        u=u,
        z=z,
        n=u + z,
        denominator=denominator,
        profiles_checked=1,
        full_d_hits=hits,
        minimum_abs_residue=distance,
        closest_positions=positions,
        closest_numerator=numerator,
        closest_remainder=remainder,
    )


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _write_text_atomic(path: Path, value: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(value, encoding="utf-8")
    temporary.replace(path)


def _append_json(handle: TextIO, value: object, *, sync: bool = False) -> None:
    handle.write(json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()
    if sync:
        os.fsync(handle.fileno())


def _separate_truncated_line(path: Path) -> bool:
    """Append a newline after a crash-truncated JSONL tail, preserving the tail."""
    if not path.exists() or path.stat().st_size == 0:
        return False
    with path.open("rb") as handle:
        handle.seek(-1, os.SEEK_END)
        terminated = handle.read(1) == b"\n"
    if terminated:
        return False
    with path.open("ab") as handle:
        handle.write(b"\n")
        handle.flush()
        os.fsync(handle.fileno())
    return True


def _read_json_lines(path: Path) -> tuple[list[dict[str, object]], int]:
    if not path.exists():
        return [], 0
    records: list[dict[str, object]] = []
    malformed = 0
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError:
                malformed += 1
                continue
            if not isinstance(value, dict):
                malformed += 1
                continue
            records.append(value)
    return records, malformed


def _config(
    *,
    run_one_cell: bool,
    one_cell_max_u: int,
    run_family: bool,
    family_min_u: int,
    family_max_u: int,
) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "run_one_cell": run_one_cell,
        "one_cell_max_u": one_cell_max_u,
        "run_family": run_family,
        "family_min_u": family_min_u,
        "family_max_u": family_max_u,
    }


def _initial_state() -> dict[str, object]:
    return {
        "one_cell_rows_checked": 0,
        "one_cell_profiles_checked": 0,
        "one_cell_full_d_hits": 0,
        "family_profiles_checked": 0,
        "family_full_d_hits": 0,
        "full_d_hits": 0,
        "completed_units": 0,
        "closest_abs_residue": None,
        "closest_witness": None,
    }


def _unit_from_record(record: dict[str, object]) -> UnitResult:
    if record.get("schema_version") != SCHEMA_VERSION or record.get("event") != "completed_unit":
        raise ValueError("record does not belong to this probe schema")
    return UnitResult(
        phase=str(record["phase"]),
        u=int(record["u"]),
        z=int(record["z"]),
        n=int(record["n"]),
        denominator=int(record["denominator"]),
        profiles_checked=int(record["profiles_checked"]),
        full_d_hits=int(record["full_d_hits"]),
        minimum_abs_residue=int(record["minimum_abs_residue"]),
        closest_positions=tuple(int(value) for value in record["closest_positions"]),  # type: ignore[union-attr]
        closest_numerator=int(record["closest_numerator"]),
        closest_remainder=int(record["closest_remainder"]),
    )


def _add_unit(state: dict[str, object], unit: UnitResult) -> None:
    if unit.phase == "one_cell":
        state["one_cell_rows_checked"] = int(state["one_cell_rows_checked"]) + 1
        state["one_cell_profiles_checked"] = int(state["one_cell_profiles_checked"]) + unit.profiles_checked
        state["one_cell_full_d_hits"] = int(state["one_cell_full_d_hits"]) + unit.full_d_hits
    elif unit.phase == "three_cell_family":
        state["family_profiles_checked"] = int(state["family_profiles_checked"]) + unit.profiles_checked
        state["family_full_d_hits"] = int(state["family_full_d_hits"]) + unit.full_d_hits
    else:
        raise ValueError(f"unknown record phase: {unit.phase}")
    state["full_d_hits"] = int(state["full_d_hits"]) + unit.full_d_hits
    state["completed_units"] = int(state["completed_units"]) + 1

    previous = state["closest_abs_residue"]
    witness = {
        "phase": unit.phase,
        "u": unit.u,
        "z": unit.z,
        "positions": unit.closest_positions,
        "denominator": unit.denominator,
        "numerator": unit.closest_numerator,
        "remainder": unit.closest_remainder,
        "abs_residue": unit.minimum_abs_residue,
    }
    previous_witness = state["closest_witness"]
    previous_key = (
        (
            str(previous_witness["phase"]),  # type: ignore[index]
            int(previous_witness["u"]),  # type: ignore[index]
            int(previous_witness["z"]),  # type: ignore[index]
            tuple(previous_witness["positions"]),  # type: ignore[index]
        )
        if isinstance(previous_witness, dict)
        else ("", 0, 0, ())
    )
    new_key = (unit.phase, unit.u, unit.z, unit.closest_positions)
    if previous is None or (unit.minimum_abs_residue, new_key) < (int(previous), previous_key):
        state["closest_abs_residue"] = unit.minimum_abs_residue
        state["closest_witness"] = witness


def _restore_records(path: Path) -> tuple[dict[str, object], dict[tuple[str, int, int], UnitResult], int]:
    raw_records, malformed = _read_json_lines(path)
    state = _initial_state()
    completed: dict[tuple[str, int, int], UnitResult] = {}
    for raw_record in raw_records:
        unit = _unit_from_record(raw_record)
        previous = completed.get(unit.key)
        if previous is not None:
            if previous != unit:
                raise ValueError(f"conflicting duplicate completed unit: {unit.key}")
            continue
        completed[unit.key] = unit
        _add_unit(state, unit)
    return state, completed, malformed


def _hit_key(record: dict[str, object]) -> tuple[str, int, int, tuple[int, ...]]:
    return (
        str(record["phase"]),
        int(record["u"]),
        int(record["z"]),
        tuple(int(value) for value in record["positions"]),  # type: ignore[union-attr]
    )


def _summary(metadata: dict[str, object]) -> str:
    records_name = Path(str(metadata["records_path"])).name
    hits_name = Path(str(metadata["hits_path"])).name
    events_name = Path(str(metadata["events_path"])).name
    checkpoint_name = Path(str(metadata["checkpoint_path"])).name
    metadata_name = Path(str(metadata["metadata_path"])).name
    log_name = Path(str(metadata["log_path"])).name
    return f"""# SDP Low-Area Full-D Verification

Status: **{metadata["status"]}**

This deterministic probe uses exact Python integers. It checks all legal
rooted singleton profiles on the completed coprime positive rows and the
completed SDP-R18f.19 three-cell family profiles. A partial run claims only
the units present in the append-only record stream. No finite claim is made
outside the displayed domains; the separate exact analytic certificate
covers the stated monotone tails.

- one-cell requested maximum `u`: `{metadata["one_cell_max_u"]}`
- completed coprime positive rows: `{metadata["one_cell_rows_checked"]}`
- legal one-cell profiles checked: `{metadata["one_cell_profiles_checked"]}`
- one-cell full-D hits: `{metadata["one_cell_full_d_hits"]}`
- family requested range: `u={metadata["family_min_u"]}..{metadata["family_max_u"]}`
- three-cell family profiles checked: `{metadata["family_profiles_checked"]}`
- family full-D hits: `{metadata["family_full_d_hits"]}`
- all full-D hits: `{metadata["full_d_hits"]}`
- closest absolute residue seen: `{metadata["closest_abs_residue"]}`
- exact analytic cutoff certificate: `{metadata["analytic_cutoff_certificate"]}`
- [append-only unit records](./{records_name})
- [append-only hit witnesses](./{hits_name})
- [event stream](./{events_name})
- [checkpoint](./{checkpoint_name})
- [metadata](./{metadata_name})
- initial scan command: `{metadata["initial_run_command"]}`
- initial scan session: `{metadata["initial_run_session_name"]}`
- initial scan elapsed seconds: `{metadata["initial_run_elapsed_seconds"]}`
- latest invocation command: `{metadata["command"]}`
- latest invocation session: `{metadata["session_name"]}`
- latest invocation elapsed seconds: `{metadata["elapsed_seconds"]}`
- [combined log](./{log_name})
- status check: `screen -ls | rg {metadata["session_name"]}`
"""


def _validate_run_args(
    *,
    run_one_cell: bool,
    one_cell_max_u: int,
    run_family: bool,
    family_min_u: int,
    family_max_u: int,
    checkpoint_units: int,
    progress_seconds: float,
    stop_after_units: int | None,
) -> None:
    if not run_one_cell and not run_family:
        raise ValueError("at least one probe phase must be enabled")
    if run_one_cell and one_cell_max_u < 2:
        raise ValueError("one_cell_max_u must be at least two")
    if run_family and (family_min_u < 8 or family_max_u < family_min_u):
        raise ValueError("family bounds must satisfy 8 <= min_u <= max_u")
    if checkpoint_units < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint_units and progress_seconds must be positive")
    if stop_after_units is not None and stop_after_units < 1:
        raise ValueError("stop_after_units must be positive")


def run_probe(  # noqa: C901
    *,
    output_prefix: Path,
    run_one_cell: bool = True,
    one_cell_max_u: int = PRODUCTION_ONE_CELL_MAX_U,
    run_family: bool = True,
    family_min_u: int = PRODUCTION_FAMILY_MIN_U,
    family_max_u: int = PRODUCTION_FAMILY_MAX_U,
    checkpoint_units: int = 25,
    progress_seconds: float = 2.0,
    resume: bool = False,
    stop_after_units: int | None = None,
    session_name: str = "unrecorded",
    log_path: Path | None = None,
    command: str | None = None,
) -> dict[str, object]:
    """Run or resume both exact finite verification phases."""
    _validate_run_args(
        run_one_cell=run_one_cell,
        one_cell_max_u=one_cell_max_u,
        run_family=run_family,
        family_min_u=family_min_u,
        family_max_u=family_max_u,
        checkpoint_units=checkpoint_units,
        progress_seconds=progress_seconds,
        stop_after_units=stop_after_units,
    )
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = output_paths(output_prefix)
    config = _config(
        run_one_cell=run_one_cell,
        one_cell_max_u=one_cell_max_u,
        run_family=run_family,
        family_min_u=family_min_u,
        family_max_u=family_max_u,
    )
    existing = tuple(path for path in paths.all_paths() if path.exists())
    if existing and not resume:
        raise FileExistsError(f"refusing to overwrite existing probe output: {existing[0]}")
    prior_metadata: dict[str, object] | None = None
    if resume and paths.metadata.exists():
        prior_metadata = json.loads(paths.metadata.read_text(encoding="utf-8"))
        prior_config = {key: prior_metadata.get(key) for key in config}
        if prior_config != config:
            raise ValueError("resume configuration does not match existing metadata")

    recovered_streams = tuple(
        str(path) for path in (paths.records, paths.hits, paths.events) if _separate_truncated_line(path)
    )
    state, completed, malformed_records = _restore_records(paths.records)
    raw_hits, malformed_hits = _read_json_lines(paths.hits)
    existing_hit_keys = {_hit_key(record) for record in raw_hits}
    started = time.time()
    derived_command = command or shlex.join(("uv", "run", "python", *sys.argv))
    initial_run = {
        "initial_run_started_unix": (
            prior_metadata.get("initial_run_started_unix", prior_metadata["started_unix"])
            if prior_metadata is not None
            else started
        ),
        "initial_run_elapsed_seconds": (
            prior_metadata.get("initial_run_elapsed_seconds", prior_metadata.get("elapsed_seconds", 0.0))
            if prior_metadata is not None
            else 0.0
        ),
        "initial_run_command": (
            prior_metadata.get("initial_run_command", prior_metadata["command"])
            if prior_metadata is not None
            else derived_command
        ),
        "initial_run_session_name": (
            prior_metadata.get("initial_run_session_name", prior_metadata["session_name"])
            if prior_metadata is not None
            else session_name
        ),
    }
    maximum_power = max(one_cell_max_u if run_one_cell else 0, family_max_u if run_family else 0)
    powers_three = tuple(3**exponent for exponent in range(maximum_power))
    metadata: dict[str, object] = {
        **config,
        **state,
        "status": "running / partial",
        "checkpoint_units": checkpoint_units,
        "progress_seconds": progress_seconds,
        "random_seed": None,
        "arithmetic": "exact Python integers",
        "analytic_cutoff_certificate": analytic_cutoff_certificate(),
        "records_path": str(paths.records),
        "hits_path": str(paths.hits),
        "events_path": str(paths.events),
        "checkpoint_path": str(paths.checkpoint),
        "metadata_path": str(paths.metadata),
        "summary_path": str(paths.summary),
        "session_name": session_name,
        "log_path": str(log_path) if log_path is not None else "unrecorded",
        "command": derived_command,
        "started_unix": started,
        **initial_run,
        "resumed": bool(existing),
        "malformed_record_lines_ignored": malformed_records,
        "malformed_hit_lines_ignored": malformed_hits,
        "recovered_truncated_streams": recovered_streams,
    }

    stop_signal = DeferredSignal()
    handled_signals = (signal.SIGHUP, signal.SIGINT, signal.SIGTERM)
    previous_handlers = {signum: signal.getsignal(signum) for signum in handled_signals}
    for signum in handled_signals:
        signal.signal(signum, stop_signal.request)

    mode = "a" if resume or existing else "x"
    last_progress = time.monotonic()
    newly_completed = 0
    since_checkpoint = 0
    current_context = "initializing"

    with (
        paths.records.open(mode, encoding="utf-8") as records_handle,
        paths.hits.open(mode, encoding="utf-8") as hits_handle,
        paths.events.open(mode, encoding="utf-8") as events_handle,
    ):

        def refresh_metadata() -> None:
            metadata.update(state)
            metadata["elapsed_seconds"] = time.time() - started
            if not existing:
                metadata["initial_run_elapsed_seconds"] = metadata["elapsed_seconds"]
            metadata["current_context"] = current_context

        def checkpoint(event: str) -> None:
            refresh_metadata()
            _append_json(
                events_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": event,
                    "elapsed_seconds": metadata["elapsed_seconds"],
                    "current_context": current_context,
                    "completed_units": state["completed_units"],
                    "one_cell_rows_checked": state["one_cell_rows_checked"],
                    "one_cell_profiles_checked": state["one_cell_profiles_checked"],
                    "family_profiles_checked": state["family_profiles_checked"],
                    "full_d_hits": state["full_d_hits"],
                },
            )
            for handle in (records_handle, hits_handle, events_handle):
                handle.flush()
                os.fsync(handle.fileno())
            _write_json_atomic(paths.checkpoint, metadata)
            _write_json_atomic(paths.metadata, metadata)
            _write_text_atomic(paths.summary, _summary(metadata))

        def heartbeat(*, force: bool = False) -> None:
            nonlocal last_progress
            now = time.monotonic()
            if force or now - last_progress >= progress_seconds:
                print(
                    f"[heartbeat] elapsed={time.time() - started:.1f}s context={current_context} "
                    f"rows={state['one_cell_rows_checked']} "
                    f"one_cell_profiles={state['one_cell_profiles_checked']} "
                    f"family_profiles={state['family_profiles_checked']} hits={state['full_d_hits']}",
                    flush=True,
                )
                last_progress = now

        def write_hit(hit: dict[str, object]) -> None:
            key = _hit_key(hit)
            if key in existing_hit_keys:
                return
            existing_hit_keys.add(key)
            _append_json(hits_handle, {"event": "full_d_hit", **hit}, sync=True)

        def record_unit(unit: UnitResult) -> None:
            nonlocal newly_completed, since_checkpoint
            _add_unit(state, unit)
            completed[unit.key] = unit
            payload = {
                "schema_version": SCHEMA_VERSION,
                "event": "completed_unit",
                **asdict(unit),
                "cumulative_completed_units": state["completed_units"],
                "cumulative_one_cell_rows": state["one_cell_rows_checked"],
                "cumulative_one_cell_profiles": state["one_cell_profiles_checked"],
                "cumulative_family_profiles": state["family_profiles_checked"],
                "cumulative_full_d_hits": state["full_d_hits"],
            }
            _append_json(records_handle, payload)
            newly_completed += 1
            since_checkpoint += 1

        checkpoint("resumed" if existing else "started")
        print(
            f"[start] mode={'resume' if existing else 'new'} one_cell={run_one_cell} "
            f"one_cell_max_u={one_cell_max_u} family={run_family} "
            f"family_range={family_min_u}..{family_max_u}",
            flush=True,
        )
        stop_reason = ""
        try:
            if run_one_cell:
                for u, z, denominator in coprime_positive_rows(one_cell_max_u):
                    key = ("one_cell", u, z)
                    if key in completed:
                        continue
                    current_context = f"one_cell:u={u},z={z}"
                    unit = evaluate_one_cell_row(
                        u,
                        z,
                        denominator=denominator,
                        powers_three=powers_three,
                        on_hit=write_hit,
                        on_profile=lambda _ordinal: heartbeat(),
                    )
                    record_unit(unit)
                    heartbeat()
                    if since_checkpoint >= checkpoint_units:
                        checkpoint("periodic_checkpoint")
                        since_checkpoint = 0
                    if stop_signal.signal_name is not None:
                        stop_reason = f"stopped by {stop_signal.signal_name}"
                        break
                    if stop_after_units is not None and newly_completed >= stop_after_units:
                        stop_reason = "unit cap reached"
                        break

            if run_family and not stop_reason:
                for u in range(family_min_u, family_max_u + 1):
                    z = u - 1
                    key = ("three_cell_family", u, z)
                    if key in completed:
                        continue
                    current_context = f"three_cell_family:u={u}"
                    unit = evaluate_three_cell_family(u, powers_three=powers_three, on_hit=write_hit)
                    record_unit(unit)
                    heartbeat()
                    if since_checkpoint >= checkpoint_units:
                        checkpoint("periodic_checkpoint")
                        since_checkpoint = 0
                    if stop_signal.signal_name is not None:
                        stop_reason = f"stopped by {stop_signal.signal_name}"
                        break
                    if stop_after_units is not None and newly_completed >= stop_after_units:
                        stop_reason = "unit cap reached"
                        break

            if stop_reason:
                metadata["status"] = f"stopped / partial ({stop_reason})"
            elif int(state["full_d_hits"]):
                metadata["status"] = "complete / full-D hits found"
            else:
                metadata["status"] = "complete / zero full-D hits"
            current_context = "finished"
            metadata["stop_reason"] = stop_reason or "requested domains complete"
            checkpoint("stopped" if stop_reason else "completed")

            if not stop_reason and run_one_cell and one_cell_max_u == PRODUCTION_ONE_CELL_MAX_U:
                actual = (int(state["one_cell_rows_checked"]), int(state["one_cell_profiles_checked"]))
                expected = (PRODUCTION_ONE_CELL_ROWS, PRODUCTION_ONE_CELL_PROFILES)
                if actual != expected:
                    raise ArithmeticError(f"production one-cell counts differ: {actual} != {expected}")
            if (
                not stop_reason
                and run_family
                and family_min_u == PRODUCTION_FAMILY_MIN_U
                and family_max_u == PRODUCTION_FAMILY_MAX_U
                and int(state["family_profiles_checked"]) != PRODUCTION_FAMILY_PROFILES
            ):
                raise ArithmeticError("production three-cell family count differs")
        except BaseException as error:
            metadata["status"] = "failed / exception"
            metadata["stop_reason"] = type(error).__name__
            metadata["exception_message"] = str(error)
            checkpoint("failed")
            raise
        finally:
            for signum, handler in previous_handlers.items():
                signal.signal(signum, handler)

    heartbeat(force=True)
    print(
        f"[complete] status={metadata['status']} rows={state['one_cell_rows_checked']} "
        f"one_cell_profiles={state['one_cell_profiles_checked']} "
        f"family_profiles={state['family_profiles_checked']} hits={state['full_d_hits']}",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--mode", choices=("all", "one-cell", "family"), default="all")
    parser.add_argument("--one-cell-max-u", type=int, default=PRODUCTION_ONE_CELL_MAX_U)
    parser.add_argument("--family-min-u", type=int, default=PRODUCTION_FAMILY_MIN_U)
    parser.add_argument("--family-max-u", type=int, default=PRODUCTION_FAMILY_MAX_U)
    parser.add_argument("--checkpoint-units", type=int, default=25)
    parser.add_argument("--progress-seconds", type=float, default=2.0)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--stop-after-units", type=int)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", required=True)
    return parser


def main() -> None:
    args = _parser().parse_args()
    metadata = run_probe(
        output_prefix=args.output_prefix,
        run_one_cell=args.mode in {"all", "one-cell"},
        one_cell_max_u=args.one_cell_max_u,
        run_family=args.mode in {"all", "family"},
        family_min_u=args.family_min_u,
        family_max_u=args.family_max_u,
        checkpoint_units=args.checkpoint_units,
        progress_seconds=args.progress_seconds,
        resume=args.resume,
        stop_after_units=args.stop_after_units,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )
    if str(metadata["status"]).startswith("stopped / partial (stopped by"):
        raise SystemExit(130)


if __name__ == "__main__":
    main()
