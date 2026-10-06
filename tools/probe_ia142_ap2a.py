#!/usr/bin/env python3
"""Exact occupancy deletion audit for standard absolute-phase charts."""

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
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia142_ar0a import RowSpec, parse_rows
from tools.probe_ia142_ed1 import _profile_from_bridge
from tools.probe_ia142_fs1 import PHASE_CHARTS, PhaseChart
from tools.probe_ut_charged_bridge import legal_bridges

SCHEMA_VERSION = "ia14.2-ap2a-v1"
DEFAULT_ROW = "27:17"
PINNED_DENOMINATOR = 5_077_565
PINNED_PROFILES = 312_455
PINNED_IMAGE_SIZE = 307_338
PINNED_COLLISION_EXCESS = 5_117

PROFILE_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "profile_index",
    "bridge_json",
    "word",
    "rho",
    "flat_endpoint",
    "occupied_phase",
    "ideal_area",
    "height",
    "support_size",
    "zero_hit",
)
IMAGE_FIELDS = (
    "schema_version",
    "image_index",
    "endpoint_residue",
    "occupied_phase",
)
ALIAS_FIELDS = (
    "schema_version",
    "chart",
    "deleted_bit",
    "coordinates",
    "denominator",
    "occupied_phase",
    "empty_phase",
    "occupied_code",
    "empty_code",
    "retained_key",
    "occupied_endpoint_residue",
    "empty_endpoint_residue",
    "occupied_label",
    "empty_label",
    "phases_checked",
    "verification",
)
CHART_FIELDS = (
    "schema_version",
    "chart",
    "coordinates",
    "deletions_tested",
    "aliases",
    "survivors",
    "proper_projection_disposition",
)


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    image: Path
    aliases: Path
    charts: Path
    survivors: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.profiles,
            self.image,
            self.aliases,
            self.charts,
            self.survivors,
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


class ZeroHit(RuntimeError):
    """Hard stop for a canonical zero endpoint."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        image=prefix.with_name(prefix.name + "-image.csv"),
        aliases=prefix.with_name(prefix.name + "-aliases.csv"),
        charts=prefix.with_name(prefix.name + "-charts.csv"),
        survivors=prefix.with_name(prefix.name + "-survivors.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def _durable_flush(handle: TextIO) -> None:
    handle.flush()
    os.fsync(handle.fileno())


def _write_jsonl(handle: TextIO, record: dict[str, object]) -> None:
    handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
    _durable_flush(handle)


def _write_atomic(path: Path, value: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = value if isinstance(value, str) else json.dumps(value, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _check_roundtrip(chart: PhaseChart, phase: int, denominator: int) -> int:
    code = chart.encode(phase, denominator)
    if not 0 <= phase < denominator:
        raise ArithmeticError("phase is outside the declared domain")
    if not 0 <= code < 1 << denominator.bit_length():
        raise ArithmeticError(f"{chart.name} code exceeds the declared bit width")
    if chart.decode(code, denominator) != phase:
        raise ArithmeticError(f"{chart.name} failed phase roundtrip")
    return code


def scan_deleted_bit(
    *,
    denominator: int,
    occupied_phases: frozenset[int],
    chart: PhaseChart,
    bit: int,
) -> tuple[dict[str, int] | None, dict[str, object]]:
    """Return the first occupied/empty one-bit alias and an exact scan digest."""
    width = denominator.bit_length()
    if not 0 <= bit < width:
        raise ValueError("deleted bit is outside the declared chart width")
    digest = hashlib.sha256()
    counts = {"checked": 0, "outside_domain": 0, "occupied_neighbor": 0, "empty_neighbor": 0}
    for occupied_phase in sorted(occupied_phases):
        occupied_code = _check_roundtrip(chart, occupied_phase, denominator)
        empty_code = occupied_code ^ (1 << bit)
        candidate_phase = chart.decode(empty_code, denominator)
        if not 0 <= candidate_phase < denominator or chart.encode(candidate_phase, denominator) != empty_code:
            status = "outside_domain"
            counts[status] += 1
        elif candidate_phase in occupied_phases:
            status = "occupied_neighbor"
            counts[status] += 1
        else:
            status = "empty_neighbor"
            counts[status] += 1
        counts["checked"] += 1
        digest.update(f"{occupied_phase},{occupied_code},{empty_code},{candidate_phase},{status}\n".encode())
        if status == "empty_neighbor":
            witness = {
                "bit": bit,
                "occupied_phase": occupied_phase,
                "empty_phase": candidate_phase,
                "occupied_code": occupied_code,
                "empty_code": empty_code,
                "retained_key": occupied_code & ~(1 << bit),
                "phases_checked": counts["checked"],
            }
            return witness, {**counts, "scan_sha256": digest.hexdigest(), "scan_complete": False}
    return None, {**counts, "scan_sha256": digest.hexdigest(), "scan_complete": True}


def _summary_text(state: dict[str, object], spec: RowSpec, paths: OutputPaths) -> str:
    return f"""# IA14.2 AP-2a Standard-Chart Occupancy Audit — Operational Manifest

Status: {state["status"]}

Exact domain: complete legal endpoint map on $({spec.n},{spec.u},{spec.z})$.

- schema: `{SCHEMA_VERSION}`
- denominator: {spec.denominator}
- accepted profiles: {state["profiles"]}/{spec.expected_profiles}
- distinct occupied residues: {state["image_size"]}
- collision excess: {state["collision_excess"]}
- zero hits: {state["zero_hits"]}
- occupied phases: {state["occupied_phases"]}
- chart deletions completed: {state["deletions_completed"]}
- occupied/empty aliases: {state["aliases"]}
- surviving deletions: {state["survivors"]}
- disposition: `{state["disposition"]}`
- current stage: `{state["stage"]}`
- current chart: `{state["current_chart"]}`
- current bit: `{state["current_bit"]}`
- stopped by: `{state["stopped_by"]}`
- failure: `{state["failure"]}`
- profiles: `{paths.profiles}`
- occupied image: `{paths.image}`
- aliases: `{paths.aliases}`
- chart aggregates: `{paths.charts}`
- survivor scans: `{paths.survivors}`
- events: `{paths.events}`
- failures: `{paths.failures}`
- checkpoint: `{paths.checkpoint}`
- command: `{state["command"]}`
- session: `{state["session_name"]}`
- status check: `screen -ls | rg {state["session_name"]}`
- log: `{state["log_path"]}`

Scope: exact only for proper coordinate subprojections of the binary,
reflected-Gray, and centered-zigzag charts on this finite translation orbit.
No arbitrary-carrier, runtime, state-complexity, cross-row, or canonical-zero
exclusion claim follows.
"""


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    spec: RowSpec,
    output_prefix: Path,
    profile_checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    expected_denominator: int | None = PINNED_DENOMINATOR,
    expected_profiles: int | None = PINNED_PROFILES,
    expected_image_size: int | None = PINNED_IMAGE_SIZE,
    expected_collision_excess: int | None = PINNED_COLLISION_EXCESS,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Enumerate the endpoint image and audit every standard-chart bit deletion."""
    if profile_checkpoint_every <= 0 or not 0 < heartbeat_seconds <= 3 or wall_seconds <= 0:
        raise ValueError("checkpoint and wall must be positive; heartbeat must lie in (0,3]")
    gates = (
        (expected_denominator, spec.denominator, "denominator"),
        (expected_profiles, spec.expected_profiles, "profile population"),
    )
    for expected, actual, label in gates:
        if expected is not None and actual != expected:
            raise ArithmeticError(f"pinned {label} gate failed: {actual} != {expected}")
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite output artifacts: {existing}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "profiles": 0,
        "image_size": 0,
        "collision_excess": 0,
        "zero_hits": 0,
        "occupied_phases": 0,
        "deletions_completed": 0,
        "aliases": 0,
        "survivors": 0,
        "stage": "initializing",
        "current_chart": None,
        "current_bit": None,
        "disposition": "running",
        "stopped_by": None,
        "failure": None,
        "session_name": session_name,
        "log_path": str(log_path),
        "command": command,
    }
    started = time.monotonic()
    last_heartbeat = started
    deferred = DeferredSignal()
    old_handlers = {signum: signal.getsignal(signum) for signum in (signal.SIGINT, signal.SIGTERM)}
    for signum in old_handlers:
        signal.signal(signum, deferred.request)

    handles = [path.open("x", newline="", encoding="utf-8") for path in paths.streams()]
    (
        profiles_handle,
        image_handle,
        aliases_handle,
        charts_handle,
        survivors_handle,
        events_handle,
        failures_handle,
    ) = handles
    profile_writer = csv.DictWriter(profiles_handle, fieldnames=PROFILE_FIELDS)
    image_writer = csv.DictWriter(image_handle, fieldnames=IMAGE_FIELDS)
    alias_writer = csv.DictWriter(aliases_handle, fieldnames=ALIAS_FIELDS)
    chart_writer = csv.DictWriter(charts_handle, fieldnames=CHART_FIELDS)
    for writer in (profile_writer, image_writer, alias_writer, chart_writer):
        writer.writeheader()

    def persist() -> None:
        state["elapsed_seconds"] = round(time.monotonic() - started, 6)
        for handle in handles:
            _durable_flush(handle)
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, spec, paths))

    def progress(*, force: bool = False) -> None:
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
                f"[heartbeat] elapsed={now - started:.2f}s stage={state['stage']} "
                f"profiles={state['profiles']} image={state['image_size']} "
                f"deletions={state['deletions_completed']} aliases={state['aliases']} "
                f"chart={state['current_chart']} bit={state['current_bit']}",
                file=out,
                flush=True,
            )
            last_heartbeat = now

    _write_jsonl(
        events_handle,
        {
            "schema_version": SCHEMA_VERSION,
            "event": "start",
            "row": asdict(spec),
            "charts": [chart.name for chart in PHASE_CHARTS],
            "command": command,
            "session": session_name,
        },
    )
    persist()
    print(
        f"[start] row=({spec.n},{spec.u},{spec.z}) profiles={spec.expected_profiles} D={spec.denominator}",
        file=out,
        flush=True,
    )

    endpoints: set[int] = set()
    try:
        state["stage"] = "enumerating_profiles"
        for profile_index, bridge in enumerate(legal_bridges(spec.u, spec.z), start=1):
            profile, record = _profile_from_bridge(spec, profile_index, bridge)
            profile_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "profile_index": profile_index,
                    "bridge_json": record["bridge_json"],
                    "word": record["word"],
                    "rho": record["rho"],
                    "flat_endpoint": profile.endpoint,
                    "occupied_phase": (-profile.endpoint) % spec.denominator,
                    "ideal_area": record["ideal_area"],
                    "height": record["height"],
                    "support_size": record["support_size"],
                    "zero_hit": record["zero_hit"],
                }
            )
            endpoints.add(profile.endpoint)
            state["profiles"] = profile_index
            state["image_size"] = len(endpoints)
            state["collision_excess"] = profile_index - len(endpoints)
            if profile.endpoint == 0:
                state["zero_hits"] = int(state["zero_hits"]) + 1
                persist()
                raise ZeroHit("flat zero endpoint found")
            if profile_index % profile_checkpoint_every == 0:
                progress(force=True)
            else:
                progress()

        if int(state["profiles"]) != spec.expected_profiles:
            raise ArithmeticError("legal bridge population did not match the row specification")
        if expected_image_size is not None and len(endpoints) != expected_image_size:
            raise ArithmeticError("pinned endpoint-image size gate failed")
        collision_excess = int(state["profiles"]) - len(endpoints)
        if expected_collision_excess is not None and collision_excess != expected_collision_excess:
            raise ArithmeticError("pinned collision-excess gate failed")
        if math.gcd(len(endpoints), spec.denominator) != 1:
            raise ArithmeticError("occupancy image and denominator unexpectedly lost coprimality")

        state["stage"] = "writing_image"
        for image_index, endpoint in enumerate(sorted(endpoints), start=1):
            image_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "image_index": image_index,
                    "endpoint_residue": endpoint,
                    "occupied_phase": (-endpoint) % spec.denominator,
                }
            )
            if image_index % profile_checkpoint_every == 0:
                progress(force=True)
            else:
                progress()
        occupied_phases = frozenset((-endpoint) % spec.denominator for endpoint in endpoints)
        if len(occupied_phases) != len(endpoints):
            raise ArithmeticError("phase negation changed image cardinality")
        state["occupied_phases"] = len(occupied_phases)
        persist()

        width = spec.denominator.bit_length()
        state["stage"] = "auditing_charts"
        for chart in PHASE_CHARTS:
            state["current_chart"] = chart.name
            chart_aliases = 0
            chart_survivors = 0
            for bit in range(width):
                state["current_bit"] = bit
                progress()
                witness, audit = scan_deleted_bit(
                    denominator=spec.denominator,
                    occupied_phases=occupied_phases,
                    chart=chart,
                    bit=bit,
                )
                if witness is None:
                    chart_survivors += 1
                    state["survivors"] = int(state["survivors"]) + 1
                    _write_jsonl(
                        survivors_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "chart": chart.name,
                            "deleted_bit": bit,
                            **audit,
                        },
                    )
                else:
                    occupied_phase = witness["occupied_phase"]
                    empty_phase = witness["empty_phase"]
                    occupied_endpoint = (-occupied_phase) % spec.denominator
                    empty_endpoint = (-empty_phase) % spec.denominator
                    if occupied_endpoint not in endpoints or empty_endpoint in endpoints:
                        raise ArithmeticError("phase alias does not have opposite occupancy labels")
                    if witness["retained_key"] != witness["empty_code"] & ~(1 << bit):
                        raise ArithmeticError("phase alias retained keys disagree")
                    alias_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "chart": chart.name,
                            "deleted_bit": bit,
                            "coordinates": width,
                            "denominator": spec.denominator,
                            "occupied_phase": occupied_phase,
                            "empty_phase": empty_phase,
                            "occupied_code": witness["occupied_code"],
                            "empty_code": witness["empty_code"],
                            "retained_key": witness["retained_key"],
                            "occupied_endpoint_residue": occupied_endpoint,
                            "empty_endpoint_residue": empty_endpoint,
                            "occupied_label": 1,
                            "empty_label": 0,
                            "phases_checked": witness["phases_checked"],
                            "verification": "opposite_occupancy_one_bit_alias",
                        }
                    )
                    _durable_flush(aliases_handle)
                    chart_aliases += 1
                    state["aliases"] = int(state["aliases"]) + 1
                state["deletions_completed"] = int(state["deletions_completed"]) + 1
                persist()
                print(
                    f"[deletion] chart={chart.name} bit={bit} "
                    f"status={'alias' if witness is not None else 'survivor'} checked={audit['checked']}",
                    file=out,
                    flush=True,
                )
            disposition = (
                "all_proper_coordinate_subprojections_alias"
                if chart_survivors == 0
                else "proper_coordinate_candidate_survives"
            )
            chart_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "chart": chart.name,
                    "coordinates": width,
                    "deletions_tested": width,
                    "aliases": chart_aliases,
                    "survivors": chart_survivors,
                    "proper_projection_disposition": disposition,
                }
            )
            _durable_flush(charts_handle)
            _write_jsonl(
                events_handle,
                {
                    "schema_version": SCHEMA_VERSION,
                    "event": "chart_complete",
                    "chart": chart.name,
                    "aliases": chart_aliases,
                    "survivors": chart_survivors,
                    "disposition": disposition,
                },
            )
            print(
                f"[chart_complete] chart={chart.name} aliases={chart_aliases} survivors={chart_survivors}",
                file=out,
                flush=True,
            )

        state["status"] = "complete"
        state["stage"] = "complete"
        state["current_chart"] = None
        state["current_bit"] = None
        state["disposition"] = (
            "all_declared_proper_coordinate_subprojections_alias"
            if int(state["survivors"]) == 0
            else "proper_coordinate_candidate_survives"
        )
        persist()
        _write_jsonl(
            events_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "event": "complete",
                "elapsed_seconds": time.monotonic() - started,
                "disposition": state["disposition"],
            },
        )
        print(
            f"[complete] profiles={state['profiles']} image={state['image_size']} "
            f"aliases={state['aliases']} survivors={state['survivors']} "
            f"disposition={state['disposition']}",
            file=out,
            flush=True,
        )
    except ProbeStopped:
        state["status"] = "stopped / partial"
        state["disposition"] = "partial"
        persist()
        _write_jsonl(
            events_handle,
            {"schema_version": SCHEMA_VERSION, "event": "stopped", "reason": state["stopped_by"]},
        )
        print(f"[stopped] reason={state['stopped_by']}", file=out, flush=True)
    except Exception as error:
        state["status"] = "failed / partial"
        state["failure"] = f"{type(error).__name__}: {error}"
        state["disposition"] = "failed"
        _write_jsonl(
            failures_handle,
            {
                "schema_version": SCHEMA_VERSION,
                "error_type": type(error).__name__,
                "error": str(error),
                "stage": state["stage"],
                "profiles": state["profiles"],
                "current_chart": state["current_chart"],
                "current_bit": state["current_bit"],
            },
        )
        persist()
        print(f"[failed] {state['failure']}", file=out, flush=True)
        raise
    finally:
        for handle in handles:
            handle.close()
        for signum, old_handler in old_handlers.items():
            signal.signal(signum, old_handler)
    return state


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--row", default=DEFAULT_ROW)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--profile-checkpoint-every", type=int, default=2_048)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=300.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main() -> int:
    args = _parser().parse_args()
    rows = parse_rows(args.row)
    if len(rows) != 1:
        raise ValueError("AP-2a requires exactly one row")
    command = shlex.join(sys.argv)
    state = run_probe(
        spec=rows[0],
        output_prefix=args.output_prefix,
        profile_checkpoint_every=args.profile_checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0 if state["status"] == "complete" else 2


if __name__ == "__main__":
    raise SystemExit(main())
