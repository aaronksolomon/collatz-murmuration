#!/usr/bin/env python3
"""Sample full-D numerator small balls against translated target labels."""

from __future__ import annotations

import argparse
import bisect
import csv
import hashlib
import json
import math
import random
import resource
import signal
import statistics
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_adversarial_admissibility_deficit import gaps_from_bridge
from tools.probe_eis_adversarial_intervals import random_legal_bridge

SCHEMA_VERSION = 1
MASTER_SEED = 20260824
SAMPLES_PER_ROW = 4000
LABEL_COUNT = 32
CHECKPOINT_EVERY = 100
HEARTBEAT_SECONDS = 3.0
WALL_CEILING_SECONDS = 30 * 60
RSS_CEILING_BYTES = 4 * 1024**3


@dataclass(frozen=True)
class RowSpec:
    n: int
    u: int
    group: str
    genealogy: str

    @property
    def z(self) -> int:
        return self.n - self.u

    @property
    def determinant(self) -> int:
        return 2**self.n - 3**self.u

    @property
    def profiles(self) -> int:
        return math.comb(self.n, self.u) // self.n


ROWS = (
    RowSpec(65, 41, "discovery", "convergent-5"),
    RowSpec(149, 94, "discovery", "semiconvergent-6.1"),
    RowSpec(233, 147, "discovery", "semiconvergent-6.2"),
    RowSpec(317, 200, "discovery", "semiconvergent-6.3"),
    RowSpec(401, 253, "discovery", "semiconvergent-6.4"),
    RowSpec(485, 306, "discovery", "convergent-7"),
    RowSpec(1539, 971, "heldout", "semiconvergent-8.1"),
    RowSpec(2593, 1636, "heldout", "semiconvergent-8.2"),
)
DISCOVERY_ROWS = 6

PROFILE_FIELDS = (
    "schema_version",
    "row_index",
    "group",
    "n",
    "u",
    "sample_index",
    "word_hex",
    "word_sha256",
    "canonical_residue",
    "rooted_zero_minimum",
    "rooted_zero_rotation",
    "canonical_hits_json",
    "rooted_hits_json",
)


@dataclass(frozen=True)
class RadiusPanel:
    name: str
    radius: int


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    labels: Path
    rows: Path
    witnesses: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.profiles, self.labels, self.rows, self.witnesses, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredSignal:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ResourceStop(RuntimeError):
    """Raised after checkpointing when a declared resource ceiling is met."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        labels=prefix.with_name(prefix.name + "-labels.jsonl"),
        rows=prefix.with_name(prefix.name + "-rows.jsonl"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def validate_rows(rows: Sequence[RowSpec]) -> None:
    if not rows:
        raise ValueError("at least one row is required")
    for row in rows:
        if not (0 < row.z < row.u):
            raise ValueError("row must satisfy 0 < z < u")
        if math.gcd(row.n, row.u) != 1 or row.determinant <= 1:
            raise ValueError("row must be coprime with positive determinant")
        if row.profiles * row.n != math.comb(row.n, row.u):
            raise ArithmeticError("legal-profile count is not integral")


def derive_seed(master_seed: int, row: RowSpec, purpose: str) -> int:
    payload = f"EIS-smallball-01:{master_seed}:{row.n}:{row.u}:{purpose}".encode()
    return int.from_bytes(hashlib.sha256(payload).digest(), "big")


def target_labels(row: RowSpec, *, master_seed: int, count: int) -> tuple[int, ...]:
    if count < 2:
        raise ValueError("at least two labels are required")
    rng = random.Random(derive_seed(master_seed, row, "labels"))
    labels = [0]
    used = {0}
    while len(labels) < count:
        label = rng.randrange(row.determinant)
        if label not in used:
            used.add(label)
            labels.append(label)
    return tuple(labels)


def common_panels(row: RowSpec) -> tuple[RadiusPanel, ...]:
    panels = [RadiusPanel(f"fixed-k{k}", row.determinant >> k) for k in (4, 8, 12)]
    panels.extend(
        RadiusPanel(f"scaled-q{q}", row.determinant >> ((row.n + q - 1) // q))
        for q in (400, 200, 100, 50)
    )
    return tuple(panels)


def density_panels(row: RowSpec, *, rooted: bool) -> tuple[RadiusPanel, ...]:
    denominator = row.profiles * (row.n if rooted else 1)
    kind = "root" if rooted else "can"
    return tuple(RadiusPanel(f"density-{kind}-t{t}", (t * row.determinant) // denominator) for t in (1, 4))


def word_and_residue(bridge: Sequence[int], row: RowSpec) -> tuple[tuple[int, ...], int]:
    gaps = gaps_from_bridge(tuple(bridge), z=row.z)
    bits: list[int] = []
    residue = 0
    power_two = 1
    for gap in gaps:
        bits.append(1)
        residue = (3 * residue + power_two) % row.determinant
        power_two = (2 * power_two) % row.determinant
        for _ in range(gap):
            bits.append(0)
            power_two = (2 * power_two) % row.determinant
    if len(bits) != row.n or sum(bits) != row.u:
        raise ArithmeticError("bridge reconstruction changed row coordinates")
    return tuple(bits), residue


def rotation_residues(bits: Sequence[int], first_residue: int, determinant: int) -> tuple[int, ...]:
    residue = first_residue
    values = []
    for bit in bits:
        values.append(residue)
        doubled = residue * (3 if bit else 1)
        if doubled & 1:
            doubled += determinant
        residue = (doubled // 2) % determinant
    if residue != first_residue:
        raise ArithmeticError("rotation residues did not close")
    return tuple(values)


def word_hex(bits: Sequence[int]) -> str:
    width = (len(bits) + 3) // 4
    return format(int("".join(str(bit) for bit in bits), 2), f"0{width}x")


def centered_distance(residue: int, label: int, determinant: int) -> int:
    delta = (residue - label) % determinant
    return min(delta, determinant - delta)


def circular_count(sorted_residues: Sequence[int], label: int, radius: int, determinant: int) -> int:
    if radius < 0:
        raise ValueError("radius must be nonnegative")
    if 2 * radius + 1 >= determinant:
        return len(sorted_residues)
    low, high = label - radius, label + radius
    if low >= 0 and high < determinant:
        return bisect.bisect_right(sorted_residues, high) - bisect.bisect_left(sorted_residues, low)
    if low < 0:
        return bisect.bisect_right(sorted_residues, high) + len(sorted_residues) - bisect.bisect_left(
            sorted_residues, low + determinant
        )
    return len(sorted_residues) - bisect.bisect_left(sorted_residues, low) + bisect.bisect_right(
        sorted_residues, high - determinant
    )


def nearest_root(
    sorted_roots: Sequence[tuple[int, int]], label: int, determinant: int
) -> tuple[int, int, int]:
    insertion = bisect.bisect_left(sorted_roots, (label, -1))
    candidates = (sorted_roots[insertion % len(sorted_roots)], sorted_roots[(insertion - 1) % len(sorted_roots)])
    residue, rotation = min(
        candidates,
        key=lambda item: (centered_distance(item[0], label, determinant), item[0], item[1]),
    )
    return centered_distance(residue, label, determinant), residue, rotation


def wilson_interval(successes: int, total: int) -> tuple[float, float]:
    if total <= 0 or not 0 <= successes <= total:
        raise ValueError("invalid Wilson counts")
    z_score = 1.959963984540054
    proportion = successes / total
    factor = z_score**2 / total
    center = (proportion + factor / 2) / (1 + factor)
    radius = z_score * math.sqrt(proportion * (1 - proportion) / total + factor / (4 * total)) / (
        1 + factor
    )
    return center - radius, center + radius


def metric_record(
    counts: Sequence[int], *, samples: int, metric: str, sum_squares: Sequence[int] | None = None
) -> dict[str, object]:
    zero = counts[0]
    controls = tuple(counts[1:])
    median = int(statistics.median(controls))
    deviation = abs(zero - median)
    tail = 1 + sum(abs(value - median) >= deviation for value in controls)
    record: dict[str, object] = {
        "zero": zero,
        "control_median": median,
        "control_minimum": min(controls),
        "control_maximum": max(controls),
        "zero_rank_low": 1 + sum(value < zero for value in controls),
        "zero_rank_high": 1 + sum(value <= zero for value in controls),
        "p_mc_numerator": tail,
        "p_mc_denominator": len(counts),
        "resolvable": median >= 20,
        "direction": "low" if 2 * zero <= median else "high" if zero >= 2 * median else "none",
    }
    if metric in {"canonical", "rooted_any"}:
        low, high = wilson_interval(zero, samples)
        record.update({"zero_rate": zero / samples, "zero_wilson_low": low, "zero_wilson_high": high})
    else:
        if sum_squares is None:
            raise ValueError("rooted-count metric requires sum squares")
        mean = zero / samples
        variance = max(0.0, (sum_squares[0] - zero * zero / samples) / (samples - 1)) if samples > 1 else 0.0
        record.update({"zero_mean_per_profile": mean, "zero_standard_error": math.sqrt(variance / samples)})
    return record


def discovery_triggers(row_records: Sequence[dict[str, object]]) -> list[dict[str, object]]:
    triggers = []
    if len(row_records) < 3:
        return triggers
    panel_names = tuple(row_records[0]["common_panel_names"])
    for panel in panel_names:
        for metric in ("canonical", "rooted_count", "rooted_any"):
            for direction in ("low", "high"):
                run: list[dict[str, object]] = []
                for row in row_records:
                    cell = row["metrics"][panel][metric]
                    qualifies = (
                        cell["resolvable"]
                        and cell["p_mc_numerator"] == 1
                        and cell["direction"] == direction
                    )
                    run = [*run, row] if qualifies else []
                    if len(run) >= 3:
                        triggers.append(
                            {
                                "panel": panel,
                                "metric": metric,
                                "direction": direction,
                                "rows": [[item["n"], item["u"]] for item in run[-3:]],
                            }
                        )
                        break
    return triggers


def max_rss_bytes() -> int:
    value = int(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
    return value if sys.platform == "darwin" else value * 1024


def append_json(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()


def write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def summary_text(state: dict[str, object]) -> str:
    return "\n".join(
        [
            "# EIS Full-D Small Balls 01 — Operational Manifest",
            "",
            f"Status: {state['status']}",
            "",
            f"- termination: `{state.get('termination')}`",
            f"- rows completed: `{state['rows_completed']}`/`{state['rows_scheduled']}`",
            f"- profiles accepted: `{state['profiles_accepted']}`",
            f"- rooted residues evaluated: `{state['rooted_residues']}`",
            f"- discovery trigger: `{state.get('discovery_trigger')}`",
            f"- maximum RSS bytes: `{state.get('max_rss_bytes')}`",
            f"- output prefix: `{state['output_prefix']}`",
            f"- log: `{state['log_path']}`",
            f"- session: `{state['session_name']}`",
            f"- command: `{state['command']}`",
            "",
            "## Artifacts",
            "",
            f"- accepted profiles: `{state['output_prefix']}-profiles.csv`",
            f"- labels and radii: `{state['output_prefix']}-labels.jsonl`",
            f"- row summaries: `{state['output_prefix']}-rows.jsonl`",
            f"- nearest witnesses: `{state['output_prefix']}-witnesses.jsonl`",
            f"- events: `{state['output_prefix']}-events.jsonl`",
            f"- checkpoint: `{state['output_prefix']}-checkpoint.json`",
            "- status check while active: `screen -ls` and tail the recorded log",
            "",
            "Profiles are independent exact-uniform legal samples; roots within one profile are dependent.",
            "No sampled zero absence is a full-population exclusion.",
            "",
        ]
    )


def checkpoint(state: dict[str, object], paths: OutputPaths, handles: Iterable[TextIO] = ()) -> None:
    for handle in handles:
        handle.flush()
    state["updated_unix"] = time.time()
    state["max_rss_bytes"] = max_rss_bytes()
    write_json_atomic(paths.checkpoint, state)
    paths.summary.write_text(summary_text(state), encoding="utf-8")


def _empty_matrix(rows: int, columns: int) -> list[list[int]]:
    return [[0] * columns for _ in range(rows)]


def _flatten(matrix: Sequence[Sequence[int]]) -> str:
    return json.dumps([value for row in matrix for value in row], separators=(",", ":"))


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    rows: tuple[RowSpec, ...],
    discovery_rows: int,
    output_prefix: Path,
    samples_per_row: int,
    label_count: int,
    checkpoint_every: int,
    heartbeat_seconds: float,
    seed: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    validate_rows(rows)
    if not 1 <= discovery_rows <= len(rows):
        raise ValueError("invalid discovery-row count")
    if samples_per_row < 1 or label_count < 2 or checkpoint_every < 1 or heartbeat_seconds <= 0:
        raise ValueError("invalid probe budget")
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    existing = [path for path in paths.all_paths() if path.exists() or path.with_suffix(path.suffix + ".tmp").exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing artifacts: {existing}")
    for path in paths.streams():
        path.touch()

    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "termination": None,
        "rows": [asdict(row) for row in rows],
        "rows_scheduled": len(rows),
        "rows_completed": 0,
        "profiles_accepted": 0,
        "rooted_residues": 0,
        "discovery_trigger": None,
        "trigger_records": [],
        "current": None,
        "samples_per_row": samples_per_row,
        "label_count": label_count,
        "seed": seed,
        "output_prefix": str(output_prefix),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    started_monotonic = time.monotonic()
    last_heartbeat = started_monotonic
    deferred = DeferredSignal()
    old_handlers = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    discovery_records: list[dict[str, object]] = []
    try:
        with (
            paths.profiles.open("a", newline="", encoding="utf-8") as profile_handle,
            paths.labels.open("a", encoding="utf-8") as label_handle,
            paths.rows.open("a", encoding="utf-8") as row_handle,
            paths.witnesses.open("a", encoding="utf-8") as witness_handle,
            paths.events.open("a", encoding="utf-8") as event_handle,
        ):
            handles = (profile_handle, label_handle, row_handle, witness_handle, event_handle)
            profile_writer = csv.DictWriter(profile_handle, fieldnames=PROFILE_FIELDS)
            profile_writer.writeheader()
            append_json(event_handle, {"event": "started", "time": time.time(), "rows": state["rows"]})
            checkpoint(state, paths, handles)

            def service(*, force: bool = False) -> None:
                nonlocal last_heartbeat
                now = time.monotonic()
                if force or now - last_heartbeat >= heartbeat_seconds:
                    print(
                        f"[heartbeat] current={state['current']} profiles={state['profiles_accepted']} "
                        f"roots={state['rooted_residues']} rss={max_rss_bytes()}",
                        file=out,
                        flush=True,
                    )
                    last_heartbeat = now
                if deferred.signal_name:
                    state["status"] = "stopped"
                    state["termination"] = f"signal_{deferred.signal_name}"
                    checkpoint(state, paths, handles)
                    raise ResourceStop(str(state["termination"]))
                if now - started_monotonic >= WALL_CEILING_SECONDS:
                    state["status"] = "stopped"
                    state["termination"] = "wall_ceiling"
                    checkpoint(state, paths, handles)
                    raise ResourceStop("wall ceiling")
                if max_rss_bytes() >= RSS_CEILING_BYTES:
                    state["status"] = "stopped"
                    state["termination"] = "rss_ceiling"
                    checkpoint(state, paths, handles)
                    raise ResourceStop("RSS ceiling")

            for row_index, row in enumerate(rows, start=1):
                if row_index == discovery_rows + 1:
                    triggers = discovery_triggers(discovery_records)
                    state["trigger_records"] = triggers
                    state["discovery_trigger"] = bool(triggers)
                    checkpoint(state, paths, handles)
                    if not triggers:
                        state["status"] = "complete"
                        state["termination"] = "discovery_target_indistinguishable"
                        break
                row_started = time.monotonic()
                determinant = row.determinant
                labels = target_labels(row, master_seed=seed, count=label_count)
                common = common_panels(row)
                canonical_panels = (*common, *density_panels(row, rooted=False))
                rooted_panels = (*common, *density_panels(row, rooted=True))
                append_json(
                    label_handle,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "row_index": row_index,
                        **asdict(row),
                        "z": row.z,
                        "D": determinant,
                        "N": row.profiles,
                        "epsilon": row.n - row.u * math.log2(3),
                        "labels": labels,
                        "canonical_panels": [asdict(panel) for panel in canonical_panels],
                        "rooted_panels": [asdict(panel) for panel in rooted_panels],
                    },
                )
                can_counts = _empty_matrix(len(canonical_panels), label_count)
                root_counts = _empty_matrix(len(rooted_panels), label_count)
                root_any = _empty_matrix(len(rooted_panels), label_count)
                root_sumsq = _empty_matrix(len(rooted_panels), label_count)
                nearest_can: list[int | None] = [None] * label_count
                nearest_root_distances: list[int | None] = [None] * label_count
                rng = random.Random(derive_seed(seed, row, "profiles"))
                state["current"] = {"row_index": row_index, "n": row.n, "u": row.u, "sample": 0}
                for sample_index in range(1, samples_per_row + 1):
                    service()
                    bridge = random_legal_bridge(row.u, row.z, rng)
                    bits, canonical_residue = word_and_residue(bridge, row)
                    roots = rotation_residues(bits, canonical_residue, determinant)
                    sorted_roots = tuple(sorted((residue, rotation) for rotation, residue in enumerate(roots)))
                    sorted_residues = tuple(item[0] for item in sorted_roots)
                    packed_word = word_hex(bits)
                    digest = hashlib.sha256(packed_word.encode()).hexdigest()

                    can_sample = _empty_matrix(len(canonical_panels), label_count)
                    root_sample = _empty_matrix(len(rooted_panels), label_count)
                    for label_index, label in enumerate(labels):
                        can_distance = centered_distance(canonical_residue, label, determinant)
                        if nearest_can[label_index] is None or can_distance < nearest_can[label_index]:
                            nearest_can[label_index] = can_distance
                            append_json(
                                witness_handle,
                                {
                                    "schema_version": SCHEMA_VERSION,
                                    "kind": "canonical_nearest_improvement",
                                    "row_index": row_index,
                                    "n": row.n,
                                    "u": row.u,
                                    "sample_index": sample_index,
                                    "label_index": label_index,
                                    "label": label,
                                    "distance": can_distance,
                                    "residue": canonical_residue,
                                    "rotation": 0,
                                    "word_hex": packed_word,
                                },
                            )
                        root_distance, root_residue, root_rotation = nearest_root(sorted_roots, label, determinant)
                        if (
                            nearest_root_distances[label_index] is None
                            or root_distance < nearest_root_distances[label_index]
                        ):
                            nearest_root_distances[label_index] = root_distance
                            append_json(
                                witness_handle,
                                {
                                    "schema_version": SCHEMA_VERSION,
                                    "kind": "rooted_nearest_improvement",
                                    "row_index": row_index,
                                    "n": row.n,
                                    "u": row.u,
                                    "sample_index": sample_index,
                                    "label_index": label_index,
                                    "label": label,
                                    "distance": root_distance,
                                    "residue": root_residue,
                                    "rotation": root_rotation,
                                    "word_hex": packed_word,
                                },
                            )
                        for panel_index, panel in enumerate(canonical_panels):
                            hit = int(can_distance <= panel.radius)
                            can_sample[panel_index][label_index] = hit
                            can_counts[panel_index][label_index] += hit
                        for panel_index, panel in enumerate(rooted_panels):
                            hits = circular_count(sorted_residues, label, panel.radius, determinant)
                            root_sample[panel_index][label_index] = hits
                            root_counts[panel_index][label_index] += hits
                            root_any[panel_index][label_index] += int(hits > 0)
                            root_sumsq[panel_index][label_index] += hits * hits

                    zero_distance, _, zero_rotation = nearest_root(sorted_roots, 0, determinant)
                    profile_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "row_index": row_index,
                            "group": row.group,
                            "n": row.n,
                            "u": row.u,
                            "sample_index": sample_index,
                            "word_hex": packed_word,
                            "word_sha256": digest,
                            "canonical_residue": canonical_residue,
                            "rooted_zero_minimum": zero_distance,
                            "rooted_zero_rotation": zero_rotation,
                            "canonical_hits_json": _flatten(can_sample),
                            "rooted_hits_json": _flatten(root_sample),
                        }
                    )
                    state["profiles_accepted"] = int(state["profiles_accepted"]) + 1
                    state["rooted_residues"] = int(state["rooted_residues"]) + row.n
                    state["current"] = {
                        "row_index": row_index,
                        "n": row.n,
                        "u": row.u,
                        "sample": sample_index,
                        "canonical_counts": can_counts,
                        "rooted_counts": root_counts,
                        "rooted_any": root_any,
                    }
                    if sample_index % checkpoint_every == 0:
                        checkpoint(state, paths, handles)
                    service()

                metrics: dict[str, dict[str, dict[str, object]]] = {}
                for panel_index, panel in enumerate(canonical_panels):
                    metrics.setdefault(panel.name, {})["canonical"] = metric_record(
                        can_counts[panel_index], samples=samples_per_row, metric="canonical"
                    )
                for panel_index, panel in enumerate(rooted_panels):
                    metrics.setdefault(panel.name, {})["rooted_count"] = metric_record(
                        root_counts[panel_index],
                        samples=samples_per_row,
                        metric="rooted_count",
                        sum_squares=root_sumsq[panel_index],
                    )
                    metrics[panel.name]["rooted_any"] = metric_record(
                        root_any[panel_index], samples=samples_per_row, metric="rooted_any"
                    )
                row_record: dict[str, object] = {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    **asdict(row),
                    "z": row.z,
                    "D": determinant,
                    "N": row.profiles,
                    "samples": samples_per_row,
                    "common_panel_names": [panel.name for panel in common],
                    "canonical_panel_names": [panel.name for panel in canonical_panels],
                    "rooted_panel_names": [panel.name for panel in rooted_panels],
                    "canonical_counts": can_counts,
                    "rooted_counts": root_counts,
                    "rooted_any": root_any,
                    "rooted_sum_squares": root_sumsq,
                    "metrics": metrics,
                    "nearest_canonical": nearest_can,
                    "nearest_rooted": nearest_root_distances,
                    "elapsed_seconds": time.monotonic() - row_started,
                }
                append_json(row_handle, row_record)
                append_json(event_handle, {"event": "row_complete", "time": time.time(), **row_record})
                state["rows_completed"] = int(state["rows_completed"]) + 1
                state["current"] = {"row_index": row_index, "mode": "complete"}
                if row_index <= discovery_rows:
                    discovery_records.append(row_record)
                checkpoint(state, paths, handles)
                print(
                    f"[row-complete] row={row_index}/{len(rows)} group={row.group} n={row.n} u={row.u} "
                    f"profiles={samples_per_row} roots={samples_per_row * row.n} "
                    f"zero_can_k8={can_counts[1][0]} zero_any_k8={root_any[1][0]} "
                    f"elapsed={row_record['elapsed_seconds']:.3f}s",
                    file=out,
                    flush=True,
                )

            if state["status"] == "running":
                if len(rows) == discovery_rows:
                    state["discovery_trigger"] = bool(discovery_triggers(discovery_records))
                    state["trigger_records"] = discovery_triggers(discovery_records)
                state["status"] = "complete"
                state["termination"] = (
                    "heldout_complete" if state["discovery_trigger"] else "full_scheduled_panel_complete"
                )
            state["current"] = None
            state["completed_unix"] = time.time()
            append_json(
                event_handle,
                {"event": "complete", "time": state["completed_unix"], "termination": state["termination"]},
            )
            checkpoint(state, paths, handles)
            print(
                f"[complete] termination={state['termination']} rows={state['rows_completed']} "
                f"profiles={state['profiles_accepted']} roots={state['rooted_residues']} "
                f"trigger={state['discovery_trigger']}",
                file=out,
                flush=True,
            )
    except ResourceStop:
        print(
            f"[stopped] termination={state['termination']} rows={state['rows_completed']} "
            f"profiles={state['profiles_accepted']}",
            file=out,
            flush=True,
        )
    except BaseException as error:
        state["status"] = "failed"
        state["termination"] = "correctness_failure"
        state["error"] = f"{type(error).__name__}: {error}"
        checkpoint(state, paths)
        raise
    finally:
        for signum, handler in old_handlers.items():
            signal.signal(signum, handler)
    return state


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--samples-per-row", type=int, default=SAMPLES_PER_ROW)
    parser.add_argument("--label-count", type=int, default=LABEL_COUNT)
    parser.add_argument("--checkpoint-every", type=int, default=CHECKPOINT_EVERY)
    parser.add_argument("--heartbeat-seconds", type=float, default=HEARTBEAT_SECONDS)
    parser.add_argument("--seed", type=int, default=MASTER_SEED)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", required=True)
    args = parser.parse_args()
    run_probe(
        rows=ROWS,
        discovery_rows=DISCOVERY_ROWS,
        output_prefix=args.output_prefix,
        samples_per_row=args.samples_per_row,
        label_count=args.label_count,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        seed=args.seed,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
    )


if __name__ == "__main__":
    main()
