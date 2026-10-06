#!/usr/bin/env python3
"""Audit deletion-minimal absolute-phase charts on the first descent orbit."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import shlex
import signal
import sys
import time
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

SCHEMA_VERSION = "ia14.2-fs1-v1"
PINNED_INPUT_SHA256 = "ae96a171ae9d8433b125ddebf8daee0077985284cfad7edb86d6d880f34ecb9e"


@dataclass(frozen=True, slots=True)
class RowExpectation:
    denominator: int
    pairs: int
    comparable_pairs: int
    comparable_residues: int


EXPECTED_PANEL = {
    (21, 13, 8): RowExpectation(502_829, 2, 0, 0),
    (27, 17, 10): RowExpectation(5_077_565, 5_142, 1_301, 1_298),
    (29, 18, 11): RowExpectation(149_450_423, 117, 0, 0),
}
POSITIVE_ROW = (27, 17, 10)

ALIAS_FIELDS = (
    "schema_version",
    "family",
    "carrier",
    "deleted_coordinate",
    "retained_modulus",
    "denominator",
    "positive_phase",
    "negative_phase",
    "positive_code",
    "negative_code",
    "retained_key",
    "positive_endpoint_residue",
    "negative_endpoint_residue",
    "positive_label",
    "negative_label",
    "verification",
)
CHART_FIELDS = (
    "schema_version",
    "family",
    "carrier",
    "coordinates",
    "deletions_tested",
    "aliases",
    "surviving_deletions",
    "disposition",
)
ROW_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "pairs",
    "repeated_residues",
    "comparable_pairs",
    "comparable_residues",
    "control_type",
)


@dataclass(frozen=True, slots=True)
class PhaseChart:
    name: str
    encode: Callable[[int, int], int]
    decode: Callable[[int, int], int]


@dataclass(frozen=True, slots=True)
class OutputPaths:
    aliases: Path
    charts: Path
    rows: Path
    survivors: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (self.aliases, self.charts, self.rows, self.survivors, self.events, self.failures)

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(slots=True)
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Raised after a cooperative signal or wall stop."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        aliases=prefix.with_name(prefix.name + "-aliases.csv"),
        charts=prefix.with_name(prefix.name + "-charts.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        survivors=prefix.with_name(prefix.name + "-survivors.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _binary_encode(phase: int, _denominator: int) -> int:
    return phase


def _binary_decode(code: int, _denominator: int) -> int:
    return code


def _gray_encode(phase: int, _denominator: int) -> int:
    return phase ^ (phase >> 1)


def _gray_decode(code: int, _denominator: int) -> int:
    phase = 0
    while code:
        phase ^= code
        code >>= 1
    return phase


def _zigzag_encode(phase: int, denominator: int) -> int:
    half = (denominator - 1) // 2
    centered = phase if phase <= half else phase - denominator
    return 2 * centered if centered >= 0 else -2 * centered - 1


def _zigzag_decode(code: int, denominator: int) -> int:
    centered = code // 2 if code % 2 == 0 else -(code + 1) // 2
    return centered if centered >= 0 else centered + denominator


PHASE_CHARTS = (
    PhaseChart("binary", _binary_encode, _binary_decode),
    PhaseChart("gray", _gray_encode, _gray_decode),
    PhaseChart("centered_zigzag", _zigzag_encode, _zigzag_decode),
)


def _prime_power_factors(value: int) -> tuple[int, ...]:
    if value < 2:
        raise ValueError("factorization requires an integer at least two")
    factors: list[int] = []
    remaining = value
    divisor = 2
    while divisor * divisor <= remaining:
        if remaining % divisor:
            divisor = 3 if divisor == 2 else divisor + 2
            continue
        prime_power = 1
        while remaining % divisor == 0:
            prime_power *= divisor
            remaining //= divisor
        factors.append(prime_power)
        divisor = 3 if divisor == 2 else divisor + 2
    if remaining > 1:
        factors.append(remaining)
    if math.prod(factors) != value:
        raise ArithmeticError("prime-power factorization did not reconstruct the denominator")
    return tuple(factors)


def _proper_divisors_from_prime_powers(factors: tuple[int, ...]) -> tuple[int, ...]:
    divisors = {1}
    for factor in factors:
        divisors |= {value * factor for value in tuple(divisors)}
    denominator = math.prod(factors)
    return tuple(sorted(value for value in divisors if 1 < value < denominator))


def _write_jsonl(handle: TextIO, record: dict[str, object]) -> None:
    handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()
    os.fsync(handle.fileno())


def _write_atomic(path: Path, value: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    if isinstance(value, str):
        temporary.write_text(value, encoding="utf-8")
    else:
        temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _flush(*handles: TextIO) -> None:
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())


def _check_chart_roundtrip(chart: PhaseChart, code: int, phase: int, denominator: int) -> None:
    if not 0 <= code < 1 << denominator.bit_length():
        raise ArithmeticError(f"{chart.name} code is outside the declared bit width")
    if not 0 <= phase < denominator or chart.decode(code, denominator) != phase:
        raise ArithmeticError(f"{chart.name} inversion failed")
    if chart.encode(phase, denominator) != code:
        raise ArithmeticError(f"{chart.name} re-encoding failed")


def find_bit_aliases(
    *, denominator: int, positive_phases: frozenset[int], chart: PhaseChart
) -> tuple[list[dict[str, int]], list[dict[str, object]]]:
    """Find one opposite-label alias for each deleted chart bit."""
    width = denominator.bit_length()
    aliases: list[dict[str, int]] = []
    survivors: list[dict[str, object]] = []
    for bit in range(width):
        witness: dict[str, int] | None = None
        audit_rows: list[dict[str, object]] = []
        for positive_phase in sorted(positive_phases):
            positive_code = chart.encode(positive_phase, denominator)
            _check_chart_roundtrip(chart, positive_code, positive_phase, denominator)
            candidate_code = positive_code ^ (1 << bit)
            candidate_phase = chart.decode(candidate_code, denominator)
            if not 0 <= candidate_phase < denominator or chart.encode(candidate_phase, denominator) != candidate_code:
                audit_rows.append(
                    {
                        "positive_phase": positive_phase,
                        "positive_code": positive_code,
                        "candidate_code": candidate_code,
                        "candidate_status": "outside_domain",
                    }
                )
                continue
            _check_chart_roundtrip(chart, candidate_code, candidate_phase, denominator)
            candidate_positive = candidate_phase in positive_phases
            audit_rows.append(
                {
                    "positive_phase": positive_phase,
                    "positive_code": positive_code,
                    "candidate_code": candidate_code,
                    "candidate_phase": candidate_phase,
                    "candidate_status": "positive" if candidate_positive else "negative",
                }
            )
            if not candidate_positive:
                witness = {
                    "bit": bit,
                    "positive_phase": positive_phase,
                    "negative_phase": candidate_phase,
                    "positive_code": positive_code,
                    "negative_code": candidate_code,
                    "retained_key": positive_code & ~(1 << bit),
                }
                break
        if witness is None:
            survivors.append({"bit": bit, "positive_audit": audit_rows})
        else:
            aliases.append(witness)
    return aliases, survivors


def find_modulus_alias(
    *, denominator: int, retained_modulus: int, positive_phases: frozenset[int]
) -> dict[str, int] | None:
    """Find an opposite-label alias under phase reduction modulo a divisor."""
    if denominator % retained_modulus or not 1 < retained_modulus < denominator:
        raise ValueError("retained modulus must be a nontrivial proper divisor")
    fiber_size = denominator // retained_modulus
    for positive_phase in sorted(positive_phases):
        key = positive_phase % retained_modulus
        for index in range(fiber_size):
            candidate = key + index * retained_modulus
            if candidate not in positive_phases:
                return {
                    "positive_phase": positive_phase,
                    "negative_phase": candidate,
                    "retained_key": key,
                }
    return None


def load_catalog(  # noqa: C901
    path: Path,
    *,
    expected_sha256: str,
    expected_panel: dict[tuple[int, int, int], RowExpectation],
) -> tuple[dict[tuple[int, int, int], dict[str, object]], str]:
    """Load and exactly validate the pinned repeated-fiber pair catalog."""
    digest = _sha256(path)
    if digest != expected_sha256:
        raise ValueError("pair catalog SHA-256 mismatch")
    rows: dict[tuple[int, int, int], dict[str, object]] = {
        key: {
            "denominator": expectation.denominator,
            "pairs": 0,
            "residues": set(),
            "comparable_pairs": 0,
            "comparable_residues": set(),
        }
        for key, expectation in expected_panel.items()
    }
    required = {"n", "u", "z", "denominator", "fixed_residue", "comparable", "validation_ok"}
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or not required.issubset(reader.fieldnames):
            raise ValueError("pair catalog schema is missing required fields")
        for record in reader:
            key = (int(record["n"]), int(record["u"]), int(record["z"]))
            if key not in rows:
                raise ValueError(f"unexpected row in pair catalog: {key}")
            if record["validation_ok"] != "1":
                raise ArithmeticError("pair catalog contains a failed validation record")
            denominator = int(record["denominator"])
            residue = int(record["fixed_residue"])
            row = rows[key]
            if denominator != row["denominator"] or not 0 <= residue < denominator:
                raise ArithmeticError("catalog denominator or residue is inconsistent")
            row["pairs"] = int(row["pairs"]) + 1
            residues = row["residues"]
            assert isinstance(residues, set)
            residues.add(residue)
            if record["comparable"] == "1":
                if residue == 0:
                    raise ArithmeticError("pinned comparable catalog unexpectedly reaches zero")
                row["comparable_pairs"] = int(row["comparable_pairs"]) + 1
                comparable_residues = row["comparable_residues"]
                assert isinstance(comparable_residues, set)
                comparable_residues.add(residue)
            elif record["comparable"] != "0":
                raise ValueError("invalid comparable flag")
    for key, expectation in expected_panel.items():
        row = rows[key]
        actual = (
            row["denominator"],
            row["pairs"],
            row["comparable_pairs"],
            len(row["comparable_residues"]),  # type: ignore[arg-type]
        )
        expected = (
            expectation.denominator,
            expectation.pairs,
            expectation.comparable_pairs,
            expectation.comparable_residues,
        )
        if actual != expected:
            raise ValueError(f"exact row gate failed for {key}: actual={actual}, expected={expected}")
    return rows, digest


def _summary_text(state: dict[str, object], paths: OutputPaths) -> str:
    return f"""# IA14.2 FS-1 Phase-Deletion Audit 01 — Operational Manifest

Status: {state['status']}

Exact domain: pinned complete repeated-fiber pair catalog on $(21,13,8)$,
$(27,17,10)$, and $(29,18,11)$; phase deletion is audited on the complete
$(27,17,10)$ translation orbit only.

- source SHA-256: `{state['input_sha256']}`
- positive descent phases: {state['positive_phases']}
- chart deletions completed: {state['chart_deletions_completed']}
- chart aliases: {state['chart_aliases']}
- surviving chart deletions: {state['chart_survivors']}
- proper-divisor carriers completed: {state['crt_deletions_completed']}
- proper-divisor aliases: {state['crt_aliases']}
- disposition: `{state['disposition']}`
- aliases: `{paths.aliases}`
- chart aggregates: `{paths.charts}`
- row controls: `{paths.rows}`
- survivor audits: `{paths.survivors}`
- events: `{paths.events}`
- failures: `{paths.failures}`
- checkpoint: `{paths.checkpoint}`
- command: `{state['command']}`
- session: `{state['session_name']}`
- log: `{state['log_path']}`

Scope: exact only for the declared binary, Gray, centered-zigzag, and proper-
CRT carriers on the pinned translation orbit. No arbitrary-carrier,
cross-row, runtime, state-size, or canonical-zero exclusion claim follows.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    input_path: Path,
    expected_input_sha256: str,
    expected_panel: dict[tuple[int, int, int], RowExpectation],
    positive_row: tuple[int, int, int],
    expected_prime_power_factors: tuple[int, ...] | None,
    output_prefix: Path,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the exact phase-coordinate deletion audit."""
    if not 0 < heartbeat_seconds <= 3 or wall_seconds <= 0:
        raise ValueError("heartbeat must lie in (0,3] and wall ceiling must be positive")
    paths = output_paths(output_prefix)
    for path in paths.all_paths():
        if path.exists() or path.with_suffix(path.suffix + ".tmp").exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "input_path": str(input_path),
        "input_sha256": "pending",
        "positive_phases": 0,
        "chart_deletions_completed": 0,
        "chart_aliases": 0,
        "chart_survivors": 0,
        "crt_deletions_completed": 0,
        "crt_aliases": 0,
        "disposition": "running",
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }
    deferred = DeferredSignal()
    previous_handlers = {
        signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)
    }

    def guard() -> None:
        if deferred.signal_name is not None:
            raise ProbeStopped(deferred.signal_name)
        if time.monotonic() - started > wall_seconds:
            raise ProbeStopped("wall_ceiling")

    def checkpoint() -> None:
        state["elapsed_seconds"] = round(time.monotonic() - started, 6)
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths))

    try:
        with (
            paths.aliases.open("x", newline="", encoding="utf-8") as aliases_handle,
            paths.charts.open("x", newline="", encoding="utf-8") as charts_handle,
            paths.rows.open("x", newline="", encoding="utf-8") as rows_handle,
            paths.survivors.open("x", encoding="utf-8") as survivors_handle,
            paths.events.open("x", encoding="utf-8") as events_handle,
            paths.failures.open("x", encoding="utf-8") as failures_handle,
        ):
            alias_writer = csv.DictWriter(aliases_handle, fieldnames=ALIAS_FIELDS)
            chart_writer = csv.DictWriter(charts_handle, fieldnames=CHART_FIELDS)
            row_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
            alias_writer.writeheader()
            chart_writer.writeheader()
            row_writer.writeheader()
            _flush(aliases_handle, charts_handle, rows_handle, survivors_handle, events_handle, failures_handle)
            _write_jsonl(events_handle, {"event": "launch", "schema_version": SCHEMA_VERSION})
            print("[launch] FS-1 phase-deletion audit", file=out, flush=True)
            rows, digest = load_catalog(
                input_path,
                expected_sha256=expected_input_sha256,
                expected_panel=expected_panel,
            )
            state["input_sha256"] = digest
            for key in sorted(rows):
                row = rows[key]
                comparable_residues = row["comparable_residues"]
                residues = row["residues"]
                assert isinstance(comparable_residues, set) and isinstance(residues, set)
                control_type = "positive_descent" if key == positive_row else "constant_negative"
                row_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": key[0],
                        "u": key[1],
                        "z": key[2],
                        "denominator": row["denominator"],
                        "pairs": row["pairs"],
                        "repeated_residues": len(residues),
                        "comparable_pairs": row["comparable_pairs"],
                        "comparable_residues": len(comparable_residues),
                        "control_type": control_type,
                    }
                )
                _flush(rows_handle)
                print(
                    f"[row] n={key[0]} u={key[1]} pairs={row['pairs']} "
                    f"comparable={row['comparable_pairs']} type={control_type}",
                    file=out,
                    flush=True,
                )
            guard()
            positive = rows[positive_row]
            denominator = int(positive["denominator"])
            delta = positive["comparable_residues"]
            assert isinstance(delta, set)
            positive_phases = frozenset((-residue) % denominator for residue in delta)
            if len(positive_phases) != len(delta):
                raise ArithmeticError("phase negation did not preserve descent-set cardinality")
            state["positive_phases"] = len(positive_phases)
            checkpoint()

            for chart in PHASE_CHARTS:
                guard()
                aliases, survivors = find_bit_aliases(
                    denominator=denominator,
                    positive_phases=positive_phases,
                    chart=chart,
                )
                for record in aliases:
                    positive_phase = record["positive_phase"]
                    negative_phase = record["negative_phase"]
                    positive_residue = (-positive_phase) % denominator
                    negative_residue = (-negative_phase) % denominator
                    if positive_residue not in delta or negative_residue in delta:
                        raise ArithmeticError("phase alias labels do not invert to the certified descent set")
                    alias_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "family": "chart_bit",
                            "carrier": chart.name,
                            "deleted_coordinate": record["bit"],
                            "retained_modulus": "",
                            "denominator": denominator,
                            "positive_phase": positive_phase,
                            "negative_phase": negative_phase,
                            "positive_code": record["positive_code"],
                            "negative_code": record["negative_code"],
                            "retained_key": record["retained_key"],
                            "positive_endpoint_residue": positive_residue,
                            "negative_endpoint_residue": negative_residue,
                            "positive_label": 1,
                            "negative_label": 0,
                            "verification": "opposite_label_one_bit_alias",
                        }
                    )
                    _flush(aliases_handle)
                for survivor in survivors:
                    _write_jsonl(
                        survivors_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "family": "chart_bit",
                            "carrier": chart.name,
                            **survivor,
                        },
                    )
                chart_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "family": "chart_bit",
                        "carrier": chart.name,
                        "coordinates": denominator.bit_length(),
                        "deletions_tested": denominator.bit_length(),
                        "aliases": len(aliases),
                        "surviving_deletions": len(survivors),
                        "disposition": "deletion_minimal" if not survivors else "proper_carrier_survives",
                    }
                )
                _flush(charts_handle)
                state["chart_deletions_completed"] = int(state["chart_deletions_completed"]) + denominator.bit_length()
                state["chart_aliases"] = int(state["chart_aliases"]) + len(aliases)
                state["chart_survivors"] = int(state["chart_survivors"]) + len(survivors)
                _write_jsonl(
                    events_handle,
                    {
                        "event": "chart_complete",
                        "chart": chart.name,
                        "aliases": len(aliases),
                        "survivors": len(survivors),
                    },
                )
                checkpoint()
                print(
                    f"[chart] name={chart.name} bits={denominator.bit_length()} "
                    f"aliases={len(aliases)} survivors={len(survivors)}",
                    file=out,
                    flush=True,
                )

            factors = _prime_power_factors(denominator)
            if expected_prime_power_factors is not None and factors != expected_prime_power_factors:
                raise ArithmeticError(f"unexpected n=27 prime-power factors: {factors}")
            divisors = _proper_divisors_from_prime_powers(factors)
            crt_aliases = 0
            crt_survivors = 0
            for retained_modulus in divisors:
                guard()
                witness = find_modulus_alias(
                    denominator=denominator,
                    retained_modulus=retained_modulus,
                    positive_phases=positive_phases,
                )
                if witness is None:
                    crt_survivors += 1
                    _write_jsonl(
                        survivors_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "family": "proper_crt",
                            "carrier": f"mod_{retained_modulus}",
                            "retained_modulus": retained_modulus,
                            "positive_phases": sorted(positive_phases),
                        },
                    )
                    continue
                positive_phase = witness["positive_phase"]
                negative_phase = witness["negative_phase"]
                positive_residue = (-positive_phase) % denominator
                negative_residue = (-negative_phase) % denominator
                if positive_residue not in delta or negative_residue in delta:
                    raise ArithmeticError("CRT alias labels do not match the descent set")
                alias_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "family": "proper_crt",
                        "carrier": f"mod_{retained_modulus}",
                        "deleted_coordinate": "",
                        "retained_modulus": retained_modulus,
                        "denominator": denominator,
                        "positive_phase": positive_phase,
                        "negative_phase": negative_phase,
                        "positive_code": positive_phase,
                        "negative_code": negative_phase,
                        "retained_key": witness["retained_key"],
                        "positive_endpoint_residue": positive_residue,
                        "negative_endpoint_residue": negative_residue,
                        "positive_label": 1,
                        "negative_label": 0,
                        "verification": "opposite_label_same_modulus_alias",
                    }
                )
                _flush(aliases_handle)
                crt_aliases += 1
            chart_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "family": "proper_crt",
                    "carrier": "all_proper_divisors",
                    "coordinates": len(factors),
                    "deletions_tested": len(divisors),
                    "aliases": crt_aliases,
                    "surviving_deletions": crt_survivors,
                    "disposition": "subgroup_firewall_reproduced" if not crt_survivors else "proper_carrier_survives",
                }
            )
            _flush(charts_handle)
            state["crt_deletions_completed"] = len(divisors)
            state["crt_aliases"] = crt_aliases
            _write_jsonl(
                events_handle,
                {
                    "event": "crt_complete",
                    "factors": factors,
                    "proper_divisors": divisors,
                    "aliases": crt_aliases,
                    "survivors": crt_survivors,
                },
            )
            if int(state["chart_survivors"]) == 0 and crt_survivors == 0:
                state["disposition"] = "chart_deletion_minimal"
            else:
                state["disposition"] = "proper_chart_carrier"
            state["status"] = "complete"
            checkpoint()
            _write_jsonl(
                events_handle,
                {
                    "event": "complete",
                    "disposition": state["disposition"],
                    "elapsed_seconds": state["elapsed_seconds"],
                },
            )
            print(
                f"[complete] phase={state['positive_phases']} chart_aliases={state['chart_aliases']} "
                f"crt_aliases={state['crt_aliases']} disposition={state['disposition']} "
                f"elapsed={state['elapsed_seconds']}s",
                file=out,
                flush=True,
            )
    except BaseException as error:
        state["status"] = "terminated / partial" if isinstance(error, ProbeStopped) else "failed / partial"
        state["error_type"] = type(error).__name__
        state["error_message"] = str(error)
        if paths.failures.exists():
            with paths.failures.open("a", encoding="utf-8") as handle:
                _write_jsonl(
                    handle,
                    {
                        "error_type": type(error).__name__,
                        "error_message": str(error),
                        "state": state,
                    },
                )
        checkpoint()
        raise
    finally:
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)
    return state


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-path", type=Path, required=True)
    parser.add_argument("--expected-input-sha256", default=PINNED_INPUT_SHA256)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=300.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    run_probe(
        input_path=args.input_path,
        expected_input_sha256=args.expected_input_sha256,
        expected_panel=EXPECTED_PANEL,
        positive_row=POSITIVE_ROW,
        expected_prime_power_factors=(5, 71, 14_303),
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=shlex.join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
