#!/usr/bin/env python3
"""Stream conditioned CTF incidence and proper-cap diagnostics on frozen E1."""

from __future__ import annotations

import argparse
import csv
import json
import os
import signal
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_ctf_closure_incidence import (  # noqa: E402
    EXPECTED_RECORDS,
    EXPECTED_ROWS,
    PINNED_INPUT,
    PINNED_SHA256,
    REQUIRED_INPUT_FIELDS,
    Profile,
    RowContext,
    _open_csv,
    _row_context,
    _sha256,
    raw_collision_pairs,
    validate_profile,
    zero_control,
)

SCHEMA_VERSION = "ctf-conditioned-incidence-e1-v1"
EXPECTED_PRIMARY_PANELS = 13
EXPECTED_PROJECTED_ZERO_RECORDS = 74_943
EXPECTED_LARGE_FACTOR_ZERO_RECORDS = 28
EXPECTED_LARGE_FACTOR_COLLISION_RECORDS = 127

ROW_27 = (27, 17)
ROW_27_DENOMINATOR = 5_077_565
ROW_27_LADDER = (5, 71, 355, 14_303, 71_515, 1_015_513)
EXPECTED_ROW_27_LADDER_ZERO_COUNTS = {
    5: 61_347,
    71: 4_260,
    355: 843,
    14_303: 23,
    71_515: 5,
    1_015_513: 2,
}

PROFILE_FIELDS = (
    "schema_version",
    "scope",
    "n",
    "u",
    "z",
    "denominator",
    "denominator_factorization",
    "prime",
    "exponent",
    "modulus",
    "complementary_modulus",
    "input_ordinal",
    "height",
    "bridge",
    "native_full_residue",
    "fixed_residue",
    "complementary_full_residue",
    "proper_cap_count",
    "proper_raw_cap_residues",
    "proper_normalized_cap_residues",
    "proper_raw_zero_depths",
    "projected_c1_holds",
    "q_cap_primitive_counterexample",
    "proper_raw_collision_pairs",
    "proper_normalized_collision_pairs",
    "raw_proper_path_injective",
    "normalized_proper_path_injective",
)

AGGREGATE_FIELDS = (
    "schema_version",
    "scope",
    "n",
    "u",
    "z",
    "denominator",
    "denominator_factorization",
    "prime",
    "exponent",
    "modulus",
    "complementary_modulus",
    "profiles_scanned",
    "proper_state_pairs_tested",
    "projected_zero_profiles",
    "projected_c1_holds",
    "q_cap_primitive_counterexamples",
    "projected_zero_with_raw_path_collision",
    "conditioned_raw_collision_pairs",
    "projected_zero_with_normalized_path_collision",
    "conditioned_normalized_collision_pairs",
    "all_profile_raw_collision_profiles",
    "all_profile_raw_collision_pairs",
    "all_profile_normalized_collision_profiles",
    "all_profile_normalized_collision_pairs",
)

LARGE_COLLISION_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "denominator_factorization",
    "modulus",
    "complementary_modulus",
    "input_ordinal",
    "height",
    "bridge",
    "depth_i",
    "depth_j",
    "raw_cap_i",
    "raw_cap_j",
    "common_projected_residue",
    "signed_difference",
    "signed_quotient",
    "complementary_residue",
    "full_raw_collision",
)

MINIMAL_FIELDS = (
    *PROFILE_FIELDS,
    "ideal_rank",
    "legal_predecessor_count",
    "minimal_qzero",
)


@dataclass(frozen=True)
class PathDiagnostics:
    """Exact raw and normalized diagnostics for the proper cap states."""

    raw_values: tuple[int, ...]
    normalized_values: tuple[int, ...]
    raw_zero_depths: tuple[int, ...]
    raw_collisions: tuple[tuple[int, int, int], ...]
    normalized_collisions: tuple[tuple[int, int, int], ...]

    @property
    def projected_c1_holds(self) -> bool:
        """Whether a proper raw cap vanishes in the projected modulus."""
        return bool(self.raw_zero_depths)


@dataclass(frozen=True)
class OutputPaths:
    """Durable output paths derived from one caller-supplied prefix."""

    events: Path
    failures: Path
    checkpoint: Path
    metadata: Path
    summary: Path
    projected_zero_profiles: Path
    divisor_aggregates: Path
    large_factor_zero_profiles: Path
    large_factor_raw_collisions: Path
    row_27_ladder_profiles: Path
    row_27_ladder_aggregates: Path
    minimal_qzero_profiles: Path


@dataclass
class DeferredSignal:
    """Remember a signal until the current profile and checkpoint are durable."""

    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        """Record the first requested signal."""
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


def _json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def normalized_cap_values(values: Sequence[int], modulus: int) -> tuple[int, ...]:
    """Return depth-normalized cap residues ``2**(-k) * value[k] mod q``."""
    if modulus <= 1 or modulus % 2 == 0:
        raise ValueError("normalized cap modulus must be odd and exceed one")
    return tuple(value * pow(2, -depth, modulus) % modulus for depth, value in enumerate(values))


def path_diagnostics(values: Sequence[int], modulus: int) -> PathDiagnostics:
    """Compute raw/normalized proper-path zeros and unordered collisions."""
    raw_values = tuple(value % modulus for value in values)
    normalized_values = normalized_cap_values(values, modulus)
    return PathDiagnostics(
        raw_values=raw_values,
        normalized_values=normalized_values,
        raw_zero_depths=tuple(depth for depth, value in enumerate(raw_values) if value == 0),
        raw_collisions=raw_collision_pairs(raw_values, modulus),
        normalized_collisions=raw_collision_pairs(normalized_values, modulus),
    )


def complementary_collision_residual(
    left_value: int,
    right_value: int,
    *,
    modulus: int,
    denominator: int,
) -> tuple[int, int]:
    """Return the signed quotient and its residue modulo ``D / q``."""
    if denominator % modulus:
        raise ValueError("projected modulus must divide the denominator")
    difference = right_value - left_value
    if difference % modulus:
        raise ValueError("cap values do not collide in the projected modulus")
    quotient = difference // modulus
    return quotient, quotient % (denominator // modulus)


def _paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        failures=prefix.with_name(prefix.name + "_failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
        projected_zero_profiles=prefix.with_name(prefix.name + "_projected_zero_profiles.csv"),
        divisor_aggregates=prefix.with_name(prefix.name + "_divisor_aggregates.csv"),
        large_factor_zero_profiles=prefix.with_name(prefix.name + "_large_factor_zero_profiles.csv"),
        large_factor_raw_collisions=prefix.with_name(prefix.name + "_large_factor_raw_cap_collisions.csv"),
        row_27_ladder_profiles=prefix.with_name(prefix.name + "_row_27_ladder_profiles.csv"),
        row_27_ladder_aggregates=prefix.with_name(prefix.name + "_row_27_ladder_aggregates.csv"),
        minimal_qzero_profiles=prefix.with_name(prefix.name + "_minimal_qzero_profiles.csv"),
    )


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(payload, indent=2, sort_keys=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _write_text_atomic(path: Path, content: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    with temporary.open("x", encoding="utf-8") as handle:
        handle.write(content)
        handle.flush()
        os.fsync(handle.fileno())
    temporary.replace(path)


def _durable_flush(handles: Sequence[object]) -> None:
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())


def _panel_key(context: RowContext, modulus: int) -> tuple[int, int, int]:
    return context.n, context.u, modulus


def _factor_coordinates(context: RowContext, modulus: int) -> tuple[str, str]:
    for prime, exponent, primary_modulus in context.primary_moduli:
        if primary_modulus == modulus:
            return str(prime), str(exponent)
    return "", ""


def _panel_definitions(
    contexts: dict[tuple[int, int], RowContext],
) -> tuple[
    list[tuple[str, RowContext, int]],
    list[tuple[str, RowContext, int]],
    dict[tuple[int, int], tuple[int, ...]],
]:
    primary: list[tuple[str, RowContext, int]] = []
    moduli_by_row: dict[tuple[int, int], set[int]] = defaultdict(set)
    for row, context in sorted(contexts.items()):
        for _, _, modulus in context.primary_moduli:
            primary.append(("proper_prime_power", context, modulus))
            moduli_by_row[row].add(modulus)

    ladder: list[tuple[str, RowContext, int]] = []
    if ROW_27 in contexts:
        context = contexts[ROW_27]
        if context.denominator != ROW_27_DENOMINATOR:
            raise ArithmeticError("row (27,17) denominator disagrees with the pinned ladder")
        for modulus in ROW_27_LADDER:
            if context.denominator % modulus:
                raise ArithmeticError(f"ladder modulus {modulus} does not divide row (27,17)")
            ladder.append(("row_27_ladder", context, modulus))
            moduli_by_row[ROW_27].add(modulus)

    return (
        primary,
        ladder,
        {row: tuple(sorted(moduli)) for row, moduli in moduli_by_row.items()},
    )


def bridge_state_key(bridge: Sequence[int], *, base: int) -> int:
    """Encode the internal endpoint-displayed bridge coordinates exactly."""
    if base < 2 or len(bridge) < 2 or bridge[0] != 0 or bridge[-1] != 0:
        raise ValueError("invalid bridge state encoding")
    key = 0
    place = 1
    for level in bridge[1:-1]:
        if not 0 <= level < base:
            raise ValueError("bridge coordinate lies outside the encoding base")
        key += level * place
        place *= base
    return key


def predecessor_state(
    profile: Profile,
    *,
    state_by_key: dict[int, int],
    base: int,
) -> tuple[int, int]:
    """Return the union of quotient-zero states over all legal predecessors."""
    bridge = profile.bridge
    predecessor_union = 0
    predecessor_count = 0
    place = 1
    key = bridge_state_key(bridge, base=base)
    for phase in range(1, profile.context.u):
        level = bridge[phase]
        if level > 0 and bridge[phase + 1] <= level - 1 + profile.context.increments[phase]:
            predecessor_key = key - place
            if predecessor_key not in state_by_key:
                raise ArithmeticError(f"legal predecessor missing before profile {profile.member_key}")
            predecessor_union |= state_by_key[predecessor_key]
            predecessor_count += 1
        place *= base
    if predecessor_count == 0:
        raise ArithmeticError(f"nonzero profile {profile.member_key} has no legal predecessor")
    return predecessor_union, predecessor_count


def _profile_record(
    profile: Profile,
    *,
    scope: str,
    modulus: int,
    diagnostics: PathDiagnostics,
) -> dict[str, object]:
    context = profile.context
    if profile.fixed_residue % modulus:
        raise ArithmeticError("attempted to record a profile outside the conditioned class")
    prime, exponent = _factor_coordinates(context, modulus)
    complement = context.denominator // modulus
    return {
        "schema_version": SCHEMA_VERSION,
        "scope": scope,
        "n": context.n,
        "u": context.u,
        "z": context.z,
        "denominator": context.denominator,
        "denominator_factorization": _json(context.factorization),
        "prime": prime,
        "exponent": exponent,
        "modulus": modulus,
        "complementary_modulus": complement,
        "input_ordinal": profile.ordinal,
        "height": profile.height,
        "bridge": _json(profile.bridge),
        "native_full_residue": profile.native_residue,
        "fixed_residue": profile.fixed_residue,
        "complementary_full_residue": profile.fixed_residue // modulus % complement,
        "proper_cap_count": len(diagnostics.raw_values),
        "proper_raw_cap_residues": _json(diagnostics.raw_values),
        "proper_normalized_cap_residues": _json(diagnostics.normalized_values),
        "proper_raw_zero_depths": _json(diagnostics.raw_zero_depths),
        "projected_c1_holds": int(diagnostics.projected_c1_holds),
        "q_cap_primitive_counterexample": int(not diagnostics.projected_c1_holds),
        "proper_raw_collision_pairs": _json(diagnostics.raw_collisions),
        "proper_normalized_collision_pairs": _json(diagnostics.normalized_collisions),
        "raw_proper_path_injective": int(not diagnostics.raw_collisions),
        "normalized_proper_path_injective": int(not diagnostics.normalized_collisions),
    }


def _update_panel_stats(
    stats: Counter[str],
    *,
    diagnostics: PathDiagnostics,
    projected_zero: bool,
) -> None:
    pair_tests = len(diagnostics.raw_values) * (len(diagnostics.raw_values) - 1) // 2
    stats["profiles_scanned"] += 1
    stats["proper_state_pairs_tested"] += pair_tests
    stats["all_profile_raw_collision_profiles"] += int(bool(diagnostics.raw_collisions))
    stats["all_profile_raw_collision_pairs"] += len(diagnostics.raw_collisions)
    stats["all_profile_normalized_collision_profiles"] += int(bool(diagnostics.normalized_collisions))
    stats["all_profile_normalized_collision_pairs"] += len(diagnostics.normalized_collisions)
    if not projected_zero:
        return
    stats["projected_zero_profiles"] += 1
    stats["projected_c1_holds"] += int(diagnostics.projected_c1_holds)
    stats["q_cap_primitive_counterexamples"] += int(not diagnostics.projected_c1_holds)
    stats["projected_zero_with_raw_path_collision"] += int(bool(diagnostics.raw_collisions))
    stats["conditioned_raw_collision_pairs"] += len(diagnostics.raw_collisions)
    stats["projected_zero_with_normalized_path_collision"] += int(bool(diagnostics.normalized_collisions))
    stats["conditioned_normalized_collision_pairs"] += len(diagnostics.normalized_collisions)


def _aggregate_record(
    *,
    scope: str,
    context: RowContext,
    modulus: int,
    stats: Counter[str],
) -> dict[str, object]:
    prime, exponent = _factor_coordinates(context, modulus)
    return {
        "schema_version": SCHEMA_VERSION,
        "scope": scope,
        "n": context.n,
        "u": context.u,
        "z": context.z,
        "denominator": context.denominator,
        "denominator_factorization": _json(context.factorization),
        "prime": prime,
        "exponent": exponent,
        "modulus": modulus,
        "complementary_modulus": context.denominator // modulus,
        **{field: stats[field] for field in AGGREGATE_FIELDS[11:]},
    }


def _summary(metadata: dict[str, object], paths: OutputPaths) -> str:
    return f"""# CTF conditioned-incidence probe

Status: {metadata["status"]}

- stage: `{metadata["stage"]}`
- input: `{metadata["input_path"]}`
- verified SHA-256: `{metadata["input_sha256"]}`
- validated input profiles: `{metadata["input_records_validated"]}`
- proper-primary panels: `{metadata["primary_panel_count"]}`
- projected-zero profile records: `{metadata["projected_zero_records_written"]}`
- projected CTF-C1 holds: `{metadata["projected_c1_holds"]}`
- projected cap-primitive counterexamples: `{metadata["q_cap_primitive_counterexamples"]}`
- large-factor projected-zero records: `{metadata["large_factor_zero_records_written"]}`
- large-factor raw-cap collision records: `{metadata["large_factor_collision_records_written"]}`
- row-(27,17) ladder records: `{metadata["row_27_ladder_records_written"]}`
- inclusion-minimal quotient-zero records: `{metadata["minimal_qzero_records_written"]}`
- elapsed seconds: `{float(metadata["elapsed_seconds"]):.3f}`

## Durable artifacts

- projected-zero profiles: [`{paths.projected_zero_profiles.name}`]({paths.projected_zero_profiles.name})
- divisor aggregates: [`{paths.divisor_aggregates.name}`]({paths.divisor_aggregates.name})
- large-factor zero profiles: [`{paths.large_factor_zero_profiles.name}`]({paths.large_factor_zero_profiles.name})
- large-factor cap collisions: [`{paths.large_factor_raw_collisions.name}`]({paths.large_factor_raw_collisions.name})
- row-(27,17) ladder profiles: [`{paths.row_27_ladder_profiles.name}`]({paths.row_27_ladder_profiles.name})
- row-(27,17) ladder aggregates: [`{paths.row_27_ladder_aggregates.name}`]({paths.row_27_ladder_aggregates.name})
- minimal quotient-zero profiles and vertical paths:
  [`{paths.minimal_qzero_profiles.name}`]({paths.minimal_qzero_profiles.name})
- checkpoint: [`{paths.checkpoint.name}`]({paths.checkpoint.name})
- events: [`{paths.events.name}`]({paths.events.name})
- failures: [`{paths.failures.name}`]({paths.failures.name})

## Detached execution

- session: `{metadata["session_name"]}`
- log: `{metadata["log_path"]}`
- status: `screen -ls | grep {metadata["session_name"]}`
- command: `{metadata["command"]}`

All arithmetic is exact Python integer arithmetic. This summary makes no
claim outside the pinned finite input.
"""


def _emit_event(handle, event: str, metadata: dict[str, object], **payload: object) -> None:
    handle.write(
        _json(
            {
                "schema_version": SCHEMA_VERSION,
                "event": event,
                "stage": metadata["stage"],
                "input_records_validated": metadata["input_records_validated"],
                "projected_zero_records_written": metadata["projected_zero_records_written"],
                "unix_time": time.time(),
                **payload,
            }
        )
        + "\n"
    )
    handle.flush()
    os.fsync(handle.fileno())


def _serialize_panels(
    panel_stats: dict[tuple[int, int, int], Counter[str]],
) -> dict[str, dict[str, int]]:
    return {
        f"{n},{u},{modulus}": {key: int(value) for key, value in sorted(stats.items())}
        for (n, u, modulus), stats in sorted(panel_stats.items())
    }


def _checkpoint(
    *,
    metadata: dict[str, object],
    panel_stats: dict[tuple[int, int, int], Counter[str]],
    paths: OutputPaths,
    event_handle,
    output_handles: Sequence[object],
    event: str,
) -> None:
    metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
    metadata["by_panel"] = _serialize_panels(panel_stats)
    _durable_flush(output_handles)
    _emit_event(event_handle, event, metadata)
    _write_json_atomic(paths.checkpoint, metadata)
    _write_json_atomic(paths.metadata, metadata)
    _write_text_atomic(paths.summary, _summary(metadata, paths))


def _failure_record(handle, metadata: dict[str, object], error: BaseException) -> None:
    handle.write(
        _json(
            {
                "schema_version": SCHEMA_VERSION,
                "stage": metadata["stage"],
                "input_records_validated": metadata["input_records_validated"],
                "error_type": type(error).__name__,
                "error": str(error),
                "unix_time": time.time(),
            }
        )
        + "\n"
    )
    handle.flush()
    os.fsync(handle.fileno())


def _check_headers(reader: csv.DictReader) -> None:
    if not REQUIRED_INPUT_FIELDS.issubset(reader.fieldnames or ()):
        missing = sorted(REQUIRED_INPUT_FIELDS - set(reader.fieldnames or ()))
        raise ValueError(f"input is missing required fields: {missing}")


def _new_metadata(
    *,
    input_path: Path,
    input_sha256: str,
    paths: OutputPaths,
    session_name: str,
    log_path: Path,
    command: str,
    expected_rows: Sequence[tuple[int, int]],
    expected_records: int,
    primary_panel_count: int,
    expected_projected_zero_records: int | None,
    expected_large_factor_zero_records: int | None,
    expected_large_factor_collision_records: int | None,
    expected_ladder_zero_counts: dict[int, int],
) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "stage": "scan",
        "input_path": str(input_path),
        "expected_input_sha256": input_sha256,
        "input_sha256": input_sha256,
        "expected_rows": [list(row) for row in expected_rows],
        "expected_records": expected_records,
        "expected_projected_zero_records": expected_projected_zero_records,
        "expected_large_factor_zero_records": expected_large_factor_zero_records,
        "expected_large_factor_collision_records": expected_large_factor_collision_records,
        "expected_row_27_ladder_zero_counts": {str(key): value for key, value in expected_ladder_zero_counts.items()},
        "input_records_validated": 0,
        "primary_panel_count": primary_panel_count,
        "projected_zero_records_written": 0,
        "projected_c1_holds": 0,
        "q_cap_primitive_counterexamples": 0,
        "first_q_cap_primitive_counterexample": None,
        "large_factor_zero_records_written": 0,
        "large_factor_collision_records_written": 0,
        "row_27_ladder_records_written": 0,
        "row_27_ladder_zero_counts": {},
        "minimal_qzero_records_written": 0,
        "event_path": str(paths.events),
        "failure_path": str(paths.failures),
        "checkpoint_path": str(paths.checkpoint),
        "metadata_path": str(paths.metadata),
        "summary_path": str(paths.summary),
        "projected_zero_profile_path": str(paths.projected_zero_profiles),
        "divisor_aggregate_path": str(paths.divisor_aggregates),
        "large_factor_zero_profile_path": str(paths.large_factor_zero_profiles),
        "large_factor_raw_collision_path": str(paths.large_factor_raw_collisions),
        "row_27_ladder_profile_path": str(paths.row_27_ladder_profiles),
        "row_27_ladder_aggregate_path": str(paths.row_27_ladder_aggregates),
        "minimal_qzero_profile_path": str(paths.minimal_qzero_profiles),
        "random_seed": "not applicable: deterministic exhaustive scan",
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
        "started_unix": time.time(),
        "elapsed_seconds": 0.0,
    }


def _validate_expected_count(label: str, actual: int, expected: int | None) -> None:
    if expected is not None and actual != expected:
        raise ArithmeticError(f"{label} mismatch: expected {expected}, found {actual}")


def run_probe(  # noqa: C901, PLR0913
    *,
    input_path: Path,
    expected_sha256: str,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_rows: Sequence[tuple[int, int]] = EXPECTED_ROWS,
    expected_records: int = EXPECTED_RECORDS,
    expected_projected_zero_records: int | None = EXPECTED_PROJECTED_ZERO_RECORDS,
    expected_large_factor_zero_records: int | None = EXPECTED_LARGE_FACTOR_ZERO_RECORDS,
    expected_large_factor_collision_records: int | None = EXPECTED_LARGE_FACTOR_COLLISION_RECORDS,
    expected_ladder_zero_counts: dict[int, int] | None = None,
    deferred_signal: DeferredSignal | None = None,
) -> dict[str, object]:
    """Run the exact one-pass conditioned-incidence census."""
    if checkpoint_every < 1 or not 0 < progress_seconds <= 3:
        raise ValueError("checkpoint interval must be positive and progress seconds must be in (0, 3]")
    if expected_records < 1 or not expected_rows:
        raise ValueError("expected universe must be nonempty")
    if expected_ladder_zero_counts is None:
        expected_ladder_zero_counts = EXPECTED_ROW_27_LADDER_ZERO_COUNTS.copy() if ROW_27 in expected_rows else {}
    actual_sha256 = _sha256(input_path)
    if actual_sha256 != expected_sha256:
        raise ValueError(f"input SHA-256 mismatch: expected {expected_sha256}, found {actual_sha256}")

    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = _paths(output_prefix)
    for path in vars(paths).values():
        for candidate in (path, path.with_suffix(path.suffix + ".tmp")):
            if candidate.exists():
                raise FileExistsError(f"refusing to overwrite {candidate}")

    contexts = {row: _row_context(*row) for row in expected_rows}
    primary_panels, ladder_panels, moduli_by_row = _panel_definitions(contexts)
    if expected_rows == EXPECTED_ROWS and len(primary_panels) != EXPECTED_PRIMARY_PANELS:
        raise ArithmeticError(
            f"proper-primary panel mismatch: expected {EXPECTED_PRIMARY_PANELS}, found {len(primary_panels)}"
        )
    primary_moduli = {(context.n, context.u, modulus): scope for scope, context, modulus in primary_panels}
    ladder_moduli = {(context.n, context.u, modulus): scope for scope, context, modulus in ladder_panels}
    modulus_bits_by_row = {
        row: {modulus: 1 << index for index, modulus in enumerate(moduli)} for row, moduli in moduli_by_row.items()
    }
    large_modulus_by_row = {
        row: max(modulus for _, _, modulus in context.primary_moduli)
        for row, context in contexts.items()
        if context.primary_moduli
    }
    metadata = _new_metadata(
        input_path=input_path,
        input_sha256=actual_sha256,
        paths=paths,
        session_name=session_name,
        log_path=log_path,
        command=command,
        expected_rows=expected_rows,
        expected_records=expected_records,
        primary_panel_count=len(primary_panels),
        expected_projected_zero_records=expected_projected_zero_records,
        expected_large_factor_zero_records=expected_large_factor_zero_records,
        expected_large_factor_collision_records=expected_large_factor_collision_records,
        expected_ladder_zero_counts=expected_ladder_zero_counts,
    )
    panel_stats: dict[tuple[int, int, int], Counter[str]] = defaultdict(Counter)

    with (
        paths.events.open("x", encoding="utf-8") as event_handle,
        paths.failures.open("x", encoding="utf-8") as failure_handle,
        paths.projected_zero_profiles.open("x", newline="", encoding="utf-8") as projected_handle,
        paths.divisor_aggregates.open("x", newline="", encoding="utf-8") as aggregate_handle,
        paths.large_factor_zero_profiles.open("x", newline="", encoding="utf-8") as large_zero_handle,
        paths.large_factor_raw_collisions.open("x", newline="", encoding="utf-8") as large_collision_handle,
        paths.row_27_ladder_profiles.open("x", newline="", encoding="utf-8") as ladder_handle,
        paths.row_27_ladder_aggregates.open("x", newline="", encoding="utf-8") as ladder_aggregate_handle,
        paths.minimal_qzero_profiles.open("x", newline="", encoding="utf-8") as minimal_handle,
    ):
        projected_writer = csv.DictWriter(projected_handle, fieldnames=PROFILE_FIELDS)
        aggregate_writer = csv.DictWriter(aggregate_handle, fieldnames=AGGREGATE_FIELDS)
        large_zero_writer = csv.DictWriter(large_zero_handle, fieldnames=PROFILE_FIELDS)
        large_collision_writer = csv.DictWriter(large_collision_handle, fieldnames=LARGE_COLLISION_FIELDS)
        ladder_writer = csv.DictWriter(ladder_handle, fieldnames=PROFILE_FIELDS)
        ladder_aggregate_writer = csv.DictWriter(ladder_aggregate_handle, fieldnames=AGGREGATE_FIELDS)
        minimal_writer = csv.DictWriter(minimal_handle, fieldnames=MINIMAL_FIELDS)
        for writer in (
            projected_writer,
            aggregate_writer,
            large_zero_writer,
            large_collision_writer,
            ladder_writer,
            ladder_aggregate_writer,
            minimal_writer,
        ):
            writer.writeheader()
        output_handles = (
            failure_handle,
            projected_handle,
            aggregate_handle,
            large_zero_handle,
            large_collision_handle,
            ladder_handle,
            ladder_aggregate_handle,
            minimal_handle,
        )
        _checkpoint(
            metadata=metadata,
            panel_stats=panel_stats,
            paths=paths,
            event_handle=event_handle,
            output_handles=output_handles,
            event="started",
        )

        try:
            seen_rows: set[tuple[int, int]] = set()
            finished_rows: set[tuple[int, int]] = set()
            active_row: tuple[int, int] | None = None
            state_by_key: dict[int, int] = {}
            last_internal_bridge: tuple[int, ...] | None = None
            last_progress = time.time()
            with _open_csv(input_path) as input_handle:
                reader = csv.DictReader(input_handle)
                _check_headers(reader)
                for scanned, raw in enumerate(reader, start=1):
                    row = int(raw["n"]), int(raw["u"])
                    if row not in contexts:
                        raise ValueError(f"unexpected row {row}")
                    context = contexts[row]
                    profile = validate_profile(raw, expected_ordinal=scanned, context=context)
                    seen_rows.add(row)
                    if row != active_row:
                        if row in finished_rows:
                            raise ValueError(f"input row {row} is not contiguous")
                        if active_row is not None:
                            finished_rows.add(active_row)
                        active_row = row
                        last_internal_bridge = None
                        control = zero_control(context)
                        zero_mask = sum(
                            bit
                            for modulus, bit in modulus_bits_by_row.get(row, {}).items()
                            if control.fixed_residue % modulus == 0
                        )
                        state_by_key = {0: zero_mask}
                    internal_bridge = profile.bridge[1:-1]
                    if last_internal_bridge is not None and internal_bridge <= last_internal_bridge:
                        raise ValueError(f"row {row} is not in strict lexicographic bridge order")
                    last_internal_bridge = internal_bridge
                    base = context.z + 1
                    predecessor_mask, predecessor_count = predecessor_state(
                        profile,
                        state_by_key=state_by_key,
                        base=base,
                    )
                    own_zero_mask = sum(
                        bit
                        for modulus, bit in modulus_bits_by_row.get(row, {}).items()
                        if profile.fixed_residue % modulus == 0
                    )
                    minimal_mask = own_zero_mask & ~predecessor_mask
                    profile_key = bridge_state_key(profile.bridge, base=base)
                    if profile_key in state_by_key:
                        raise ValueError(f"duplicate bridge state on row {row}")
                    state_by_key[profile_key] = predecessor_mask | own_zero_mask
                    proper_caps = profile.cap_values[:-1]
                    for modulus in moduli_by_row.get(row, ()):
                        diagnostics = path_diagnostics(proper_caps, modulus)
                        key = _panel_key(context, modulus)
                        projected_zero = profile.fixed_residue % modulus == 0
                        _update_panel_stats(
                            panel_stats[key],
                            diagnostics=diagnostics,
                            projected_zero=projected_zero,
                        )

                        record: dict[str, object] | None = None
                        if key in primary_moduli and projected_zero:
                            record = _profile_record(
                                profile,
                                scope=primary_moduli[key],
                                modulus=modulus,
                                diagnostics=diagnostics,
                            )
                            projected_writer.writerow(record)
                            metadata["projected_zero_records_written"] = (
                                int(metadata["projected_zero_records_written"]) + 1
                            )
                            metadata["projected_c1_holds"] = int(metadata["projected_c1_holds"]) + int(
                                diagnostics.projected_c1_holds
                            )
                            metadata["q_cap_primitive_counterexamples"] = int(
                                metadata["q_cap_primitive_counterexamples"]
                            ) + int(not diagnostics.projected_c1_holds)
                            if (
                                not diagnostics.projected_c1_holds
                                and metadata["first_q_cap_primitive_counterexample"] is None
                            ):
                                metadata["first_q_cap_primitive_counterexample"] = {
                                    "n": context.n,
                                    "u": context.u,
                                    "modulus": modulus,
                                    "input_ordinal": profile.ordinal,
                                    "height": profile.height,
                                    "bridge": list(profile.bridge),
                                }

                            if large_modulus_by_row.get(row) == modulus:
                                large_zero_writer.writerow(
                                    {
                                        **record,
                                        "scope": "largest_proper_prime_power",
                                    }
                                )
                                metadata["large_factor_zero_records_written"] = (
                                    int(metadata["large_factor_zero_records_written"]) + 1
                                )

                        if key in ladder_moduli and projected_zero:
                            if record is None:
                                record = _profile_record(
                                    profile,
                                    scope=ladder_moduli[key],
                                    modulus=modulus,
                                    diagnostics=diagnostics,
                                )
                            ladder_writer.writerow(
                                {
                                    **record,
                                    "scope": ladder_moduli[key],
                                }
                            )
                            metadata["row_27_ladder_records_written"] = (
                                int(metadata["row_27_ladder_records_written"]) + 1
                            )

                        modulus_bit = modulus_bits_by_row[row][modulus]
                        if minimal_mask & modulus_bit:
                            if record is None:
                                scope = primary_moduli[key] if key in primary_moduli else ladder_moduli[key]
                                record = _profile_record(
                                    profile,
                                    scope=scope,
                                    modulus=modulus,
                                    diagnostics=diagnostics,
                                )
                            scopes = tuple(
                                scope
                                for mapping in (primary_moduli, ladder_moduli)
                                if (scope := mapping.get(key)) is not None
                            )
                            minimal_writer.writerow(
                                {
                                    **record,
                                    "scope": "+".join(scopes),
                                    "ideal_rank": sum(profile.bridge[:-1]),
                                    "legal_predecessor_count": predecessor_count,
                                    "minimal_qzero": 1,
                                }
                            )
                            metadata["minimal_qzero_records_written"] = (
                                int(metadata["minimal_qzero_records_written"]) + 1
                            )

                        if large_modulus_by_row.get(row) == modulus:
                            complement = context.denominator // modulus
                            for left, right, common in diagnostics.raw_collisions:
                                quotient, residual = complementary_collision_residual(
                                    proper_caps[left],
                                    proper_caps[right],
                                    modulus=modulus,
                                    denominator=context.denominator,
                                )
                                large_collision_writer.writerow(
                                    {
                                        "schema_version": SCHEMA_VERSION,
                                        "n": context.n,
                                        "u": context.u,
                                        "z": context.z,
                                        "denominator": context.denominator,
                                        "denominator_factorization": _json(context.factorization),
                                        "modulus": modulus,
                                        "complementary_modulus": complement,
                                        "input_ordinal": profile.ordinal,
                                        "height": profile.height,
                                        "bridge": _json(profile.bridge),
                                        "depth_i": left,
                                        "depth_j": right,
                                        "raw_cap_i": proper_caps[left],
                                        "raw_cap_j": proper_caps[right],
                                        "common_projected_residue": common,
                                        "signed_difference": proper_caps[right] - proper_caps[left],
                                        "signed_quotient": quotient,
                                        "complementary_residue": residual,
                                        "full_raw_collision": int(residual == 0),
                                    }
                                )
                                metadata["large_factor_collision_records_written"] = (
                                    int(metadata["large_factor_collision_records_written"]) + 1
                                )

                    metadata["input_records_validated"] = scanned
                    if deferred_signal is not None and deferred_signal.signal_name:
                        metadata["status"] = f"stopped / partial after {deferred_signal.signal_name}"
                        metadata["stage"] = "scan:signal_stop"
                        _checkpoint(
                            metadata=metadata,
                            panel_stats=panel_stats,
                            paths=paths,
                            event_handle=event_handle,
                            output_handles=output_handles,
                            event="signal_stop",
                        )
                        print(
                            f"[conditioned-incidence-stopped] signal={deferred_signal.signal_name} records={scanned}",
                            flush=True,
                        )
                        return metadata
                    now = time.time()
                    if scanned % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                        _checkpoint(
                            metadata=metadata,
                            panel_stats=panel_stats,
                            paths=paths,
                            event_handle=event_handle,
                            output_handles=output_handles,
                            event="scan_checkpoint",
                        )
                        print(
                            f"[conditioned-incidence] records={scanned} "
                            f"q_zero={metadata['projected_zero_records_written']} "
                            f"q_primitive={metadata['q_cap_primitive_counterexamples']} "
                            f"large_collisions={metadata['large_factor_collision_records_written']} "
                            f"elapsed={now - float(metadata['started_unix']):.1f}s",
                            flush=True,
                        )
                        last_progress = now

            if int(metadata["input_records_validated"]) != expected_records:
                raise ValueError(
                    "input record count mismatch: "
                    f"expected {expected_records}, found {metadata['input_records_validated']}"
                )
            if seen_rows != set(expected_rows):
                raise ValueError(f"input row set mismatch: expected {sorted(expected_rows)}, found {sorted(seen_rows)}")

            metadata["stage"] = "aggregate"
            for scope, context, modulus in primary_panels:
                aggregate_writer.writerow(
                    _aggregate_record(
                        scope=scope,
                        context=context,
                        modulus=modulus,
                        stats=panel_stats[_panel_key(context, modulus)],
                    )
                )
            for scope, context, modulus in ladder_panels:
                ladder_aggregate_writer.writerow(
                    _aggregate_record(
                        scope=scope,
                        context=context,
                        modulus=modulus,
                        stats=panel_stats[_panel_key(context, modulus)],
                    )
                )

            ladder_counts = {
                modulus: panel_stats[(ROW_27[0], ROW_27[1], modulus)]["projected_zero_profiles"]
                for modulus in ROW_27_LADDER
                if ROW_27 in contexts
            }
            metadata["row_27_ladder_zero_counts"] = {str(key): int(value) for key, value in ladder_counts.items()}
            _validate_expected_count(
                "projected-zero record count",
                int(metadata["projected_zero_records_written"]),
                expected_projected_zero_records,
            )
            _validate_expected_count(
                "large-factor zero record count",
                int(metadata["large_factor_zero_records_written"]),
                expected_large_factor_zero_records,
            )
            _validate_expected_count(
                "large-factor collision record count",
                int(metadata["large_factor_collision_records_written"]),
                expected_large_factor_collision_records,
            )
            if ladder_counts != expected_ladder_zero_counts:
                raise ArithmeticError(
                    f"row-(27,17) ladder count mismatch: expected {expected_ladder_zero_counts}, found {ladder_counts}"
                )

            metadata["status"] = "complete"
            metadata["stage"] = "complete"
            _checkpoint(
                metadata=metadata,
                panel_stats=panel_stats,
                paths=paths,
                event_handle=event_handle,
                output_handles=output_handles,
                event="complete",
            )
            print(
                f"[conditioned-incidence-complete] records={metadata['input_records_validated']} "
                f"q_zero={metadata['projected_zero_records_written']} "
                f"q_primitive={metadata['q_cap_primitive_counterexamples']} "
                f"elapsed={metadata['elapsed_seconds']:.1f}s",
                flush=True,
            )
        except BaseException as error:
            metadata["status"] = "failed / partial"
            metadata["stage"] = f"{metadata['stage']}:failed"
            _failure_record(failure_handle, metadata, error)
            _checkpoint(
                metadata=metadata,
                panel_stats=panel_stats,
                paths=paths,
                event_handle=event_handle,
                output_handles=output_handles,
                event="failed",
            )
            print(
                f"[conditioned-incidence-failed] {type(error).__name__}: {error}",
                file=sys.stderr,
                flush=True,
            )
            raise

    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=PINNED_INPUT)
    parser.add_argument("--expected-sha256", default=PINNED_SHA256)
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730"),
    )
    parser.add_argument("--checkpoint-every", type=int, default=5_000)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", default="ctf_conditioned_incidence_20260730")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/cap_tower_first_return/ctf_conditioned_incidence_20260730.log"),
    )
    parser.add_argument("--command", default="")
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    command = args.command or " ".join([sys.executable, *sys.argv])
    deferred = DeferredSignal()
    signal.signal(signal.SIGINT, deferred.request)
    signal.signal(signal.SIGTERM, deferred.request)
    signal.signal(signal.SIGHUP, deferred.request)
    run_probe(
        input_path=args.input,
        expected_sha256=args.expected_sha256,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
        deferred_signal=deferred,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
