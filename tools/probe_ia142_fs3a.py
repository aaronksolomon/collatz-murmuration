#!/usr/bin/env python3
"""Search untouched n=27 rows and replay the frozen FS-2 carriers."""

from __future__ import annotations

import argparse
import csv
import json
import shlex
import signal
import sys
import time
from collections import defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import asdict, dataclass
from itertools import combinations
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ctf_closure_atoms import character, fixed_source, profile_rank
from tools.probe_ctf_exchange_incidence import cyclic_support_span, exchange_response
from tools.probe_ctf_global_scale_wall import response_numerators
from tools.probe_ia142_ar0a import RowSpec, parse_rows
from tools.probe_ia142_ar0b import _durable_flush, _write_atomic, _write_jsonl
from tools.probe_ia142_ed1 import (
    PROFILE_FIELDS,
    CompactProfile,
    ZeroHit,
    _profile_from_bridge,
    _row_increments,
    _row_weights,
)
from tools.probe_ia142_fs2 import (
    CARRIER_FIELDS,
    EXPECTED_PANEL,
    PINNED_INPUT_SHA256,
    POSITIVE_ROW,
    FiberFeatures,
    build_features,
    carrier_key,
    coordinatewise_comparable,
    evaluate_carrier,
    load_fibers,
)
from tools.probe_ut_charged_bridge import legal_bridges

SCHEMA_VERSION = "ia14.2-fs3a-v1"
DEFAULT_ROWS = "27:16,27:14"
PINNED_PROFILE_TOTAL = 1_225_785
DEFAULT_CALIBRATION_INPUT = Path(
    "working_data/cap_tower_first_return/ctf_closure_atoms_e1_v2_20260730_pairs.csv"
)
CARRIER_MASKS = {"AR": 48, "AS": 144, "V": 512}
CALIBRATION_EXPECTED = {
    "AR": (4_982, 110, 3),
    "AS": (5_076, 16, 2),
    "V": (3_806, 1_286, 16),
}

ROW_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "expected_profiles",
    "profiles",
    "distinct_targets",
    "repeated_fibers",
    "collision_pairs",
    "maximum_fiber_size",
    "comparable_pairs",
    "positive_fibers",
    "negative_fibers",
    "zero_hits",
    "disposition",
)
CARRIER_REPLAY_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    *CARRIER_FIELDS[1:],
)


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    fibers: Path
    carriers: Path
    aliases: Path
    cells: Path
    rows: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.profiles,
            self.fibers,
            self.carriers,
            self.aliases,
            self.cells,
            self.rows,
            self.events,
            self.failures,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Cooperative partial-run stop."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        fibers=prefix.with_name(prefix.name + "-fibers.jsonl"),
        carriers=prefix.with_name(prefix.name + "-carriers.csv"),
        aliases=prefix.with_name(prefix.name + "-aliases.jsonl"),
        cells=prefix.with_name(prefix.name + "-cells.jsonl"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _member_shape(bridge: tuple[int, ...]) -> tuple[int, int, int, int]:
    return (
        sum(bridge),
        max(bridge),
        sum(value > 0 for value in bridge),
        sum(abs(right - left) for left, right in zip(bridge, bridge[1:])),
    )


def _pair_data(
    left: CompactProfile,
    right: CompactProfile,
    *,
    spec: RowSpec,
) -> tuple[int, tuple[object, ...], tuple[int, ...], bool]:
    """Return the frozen R, S, V data and comparable flag for one pair."""
    left_source = fixed_source(left.bridge, homogeneous_height=spec.z)
    right_source = fixed_source(right.bridge, homogeneous_height=spec.z)
    delta = tuple(b - a for a, b in zip(left_source, right_source, strict=True))
    weights = _row_weights(spec.u, spec.z)
    quotient, remainder = divmod(character(delta, weights), spec.denominator)
    if remainder:
        raise ArithmeticError("equal flat endpoints lost fixed-height character equality")
    response = exchange_response(
        increments=_row_increments(spec.u, spec.z),
        source_difference=delta,
        weights=weights,
        denominator=spec.denominator,
    )
    numerators = response_numerators(_row_increments(spec.u, spec.z), delta)
    if numerators != tuple(spec.denominator * value for value in response):
        raise ArithmeticError("integral response and response numerators disagree")
    support = tuple(index for index, value in enumerate(response) if value)
    scalars: tuple[object, ...] = (
        quotient,
        "".join("+" if value > 0 else "-" if value < 0 else "0" for value in response),
        len(support),
        cyclic_support_span(support, period=spec.u),
        sum(abs(value) for value in response),
        max((abs(value) for value in response), default=0),
    )
    return profile_rank(left.bridge, right.bridge), scalars, response, coordinatewise_comparable(
        left.bridge, right.bridge
    )


def build_fiber_feature(
    residue: int,
    members: Sequence[CompactProfile],
    *,
    spec: RowSpec,
) -> tuple[FiberFeatures, dict[str, object], int]:
    """Build one complete repeated-fiber carrier record from legal profiles."""
    ordered = tuple(sorted(members, key=lambda member: (member.height, member.bridge, member.index)))
    bridges = tuple(member.bridge for member in ordered)
    if len(set(bridges)) != len(bridges) or len(bridges) < 2:
        raise ArithmeticError("fiber members are duplicate or not repeated")
    ranks: list[int] = []
    scalars: list[tuple[object, ...]] = []
    responses: list[tuple[int, ...]] = []
    comparable_pairs = 0
    for left, right in combinations(ordered, 2):
        rank, scalar, response, comparable = _pair_data(left, right, spec=spec)
        ranks.append(rank)
        scalars.append(scalar)
        responses.append(response)
        comparable_pairs += int(comparable)
    label = int(comparable_pairs > 0)
    blocks: dict[str, object] = {
        "A": tuple(sorted(_member_shape(bridge) for bridge in bridges)),
        "R": tuple(sorted(ranks)),
        "S": tuple(sorted(scalars)),
        "V": tuple(sorted(responses)),
    }
    feature = FiberFeatures(residue=residue, label=label, blocks=blocks)
    record = {
        "schema_version": SCHEMA_VERSION,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "denominator": spec.denominator,
        "residue": residue,
        "members": len(ordered),
        "pairs": len(ranks),
        "comparable_pairs": comparable_pairs,
        "label": label,
        "bridges": bridges,
        "profile_indices": tuple(member.index for member in ordered),
        "blocks": blocks,
    }
    return feature, record, comparable_pairs


def calibration_gate(path: Path) -> dict[str, object]:
    """Reproduce the three frozen carrier statistics on the pinned FS-2 row."""
    fibers, _row_stats, digest = load_fibers(
        path,
        expected_sha256=PINNED_INPUT_SHA256,
        expected_panel=EXPECTED_PANEL,
        positive_row=POSITIVE_ROW,
    )
    features = build_features(fibers)
    if (len(features), sum(feature.label for feature in features)) != (5_092, 1_298):
        raise ArithmeticError("FS-2 calibration label totals changed")
    carriers: dict[str, dict[str, object]] = {}
    for code, mask in CARRIER_MASKS.items():
        result = evaluate_carrier(features, mask)
        actual = (result.carrier_cells, result.compression, result.maximum_cell_size)
        if result.classification != "proper_finite_factorization" or actual != CALIBRATION_EXPECTED[code]:
            raise ArithmeticError(f"FS-2 calibration failed for {code}: {result}")
        carriers[code] = {
            "cells": result.carrier_cells,
            "compression": result.compression,
            "maximum_cell_size": result.maximum_cell_size,
        }
    return {"input_sha256": digest, "fibers": len(features), "positive_fibers": 1_298, "carriers": carriers}


def _alias_payload(
    *,
    code: str,
    result,
    features: Sequence[FiberFeatures],
    fiber_records: dict[int, dict[str, object]],
    spec: RowSpec,
) -> dict[str, object]:
    if result.alias is None:
        raise ValueError("alias payload requires an alias")
    negative, positive = result.alias
    by_residue = {feature.residue: feature for feature in features}
    blocks = result.blocks
    key = carrier_key(by_residue[negative], blocks)
    if carrier_key(by_residue[positive], blocks) != key:
        raise ArithmeticError("reported alias residues do not share a carrier key")
    return {
        "schema_version": SCHEMA_VERSION,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "carrier": code,
        "blocks": blocks,
        "key": key,
        "negative_residue": negative,
        "positive_residue": positive,
        "negative_label": 0,
        "positive_label": 1,
        "negative_bridges": fiber_records[negative]["bridges"],
        "positive_bridges": fiber_records[positive]["bridges"],
    }


def _complete_cells(features: Sequence[FiberFeatures], *, code: str, result, spec: RowSpec) -> list[dict[str, object]]:
    groups: dict[tuple[object, ...], list[FiberFeatures]] = defaultdict(list)
    for feature in features:
        groups[carrier_key(feature, result.blocks)].append(feature)
    cells: list[dict[str, object]] = []
    for key, members in sorted(groups.items(), key=lambda item: min(member.residue for member in item[1])):
        labels = {member.label for member in members}
        if len(labels) != 1:
            raise ArithmeticError("no-alias carrier has a mixed-label cell")
        cells.append(
            {
                "schema_version": SCHEMA_VERSION,
                "n": spec.n,
                "u": spec.u,
                "z": spec.z,
                "carrier": code,
                "blocks": result.blocks,
                "key": key,
                "label": next(iter(labels)),
                "residues": sorted(member.residue for member in members),
            }
        )
    return cells


def _summary_text(state: dict[str, object], rows: Sequence[RowSpec], paths: OutputPaths) -> str:
    domain = ", ".join(f"({row.n},{row.u},{row.z})" for row in rows)
    return f"""# IA14.2 FS-3 Held-Out Row Replay — Operational Manifest

Status: {state['status']}

Exact ordered panel: {domain}; stop after the first complete mixed-label row.

- schema: `{SCHEMA_VERSION}`
- calibration: `{json.dumps(state['calibration'], sort_keys=True)}`
- session: `{state['session_name']}`
- command: `{state['command']}`
- status check: `screen -ls | rg {state['session_name']}`
- log: `{state['log_path']}`
- completed rows: {state['rows_completed']}/{len(rows)}
- accepted profiles: {state['profiles']}
- repeated fibers: {state['repeated_fibers']}
- collision pairs: {state['collision_pairs']}
- comparable pairs: {state['comparable_pairs']}
- positive / negative fibers: {state['positive_fibers']} / {state['negative_fibers']}
- replay row: `{json.dumps(state['replay_row'], sort_keys=True)}`
- carrier dispositions: `{json.dumps(state['carrier_dispositions'], sort_keys=True)}`
- panel disposition: `{state['panel_disposition']}`
- current row: {state['current_row']}
- current profile: {state['current_profile']}
- current distinct targets: {state['current_distinct_targets']}
- stopped by: {state['stopped_by']}
- failure: `{state['failure']}`

Artifacts: `{paths.profiles}`, `{paths.fibers}`, `{paths.carriers}`,
`{paths.aliases}`, `{paths.cells}`, `{paths.rows}`, `{paths.events}`,
`{paths.failures}`, `{paths.checkpoint}`.

Scope: exact only for the declared ordered panel and frozen $AR$, $AS$, and
$V$ carriers. A constant-label row does not validate a carrier. No general
complexity bound or canonical-zero conclusion follows.
"""


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    rows: Sequence[RowSpec],
    calibration_input: Path,
    output_prefix: Path,
    profile_checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    pinned_profile_total: int | None = PINNED_PROFILE_TOTAL,
    calibration_override: dict[str, object] | None = None,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the ordered held-out row search and frozen-carrier replay."""
    if profile_checkpoint_every < 1 or not 0 < heartbeat_seconds <= 3 or wall_seconds <= 0:
        raise ValueError("invalid checkpoint, heartbeat, or wall setting")
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists() or path.with_suffix(path.suffix + ".tmp").exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite output artifacts: {existing}")
    expected_total = sum(row.expected_profiles for row in rows)
    if pinned_profile_total is not None and expected_total != pinned_profile_total:
        raise ArithmeticError("requested panel does not match the pinned profile total")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    started = time.monotonic()
    last_heartbeat = started
    deferred = DeferredSignal()
    old_handlers = {signum: signal.getsignal(signum) for signum in (signal.SIGINT, signal.SIGTERM)}
    for signum in old_handlers:
        signal.signal(signum, deferred.request)
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "calibration": "pending",
        "rows_completed": 0,
        "profiles": 0,
        "repeated_fibers": 0,
        "collision_pairs": 0,
        "comparable_pairs": 0,
        "positive_fibers": 0,
        "negative_fibers": 0,
        "replay_row": None,
        "carrier_dispositions": {},
        "panel_disposition": "running",
        "current_row": None,
        "current_profile": None,
        "current_distinct_targets": 0,
        "stopped_by": None,
        "failure": None,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }
    handles = [path.open("x", newline="", encoding="utf-8") for path in paths.streams()]
    (
        profiles_handle,
        fibers_handle,
        carriers_handle,
        aliases_handle,
        cells_handle,
        rows_handle,
        failures_handle,
        events_handle,
    ) = (handles[0], handles[1], handles[2], handles[3], handles[4], handles[5], handles[7], handles[6])
    profile_writer = csv.DictWriter(profiles_handle, fieldnames=PROFILE_FIELDS)
    carrier_writer = csv.DictWriter(carriers_handle, fieldnames=CARRIER_REPLAY_FIELDS)
    row_writer = csv.DictWriter(rows_handle, fieldnames=ROW_FIELDS)
    profile_writer.writeheader()
    carrier_writer.writeheader()
    row_writer.writeheader()

    def persist() -> None:
        state["elapsed_seconds"] = round(time.monotonic() - started, 6)
        for handle in handles:
            _durable_flush(handle)
        _write_atomic(paths.checkpoint, json.dumps(state, indent=2, sort_keys=True) + "\n")
        _write_atomic(paths.summary, _summary_text(state, rows, paths))

    def guard(*, force: bool = False) -> None:
        nonlocal last_heartbeat
        now = time.monotonic()
        if deferred.signal_name is not None:
            state["stopped_by"] = deferred.signal_name
            raise ProbeStopped(deferred.signal_name)
        if now - started >= wall_seconds:
            state["stopped_by"] = "wall_seconds"
            raise ProbeStopped("wall_seconds")
        if force or now - last_heartbeat >= heartbeat_seconds:
            persist()
            print(
                f"[heartbeat] elapsed={now - started:.2f}s rows={state['rows_completed']} "
                f"profiles={state['profiles']} row={state['current_row']} "
                f"profile={state['current_profile']} targets={state['current_distinct_targets']}",
                file=out,
                flush=True,
            )
            last_heartbeat = now

    try:
        persist()
        print("[launch] FS-3a held-out row search and carrier replay", file=out, flush=True)
        calibration = calibration_override if calibration_override is not None else calibration_gate(calibration_input)
        state["calibration"] = calibration
        _write_jsonl(events_handle, {"event": "calibration_passed", "calibration": calibration}, durable=True)
        persist()
        print("[calibration] FS-2 AR/AS/V statistics reproduced", file=out, flush=True)

        replay_found = False
        for row_index, spec in enumerate(rows, start=1):
            state["current_row"] = row_index
            state["current_profile"] = 0
            state["current_distinct_targets"] = 0
            buckets: dict[int, CompactProfile | list[CompactProfile]] = {}
            row_profiles = 0
            row_zero_hits = 0
            print(
                f"[row-start] index={row_index} row=({spec.n},{spec.u},{spec.z}) "
                f"expected={spec.expected_profiles}",
                file=out,
                flush=True,
            )
            for profile_index, bridge in enumerate(legal_bridges(spec.u, spec.z), start=1):
                profile, record = _profile_from_bridge(spec, profile_index, bridge)
                state["current_profile"] = profile_index
                row_profiles += 1
                state["profiles"] = int(state["profiles"]) + 1
                profile_writer.writerow(
                    {
                        **record,
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                        "denominator": spec.denominator,
                    }
                )
                prior = buckets.get(profile.endpoint)
                if prior is None:
                    buckets[profile.endpoint] = profile
                elif isinstance(prior, list):
                    prior.append(profile)
                else:
                    buckets[profile.endpoint] = [prior, profile]
                state["current_distinct_targets"] = len(buckets)
                if profile.endpoint == 0:
                    row_zero_hits += 1
                    _write_jsonl(
                        events_handle,
                        {
                            "event": "zero_hit",
                            "row_index": row_index,
                            "profile_index": profile_index,
                            "bridge": profile.bridge,
                            "rho": profile.numerator,
                        },
                        durable=True,
                    )
                    raise ZeroHit("flat zero endpoint requires independent audit")
                if int(state["profiles"]) % profile_checkpoint_every == 0:
                    guard(force=True)
                else:
                    guard()
            if row_profiles != spec.expected_profiles:
                raise ArithmeticError("generated row population does not match binomial/n")

            repeated = {residue: members for residue, members in buckets.items() if isinstance(members, list)}
            features: list[FiberFeatures] = []
            fiber_records: dict[int, dict[str, object]] = {}
            comparable_pairs = 0
            for fiber_index, (residue, members) in enumerate(sorted(repeated.items()), start=1):
                guard()
                feature, fiber_record, pair_count = build_fiber_feature(residue, members, spec=spec)
                features.append(feature)
                fiber_records[residue] = fiber_record
                comparable_pairs += pair_count
                _write_jsonl(fibers_handle, fiber_record, durable=True)
                if fiber_index % 128 == 0:
                    guard(force=True)

            collision_pairs = sum(len(members) * (len(members) - 1) // 2 for members in repeated.values())
            positive_fibers = sum(feature.label for feature in features)
            negative_fibers = len(features) - positive_fibers
            state["rows_completed"] = int(state["rows_completed"]) + 1
            state["repeated_fibers"] = int(state["repeated_fibers"]) + len(features)
            state["collision_pairs"] = int(state["collision_pairs"]) + collision_pairs
            state["comparable_pairs"] = int(state["comparable_pairs"]) + comparable_pairs
            state["positive_fibers"] = int(state["positive_fibers"]) + positive_fibers
            state["negative_fibers"] = int(state["negative_fibers"]) + negative_fibers
            if positive_fibers and negative_fibers:
                disposition = "mixed_label_replay"
            elif positive_fibers:
                disposition = "constant_positive"
            elif features:
                disposition = "constant_negative"
            else:
                disposition = "target_isolation"
            row_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "expected_profiles": spec.expected_profiles,
                    "profiles": row_profiles,
                    "distinct_targets": len(buckets),
                    "repeated_fibers": len(features),
                    "collision_pairs": collision_pairs,
                    "maximum_fiber_size": max(
                        (len(members) if isinstance(members, list) else 1 for members in buckets.values()),
                        default=0,
                    ),
                    "comparable_pairs": comparable_pairs,
                    "positive_fibers": positive_fibers,
                    "negative_fibers": negative_fibers,
                    "zero_hits": row_zero_hits,
                    "disposition": disposition,
                }
            )
            _write_jsonl(
                events_handle,
                {
                    "event": "row_complete",
                    "row": asdict(spec),
                    "repeated_fibers": len(features),
                    "collision_pairs": collision_pairs,
                    "comparable_pairs": comparable_pairs,
                    "positive_fibers": positive_fibers,
                    "negative_fibers": negative_fibers,
                    "disposition": disposition,
                },
                durable=True,
            )
            persist()
            print(
                f"[row-complete] row=({spec.n},{spec.u},{spec.z}) profiles={row_profiles} "
                f"fibers={len(features)} positive={positive_fibers} negative={negative_fibers} "
                f"comparables={comparable_pairs} disposition={disposition}",
                file=out,
                flush=True,
            )
            if disposition != "mixed_label_replay":
                continue

            replay_found = True
            state["replay_row"] = {"n": spec.n, "u": spec.u, "z": spec.z}
            dispositions: dict[str, str] = {}
            for code, mask in CARRIER_MASKS.items():
                guard()
                result = evaluate_carrier(features, mask)
                dispositions[code] = result.classification
                carrier_writer.writerow(
                    {
                        **result.csv_record(),
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        "n": spec.n,
                        "u": spec.u,
                        "z": spec.z,
                    }
                )
                if result.alias is not None:
                    _write_jsonl(
                        aliases_handle,
                        _alias_payload(
                            code=code,
                            result=result,
                            features=features,
                            fiber_records=fiber_records,
                            spec=spec,
                        ),
                        durable=True,
                    )
                else:
                    for cell in _complete_cells(features, code=code, result=result, spec=spec):
                        _write_jsonl(cells_handle, cell)
                    _durable_flush(cells_handle)
                _write_jsonl(
                    events_handle,
                    {
                        "event": "carrier_complete",
                        "carrier": code,
                        "classification": result.classification,
                        "cells": result.carrier_cells,
                        "compression": result.compression,
                        "maximum_cell_size": result.maximum_cell_size,
                        "alias": result.alias,
                    },
                    durable=True,
                )
                persist()
                print(
                    f"[carrier] {code} class={result.classification} cells={result.carrier_cells} "
                    f"compression={result.compression} alias={result.alias}",
                    file=out,
                    flush=True,
                )
            state["carrier_dispositions"] = dispositions
            state["panel_disposition"] = "held_out_replay_complete"
            break

        if not replay_found:
            state["panel_disposition"] = "no_held_out_positive_row"
        state["status"] = "complete"
        state["current_profile"] = None
        persist()
        _write_jsonl(
            events_handle,
            {
                "event": "complete",
                "panel_disposition": state["panel_disposition"],
                "carrier_dispositions": state["carrier_dispositions"],
                "elapsed_seconds": state["elapsed_seconds"],
            },
            durable=True,
        )
        print(
            f"[complete] disposition={state['panel_disposition']} "
            f"carriers={state['carrier_dispositions']} elapsed={state['elapsed_seconds']}s",
            file=out,
            flush=True,
        )
    except ZeroHit as error:
        state["status"] = "zero_hit / partial"
        state["panel_disposition"] = "zero_hit"
        state["stopped_by"] = "zero_hit"
        state["failure"] = str(error)
        persist()
        print(f"[zero-hit] {error}", file=out, flush=True)
    except ProbeStopped as error:
        state["status"] = "terminated / partial"
        state["failure"] = str(error)
        persist()
        print(f"[stopped] {error}", file=out, flush=True)
    except BaseException as error:
        state["status"] = "failed / partial"
        state["failure"] = f"{type(error).__name__}: {error}"
        _write_jsonl(
            failures_handle,
            {"error_type": type(error).__name__, "error_message": str(error), "state": state},
            durable=True,
        )
        persist()
        print(f"[failure] {state['failure']}", file=out, flush=True)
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
    parser.add_argument("--calibration-input", type=Path, default=DEFAULT_CALIBRATION_INPUT)
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/endpoint-image-tractability/IA14.2-fs3a-01"),
    )
    parser.add_argument("--profile-checkpoint-every", type=int, default=5_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=600.0)
    parser.add_argument("--pinned-profile-total", type=int, default=PINNED_PROFILE_TOTAL)
    parser.add_argument("--session-name", default="ia142_fs3a_01")
    parser.add_argument(
        "--log-path",
        type=Path,
        default=Path("working_data/endpoint-image-tractability/IA14.2-fs3a-01.log"),
    )
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    command = shlex.join([str(Path(__file__)), *(sys.argv[1:] if argv is None else argv)])
    run_probe(
        rows=parse_rows(args.rows),
        calibration_input=args.calibration_input,
        output_prefix=args.output_prefix,
        profile_checkpoint_every=args.profile_checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
        pinned_profile_total=args.pinned_profile_total,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
