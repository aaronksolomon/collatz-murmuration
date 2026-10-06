#!/usr/bin/env python3
"""Scale-safe exact TFT-R5 audit for the larger prime comparison row."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import os
import resource
import shlex
import shutil
import signal
import sys
import time
from array import array
from collections import deque
from collections.abc import Callable
from contextlib import ExitStack
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import ideal_from_bridge, inverse_knight_unit
from tools.probe_ia142_ar0a import RowSpec
from tools.probe_ia142_ed1 import _profile_from_bridge
from tools.probe_ia142_nd0 import positive_cell_mass
from tools.probe_tft1_edge import TargetSpec, edge_fields, edge_rejects, frobenius_cells
from tools.probe_ut_charged_bridge import legal_bridges

SCHEMA_VERSION = "tft-t1e2-v1"
PRODUCTION_ROW = RowSpec(27, 14, 13, 129_434_759, 742_900)
PRODUCTION_TARGETS = (
    TargetSpec("zero", "primary_missing", 0, 0),
    TargetSpec("gap_alias", "matched_missing", 129_434_583, 0),
    TargetSpec("occupied_left", "occupied_control", 129_434_582, 1),
    TargetSpec("anchor", "occupied_control", 1, 1),
)
PINNED_PROFILES = Path("working_data/endpoint-image-tractability/IA14.2-fs3a-01-profiles.csv")
PINNED_ROWS = Path("working_data/endpoint-image-tractability/IA14.2-fs3a-01-rows.csv")
EXPECTED_PROFILE_HASH = "369f4715c58a6981904cc5765a7d28b9a4f07af7f726f46fe712009fee9fb636"
EXPECTED_ROW_HASH = "3e57c9459477ac167ce61c00060748b258edce7a8321dddfe29c4641978cd9ee"

PROFILE_FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "denominator",
    "profile_index",
    "ideal_mask",
    "ideal_size",
    "positive_mass",
    "flat_endpoint",
    "pinned_endpoint",
)
EDGE_BASE_FIELDS = (
    "schema_version",
    "edge_index",
    "lower_profile_index",
    "upper_profile_index",
    "lower_mask",
    "upper_mask",
    "cell_index",
    "cell_label",
    "cell_mass",
    "lower_mass",
    "upper_mass",
)
VERTEX_FIELDS = (
    "schema_version",
    "target_label",
    "target",
    "target_phase",
    "profile_index",
    "ideal_mask",
    "ideal_size",
    "positive_mass",
    "flat_endpoint",
    "incident_edges",
    "rejecting_edges",
    "minimum_rejecting_cell_mass",
    "minimum_rejecting_margin",
    "target_bearing",
    "uncovered",
)
TARGET_FIELDS = (
    "schema_version",
    "target_label",
    "target_role",
    "target",
    "target_phase",
    "expected_multiplicity",
    "observed_multiplicity",
    "vertices",
    "edges",
    "rejecting_edges",
    "uncovered_vertices",
    "target_bearing_vertices",
    "minimum_incident_edges",
    "maximum_incident_edges",
    "minimum_rejecting_incident_edges",
    "maximum_rejecting_incident_edges",
    "maximum_matching_size",
    "minimum_edge_cover_size",
    "local_disposition",
)
COVER_FIELDS = (
    "schema_version",
    "target_label",
    "cover_index",
    "edge_index",
    "left_profile_index",
    "right_profile_index",
    "cell_label",
)
UINT32_MAX = 2**32 - 1
UINT64_MAX = 2**64 - 1


@dataclass(frozen=True)
class OutputPaths:
    profiles: Path
    edges: Path
    vertices: Path
    targets: Path
    covers: Path
    witnesses: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.profiles,
            self.edges,
            self.vertices,
            self.targets,
            self.covers,
            self.witnesses,
            self.events,
            self.failures,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredStop:
    signal_name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.signal_name is None:
            self.signal_name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """A signal interrupted the exact audit."""


class ResourceStopped(RuntimeError):
    """A preregistered wall, memory, or output ceiling stopped the audit."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profiles=prefix.with_name(prefix.name + "-profiles.csv"),
        edges=prefix.with_name(prefix.name + "-edges.csv"),
        vertices=prefix.with_name(prefix.name + "-vertices.csv"),
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        covers=prefix.with_name(prefix.name + "-covers.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while chunk := handle.read(1024 * 1024):
            digest.update(chunk)
    return digest.hexdigest()


def _write_atomic(path: Path, value: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = value if isinstance(value, str) else json.dumps(value, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _flush(handles: tuple[TextIO, ...]) -> None:
    for handle in handles:
        handle.flush()
        os.fsync(handle.fileno())


def _jsonl(handle: TextIO, record: dict[str, object], *, durable: bool = False) -> None:
    handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
    if durable:
        _flush((handle,))


def _is_prime(value: int) -> bool:
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 2
    return True


def _rss_bytes() -> int:
    maximum = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return maximum if sys.platform == "darwin" else maximum * 1024


def _mask_labels(mask: int, cells: tuple[int, ...]) -> list[int]:
    return [label for bit, label in enumerate(cells) if mask & (1 << bit)]


def _load_row_gate(path: Path, spec: RowSpec) -> int:
    matches: list[dict[str, str]] = []
    with path.open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            if (int(record["n"]), int(record["u"]), int(record["z"]), int(record["denominator"])) == (
                spec.n,
                spec.u,
                spec.z,
                spec.denominator,
            ):
                matches.append(record)
    if len(matches) != 1:
        raise ArithmeticError("pinned row summary has the wrong row identity")
    row = matches[0]
    if (
        int(row["expected_profiles"]) != spec.expected_profiles
        or int(row["profiles"]) != spec.expected_profiles
        or int(row["distinct_targets"]) != spec.expected_profiles
        or int(row["zero_hits"]) != 0
    ):
        raise ArithmeticError("pinned row summary failed its population or image gate")
    return int(row["row_index"])


def _load_pinned_endpoints(
    path: Path,
    spec: RowSpec,
    row_index: int,
    progress: Callable[..., None],
) -> array:
    endpoints = array("I", [UINT32_MAX]) * (spec.expected_profiles + 1)
    accepted = 0
    with path.open(newline="", encoding="utf-8") as handle:
        for source_rows, record in enumerate(csv.DictReader(handle), start=1):
            if int(record["row_index"]) != row_index:
                progress("pinned_profiles", source_rows, None)
                continue
            if (int(record["n"]), int(record["u"]), int(record["z"]), int(record["denominator"])) != (
                spec.n,
                spec.u,
                spec.z,
                spec.denominator,
            ):
                raise ArithmeticError("pinned profile row identity disagrees with its row index")
            index = int(record["profile_index"])
            if not 1 <= index <= spec.expected_profiles or endpoints[index] != UINT32_MAX:
                raise ArithmeticError("pinned profile index is duplicated or out of range")
            endpoints[index] = int(record["flat_endpoint"])
            accepted += 1
            progress("pinned_profiles", source_rows, None)
    if accepted != spec.expected_profiles or UINT32_MAX in endpoints[1:]:
        raise ArithmeticError("pinned profile stream has the wrong row population")
    return endpoints


def _audit_gap_and_targets(
    endpoints: array,
    spec: RowSpec,
    targets: tuple[TargetSpec, ...],
    expected_gap_length: int,
) -> tuple[int, int]:
    occupied = sorted(endpoints[1:])
    if len(set(occupied)) != spec.expected_profiles or 0 in occupied:
        raise ArithmeticError("pinned endpoint image is not injective or contains zero")
    left, right = occupied[-1], occupied[0]
    gap_length = (right - left - 1) % spec.denominator
    if right != 1 or gap_length != expected_gap_length:
        raise ArithmeticError("pinned zero-containing gap disagrees with preregistration")
    expected_values = (0, (left + 1) % spec.denominator, left, right)
    if tuple(target.value for target in targets) != expected_values:
        raise ArithmeticError("declared targets are not the preregistered zero-gap quartet")
    occupied_set = set(occupied)
    multiplicities = tuple(int(value in occupied_set) for value in expected_values)
    if multiplicities != tuple(target.expected_multiplicity for target in targets):
        raise ArithmeticError("pinned target multiplicities disagree")
    return left, right


def _edge_record_values(
    record: dict[str, str],
    target: TargetSpec,
) -> tuple[int, int, int, int]:
    return (
        int(record["lower_profile_index"]),
        int(record["upper_profile_index"]),
        int(record["cell_label"]),
        int(record[f"{target.label}_reject"]),
    )


def _maximum_matching(  # noqa: C901
    *,
    edge_path: Path,
    target: TargetSpec,
    sizes: array,
    vertex_count: int,
    progress: Callable[..., None],
) -> tuple[int, array, array]:
    sys.setrecursionlimit(max(sys.getrecursionlimit(), 10_000))
    adjacency: list[array | None] = [None] * (vertex_count + 1)
    left_vertices: list[int] = []
    with edge_path.open(newline="", encoding="utf-8") as handle:
        for count, record in enumerate(csv.DictReader(handle), start=1):
            lower, upper, _, reject = _edge_record_values(record, target)
            if reject:
                left, right = (lower, upper) if sizes[lower] % 2 == 0 else (upper, lower)
                if adjacency[left] is None:
                    adjacency[left] = array("I")
                    left_vertices.append(left)
                adjacency[left].append(right)
            progress(f"matching_graph_{target.label}", count, None)

    pair_left = array("i", [-1]) * (vertex_count + 1)
    pair_right = array("i", [-1]) * (vertex_count + 1)
    distance = array("i", [-1]) * (vertex_count + 1)

    def breadth_first() -> bool:
        queue: deque[int] = deque()
        found = False
        for left in left_vertices:
            if pair_left[left] < 0:
                distance[left] = 0
                queue.append(left)
            else:
                distance[left] = -1
        while queue:
            left = queue.popleft()
            neighbors = adjacency[left]
            assert neighbors is not None
            for right in neighbors:
                mate = pair_right[right]
                if mate < 0:
                    found = True
                elif distance[mate] < 0:
                    distance[mate] = distance[left] + 1
                    queue.append(mate)
        return found

    def depth_first(left: int) -> bool:
        neighbors = adjacency[left]
        assert neighbors is not None
        for right in neighbors:
            mate = pair_right[right]
            if mate < 0 or (distance[mate] == distance[left] + 1 and depth_first(mate)):
                pair_left[left] = right
                pair_right[right] = left
                return True
        distance[left] = -1
        return False

    matching = 0
    phase = 0
    while breadth_first():
        phase += 1
        for left in left_vertices:
            if pair_left[left] < 0 and depth_first(left):
                matching += 1
        progress(f"matching_search_{target.label}", matching, vertex_count // 2, force=True)
    return matching, pair_left, pair_right


def _write_minimum_cover(  # noqa: C901
    *,
    edge_path: Path,
    target: TargetSpec,
    sizes: array,
    vertex_count: int,
    matching: int,
    pair_left: array,
    writer: csv.DictWriter,
    progress: Callable[..., None],
) -> int:
    covered = bytearray(vertex_count + 1)
    for left in range(1, vertex_count + 1):
        right = pair_left[left]
        if right >= 0:
            covered[left] = 1
            covered[right] = 1
    cover_count = 0
    with edge_path.open(newline="", encoding="utf-8") as handle:
        for count, record in enumerate(csv.DictReader(handle), start=1):
            lower, upper, label, reject = _edge_record_values(record, target)
            if not reject:
                progress(f"cover_{target.label}", count, None)
                continue
            left, right = (lower, upper) if sizes[lower] % 2 == 0 else (upper, lower)
            matching_edge = pair_left[left] == right
            uncovered_lower = not covered[lower]
            uncovered_upper = not covered[upper]
            if matching_edge or uncovered_lower or uncovered_upper:
                if not matching_edge and uncovered_lower and uncovered_upper:
                    raise ArithmeticError("maximum matching left an augmenting one-edge path")
                cover_count += 1
                writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "target_label": target.label,
                        "cover_index": cover_count,
                        "edge_index": int(record["edge_index"]),
                        "left_profile_index": lower,
                        "right_profile_index": upper,
                        "cell_label": label,
                    }
                )
                covered[lower] = 1
                covered[upper] = 1
            progress(f"cover_{target.label}", count, None)
    if 0 in covered[1:] or cover_count != vertex_count - matching:
        raise ArithmeticError("derived minimum edge cover failed coverage or size audit")
    return cover_count


def _summary_text(state: dict[str, object], paths: OutputPaths, command: str) -> str:
    target_summaries = state["target_summaries"]
    assert isinstance(target_summaries, list)
    lines = [
        "# TFT-1E Larger Prime-Row Audit 02 — Operational Manifest",
        "",
        f"Status: {state['status']}",
        "",
        f"Disposition: `{state['panel_disposition']}`",
        "",
        f"Command: `{command}`",
        "",
        f"Row: `(n,u,z,D)=({state['n']},{state['u']},{state['z']},{state['denominator']})`",
        "",
        f"Profiles: {state['profiles']}; cells: {state['cells']}; Hasse edges: {state['edges']}.",
        "",
        "## Target Counters",
        "",
        "| Target | Residue | Rejecting edges | Uncovered vertices | Minimum edge cover |",
        "|---|---:|---:|---:|---:|",
    ]
    for item in target_summaries:
        assert isinstance(item, dict)
        cover = item["minimum_edge_cover_size"]
        lines.append(
            f"| `{item['target_label']}` | {item['target']} | {item['rejecting_edges']} | "
            f"{item['uncovered_vertices']} | {cover if cover != '' else 'n/a'} |"
        )
    lines.extend(
        [
            "",
            "## Artifacts",
            "",
            *[f"- `{path}`" for path in paths.all_paths() if path != paths.summary],
            "",
            "Scope: exact finite TFT-R5 audit on the declared larger prime row only.",
            "",
        ]
    )
    return "\n".join(lines)


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    spec: RowSpec,
    targets: tuple[TargetSpec, ...],
    pinned_profiles_path: Path,
    pinned_rows_path: Path,
    output_prefix: Path,
    expected_profile_hash: str | None,
    expected_row_hash: str | None,
    expected_cells: int,
    expected_gap_length: int,
    checkpoint_interval: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    memory_gib: float,
    output_gib: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
    deferred_stop: DeferredStop | None = None,
) -> dict[str, object]:
    if len(targets) != 4 or len({target.label for target in targets}) != 4:
        raise ValueError("the comparison requires four uniquely labelled targets")
    if not _is_prime(spec.denominator):
        raise ArithmeticError("the declared determinant is not prime")
    if expected_profile_hash and sha256_file(pinned_profiles_path) != expected_profile_hash:
        raise ArithmeticError("pinned profile hash mismatch")
    if expected_row_hash and sha256_file(pinned_rows_path) != expected_row_hash:
        raise ArithmeticError("pinned row hash mismatch")
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite probe outputs: {existing}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    start = time.monotonic()
    last_report = start
    opened: list[TextIO] = []
    counters: dict[str, object] = {"status": "running", "stage": "initializing", "accepted": 0}

    def progress(stage: str, accepted: int, total: int | None = None, *, force: bool = False) -> None:
        nonlocal last_report
        now = time.monotonic()
        counters.update({"stage": stage, "accepted": accepted, "total": total})
        if deferred_stop is not None and deferred_stop.signal_name is not None:
            raise ProbeStopped(f"received {deferred_stop.signal_name}")
        if now - start > wall_seconds:
            raise ResourceStopped("wall ceiling reached")
        due = force or accepted % checkpoint_interval == 0 or now - last_report >= heartbeat_seconds
        if not due:
            return
        _flush(tuple(opened))
        rss = _rss_bytes()
        output_bytes = sum(path.stat().st_size for path in paths.streams() if path.exists())
        free_bytes = shutil.disk_usage(output_prefix.parent).free
        counters.update(
            {
                "elapsed_seconds": round(now - start, 6),
                "rss_bytes": rss,
                "output_bytes": output_bytes,
                "free_bytes": free_bytes,
            }
        )
        _write_atomic(paths.checkpoint, counters)
        total_text = "?" if total is None else str(total)
        print(
            f"[heartbeat] stage={stage} accepted={accepted}/{total_text} "
            f"elapsed={now - start:.1f}s rss_gib={rss / 2**30:.2f} output_gib={output_bytes / 2**30:.2f}",
            file=out,
            flush=True,
        )
        last_report = now
        if rss > memory_gib * 2**30:
            raise ResourceStopped("memory ceiling reached")
        if output_bytes > output_gib * 2**30 or free_bytes < 2**30:
            raise ResourceStopped("output or free-space ceiling reached")

    with ExitStack() as stack:
        handles = {path: stack.enter_context(path.open("x", newline="", encoding="utf-8")) for path in paths.streams()}
        opened.extend(handles.values())
        writers = {
            "profiles": csv.DictWriter(handles[paths.profiles], fieldnames=PROFILE_FIELDS),
            "edges": csv.DictWriter(handles[paths.edges], fieldnames=edge_fields(targets)),
            "vertices": csv.DictWriter(handles[paths.vertices], fieldnames=VERTEX_FIELDS),
            "targets": csv.DictWriter(handles[paths.targets], fieldnames=TARGET_FIELDS),
            "covers": csv.DictWriter(handles[paths.covers], fieldnames=COVER_FIELDS),
        }
        for writer in writers.values():
            writer.writeheader()
        _jsonl(
            handles[paths.events],
            {
                "event": "start",
                "schema_version": SCHEMA_VERSION,
                "command": command,
                "session_name": session_name,
                "log_path": str(log_path),
                "spec": asdict(spec),
                "targets": [asdict(target) for target in targets],
                "input_hashes": {
                    str(pinned_profiles_path): sha256_file(pinned_profiles_path),
                    str(pinned_rows_path): sha256_file(pinned_rows_path),
                },
            },
            durable=True,
        )
        row_index = _load_row_gate(pinned_rows_path, spec)
        pinned_endpoints = _load_pinned_endpoints(pinned_profiles_path, spec, row_index, progress)
        gap_left, gap_right = _audit_gap_and_targets(pinned_endpoints, spec, targets, expected_gap_length)
        progress("pinned_inputs", spec.expected_profiles, spec.expected_profiles, force=True)

        cells = frobenius_cells(spec.u, spec.z)
        if len(cells) != expected_cells or len(cells) != (spec.u - 1) * (spec.z - 1) // 2:
            raise ArithmeticError("Frobenius-cell population failed")
        bit_values = tuple(1 << index for index in range(len(cells)))
        cell_indexes = {label: index for index, label in enumerate(cells)}
        cell_masses = tuple(positive_cell_mass(label, u=spec.u, z=spec.z) for label in cells)
        alpha = inverse_knight_unit(spec.u, spec.z, spec.denominator)
        kappa = 24 * (alpha - 1) * pow(2, -spec.n, spec.denominator) % spec.denominator
        if math.gcd(kappa, spec.denominator) != 1:
            raise ArithmeticError("positive-mass multiplier is not a unit")
        inverse_kappa = pow(kappa, -1, spec.denominator)
        phases = tuple((inverse_kappa * (target.value - 1)) % spec.denominator for target in targets)

        masks: list[int] = [0] * (spec.expected_profiles + 1)
        masses = array("Q", [0]) * (spec.expected_profiles + 1)
        endpoints = array("I", [0]) * (spec.expected_profiles + 1)
        sizes = array("B", [0]) * (spec.expected_profiles + 1)
        by_mask: dict[int, int] = {}
        observed_endpoints: set[int] = set()
        observed_masses: set[int] = set()
        for index, bridge in enumerate(legal_bridges(spec.u, spec.z), start=1):
            if index > spec.expected_profiles:
                raise ArithmeticError("legal bridge enumeration exceeded its population gate")
            compact, _ = _profile_from_bridge(spec, index, bridge)
            ideal = ideal_from_bridge(spec.u, spec.z, bridge)
            mask = sum(bit_values[cell_indexes[label]] for label in ideal)
            mass = sum(cell_masses[cell_indexes[label]] for label in ideal)
            endpoint = (1 + kappa * mass) % spec.denominator
            if endpoint != compact.endpoint or endpoint != pinned_endpoints[index]:
                raise ArithmeticError(f"profile endpoint/mass replay failed at profile {index}")
            if mask in by_mask:
                raise ArithmeticError("legal bridge ideal mask collision")
            masks[index] = mask
            masses[index] = mass
            endpoints[index] = endpoint
            sizes[index] = len(ideal)
            by_mask[mask] = index
            observed_endpoints.add(endpoint)
            observed_masses.add(mass)
            writers["profiles"].writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "profile_index": index,
                    "ideal_mask": mask,
                    "ideal_size": len(ideal),
                    "positive_mass": mass,
                    "flat_endpoint": endpoint,
                    "pinned_endpoint": pinned_endpoints[index],
                }
            )
            progress("profiles", index, spec.expected_profiles)
        if len(by_mask) != spec.expected_profiles:
            raise ArithmeticError("regenerated profile population failed")
        if len(observed_endpoints) != spec.expected_profiles or len(observed_masses) != spec.expected_profiles:
            raise ArithmeticError("endpoint or mass injectivity failed")
        observed_multiplicities = tuple(
            sum(endpoint == target.value for endpoint in endpoints[1:]) for target in targets
        )
        if observed_multiplicities != tuple(target.expected_multiplicity for target in targets):
            raise ArithmeticError("regenerated target multiplicities failed")
        progress("profiles", spec.expected_profiles, spec.expected_profiles, force=True)

        incident = array("I", [0]) * (spec.expected_profiles + 1)
        rejecting = [array("I", [0]) * (spec.expected_profiles + 1) for _ in targets]
        minimum_cell = [array("Q", [UINT64_MAX]) * (spec.expected_profiles + 1) for _ in targets]
        minimum_margin = [array("I", [UINT32_MAX]) * (spec.expected_profiles + 1) for _ in targets]
        rejecting_edge_totals = [0] * len(targets)
        edge_count = 0
        for lower in range(1, spec.expected_profiles + 1):
            lower_mask = masks[lower]
            lower_mass = masses[lower]
            for bit, (bit_value, label, width) in enumerate(zip(bit_values, cells, cell_masses, strict=True)):
                if lower_mask & bit_value:
                    continue
                upper = by_mask.get(lower_mask | bit_value)
                if upper is None:
                    continue
                if masses[upper] - lower_mass != width or sizes[upper] != sizes[lower] + 1:
                    raise ArithmeticError("Hasse edge failed its one-cell mass audit")
                edge_count += 1
                incident[lower] += 1
                incident[upper] += 1
                record: dict[str, object] = {
                    "schema_version": SCHEMA_VERSION,
                    "edge_index": edge_count,
                    "lower_profile_index": lower,
                    "upper_profile_index": upper,
                    "lower_mask": lower_mask,
                    "upper_mask": masks[upper],
                    "cell_index": bit,
                    "cell_label": label,
                    "cell_mass": width,
                    "lower_mass": lower_mass,
                    "upper_mass": masses[upper],
                }
                for target_number, (target, phase) in enumerate(zip(targets, phases, strict=True)):
                    offset, reject, margin = edge_rejects(
                        target_phase=phase,
                        lower_mass=lower_mass,
                        cell_mass=width,
                        denominator=spec.denominator,
                    )
                    record[f"{target.label}_phase_offset"] = offset
                    record[f"{target.label}_reject"] = reject
                    record[f"{target.label}_margin"] = margin
                    if reject:
                        rejecting_edge_totals[target_number] += 1
                        for vertex in (lower, upper):
                            rejecting[target_number][vertex] += 1
                            minimum_cell[target_number][vertex] = min(minimum_cell[target_number][vertex], width)
                            minimum_margin[target_number][vertex] = min(minimum_margin[target_number][vertex], margin)
                writers["edges"].writerow(record)
                progress("edges", edge_count, None)
        if not edge_count or sum(incident) != 2 * edge_count:
            raise ArithmeticError("Hasse incidence total failed")
        progress("edges", edge_count, edge_count, force=True)

        _flush((handles[paths.edges],))
        replay_incident = array("I", [0]) * (spec.expected_profiles + 1)
        replay_rejecting = [array("I", [0]) * (spec.expected_profiles + 1) for _ in targets]
        replay_count = 0
        with paths.edges.open(newline="", encoding="utf-8") as replay_handle:
            for record in csv.DictReader(replay_handle):
                replay_count += 1
                lower = int(record["lower_profile_index"])
                upper = int(record["upper_profile_index"])
                bit = int(record["cell_index"])
                label = int(record["cell_label"])
                width = int(record["cell_mass"])
                if (
                    int(record["lower_mask"]) != masks[lower]
                    or int(record["upper_mask"]) != masks[upper]
                    or masks[upper] ^ masks[lower] != bit_values[bit]
                    or cells[bit] != label
                    or masses[upper] - masses[lower] != width
                ):
                    raise ArithmeticError("streamed edge structural replay failed")
                replay_incident[lower] += 1
                replay_incident[upper] += 1
                for target_number, (target, phase) in enumerate(zip(targets, phases, strict=True)):
                    offset, reject, margin = edge_rejects(
                        target_phase=phase,
                        lower_mass=masses[lower],
                        cell_mass=width,
                        denominator=spec.denominator,
                    )
                    if (
                        int(record[f"{target.label}_phase_offset"]) != offset
                        or int(record[f"{target.label}_reject"]) != reject
                        or int(record[f"{target.label}_margin"]) != margin
                    ):
                        raise ArithmeticError("streamed target edge flag replay failed")
                    if reject:
                        replay_rejecting[target_number][lower] += 1
                        replay_rejecting[target_number][upper] += 1
                progress("edge_replay", replay_count, edge_count)
        if replay_count != edge_count or replay_incident != incident or replay_rejecting != rejecting:
            raise ArithmeticError("streamed edge counter replay failed")
        del replay_incident, replay_rejecting
        progress("edge_replay", replay_count, replay_count, force=True)

        uncovered_by_target: list[list[int]] = []
        vertex_records = 0
        for target_number, (target, phase) in enumerate(zip(targets, phases, strict=True)):
            uncovered: list[int] = []
            target_bearing = 0
            for index in range(1, spec.expected_profiles + 1):
                vertex_records += 1
                bears_target = endpoints[index] == target.value
                is_uncovered = rejecting[target_number][index] == 0
                if bears_target:
                    target_bearing += 1
                    if not is_uncovered:
                        raise ArithmeticError("edge rejected an incident target-bearing vertex")
                if is_uncovered:
                    uncovered.append(index)
                writers["vertices"].writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "target_label": target.label,
                        "target": target.value,
                        "target_phase": phase,
                        "profile_index": index,
                        "ideal_mask": masks[index],
                        "ideal_size": sizes[index],
                        "positive_mass": masses[index],
                        "flat_endpoint": endpoints[index],
                        "incident_edges": incident[index],
                        "rejecting_edges": rejecting[target_number][index],
                        "minimum_rejecting_cell_mass": (
                            ""
                            if minimum_cell[target_number][index] == UINT64_MAX
                            else minimum_cell[target_number][index]
                        ),
                        "minimum_rejecting_margin": (
                            ""
                            if minimum_margin[target_number][index] == UINT32_MAX
                            else minimum_margin[target_number][index]
                        ),
                        "target_bearing": int(bears_target),
                        "uncovered": int(is_uncovered),
                    }
                )
                progress("vertices", vertex_records, spec.expected_profiles * len(targets))
            if target_bearing != target.expected_multiplicity:
                raise ArithmeticError("target-bearing vertex count failed")
            uncovered_by_target.append(uncovered)
            if uncovered:
                least = min(uncovered)
                minimum_mass_index = min(uncovered, key=lambda item: (masses[item], item))
                _jsonl(
                    handles[paths.witnesses],
                    {
                        "kind": "uncovered_extrema",
                        "target_label": target.label,
                        "target": target.value,
                        "uncovered_vertices": len(uncovered),
                        "least_profile": {
                            "profile_index": least,
                            "ideal_mask": masks[least],
                            "ideal_labels": _mask_labels(masks[least], cells),
                            "positive_mass": masses[least],
                            "flat_endpoint": endpoints[least],
                            "incident_edges": incident[least],
                        },
                        "minimum_mass_profile": {
                            "profile_index": minimum_mass_index,
                            "ideal_mask": masks[minimum_mass_index],
                            "ideal_labels": _mask_labels(masks[minimum_mass_index], cells),
                            "positive_mass": masses[minimum_mass_index],
                            "flat_endpoint": endpoints[minimum_mass_index],
                        },
                    },
                )
        progress("vertices", vertex_records, vertex_records, force=True)

        cover_stats: list[tuple[int | str, int | str]] = []
        for target_number, target in enumerate(targets):
            matching_size: int | str = ""
            cover_size: int | str = ""
            if not uncovered_by_target[target_number]:
                matching_size, pair_left, pair_right = _maximum_matching(
                    edge_path=paths.edges,
                    target=target,
                    sizes=sizes,
                    vertex_count=spec.expected_profiles,
                    progress=progress,
                )
                cover_size = _write_minimum_cover(
                    edge_path=paths.edges,
                    target=target,
                    sizes=sizes,
                    vertex_count=spec.expected_profiles,
                    matching=matching_size,
                    pair_left=pair_left,
                    writer=writers["covers"],
                    progress=progress,
                )
                del pair_left, pair_right
            cover_stats.append((matching_size, cover_size))

        if uncovered_by_target[0]:
            disposition = "TFT-1ER"
        elif uncovered_by_target[1]:
            disposition = "TFT-1EU"
        else:
            disposition = "TFT-1EG"
        target_summaries: list[dict[str, object]] = []
        for target_number, (target, phase) in enumerate(zip(targets, phases, strict=True)):
            uncovered_count = len(uncovered_by_target[target_number])
            local = (
                "occupied_soundness_control"
                if target.role == "occupied_control"
                else "value_one_reconstruction_boundary"
                if uncovered_count
                else "edge_covered"
            )
            summary = {
                "schema_version": SCHEMA_VERSION,
                "target_label": target.label,
                "target_role": target.role,
                "target": target.value,
                "target_phase": phase,
                "expected_multiplicity": target.expected_multiplicity,
                "observed_multiplicity": observed_multiplicities[target_number],
                "vertices": spec.expected_profiles,
                "edges": edge_count,
                "rejecting_edges": rejecting_edge_totals[target_number],
                "uncovered_vertices": uncovered_count,
                "target_bearing_vertices": observed_multiplicities[target_number],
                "minimum_incident_edges": min(incident[1:]),
                "maximum_incident_edges": max(incident[1:]),
                "minimum_rejecting_incident_edges": min(rejecting[target_number][1:]),
                "maximum_rejecting_incident_edges": max(rejecting[target_number][1:]),
                "maximum_matching_size": cover_stats[target_number][0],
                "minimum_edge_cover_size": cover_stats[target_number][1],
                "local_disposition": local,
            }
            writers["targets"].writerow(summary)
            target_summaries.append(summary)

        elapsed = time.monotonic() - start
        state: dict[str, object] = {
            "schema_version": SCHEMA_VERSION,
            "status": "complete",
            "panel_disposition": disposition,
            "n": spec.n,
            "u": spec.u,
            "z": spec.z,
            "denominator": spec.denominator,
            "row_index": row_index,
            "prime": True,
            "cells": len(cells),
            "profiles": spec.expected_profiles,
            "distinct_endpoints": len(observed_endpoints),
            "collision_excess": spec.expected_profiles - len(observed_endpoints),
            "edges": edge_count,
            "zero_gap_left": gap_left,
            "zero_gap_right": gap_right,
            "zero_gap_length": expected_gap_length,
            "kappa": kappa,
            "elapsed_seconds": round(elapsed, 6),
            "maximum_rss_bytes": _rss_bytes(),
            "target_summaries": target_summaries,
        }
        _jsonl(
            handles[paths.events],
            {"event": "complete", "panel_disposition": disposition, "elapsed_seconds": round(elapsed, 6)},
            durable=True,
        )
        _flush(tuple(opened))
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths, command))
        print(
            f"[complete] disposition={disposition} profiles={spec.expected_profiles} "
            f"edges={edge_count} elapsed={elapsed:.1f}s",
            file=out,
            flush=True,
        )
        return state


def _record_terminal(prefix: Path, error: BaseException, command: str, disposition: str) -> None:
    paths = output_paths(prefix)
    record = {
        "schema_version": SCHEMA_VERSION,
        "event": "terminal",
        "disposition": disposition,
        "error_type": type(error).__name__,
        "error": str(error),
        "command": command,
    }
    target = paths.events if disposition == "TFT-1EN" else paths.failures
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("a", encoding="utf-8") as handle:
        _jsonl(handle, record, durable=True)
    _write_atomic(paths.checkpoint, {"status": "incomplete", **record})
    if not paths.summary.exists():
        _write_atomic(
            paths.summary,
            "# TFT-1E Larger Prime-Row Audit 02 — Operational Manifest\n\n"
            f"Status: incomplete\n\nDisposition: `{disposition}`\n\n"
            f"Terminal condition: `{type(error).__name__}: {error}`\n",
        )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pinned-profiles-path", type=Path, default=PINNED_PROFILES)
    parser.add_argument("--pinned-rows-path", type=Path, default=PINNED_ROWS)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--expected-profile-hash", default=EXPECTED_PROFILE_HASH)
    parser.add_argument("--expected-row-hash", default=EXPECTED_ROW_HASH)
    parser.add_argument("--expected-cells", type=int, default=78)
    parser.add_argument("--expected-gap-length", type=int, default=177)
    parser.add_argument("--checkpoint-interval", type=int, default=10_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=3_600.0)
    parser.add_argument("--memory-gib", type=float, default=8.0)
    parser.add_argument("--output-gib", type=float, default=8.0)
    parser.add_argument("--session-name", default="tft_t1e_02")
    parser.add_argument("--log-path", type=Path, required=True)
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    command = shlex.join(sys.argv)
    deferred = DeferredStop()
    previous = {signum: signal.signal(signum, deferred.request) for signum in (signal.SIGINT, signal.SIGTERM)}
    try:
        run_probe(
            spec=PRODUCTION_ROW,
            targets=PRODUCTION_TARGETS,
            pinned_profiles_path=args.pinned_profiles_path,
            pinned_rows_path=args.pinned_rows_path,
            output_prefix=args.output_prefix,
            expected_profile_hash=args.expected_profile_hash,
            expected_row_hash=args.expected_row_hash,
            expected_cells=args.expected_cells,
            expected_gap_length=args.expected_gap_length,
            checkpoint_interval=args.checkpoint_interval,
            heartbeat_seconds=args.heartbeat_seconds,
            wall_seconds=args.wall_seconds,
            memory_gib=args.memory_gib,
            output_gib=args.output_gib,
            session_name=args.session_name,
            log_path=args.log_path,
            command=command,
            deferred_stop=deferred,
        )
    except ResourceStopped as error:
        _record_terminal(args.output_prefix, error, command, "TFT-1EN")
        print(f"[incomplete] disposition=TFT-1EN error={error}", flush=True)
        return 2
    except BaseException as error:
        _record_terminal(args.output_prefix, error, command, "TFT-1EA")
        print(f"[failed] disposition=TFT-1EA error={type(error).__name__}: {error}", flush=True)
        return 1
    finally:
        for signum, handler in previous.items():
            signal.signal(signum, handler)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
