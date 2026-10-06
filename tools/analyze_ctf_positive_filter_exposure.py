#!/usr/bin/env python3
"""Census the cheapest positive-weight prerequisites for neutral filters.

For every positive profile in the pinned complete CTF-E1 universe, compute
the exact positive Knight weight ``W(I)`` of its SDP gap ideal and the exact
maximum ``W(I)-w_min`` over proper upper filters.  A value below the full
denominator is a rigorous no-wrap certificate: the profile has no proper
neutral upper filter.

The analyzer also applies relaxed versions of the two-sided seam and
heavy-generator necessities for filters with at most K generators.  These
are profile-level necessary prefilters, not existence tests.  The pinned
comparable-pair parent catalog supplies exact known neutral-filter controls.
"""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import math
import os
import signal
import sys
import time
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.analyze_ctf_neutral_filter_hierarchy import (  # noqa: E402
    legal_gap_word,
    lower_mechanical_increments,
)

SCHEMA_VERSION = "ctf-positive-filter-exposure-v2"
SOURCE_INPUT = Path("working_data/cap_tower_first_return/ctf_cap_towers_all_heights_20260727_records.csv.gz")
SOURCE_SHA256 = "0c81ce0232fc00e7cadd4cd1059f0a451602ded836f31727758ff3ebb7567621"
SOURCE_RECORDS = 1_552_622
CONTROL_INPUT = Path("working_data/cap_tower_first_return/ctf_full_neutral_filter_atoms_v2_20260801_parents.csv")
CONTROL_SHA256 = "e727dd94cf2e8b914c90a69817a38ca203595b957c3be622d8476dc65b3ca131"
CONTROL_RECORDS = 1_298
GENERATOR_BOUNDS = (1, 2, 3, 4, 6, 9)

SOURCE_FIELDS = {"ordinal", "n", "u", "height", "bridge", "full_zero"}
CONTROL_FIELDS = {"schema_version", "n", "u", "z", "denominator", "parent_bridge", "minimum_filter_generators"}

CONTROL_OUTPUT_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "ordinal",
    "height",
    "area",
    "descent_rank",
    "ideal_positive_weight",
    "minimal_gap_weight",
    "maximum_proper_filter_weight",
    "exposure_pass",
    "profile_earliest_phase",
    "profile_terminal_distance",
    "profile_seam_factor",
    "exact_minimum_filter_generators",
    "smallest_heavy_seam_bound",
    *(f"heavy_seam_candidate_k{bound}" for bound in GENERATOR_BOUNDS),
    "bridge",
)

AGGREGATE_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "descent_rank",
    "profiles",
    "no_wrap_certificates",
    "exposure_passes",
    *(f"heavy_seam_candidate_k{bound}" for bound in GENERATOR_BOUNDS),
    "minimum_area",
    "maximum_area",
    "minimum_maximum_proper_filter_weight",
    "maximum_maximum_proper_filter_weight",
)


@dataclass(frozen=True)
class Exposure:
    """Exact positive-weight prerequisites for one profile."""

    n: int
    u: int
    z: int
    denominator: int
    ordinal: int
    height: int
    bridge: tuple[int, ...]
    area: int
    descent_rank: int
    ideal_weight: int
    minimal_gap_weight: int
    maximum_proper_filter_weight: int
    profile_earliest_phase: int
    profile_terminal_distance: int
    profile_seam_factor: int
    heavy_seam_candidates: tuple[bool, ...]

    @property
    def exposure_pass(self) -> bool:
        return self.maximum_proper_filter_weight >= self.denominator

    @property
    def smallest_candidate_bound(self) -> int | None:
        return next(
            (bound for bound, present in zip(GENERATOR_BOUNDS, self.heavy_seam_candidates, strict=True) if present),
            None,
        )


@dataclass(frozen=True)
class OutputPaths:
    controls: Path
    aggregates: Path
    witnesses: Path
    events: Path
    failures: Path
    checkpoint: Path
    metadata: Path
    summary: Path


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class AnalyzerInterrupted(InterruptedError):
    """Raised at a durable profile boundary after a signal."""


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _bridge(encoded: str) -> tuple[int, ...]:
    value = json.loads(encoded)
    if not isinstance(value, list) or any(type(item) is not int for item in value):
        raise ValueError("bridge must encode a JSON integer list")
    return tuple(value)


def positive_cell_weight(*, u: int, z: int, phase: int, height: int) -> tuple[int, int, int]:
    """Return Frobenius coordinates and positive Knight weight of one cell."""
    prefix = (phase * z) // u
    a = prefix - height + 1
    b = u - phase
    if not (1 <= a < z and 1 <= b < u and a * u + b * z < u * z):
        raise ArithmeticError("cell failed the temporal Frobenius-coordinate formula")
    return a, b, (1 << (u + a - b)) * 3**b


def analyze_profile(raw: dict[str, str]) -> Exposure:  # noqa: C901
    """Validate one source profile and compute exact exposure predicates."""
    missing = SOURCE_FIELDS - set(raw)
    if missing:
        raise ValueError(f"source row is missing required fields: {sorted(missing)}")
    n, u = int(raw["n"]), int(raw["u"])
    z = n - u
    denominator = (1 << n) - 3**u
    if not 1 < z < u or math.gcd(u, z) != 1 or denominator <= 1:
        raise ValueError("source row lies outside the positive coprime binary strip")
    bridge = _bridge(raw["bridge"])
    increments = lower_mechanical_increments(u, z)
    gaps = legal_gap_word(bridge, increments)
    if len(bridge) != u + 1 or sum(gaps) != z:
        raise ArithmeticError("source bridge failed its dimension or gap budget")
    height = int(raw["height"])
    if height != max(bridge) or height <= 0 or height > z:
        raise ArithmeticError("source height failed reconstruction")
    if raw["full_zero"] != "0":
        raise ArithmeticError("pinned source unexpectedly contains a full-zero profile")

    cells: list[tuple[int, int, int, int]] = []
    for phase in range(1, u):
        for cell_height in range(1, bridge[phase] + 1):
            a, b, weight = positive_cell_weight(u=u, z=z, phase=phase, height=cell_height)
            cells.append((phase, a, b, weight))
    if not cells:
        raise ArithmeticError("positive source profile has an empty gap ideal")
    ideal_weight = sum(cell[3] for cell in cells)
    minimal_phases = tuple(
        phase for phase in range(1, u) if bridge[phase] > 0 and (bridge[phase - 1] == 0 or increments[phase - 1] > 0)
    )
    if not minimal_phases:
        raise ArithmeticError("nonempty gap ideal has no minimal gap")
    minimal_gap_weight = min(positive_cell_weight(u=u, z=z, phase=phase, height=1)[2] for phase in minimal_phases)
    maximum_proper = ideal_weight - minimal_gap_weight

    earliest_phase = min(cell[0] for cell in cells)
    terminal_distance = u - max(cell[0] for cell in cells)
    profile_seam_factor = (1 << earliest_phase) * 3 ** (terminal_distance - 1)
    candidates: list[bool] = []
    for bound in GENERATOR_BOUNDS:
        seam_possible = profile_seam_factor * denominator < bound * (1 << n)
        heavy_generator_available = any(bound * a * b * weight >= denominator for _, a, b, weight in cells)
        candidates.append(seam_possible and heavy_generator_available)
    return Exposure(
        n=n,
        u=u,
        z=z,
        denominator=denominator,
        ordinal=int(raw["ordinal"]),
        height=height,
        bridge=bridge,
        area=len(cells),
        descent_rank=sum(gap > 0 for gap in gaps),
        ideal_weight=ideal_weight,
        minimal_gap_weight=minimal_gap_weight,
        maximum_proper_filter_weight=maximum_proper,
        profile_earliest_phase=earliest_phase,
        profile_terminal_distance=terminal_distance,
        profile_seam_factor=profile_seam_factor,
        heavy_seam_candidates=tuple(candidates),
    )


def _load_controls(path: Path) -> dict[tuple[int, int, tuple[int, ...]], int]:
    controls: dict[tuple[int, int, tuple[int, ...]], int] = {}
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or CONTROL_FIELDS - set(reader.fieldnames):
            raise ValueError("control CSV header is missing required fields")
        for row in reader:
            if row["schema_version"] != "ctf-full-neutral-filter-atoms-v2":
                raise ValueError("control parent has an unexpected schema")
            n, u, z, denominator = (int(row[field]) for field in ("n", "u", "z", "denominator"))
            if n != u + z or denominator != (1 << n) - 3**u:
                raise ArithmeticError("control row arithmetic failed reconstruction")
            key = (n, u, _bridge(row["parent_bridge"]))
            if key in controls:
                raise ArithmeticError("duplicate control parent")
            controls[key] = int(row["minimum_filter_generators"])
    return controls


def _paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        controls=prefix.with_name(prefix.name + "_neutral_controls.csv"),
        aggregates=prefix.with_name(prefix.name + "_aggregates.csv"),
        witnesses=prefix.with_name(prefix.name + "_witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "_events.jsonl"),
        failures=prefix.with_name(prefix.name + "_failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "_checkpoint.json"),
        metadata=prefix.with_name(prefix.name + "_metadata.json"),
        summary=prefix.with_name(prefix.name + "_summary.md"),
    )


def _atomic_json(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _json_line(handle: object, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()


def _exposure_payload(exposure: Exposure) -> dict[str, object]:
    return {
        "n": exposure.n,
        "u": exposure.u,
        "z": exposure.z,
        "denominator": exposure.denominator,
        "ordinal": exposure.ordinal,
        "height": exposure.height,
        "area": exposure.area,
        "descent_rank": exposure.descent_rank,
        "ideal_positive_weight": exposure.ideal_weight,
        "minimal_gap_weight": exposure.minimal_gap_weight,
        "maximum_proper_filter_weight": exposure.maximum_proper_filter_weight,
        "exposure_pass": int(exposure.exposure_pass),
        "profile_earliest_phase": exposure.profile_earliest_phase,
        "profile_terminal_distance": exposure.profile_terminal_distance,
        "profile_seam_factor": exposure.profile_seam_factor,
        "smallest_heavy_seam_bound": exposure.smallest_candidate_bound,
        "bridge": exposure.bridge,
    }


def _control_record(exposure: Exposure, minimum: int) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        **_exposure_payload(exposure),
        "exact_minimum_filter_generators": minimum,
        **{
            f"heavy_seam_candidate_k{bound}": int(present)
            for bound, present in zip(GENERATOR_BOUNDS, exposure.heavy_seam_candidates, strict=True)
        },
        "bridge": json.dumps(exposure.bridge, separators=(",", ":")),
    }


def _summary(metadata: dict[str, object], paths: OutputPaths) -> str:
    return f"""# Positive Neutral-Filter Exposure Census

Status: `{metadata["status"]}`

Scope: exact positive-weight necessary conditions on the pinned ten-row
positive-profile universe; no full-zero parent occurs in the source.

- profiles scanned: `{metadata["profiles_completed"]}`
- no-wrap certificates: `{metadata["no_wrap_certificates"]}`
- exposure passes: `{metadata["exposure_passes"]}`
- known full-D neutral parents recovered: `{metadata["neutral_controls_recovered"]}`
- area-one profiles: `{metadata["area_one_profiles"]}`
- area-one no-wrap certificates: `{metadata["area_one_no_wrap_certificates"]}`
- no-wrap area distribution: `{json.dumps(metadata["no_wrap_area_distribution"], sort_keys=True)}`
- heavy/seam candidate counts: `{json.dumps(metadata["heavy_seam_candidate_counts"], sort_keys=True)}`
- elapsed seconds: `{metadata["elapsed_seconds"]}`

## Durable artifacts

- [known neutral controls]({paths.controls.name})
- [row/rank aggregates]({paths.aggregates.name})
- [first and extremal witnesses]({paths.witnesses.name})
- [checkpoint]({paths.checkpoint.name})
- [events]({paths.events.name})
- [failures]({paths.failures.name})

## Detached execution

- session: `{metadata["session_name"]}`
- log: `{metadata["log_path"]}`
- command: `{metadata["command"]}`

## Boundary

The inequality `W(I) - w_min < D` is a proof that no proper neutral upper
filter exists.  Its failure is only exposure to a possible multiple, never
an existence result.  Likewise, the profile-level heavy/seam predicate only
relaxes two separate necessities for a neutral path under the displayed
generator bound; it is not sufficient.
"""


def run_analyzer(  # noqa: C901, PLR0913, PLR0915
    *,
    source_path: Path,
    source_sha256: str,
    expected_source_records: int,
    control_path: Path,
    control_sha256: str,
    expected_controls: int,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the exact streaming exposure census."""
    if checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("checkpoint cadence and progress interval must be positive")
    for path, expected in ((source_path, source_sha256), (control_path, control_sha256)):
        if not path.is_file():
            raise FileNotFoundError(path)
        actual = _sha256(path)
        if actual != expected:
            raise ValueError(f"input SHA-256 mismatch for {path}: expected {expected}, found {actual}")
    controls = _load_controls(control_path)
    if len(controls) != expected_controls:
        raise ArithmeticError("control-parent count mismatch")
    paths = _paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    for path in paths.__dict__.values():
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.monotonic()
    metadata: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running / partial",
        "source_path": str(source_path.resolve()),
        "source_sha256": source_sha256,
        "control_path": str(control_path.resolve()),
        "control_sha256": control_sha256,
        "expected_source_records": expected_source_records,
        "expected_controls": expected_controls,
        "profiles_completed": 0,
        "no_wrap_certificates": 0,
        "exposure_passes": 0,
        "neutral_controls_recovered": 0,
        "area_one_profiles": 0,
        "area_one_no_wrap_certificates": 0,
        "no_wrap_area_distribution": {},
        "heavy_seam_candidate_counts": {str(bound): 0 for bound in GENERATOR_BOUNDS},
        "extrema": {},
        "aggregate_state": {},
        "command": command,
        "session_name": session_name,
        "log_path": str(log_path),
        "analyzer_sha256": _sha256(Path(__file__).resolve()),
        "elapsed_seconds": 0.0,
    }
    aggregates: dict[tuple[int, int, int, int, int], Counter[str]] = defaultdict(Counter)
    recovered: set[tuple[int, int, tuple[int, ...]]] = set()
    first_witnesses: set[tuple[int, int, str]] = set()
    extrema: dict[str, dict[str, object]] = {}
    metadata["extrema"] = extrema
    signal_state = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, signal_state.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    last_progress = time.monotonic()

    def checkpoint() -> None:
        metadata["aggregate_state"] = {
            json.dumps(key, separators=(",", ":")): dict(counter) for key, counter in sorted(aggregates.items())
        }
        metadata["elapsed_seconds"] = round(time.monotonic() - started, 6)
        _atomic_json(paths.checkpoint, metadata)

    def record_ratio_extremum(
        *,
        kind: str,
        exposure: Exposure,
        maximize: bool,
        witnesses_handle: object,
    ) -> None:
        numerator = exposure.maximum_proper_filter_weight
        denominator = exposure.denominator
        current = extrema.get(kind)
        improved = current is None
        if current is not None:
            current_numerator = int(current["ratio_numerator"])
            current_denominator = int(current["ratio_denominator"])
            comparison = numerator * current_denominator - current_numerator * denominator
            improved = comparison > 0 if maximize else comparison < 0
        if improved:
            payload = {
                "witness_kind": f"{kind}_so_far",
                "ratio_numerator": numerator,
                "ratio_denominator": denominator,
                "signed_distance_from_denominator": numerator - denominator,
                **_exposure_payload(exposure),
            }
            extrema[kind] = payload
            _json_line(witnesses_handle, payload)

    try:
        with (
            gzip.open(source_path, "rt", newline="", encoding="utf-8") as source_handle,
            paths.controls.open("x", newline="", encoding="utf-8") as controls_handle,
            paths.witnesses.open("x", encoding="utf-8") as witnesses_handle,
            paths.events.open("x", encoding="utf-8") as events_handle,
            paths.failures.open("x", encoding="utf-8") as failures_handle,
        ):
            reader = csv.DictReader(source_handle)
            if reader.fieldnames is None or SOURCE_FIELDS - set(reader.fieldnames):
                raise ValueError("source CSV header is missing required fields")
            control_writer = csv.DictWriter(controls_handle, fieldnames=CONTROL_OUTPUT_FIELDS)
            control_writer.writeheader()
            controls_handle.flush()
            _json_line(events_handle, {"event": "start", "time": time.time()})
            for raw in reader:
                exposure = analyze_profile(raw)
                metadata["profiles_completed"] = int(metadata["profiles_completed"]) + 1
                status = "exposure" if exposure.exposure_pass else "no_wrap"
                metadata["exposure_passes" if exposure.exposure_pass else "no_wrap_certificates"] = (
                    int(metadata["exposure_passes" if exposure.exposure_pass else "no_wrap_certificates"]) + 1
                )
                if not exposure.exposure_pass:
                    area_key = str(exposure.area)
                    metadata["no_wrap_area_distribution"][area_key] = (
                        int(metadata["no_wrap_area_distribution"].get(area_key, 0)) + 1
                    )
                if exposure.area == 1:
                    metadata["area_one_profiles"] = int(metadata["area_one_profiles"]) + 1
                    if not exposure.exposure_pass:
                        metadata["area_one_no_wrap_certificates"] = int(metadata["area_one_no_wrap_certificates"]) + 1
                aggregate_key = (
                    exposure.n,
                    exposure.u,
                    exposure.z,
                    exposure.denominator,
                    exposure.descent_rank,
                )
                aggregate = aggregates[aggregate_key]
                aggregate["profiles"] += 1
                aggregate["exposure_passes" if exposure.exposure_pass else "no_wrap_certificates"] += 1
                aggregate["minimum_area"] = min(aggregate.get("minimum_area", exposure.area), exposure.area)
                aggregate["maximum_area"] = max(aggregate.get("maximum_area", exposure.area), exposure.area)
                weight = exposure.maximum_proper_filter_weight
                aggregate["minimum_maximum_proper_filter_weight"] = min(
                    aggregate.get("minimum_maximum_proper_filter_weight", weight), weight
                )
                aggregate["maximum_maximum_proper_filter_weight"] = max(
                    aggregate.get("maximum_maximum_proper_filter_weight", weight), weight
                )
                for bound, present in zip(GENERATOR_BOUNDS, exposure.heavy_seam_candidates, strict=True):
                    if present:
                        field = f"heavy_seam_candidate_k{bound}"
                        aggregate[field] += 1
                        metadata["heavy_seam_candidate_counts"][str(bound)] += 1
                witness_key = (exposure.n, exposure.descent_rank, status)
                if witness_key not in first_witnesses:
                    first_witnesses.add(witness_key)
                    _json_line(
                        witnesses_handle,
                        {"witness_kind": f"first_{status}_by_row_rank", **_exposure_payload(exposure)},
                    )
                if not exposure.exposure_pass:
                    _json_line(
                        witnesses_handle,
                        {"witness_kind": "no_wrap_certificate", **_exposure_payload(exposure)},
                    )
                record_ratio_extremum(
                    kind="closest_no_wrap_ratio" if not exposure.exposure_pass else "weakest_exposure_ratio",
                    exposure=exposure,
                    maximize=not exposure.exposure_pass,
                    witnesses_handle=witnesses_handle,
                )

                control_key = (exposure.n, exposure.u, exposure.bridge)
                minimum = controls.get(control_key)
                if minimum is not None:
                    if not exposure.exposure_pass:
                        raise ArithmeticError("known neutral-filter parent failed exposure")
                    validation_bound = next((bound for bound in GENERATOR_BOUNDS if bound >= minimum), None)
                    if validation_bound is None:
                        raise ArithmeticError("known neutral-filter minimum exceeds the staged bounds")
                    bound_index = GENERATOR_BOUNDS.index(validation_bound)
                    if not exposure.heavy_seam_candidates[bound_index]:
                        raise ArithmeticError("known neutral-filter parent failed its staged heavy/seam bound")
                    if control_key in recovered:
                        raise ArithmeticError("known neutral parent appears twice in the source")
                    recovered.add(control_key)
                    control_writer.writerow(_control_record(exposure, minimum))
                    controls_handle.flush()
                    metadata["neutral_controls_recovered"] = len(recovered)

                completed = int(metadata["profiles_completed"])
                now = time.monotonic()
                if completed % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                    checkpoint()
                    print(
                        f"[progress] profiles={completed} no_wrap={metadata['no_wrap_certificates']} "
                        f"exposure={metadata['exposure_passes']} elapsed={metadata['elapsed_seconds']}s",
                        flush=True,
                    )
                    last_progress = now
                if signal_state.signal_name is not None:
                    raise AnalyzerInterrupted(signal_state.signal_name)

            if int(metadata["profiles_completed"]) != expected_source_records:
                raise ArithmeticError("source record count mismatch")
            if len(recovered) != expected_controls:
                raise ArithmeticError("not every known neutral-filter parent was recovered")
            metadata["status"] = "complete"
            metadata["neutral_controls_recovered"] = len(recovered)
            metadata["aggregate_state"] = {}
            metadata["elapsed_seconds"] = round(time.monotonic() - started, 6)
            _json_line(events_handle, {"event": "complete", "time": time.time(), "metadata": metadata})
            _ = failures_handle
    except BaseException as error:
        metadata["status"] = "interrupted / partial" if isinstance(error, AnalyzerInterrupted) else "failed / partial"
        metadata["error_type"] = type(error).__name__
        metadata["error"] = str(error)
        checkpoint()
        if paths.failures.exists():
            with paths.failures.open("a", encoding="utf-8") as handle:
                _json_line(handle, {"error_type": type(error).__name__, "error": str(error), "metadata": metadata})
        _atomic_json(paths.metadata, metadata)
        raise
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)

    with paths.aggregates.open("x", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=AGGREGATE_FIELDS)
        writer.writeheader()
        for key in sorted(aggregates):
            n, u, z, denominator, rank = key
            counter = aggregates[key]
            writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": n,
                    "u": u,
                    "z": z,
                    "denominator": denominator,
                    "descent_rank": rank,
                    **{field: counter.get(field, 0) for field in AGGREGATE_FIELDS[6:]},
                }
            )
    metadata["output_sha256"] = {
        "controls": _sha256(paths.controls),
        "aggregates": _sha256(paths.aggregates),
        "witnesses": _sha256(paths.witnesses),
        "events": _sha256(paths.events),
        "failures": _sha256(paths.failures),
    }
    _atomic_json(paths.metadata, metadata)
    _atomic_json(paths.checkpoint, metadata)
    paths.summary.write_text(_summary(metadata, paths), encoding="utf-8")
    print(
        f"[complete] profiles={metadata['profiles_completed']} no_wrap={metadata['no_wrap_certificates']} "
        f"exposure={metadata['exposure_passes']} elapsed={metadata['elapsed_seconds']}s",
        flush=True,
    )
    return metadata


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE_INPUT)
    parser.add_argument("--source-sha256", default=SOURCE_SHA256)
    parser.add_argument("--expected-source-records", type=int, default=SOURCE_RECORDS)
    parser.add_argument("--controls", type=Path, default=CONTROL_INPUT)
    parser.add_argument("--controls-sha256", default=CONTROL_SHA256)
    parser.add_argument("--expected-controls", type=int, default=CONTROL_RECORDS)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=10_000)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    run_analyzer(
        source_path=args.source,
        source_sha256=args.source_sha256,
        expected_source_records=args.expected_source_records,
        control_path=args.controls,
        control_sha256=args.controls_sha256,
        expected_controls=args.expected_controls,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )


if __name__ == "__main__":
    main()
