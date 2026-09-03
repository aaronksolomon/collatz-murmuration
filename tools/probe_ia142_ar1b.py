#!/usr/bin/env python3
"""Exact complete legal-target spectrum at the AR-1a transition pairs."""

from __future__ import annotations

import argparse
import csv
import json
import math
import shlex
import signal
import sys
import time
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia14_hc0_reference import rho_by_definition
from tools.probe_ia142_ar0a import CarrierKey, RowSpec, parse_rows
from tools.probe_ia142_ar0b import (
    EXPECTED_HASHES,
    CanonicalProfile,
    ChartProfile,
    FiberInfo,
    _chart_profiles,
    _durable_flush,
    _fiber_info,
    _stable_key,
    _write_atomic,
    _write_jsonl,
    carrier_key,
    input_paths,
    load_profiles,
    target_jet_state,
)

SCHEMA_VERSION = "ia14.2-ar1b-v1"
DEFAULT_ROWS = "19:10,19:11,20:11"
SELECTED_PAIRS = ((1, 1), (2, 1), (1, 5), (1, 6))
PINNED_ZERO_SIGNATURES = {
    (19, 10): (2, 0, 1, 0),
    (19, 11): (10, 0, 1, 0),
    (20, 11): (43, 0, 1, 0),
}

TARGET_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "target_index",
    "target_kind",
    "target_rank",
    "profile_index",
    "word",
    "canonical_numerator",
    "target_residue",
    "exact_target_profiles",
)
PAIR_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "target_index",
    "target_kind",
    "target_rank",
    "target_residue",
    "b",
    "c",
    "boundary_modulus",
    "boundary_budget_bits",
    "fibers",
    "profiles",
    "maximum_fiber_size",
    "maximum_variable_coordinates",
    "envelope_hard_fibers",
    "target_bearing_fibers",
    "false_hard_fibers",
    "resolved",
    "resolved_before_reconstruction",
    "witness_id",
)
SPECTRUM_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "b",
    "c",
    "legal_targets",
    "zero_false_hard_fibers",
    "zero_resolved",
    "legal_resolved_targets",
    "legal_resolved_fraction",
    "legal_false_hard_minimum",
    "legal_false_hard_maximum",
    "legal_strictly_below_zero",
    "legal_equal_zero",
    "legal_strictly_above_zero",
    "zero_lower_rank_fraction",
    "zero_upper_rank_fraction",
    "histogram_json",
)
ROW_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "profiles",
    "legal_targets",
    "target_records",
    "pair_records",
    "spectrum_records",
    "witnesses",
    "zero_signature",
    "legal_zero_signature_matches",
    "legal_componentwise_no_harder",
    "legal_resolved_both",
    "legal_resolved_both_fraction",
    "strongly_selective",
    "row_genericity_fast_fail",
    "disposition",
    "status",
)


@dataclass(frozen=True)
class OutputPaths:
    targets: Path
    pairs: Path
    spectra: Path
    rows: Path
    witnesses: Path
    failures: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.targets,
            self.pairs,
            self.spectra,
            self.rows,
            self.witnesses,
            self.failures,
            self.events,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class SpectrumTarget:
    index: int
    kind: str
    rank: int | None
    residue: int
    profile: CanonicalProfile | None


@dataclass(frozen=True)
class CompiledFiber:
    index: int
    fiber: FiberInfo
    prefix_a: int
    prefix_constant: int
    suffix_a: int
    suffix_constant: int
    modulus_two: int
    modulus_three: int
    inverse_two: int

    @property
    def modulus(self) -> int:
        return self.modulus_two * self.modulus_three


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Internal cooperative-stop marker."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        pairs=prefix.with_name(prefix.name + "-pairs.csv"),
        spectra=prefix.with_name(prefix.name + "-spectra.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def spectrum_targets(profiles: Sequence[CanonicalProfile], spec: RowSpec) -> tuple[SpectrumTarget, ...]:
    ordered = sorted(profiles, key=lambda profile: (profile.numerator, profile.word))
    residues = [profile.numerator % spec.denominator for profile in ordered]
    if 0 in residues:
        raise ArithmeticError("HC-0 input contains a canonical zero target hit")
    if len(set(residues)) != len(residues):
        raise ArithmeticError("legal endpoint target residues are not collision-free")
    targets = [SpectrumTarget(0, "zero", None, 0, None)]
    targets.extend(
        SpectrumTarget(rank + 1, "planted", rank, residue, profile)
        for rank, (profile, residue) in enumerate(zip(ordered, residues, strict=True))
    )
    return tuple(targets)


def compiled_state(compiled: CompiledFiber, target_residue: int) -> int:
    prefix_state = (compiled.prefix_a * target_residue + compiled.prefix_constant) % compiled.modulus_two
    suffix_state = (compiled.suffix_a * target_residue + compiled.suffix_constant) % compiled.modulus_three
    multiplier = ((suffix_state - prefix_state) * compiled.inverse_two) % compiled.modulus_three
    return prefix_state + compiled.modulus_two * multiplier


def compile_fibers(
    chart: Sequence[ChartProfile],
    *,
    spec: RowSpec,
    b: int,
    c: int,
) -> tuple[CompiledFiber, ...]:
    grouped: dict[CarrierKey, list[ChartProfile]] = defaultdict(list)
    for profile in chart:
        grouped[carrier_key(profile, b=b, c=c)].append(profile)
    fibers = tuple(
        _fiber_info(key, profiles)
        for key, profiles in sorted(
            grouped.items(),
            key=lambda item: (item[0].support, item[0].prefix, item[0].suffix),
        )
    )
    if sum(len(fiber.profiles) for fiber in fibers) != spec.expected_profiles:
        raise ArithmeticError("carrier partition does not cover the row")

    modulus_two = 1 << b
    modulus_three = 3**c
    inverse_two = pow(modulus_two, -1, modulus_three)
    result = []
    for index, fiber in enumerate(fibers, start=1):
        prefix_weight = sum(fiber.key.prefix)
        compiled = CompiledFiber(
            index=index,
            fiber=fiber,
            prefix_a=pow(3, -spec.u, modulus_two),
            prefix_constant=(-pow(3, -prefix_weight, modulus_two) * rho_by_definition(fiber.key.prefix)) % modulus_two,
            suffix_a=-pow(2, -spec.n, modulus_three),
            suffix_constant=(pow(2, -len(fiber.key.suffix), modulus_three) * rho_by_definition(fiber.key.suffix))
            % modulus_three,
            modulus_two=modulus_two,
            modulus_three=modulus_three,
            inverse_two=inverse_two,
        )
        for residue in (0, 1, spec.denominator - 1):
            if compiled_state(compiled, residue) != target_jet_state(
                fiber.key,
                target_residue=residue,
                n=spec.n,
                u=spec.u,
                b=b,
                c=c,
            ):
                raise ArithmeticError("compiled CRT state audit failed")
        result.append(compiled)
    return tuple(result)


def evaluate_target_pair(  # noqa: C901
    *,
    spec: RowSpec,
    target: SpectrumTarget,
    b: int,
    c: int,
    fibers: Sequence[CompiledFiber],
    chart_maximum: int,
) -> tuple[dict[str, object], dict[str, object] | None]:
    modulus = (1 << b) * 3**c
    if modulus * spec.denominator <= chart_maximum:
        raise ArithmeticError("declared target-spectrum pair is not saturated")
    maximum_fiber = max(len(compiled.fiber.profiles) for compiled in fibers)
    maximum_variable = max(compiled.fiber.variable_coordinates for compiled in fibers)
    own_key: CarrierKey | None = None
    if target.profile is not None:
        word = target.profile.word
        positions = tuple(index for index, bit in enumerate(word) if bit)
        own_chart = ChartProfile(target.profile, word, positions, target.profile.numerator)
        own_key = carrier_key(own_chart, b=b, c=c)

    hard = 0
    own_hard = False
    own_compiled: CompiledFiber | None = None
    adversary: tuple[tuple[object, ...], CompiledFiber, int, int] | None = None
    for compiled in fibers:
        if own_key is not None and compiled.fiber.key == own_key:
            own_compiled = compiled
        state = compiled_state(compiled, target.residue)
        target_numerator = target.residue + state * spec.denominator
        fiber = compiled.fiber
        if not fiber.rho_minus <= target_numerator <= fiber.rho_plus:
            continue
        hard += 1
        if own_key is not None and fiber.key == own_key:
            own_hard = True
            continue
        slack = min(target_numerator - fiber.rho_minus, fiber.rho_plus - target_numerator)
        key_text = _stable_key(fiber.key)
        score: tuple[object, ...] = (
            len(fiber.profiles),
            fiber.variable_coordinates,
            slack,
            key_text,
        )
        if adversary is None or score > adversary[0]:
            adversary = score, compiled, state, target_numerator

    if target.profile is not None:
        quotient = (target.profile.numerator - target.residue) // spec.denominator
        if quotient < 0 or quotient >= modulus:
            raise ArithmeticError("exact planted quotient lies outside saturated state range")
        if own_compiled is None or compiled_state(own_compiled, target.residue) != quotient or not own_hard:
            raise ArithmeticError("planted target failed exact CRT/envelope audit")
    false_hard = hard - int(own_hard)
    if false_hard != (hard if target.kind == "zero" else hard - 1):
        raise ArithmeticError("false-hard count does not match target-bearing identity")
    if (false_hard > 0) != (adversary is not None):
        raise ArithmeticError("adversarial witness disposition mismatch")

    witness = None
    if adversary is not None:
        _, compiled, state, target_numerator = adversary
        fiber = compiled.fiber
        nearest = min(
            fiber.profiles,
            key=lambda profile: (
                abs(profile.numerator - target_numerator),
                profile.numerator,
                profile.word,
            ),
        )
        witness = {
            "schema_version": SCHEMA_VERSION,
            "n": spec.n,
            "u": spec.u,
            "z": spec.z,
            "denominator": spec.denominator,
            "target_index": target.index,
            "target_kind": target.kind,
            "target_rank": target.rank,
            "target_residue": target.residue,
            "b": b,
            "c": c,
            "fiber_index": compiled.index,
            "support": fiber.key.support,
            "prefix": "".join(map(str, fiber.key.prefix)),
            "suffix": "".join(map(str, fiber.key.suffix)),
            "fiber_size": len(fiber.profiles),
            "variable_coordinates": fiber.variable_coordinates,
            "p_minus": fiber.p_minus,
            "p_plus": fiber.p_plus,
            "rho_minus": fiber.rho_minus,
            "rho_plus": fiber.rho_plus,
            "jet_state": state,
            "target_numerator": target_numerator,
            "envelope_slack": min(
                target_numerator - fiber.rho_minus,
                fiber.rho_plus - target_numerator,
            ),
            "exact_gap": abs(nearest.numerator - target_numerator),
            "nearest_profile_index": nearest.source.index,
            "nearest_word": "".join(map(str, nearest.word)),
            "nearest_numerator": nearest.numerator,
            "carrier_key": _stable_key(fiber.key),
        }

    record = {
        "schema_version": SCHEMA_VERSION,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "target_index": target.index,
        "target_kind": target.kind,
        "target_rank": "" if target.rank is None else target.rank,
        "target_residue": target.residue,
        "b": b,
        "c": c,
        "boundary_modulus": modulus,
        "boundary_budget_bits": math.log2(modulus),
        "fibers": len(fibers),
        "profiles": spec.expected_profiles,
        "maximum_fiber_size": maximum_fiber,
        "maximum_variable_coordinates": maximum_variable,
        "envelope_hard_fibers": hard,
        "target_bearing_fibers": int(own_hard),
        "false_hard_fibers": false_hard,
        "resolved": int(false_hard == 0),
        "resolved_before_reconstruction": int(false_hard == 0 and maximum_fiber > 1),
        "witness_id": "",
    }
    return record, witness


def _summary_text(
    state: dict[str, object],
    rows: Sequence[RowSpec],
    paths: OutputPaths,
    *,
    input_prefix: Path,
    session_name: str,
    command: str,
    log_path: Path,
) -> str:
    domain = ", ".join(f"({row.n},{row.u},{row.z})" for row in rows)
    return f"""# IA14.2 AR-1b Target-Selectivity Spectrum — Operational Manifest

Status: {state["status"]}

Exact domain: {domain}

- schema: `{SCHEMA_VERSION}`
- input prefix: `{input_prefix}`
- selected pairs: `{SELECTED_PAIRS}`
- session: `{session_name}`
- command: `{command}`
- status check: `screen -ls | rg {session_name}`
- log: `{log_path}`
- completed rows: {state["rows_completed"]}/{len(rows)}
- accepted canonical profiles: {state["profiles"]}
- completed target records: {state["targets"]}
- completed target/pair records: {state["pair_records"]}
- completed pair-spectrum records: {state["spectra"]}
- adversarial false-hard witnesses: {state["witnesses"]}
- row genericity fast-fails: {state["row_genericity_fast_fails"]}
- strongly selective rows: {state["strongly_selective_rows"]}
- panel disposition: {state["panel_disposition"]}
- current stage: {state["current_stage"]}
- current row: {state["current_row"]}
- current target: {state["current_target"]}
- current pair: {state["current_pair"]}
- stopped by: {state["stopped_by"]}
- failure: {state["failure"]}

Artifacts: `{paths.targets}`, `{paths.pairs}`, `{paths.spectra}`,
`{paths.rows}`, `{paths.witnesses}`, `{paths.failures}`, `{paths.events}`,
`{paths.checkpoint}`.

This manifest records an exact canonical four-pair target spectrum. It does
not establish a universal target distinction or an all-row scale transition.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    rows: Sequence[RowSpec],
    input_prefix: Path,
    output_prefix: Path,
    target_checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_hashes: dict[str, str] | None = EXPECTED_HASHES,
    expected_zero_signatures: dict[tuple[int, int], tuple[int, ...]] | None = PINNED_ZERO_SIGNATURES,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    if target_checkpoint_every < 1 or heartbeat_seconds <= 0 or wall_seconds <= 0:
        raise ValueError("checkpoint and time controls must be positive")
    if any(row.u < 6 for row in rows):
        raise ValueError("every spectrum row must support suffix pair c=6")
    inputs = input_paths(input_prefix)
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    if existing := [path for path in paths.all_paths() if path.exists()]:
        raise FileExistsError(f"refusing to overwrite {existing[0]}")

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "rows_total": len(rows),
        "rows_completed": 0,
        "profiles": 0,
        "targets": 0,
        "pair_records": 0,
        "spectra": 0,
        "witnesses": 0,
        "row_genericity_fast_fails": 0,
        "strongly_selective_rows": 0,
        "panel_disposition": None,
        "current_stage": "opening",
        "current_row": None,
        "current_target": None,
        "current_pair": None,
        "stopped_by": None,
        "failure": None,
        "started_unix": time.time(),
        "updated_unix": time.time(),
    }
    context: dict[str, object] = {}
    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    start = time.monotonic()
    last_heartbeat = start

    handles = [path.open("x", newline="", encoding="utf-8") for path in paths.streams()]
    (
        targets_handle,
        pairs_handle,
        spectra_handle,
        rows_handle,
        witnesses_handle,
        failures_handle,
        events_handle,
    ) = handles
    target_writer = csv.DictWriter(targets_handle, fieldnames=TARGET_FIELDS)
    pair_writer = csv.DictWriter(pairs_handle, fieldnames=PAIR_FIELDS)
    spectrum_writer = csv.DictWriter(spectra_handle, fieldnames=SPECTRUM_FIELDS)
    row_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
    for writer in (target_writer, pair_writer, spectrum_writer, row_writer):
        writer.writeheader()
    for handle in handles:
        _durable_flush(handle)

    def persist() -> None:
        for handle in handles:
            _durable_flush(handle)
        state["updated_unix"] = time.time()
        _write_atomic(paths.checkpoint, json.dumps(state, indent=2, sort_keys=True) + "\n")
        _write_atomic(
            paths.summary,
            _summary_text(
                state,
                rows,
                paths,
                input_prefix=input_prefix,
                session_name=session_name,
                command=command,
                log_path=log_path,
            ),
        )

    def stop_if_requested() -> None:
        if deferred.signal_name:
            state["stopped_by"] = deferred.signal_name
            raise ProbeStopped
        if time.monotonic() - start >= wall_seconds:
            state["stopped_by"] = "wall_seconds"
            raise ProbeStopped

    def heartbeat(*, force: bool = False) -> None:
        nonlocal last_heartbeat
        now = time.monotonic()
        if force or now - last_heartbeat >= heartbeat_seconds:
            persist()
            print(
                f"[heartbeat] stage={state['current_stage']} row={state['current_row']} "
                f"target={state['current_target']} pair={state['current_pair']} "
                f"records={state['pair_records']} elapsed={now - start:.2f}s",
                file=out,
                flush=True,
            )
            last_heartbeat = now

    try:
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "start",
                "rows": [asdict(row) for row in rows],
                "selected_pairs": SELECTED_PAIRS,
                "input_hashes": expected_hashes,
                "expected_zero_signatures": (
                    None
                    if expected_zero_signatures is None
                    else {f"{n}:{u}": signature for (n, u), signature in expected_zero_signatures.items()}
                ),
                "session": session_name,
                "command": command,
            },
            durable=True,
        )
        persist()
        state["current_stage"] = "input_audit"
        profiles_by_row = load_profiles(inputs=inputs, rows=rows, expected_hashes=expected_hashes)
        state["profiles"] = sum(len(profiles) for profiles in profiles_by_row.values())
        persist()

        for row_index, spec in enumerate(rows, start=1):
            stop_if_requested()
            profiles = profiles_by_row[(spec.n, spec.u)]
            state["current_row"] = {"row_index": row_index, **asdict(spec)}
            state["current_stage"] = "compile_fibers"
            chart = _chart_profiles(profiles, spec, 0)
            chart_maximum = max(profile.numerator for profile in chart)
            targets = spectrum_targets(profiles, spec)
            fibers_by_pair = {pair: compile_fibers(chart, spec=spec, b=pair[0], c=pair[1]) for pair in SELECTED_PAIRS}
            _write_jsonl(
                events_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "row_start",
                    "row_index": row_index,
                    **asdict(spec),
                    "targets": len(targets),
                    "fiber_counts": {f"{b}:{c}": len(fibers_by_pair[(b, c)]) for b, c in SELECTED_PAIRS},
                },
                durable=True,
            )

            signatures: list[tuple[int, ...]] = []
            row_witnesses = 0
            for target in targets:
                stop_if_requested()
                state["current_stage"] = "target_pairs"
                state["current_target"] = {
                    "index": target.index,
                    "kind": target.kind,
                    "rank": target.rank,
                    "residue": target.residue,
                }
                context = {"row_index": row_index, **asdict(spec), **state["current_target"]}
                target_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "target_index": target.index,
                        "target_kind": target.kind,
                        "target_rank": "" if target.rank is None else target.rank,
                        "profile_index": "" if target.profile is None else target.profile.index,
                        "word": "" if target.profile is None else "".join(map(str, target.profile.word)),
                        "canonical_numerator": "" if target.profile is None else target.profile.numerator,
                        "target_residue": target.residue,
                        "exact_target_profiles": int(target.kind == "planted"),
                    }
                )
                state["targets"] = int(state["targets"]) + 1
                signature = []
                for b, c in SELECTED_PAIRS:
                    stop_if_requested()
                    state["current_pair"] = {"b": b, "c": c}
                    record, witness = evaluate_target_pair(
                        spec=spec,
                        target=target,
                        b=b,
                        c=c,
                        fibers=fibers_by_pair[(b, c)],
                        chart_maximum=chart_maximum,
                    )
                    record["row_index"] = row_index
                    witness_id = ""
                    if witness is not None:
                        witness_id = f"r{row_index}-t{target.index}-b{b}-c{c}"
                        witness["witness_id"] = witness_id
                        witness["row_index"] = row_index
                        _write_jsonl(witnesses_handle, witness)
                        state["witnesses"] = int(state["witnesses"]) + 1
                        row_witnesses += 1
                    record["witness_id"] = witness_id
                    pair_writer.writerow(record)
                    state["pair_records"] = int(state["pair_records"]) + 1
                    signature.append(int(record["false_hard_fibers"]))
                    heartbeat()
                signatures.append(tuple(signature))
                if int(state["targets"]) % target_checkpoint_every == 0:
                    heartbeat(force=True)

            zero_signature = signatures[0]
            pinned = None if expected_zero_signatures is None else expected_zero_signatures.get((spec.n, spec.u))
            if pinned is not None and zero_signature != pinned:
                raise ArithmeticError(f"pinned zero signature mismatch: {zero_signature} != {pinned}")
            legal_signatures = signatures[1:]
            legal_count = len(legal_signatures)
            state["current_stage"] = "spectra"
            for pair_index, (b, c) in enumerate(SELECTED_PAIRS):
                values = [signature[pair_index] for signature in legal_signatures]
                zero_value = zero_signature[pair_index]
                histogram = Counter(values)
                below = sum(count for value, count in histogram.items() if value < zero_value)
                equal = histogram[zero_value]
                above = legal_count - below - equal
                resolved = histogram[0]
                spectrum_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "b": b,
                        "c": c,
                        "legal_targets": legal_count,
                        "zero_false_hard_fibers": zero_value,
                        "zero_resolved": int(zero_value == 0),
                        "legal_resolved_targets": resolved,
                        "legal_resolved_fraction": resolved / legal_count,
                        "legal_false_hard_minimum": min(values),
                        "legal_false_hard_maximum": max(values),
                        "legal_strictly_below_zero": below,
                        "legal_equal_zero": equal,
                        "legal_strictly_above_zero": above,
                        "zero_lower_rank_fraction": below / legal_count,
                        "zero_upper_rank_fraction": (below + equal) / legal_count,
                        "histogram_json": json.dumps(dict(sorted(histogram.items())), separators=(",", ":")),
                    }
                )
                state["spectra"] = int(state["spectra"]) + 1

            exact_matches = sum(signature == zero_signature for signature in legal_signatures)
            componentwise = sum(
                all(value <= zero for value, zero in zip(signature, zero_signature, strict=True))
                for signature in legal_signatures
            )
            resolved_both = sum(signature[1] == 0 and signature[3] == 0 for signature in legal_signatures)
            resolved_both_fraction = resolved_both / legal_count
            prefix_zero_ties = sum(signature[1] == 0 for signature in legal_signatures)
            suffix_zero_ties = sum(signature[3] == 0 for signature in legal_signatures)
            strongly_selective = int(
                prefix_zero_ties / legal_count <= 0.01
                and suffix_zero_ties / legal_count <= 0.01
                and componentwise / legal_count <= 0.01
            )
            genericity_fast_fail = int(resolved_both_fraction >= 0.10)
            disposition = (
                "strongly_selective"
                if strongly_selective
                else "genericity_fast_fail"
                if genericity_fast_fail
                else "mixed"
            )
            row_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "profiles": len(profiles),
                    "legal_targets": legal_count,
                    "target_records": len(targets),
                    "pair_records": len(targets) * len(SELECTED_PAIRS),
                    "spectrum_records": len(SELECTED_PAIRS),
                    "witnesses": row_witnesses,
                    "zero_signature": json.dumps(zero_signature, separators=(",", ":")),
                    "legal_zero_signature_matches": exact_matches,
                    "legal_componentwise_no_harder": componentwise,
                    "legal_resolved_both": resolved_both,
                    "legal_resolved_both_fraction": resolved_both_fraction,
                    "strongly_selective": strongly_selective,
                    "row_genericity_fast_fail": genericity_fast_fail,
                    "disposition": disposition,
                    "status": "complete",
                }
            )
            state["rows_completed"] = int(state["rows_completed"]) + 1
            state["row_genericity_fast_fails"] = int(state["row_genericity_fast_fails"]) + genericity_fast_fail
            state["strongly_selective_rows"] = int(state["strongly_selective_rows"]) + strongly_selective
            state["current_target"] = None
            state["current_pair"] = None
            _write_jsonl(
                events_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "row_complete",
                    "row_index": row_index,
                    "zero_signature": zero_signature,
                    "resolved_both": resolved_both,
                    "resolved_both_fraction": resolved_both_fraction,
                    "disposition": disposition,
                },
                durable=True,
            )
            persist()
            print(
                f"[row_complete] row={row_index}/{len(rows)} n={spec.n} u={spec.u} "
                f"targets={legal_count} zero={zero_signature} both={resolved_both} "
                f"fraction={resolved_both_fraction:.6f} disposition={disposition}",
                file=out,
                flush=True,
            )

        state["panel_disposition"] = (
            "genericity_fast_fail"
            if int(state["row_genericity_fast_fails"]) == len(rows)
            else "strongly_selective"
            if int(state["strongly_selective_rows"]) == len(rows)
            else "mixed"
        )
        state["status"] = "complete"
        state["current_stage"] = "complete"
        state["current_row"] = None
        state["current_target"] = None
        state["current_pair"] = None
        persist()
        elapsed = time.monotonic() - start
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "complete",
                "elapsed_seconds": elapsed,
                "panel_disposition": state["panel_disposition"],
            },
            durable=True,
        )
        print(
            f"[complete] rows={state['rows_completed']} targets={state['targets']} "
            f"records={state['pair_records']} spectra={state['spectra']} "
            f"disposition={state['panel_disposition']} elapsed={elapsed:.2f}s",
            file=out,
            flush=True,
        )
    except ProbeStopped:
        state["status"] = "partial"
        state["current_stage"] = "stopped"
        persist()
        _write_jsonl(
            events_handle,
            {"schema_version": SCHEMA_VERSION, "event": "stopped", "context": context, "state": state},
            durable=True,
        )
        print(f"[stopped] by={state['stopped_by']} context={context}", file=out, flush=True)
    except Exception as exc:
        state["status"] = "failed"
        state["current_stage"] = "failed"
        state["failure"] = f"{type(exc).__name__}: {exc}"
        failure = {
            "schema_version": SCHEMA_VERSION,
            "failure": state["failure"],
            "context": context,
        }
        _write_jsonl(failures_handle, failure, durable=True)
        _write_jsonl(events_handle, {"event": "failure", **failure}, durable=True)
        persist()
        print(f"[failure] {failure}", file=out, flush=True)
        raise
    finally:
        for handle in handles:
            handle.close()
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
    return state


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", default=DEFAULT_ROWS)
    parser.add_argument(
        "--input-prefix",
        type=Path,
        default=Path("working_data/cross-row-structure/IA14-hc0-01"),
    )
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/cross-row-structure/IA14.2-ar1b-01"),
    )
    parser.add_argument("--target-checkpoint-every", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=900.0)
    parser.add_argument("--session-name", default="ia142_ar1b_01")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/cross-row-structure/IA14.2-ar1b-01.log"),
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    command = shlex.join([str(Path(__file__)), *(sys.argv[1:] if argv is None else argv)])
    run_probe(
        rows=parse_rows(args.rows),
        input_prefix=args.input_prefix,
        output_prefix=args.output_prefix,
        target_checkpoint_every=args.target_checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
