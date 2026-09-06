#!/usr/bin/env python3
"""Audit endpoint return on the first prime coprime RLL collision row."""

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
from collections import defaultdict, deque
from dataclasses import dataclass
from itertools import pairwise
from pathlib import Path
from typing import Iterable, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_constrained_rho_floor_loss import (
    canonical_ab_bridge,
    rooted_from_bridge,
    rotate,
)
from tools.probe_eis_collision_circuits import iter_legal_bridges
from tools.probe_ia11_endpoint_audit import (
    factor_prime_powers,
    flat_endpoint,
    ideal_from_bridge,
    inverse_knight_unit,
)
from tools.probe_local_ladder_chain_charging import balanced_canonical
from tools.probe_rll_exchange_convexity import canonical_rotation, exchange, rho_profile_gap

SCHEMA_VERSION = "frll-c01-v1"
ROW = (21, 13, 8, 502_829)
EXPECTED_PROFILES = 9_690
EXPECTED_ENDPOINTS = 9_688
EXPECTED_COLLISION_PAIRS = ((902, 5900), (1919, 6376))
PINNED_HASHES = {
    "profiles": "eb9c1fbf97eb94809402350a828f2137c43d7552ca732270f3bf838e756835d9",
    "collisions": "c096483e077d7958e33b8feb3e06defead8199b57bed71ee6475610708dfd18a",
    "rows": "4b4b0df81e02b4d2a52789f69026a5f418ad1fef32c7794e555938a070af71e4",
}

VERTEX_FIELDS = (
    "schema_version",
    "vertex_id",
    "profile_index",
    "necklace",
    "canonical_root_index",
    "rooted_g",
    "bridge",
    "ideal",
    "rho_min",
    "rho_canonical",
    "end_residue",
    "flat_endpoint",
    "zero_endpoint",
)
EDGE_FIELDS = (
    "schema_version",
    "edge_id",
    "source_id",
    "target_id",
    "source_profile_index",
    "target_profile_index",
    "donors",
    "selected_donor",
    "source_rho_min",
    "target_rho_min",
)
RANK_FIELDS = (
    "schema_version",
    "vertex_id",
    "profile_index",
    "rho_min",
    "depth_rll",
    "shortest_sink_distance",
    "outdegree",
    "end_residue",
    "flat_endpoint",
)
DEPTH_FIELDS = (
    "schema_version",
    "depth_rll",
    "vertices",
    "distinct_endpoints",
    "endpoint_collision_excess",
    "maximum_endpoint_multiplicity",
    "word_reconstructing",
    "endpoint_determining",
)
PAIR_FIELDS = (
    "schema_version",
    "pair_index",
    "left_profile_index",
    "right_profile_index",
    "source_profile_index",
    "target_profile_index",
    "common_endpoint",
    "ideal_relation",
    "reachable",
    "shortest_path_length",
    "reachable_vertices",
    "return_branch",
    "containment_branch",
)


@dataclass(frozen=True)
class OutputPaths:
    vertices: Path
    edges: Path
    ranks: Path
    depths: Path
    pairs: Path
    witnesses: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.vertices,
            self.edges,
            self.ranks,
            self.depths,
            self.pairs,
            self.witnesses,
            self.events,
            self.failures,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass(frozen=True)
class Vertex:
    vertex_id: int
    profile_index: int
    necklace: tuple[int, ...]
    root_index: int
    rooted_g: tuple[int, ...]
    bridge: tuple[int, ...]
    ideal: frozenset[int]
    rho_values: tuple[int, ...]
    rho_min: int
    rho_canonical: int
    end_residue: int
    flat_endpoint: int


@dataclass(frozen=True)
class TransferAudit:
    target: tuple[int, ...]
    improves: bool
    local_root: int
    local_delta: int


@dataclass(frozen=True)
class CollisionPair:
    pair_index: int
    left_profile_index: int
    right_profile_index: int
    input_endpoint: int


@dataclass
class DeferredSignal:
    name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.name is None:
            self.name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Cooperative stop after preserving the current checkpoint."""


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        vertices=prefix.with_name(prefix.name + "-vertices.csv"),
        edges=prefix.with_name(prefix.name + "-edges.csv"),
        ranks=prefix.with_name(prefix.name + "-ranks.csv"),
        depths=prefix.with_name(prefix.name + "-depths.csv"),
        pairs=prefix.with_name(prefix.name + "-pairs.csv"),
        witnesses=prefix.with_name(prefix.name + "-witnesses.jsonl"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        failures=prefix.with_name(prefix.name + "-failures.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _write_atomic(path: Path, payload: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(payload, encoding="utf-8")
    os.replace(temporary, path)


def _compact_json(value: object) -> str:
    return json.dumps(value, separators=(",", ":"), sort_keys=True)


def _summary_text(metadata: dict[str, object], paths: OutputPaths) -> str:
    artifact_lines = [f"- `{path}`" for path in paths.streams()]
    return "\n".join(
        [
            "# FRLL-C0/C1 Prime Endpoint-Return Audit 01 — Operational Manifest",
            "",
            f"Status: {metadata['status']}",
            "",
            f"- schema: `{SCHEMA_VERSION}`",
            f"- row: `{metadata['row']}`",
            f"- input hashes: `{_compact_json(metadata['input_hashes'])}`",
            f"- session: `{metadata['session_name']}`",
            f"- command: `{metadata['command']}`",
            f"- log: `{metadata['log_path']}`",
            f"- current stage: `{metadata.get('stage')}`",
            f"- profiles accepted: `{metadata.get('profiles_accepted', 0)}`",
            f"- candidate transfers: `{metadata.get('candidate_transfers', 0)}`",
            f"- improving RLL edges: `{metadata.get('improving_edges', 0)}`",
            f"- collision queries: `{metadata.get('collision_queries', 0)}`",
            f"- reachable collision orientations: `{metadata.get('reachable_queries', 0)}`",
            f"- `C0` disposition: `{metadata.get('c0_disposition')}`",
            f"- `C1` return disposition: `{metadata.get('return_disposition')}`",
            f"- `C1` containment dispositions: `{metadata.get('containment_dispositions')}`",
            f"- `C1` depth disposition: `{metadata.get('depth_disposition')}`",
            f"- graph hashes: `{_compact_json(metadata.get('graph_hashes', {}))}`",
            f"- stopped by: `{metadata.get('stopped_by')}`",
            f"- failure: `{metadata.get('failure')}`",
            "",
            "Artifacts:",
            "",
            *artifact_lines,
            "",
            "Scope: complete only for the pinned prime coprime row. No zero,",
            "severity, descent, genealogy, all-row, or cycle-exclusion claim follows.",
            "",
        ]
    )


def _checkpoint(metadata: dict[str, object], paths: OutputPaths) -> None:
    _write_atomic(paths.checkpoint, json.dumps(metadata, indent=2, sort_keys=True) + "\n")
    _write_atomic(paths.summary, _summary_text(metadata, paths))


def _flush(handles: Iterable[TextIO]) -> None:
    for handle in handles:
        if handle.closed:
            continue
        handle.flush()
        os.fsync(handle.fileno())


def _append_jsonl(path: Path, value: object) -> None:
    with path.open("a", encoding="utf-8") as handle:
        handle.write(_compact_json(value) + "\n")
        handle.flush()
        os.fsync(handle.fileno())


def _check_limits(
    *,
    started: float,
    wall_seconds: float,
    output_ceiling_bytes: int,
    paths: OutputPaths,
    deferred: DeferredSignal,
) -> None:
    if deferred.name is not None:
        raise ProbeStopped(deferred.name)
    if time.monotonic() - started > wall_seconds:
        raise ProbeStopped("wall_ceiling")
    size = sum(path.stat().st_size for path in paths.streams() if path.exists())
    if size > output_ceiling_bytes:
        raise ProbeStopped("output_ceiling")


def root_transport_unit(gaps: tuple[int, ...], source_root: int, target_root: int, modulus: int) -> int:
    """Return the unit sending one rooted numerator to another modulo ``modulus``."""
    size = len(gaps)
    if not 0 <= source_root < size or not 0 <= target_root < size:
        raise ValueError("root index outside the gap word")
    unit = 1
    index = source_root
    while index != target_root:
        unit = unit * 3 * pow(2, -(gaps[index] + 1), modulus) % modulus
        index = (index + 1) % size
    return unit


def rotation_shift(source: tuple[int, ...], target: tuple[int, ...]) -> int:
    shifts = tuple(index for index in range(len(source)) if rotate(source, index) == target)
    if len(shifts) != 1:
        raise ArithmeticError("coprime-row rotation must be unique")
    return shifts[0]


def is_signed_two_three_unit(value: int) -> bool:
    remainder = abs(value)
    if remainder == 0:
        return False
    while remainder % 2 == 0:
        remainder //= 2
    while remainder % 3 == 0:
        remainder //= 3
    return remainder == 1


def audit_transfer(gaps: tuple[int, ...], donor: int, modulus: int) -> TransferAudit:
    """Verify the full RLL-R3 identities for one legal oriented transfer."""
    if gaps[donor] <= 0:
        raise ValueError("RLL donor must carry positive gap mass")
    recipient = (donor - 1) % len(gaps)
    target_raw = exchange(gaps, donor, recipient)
    source_values = rho_profile_gap(gaps)
    target_values = rho_profile_gap(target_raw)
    baseline = 3 ** (len(gaps) - 1)
    shifted = source_values[donor] - baseline
    if shifted % 2:
        raise ArithmeticError("RLL halving term is not integral")
    if target_values[donor] != baseline + shifted // 2:
        raise ArithmeticError("RLL changed-root identity failed")
    if any(target_values[index] <= source_values[index] for index in range(len(gaps)) if index != donor):
        raise ArithmeticError("RLL unchanged-root strict increase failed")
    improves = min(target_values) > min(source_values)
    criterion = shifted > 2 * (min(source_values) - baseline)
    if improves != criterion:
        raise ArithmeticError("RLL exact improvement criterion failed")
    local_root = (donor + 1) % len(gaps)
    local_delta = target_values[local_root] - source_values[local_root]
    if not is_signed_two_three_unit(local_delta) or local_delta % modulus == 0:
        raise ArithmeticError("common-root edge increment is not a nonzero signed {2,3}-unit")
    return TransferAudit(
        target=canonical_rotation(target_raw),
        improves=improves,
        local_root=local_root,
        local_delta=local_delta,
    )


def ideal_relation(left: frozenset[int], right: frozenset[int]) -> str:
    if left == right:
        return "equal"
    if left < right:
        return "left_proper_subset"
    if right < left:
        return "right_proper_subset"
    return "incomparable"


def shortest_path(adjacency: Sequence[tuple[int, ...]], source: int, target: int) -> tuple[tuple[int, ...] | None, int]:
    """Return one shortest directed path and the complete reachable-cone size."""
    queue = deque([source])
    parent: dict[int, int | None] = {source: None}
    while queue:
        current = queue.popleft()
        for child in adjacency[current]:
            if child in parent:
                continue
            parent[child] = current
            queue.append(child)
    if target not in parent:
        return None, len(parent)
    reverse_path = [target]
    while reverse_path[-1] != source:
        predecessor = parent[reverse_path[-1]]
        if predecessor is None:
            raise ArithmeticError("shortest-path predecessor chain ended early")
        reverse_path.append(predecessor)
    return tuple(reversed(reverse_path)), len(parent)


def compute_sink_ranks(
    vertices: Sequence[Vertex], adjacency: Sequence[tuple[int, ...]], sink_id: int
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Compute longest and shortest remaining distance in a strict-potential DAG."""
    depth = [-1] * len(vertices)
    shortest = [-1] * len(vertices)
    depth[sink_id] = 0
    shortest[sink_id] = 0
    for vertex in sorted(vertices, key=lambda item: item.rho_min, reverse=True):
        if vertex.vertex_id == sink_id:
            continue
        children = adjacency[vertex.vertex_id]
        if not children or any(depth[child] < 0 for child in children):
            raise ArithmeticError("strict-potential order did not resolve every path to the sink")
        depth[vertex.vertex_id] = 1 + max(depth[child] for child in children)
        shortest[vertex.vertex_id] = 1 + min(shortest[child] for child in children)
    if min(depth) < 0 or min(shortest) < 0:
        raise ArithmeticError("rank computation left unresolved vertices")
    return tuple(depth), tuple(shortest)


def _load_row_gate(path: Path) -> None:
    matches: list[dict[str, str]] = []
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if (int(row["n"]), int(row["u"]), int(row["z"])) == ROW[:3]:
                matches.append(row)
    if len(matches) != 1:
        raise ArithmeticError("pinned row census has the wrong row multiplicity")
    row = matches[0]
    required = {
        "denominator": ROW[3],
        "profiles": EXPECTED_PROFILES,
        "expected_profiles": EXPECTED_PROFILES,
        "endpoint_classes": EXPECTED_ENDPOINTS,
        "collision_pairs": len(EXPECTED_COLLISION_PAIRS),
        "collision_fibers": len(EXPECTED_COLLISION_PAIRS),
        "maximum_fiber_size": 2,
    }
    for field, expected in required.items():
        if int(row[field]) != expected:
            raise ArithmeticError(f"pinned row field {field} changed")


def _load_collision_gate(path: Path) -> tuple[CollisionPair, ...]:
    pairs: list[CollisionPair] = []
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            if (int(row["n"]), int(row["u"]), int(row["z"])) != ROW[:3]:
                continue
            left = int(row["left_ordinal"])
            right = int(row["right_ordinal"])
            if int(row["is_flat_collision"]) != 1:
                raise ArithmeticError("pinned collision is not a flat endpoint collision")
            pairs.append(
                CollisionPair(
                    pair_index=len(pairs) + 1,
                    left_profile_index=left,
                    right_profile_index=right,
                    input_endpoint=int(row["left_flat_endpoint"]),
                )
            )
    observed = tuple(sorted((pair.left_profile_index, pair.right_profile_index) for pair in pairs))
    if observed != EXPECTED_COLLISION_PAIRS:
        raise ArithmeticError("pinned collision pair catalog changed")
    return tuple(pairs)


def _vertex_record(vertex: Vertex) -> dict[str, object]:
    return {
        "schema_version": SCHEMA_VERSION,
        "vertex_id": vertex.vertex_id,
        "profile_index": vertex.profile_index,
        "necklace": _compact_json(vertex.necklace),
        "canonical_root_index": vertex.root_index,
        "rooted_g": _compact_json(vertex.rooted_g),
        "bridge": _compact_json(vertex.bridge),
        "ideal": _compact_json(sorted(vertex.ideal)),
        "rho_min": vertex.rho_min,
        "rho_canonical": vertex.rho_canonical,
        "end_residue": vertex.end_residue,
        "flat_endpoint": vertex.flat_endpoint,
        "zero_endpoint": int(vertex.end_residue == 0),
    }


def _path_witness(
    *,
    pair_index: int,
    path: tuple[int, ...],
    vertices: Sequence[Vertex],
    edge_donors: dict[tuple[int, int], tuple[int, ...]],
    modulus: int,
) -> dict[str, object]:
    edge_ledger: list[dict[str, object]] = []
    canonical_delta_sum = 0
    for source_id, target_id in pairwise(path):
        source = vertices[source_id]
        target = vertices[target_id]
        donor = edge_donors[(source_id, target_id)][0]
        target_raw = exchange(source.necklace, donor, (donor - 1) % len(source.necklace))
        if canonical_rotation(target_raw) != target.necklace:
            raise ArithmeticError("stored path edge does not reconstruct its target")
        local_root = (donor + 1) % len(source.necklace)
        source_local = rho_profile_gap(source.necklace)[local_root]
        target_raw_values = rho_profile_gap(target_raw)
        target_local = target_raw_values[local_root]
        local_delta = target_local - source_local
        target_shift = rotation_shift(target_raw, target.necklace)
        target_root_raw = (target_shift + target.root_index) % len(target.necklace)
        source_unit = root_transport_unit(source.necklace, local_root, source.root_index, modulus)
        target_unit = root_transport_unit(target_raw, local_root, target_root_raw, modulus)
        if source_unit * source_local % modulus != source.end_residue:
            raise ArithmeticError("source root transport failed")
        if target_unit * target_local % modulus != target.end_residue:
            raise ArithmeticError("target root transport failed")
        canonical_delta = (target.end_residue - source.end_residue) % modulus
        transported_delta = (target_unit * target_local - source_unit * source_local) % modulus
        if transported_delta != canonical_delta:
            raise ArithmeticError("transported edge delta disagrees with canonical endpoints")
        canonical_delta_sum = (canonical_delta_sum + canonical_delta) % modulus
        edge_ledger.append(
            {
                "source_profile_index": source.profile_index,
                "target_profile_index": target.profile_index,
                "donor": donor,
                "local_root": local_root,
                "local_delta": local_delta,
                "source_transport_unit": source_unit,
                "target_transport_unit": target_unit,
                "canonical_delta_mod_d": canonical_delta,
                "transported_delta_mod_d": transported_delta,
            }
        )
    if vertices[path[0]].end_residue != vertices[path[-1]].end_residue or canonical_delta_sum != 0:
        raise ArithmeticError("endpoint-return path failed full-D cancellation")
    return {
        "schema_version": SCHEMA_VERSION,
        "event": "shortest_endpoint_return",
        "pair_index": pair_index,
        "path_vertex_ids": path,
        "path_profile_indices": tuple(vertices[index].profile_index for index in path),
        "path_length": len(path) - 1,
        "common_endpoint": vertices[path[0]].end_residue,
        "ideal_relation": ideal_relation(vertices[path[0]].ideal, vertices[path[-1]].ideal),
        "canonical_delta_sum_mod_d": canonical_delta_sum,
        "edge_ledger": edge_ledger,
    }


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    profiles_input: Path,
    collisions_input: Path,
    rows_input: Path,
    output_prefix: Path,
    checkpoint_every: int,
    heartbeat_seconds: float,
    wall_seconds: float,
    output_ceiling_bytes: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None = None,
) -> dict[str, object]:
    """Run the complete pinned FRLL-C0/C1 audit."""
    if checkpoint_every < 1 or heartbeat_seconds <= 0 or wall_seconds <= 0 or output_ceiling_bytes <= 0:
        raise ValueError("checkpoint, heartbeat, wall, and output ceilings must be positive")
    paths = output_paths(output_prefix)
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    for path in paths.all_paths():
        if path.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {path}")

    inputs = {"profiles": profiles_input, "collisions": collisions_input, "rows": rows_input}
    input_hashes = {name: sha256_file(path) for name, path in inputs.items()}
    if input_hashes != PINNED_HASHES:
        raise ArithmeticError("pinned input hash mismatch")

    n, u, z, modulus = ROW
    if (1 << n) - 3**u != modulus or math.gcd(u, z) != 1:
        raise ArithmeticError("pinned row arithmetic failed")
    factors = factor_prime_powers(modulus)
    if factors != ((modulus, 1, modulus),):
        raise ArithmeticError("pinned determinant is not prime")
    _load_row_gate(rows_input)
    collision_pairs = _load_collision_gate(collisions_input)

    started = time.monotonic()
    deferred = DeferredSignal()
    previous_handlers = {
        signum: signal.getsignal(signum) for signum in (signal.SIGINT, signal.SIGTERM)
    }
    for signum in previous_handlers:
        signal.signal(signum, deferred.request)

    metadata: dict[str, object] = {
        "status": "running",
        "row": [n, u, z, modulus],
        "input_hashes": input_hashes,
        "session_name": session_name,
        "command": command,
        "log_path": str(log_path),
        "stage": "initializing",
        "profiles_accepted": 0,
        "candidate_transfers": 0,
        "improving_edges": 0,
        "collision_queries": 0,
        "reachable_queries": 0,
        "c0_disposition": None,
        "return_disposition": None,
        "containment_dispositions": [],
        "depth_disposition": None,
        "stopped_by": None,
        "failure": None,
        "started_unix": time.time(),
    }
    _checkpoint(metadata, paths)

    handles: tuple[TextIO, ...] = ()
    try:
        with (
            paths.vertices.open("w", newline="", encoding="utf-8") as vertex_handle,
            paths.edges.open("w", newline="", encoding="utf-8") as edge_handle,
            paths.ranks.open("w", newline="", encoding="utf-8") as rank_handle,
            paths.depths.open("w", newline="", encoding="utf-8") as depth_handle,
            paths.pairs.open("w", newline="", encoding="utf-8") as pair_handle,
            paths.witnesses.open("w", encoding="utf-8") as witness_handle,
            paths.events.open("w", encoding="utf-8") as event_handle,
            paths.failures.open("w", encoding="utf-8") as failure_handle,
        ):
            handles = (
                vertex_handle,
                edge_handle,
                rank_handle,
                depth_handle,
                pair_handle,
                witness_handle,
                event_handle,
                failure_handle,
            )
            vertex_writer = csv.DictWriter(vertex_handle, fieldnames=VERTEX_FIELDS)
            edge_writer = csv.DictWriter(edge_handle, fieldnames=EDGE_FIELDS)
            rank_writer = csv.DictWriter(rank_handle, fieldnames=RANK_FIELDS)
            depth_writer = csv.DictWriter(depth_handle, fieldnames=DEPTH_FIELDS)
            pair_writer = csv.DictWriter(pair_handle, fieldnames=PAIR_FIELDS)
            for writer in (vertex_writer, edge_writer, rank_writer, depth_writer, pair_writer):
                writer.writeheader()
            _flush(handles)

            alpha = inverse_knight_unit(u, z, modulus)
            row_unit = -6 * (alpha - 1) * pow(2, -n, modulus) % modulus
            if math.gcd(row_unit, modulus) != 1:
                raise ArithmeticError("rooted-to-flat row factor is not a unit")

            metadata["stage"] = "profiles"
            _checkpoint(metadata, paths)
            vertices: list[Vertex] = []
            by_necklace: dict[tuple[int, ...], int] = {}
            by_profile: dict[int, int] = {}
            last_heartbeat = time.monotonic()
            with profiles_input.open(newline="", encoding="utf-8") as profile_input_handle:
                for row in csv.DictReader(profile_input_handle):
                    if (int(row["n"]), int(row["u"]), int(row["z"])) != ROW[:3]:
                        continue
                    if int(row["denominator"]) != modulus:
                        raise ArithmeticError("profile determinant mismatch")
                    profile_index = int(row["profile_index"])
                    bridge = tuple(int(value) for value in json.loads(row["bridge"]))
                    input_ideal = frozenset(int(value) for value in json.loads(row["ideal"]))
                    rooted_g = rooted_from_bridge(bridge, z)
                    canonical = canonical_ab_bridge(rooted_g)
                    if canonical.bridge != bridge or canonical.rooted_g != rooted_g:
                        raise ArithmeticError("canonical bridge round trip failed")
                    ideal = ideal_from_bridge(u, z, bridge)
                    if ideal != input_ideal:
                        raise ArithmeticError("input and reconstructed ideals disagree")
                    endpoint = flat_endpoint(ideal, alpha=alpha, modulus=modulus)
                    if endpoint != int(row["flat_endpoint"]):
                        raise ArithmeticError("input and reconstructed flat endpoints disagree")
                    rho_values = rho_profile_gap(canonical.necklace)
                    rho_canonical = rho_values[canonical.root_index]
                    if rho_canonical != canonical.f_canonical or min(rho_values) != canonical.rho_min:
                        raise ArithmeticError("canonical and rooted rho values disagree")
                    end_residue = rho_canonical % modulus
                    if row_unit * end_residue % modulus != endpoint:
                        raise ArithmeticError("rooted and flat endpoint coordinates lost their row-unit relation")
                    vertex = Vertex(
                        vertex_id=len(vertices),
                        profile_index=profile_index,
                        necklace=canonical.necklace,
                        root_index=canonical.root_index,
                        rooted_g=rooted_g,
                        bridge=bridge,
                        ideal=ideal,
                        rho_values=rho_values,
                        rho_min=canonical.rho_min,
                        rho_canonical=rho_canonical,
                        end_residue=end_residue,
                        flat_endpoint=endpoint,
                    )
                    if vertex.necklace in by_necklace or profile_index in by_profile:
                        raise ArithmeticError("profile-to-necklace map is not injective")
                    by_necklace[vertex.necklace] = vertex.vertex_id
                    by_profile[profile_index] = vertex.vertex_id
                    vertices.append(vertex)
                    vertex_writer.writerow(_vertex_record(vertex))
                    metadata["profiles_accepted"] = len(vertices)
                    if len(vertices) % checkpoint_every == 0:
                        _flush(handles)
                        _checkpoint(metadata, paths)
                        _check_limits(
                            started=started,
                            wall_seconds=wall_seconds,
                            output_ceiling_bytes=output_ceiling_bytes,
                            paths=paths,
                            deferred=deferred,
                        )
                    now = time.monotonic()
                    if out is not None and now - last_heartbeat >= heartbeat_seconds:
                        print(
                            f"[heartbeat] stage=profiles accepted={len(vertices)}/{EXPECTED_PROFILES}",
                            file=out,
                            flush=True,
                        )
                        last_heartbeat = now

            if len(vertices) != EXPECTED_PROFILES or set(by_profile) != set(range(1, EXPECTED_PROFILES + 1)):
                raise ArithmeticError("complete profile population failed")
            generated_bridges = set(iter_legal_bridges(u, z))
            accepted_bridges = {vertex.bridge for vertex in vertices}
            if len(generated_bridges) != EXPECTED_PROFILES or generated_bridges != accepted_bridges:
                raise ArithmeticError("independent legal-bridge population disagrees with the pinned profiles")
            if len({vertex.flat_endpoint for vertex in vertices}) != EXPECTED_ENDPOINTS:
                raise ArithmeticError("endpoint-class count changed")
            event_handle.write(
                _compact_json({"event": "profiles_complete", "profiles": len(vertices), "row_unit": row_unit}) + "\n"
            )
            _flush(handles)

            metadata["stage"] = "graph"
            _checkpoint(metadata, paths)
            adjacency_lists: list[list[int]] = [[] for _ in vertices]
            edge_donors: dict[tuple[int, int], tuple[int, ...]] = {}
            edge_id = 0
            transfer_count = 0
            duplicate_improving_transfers = 0
            for source in vertices:
                neighbor_donors: dict[int, list[int]] = defaultdict(list)
                for donor, gap in enumerate(source.necklace):
                    if gap == 0:
                        continue
                    audit = audit_transfer(source.necklace, donor, modulus)
                    transfer_count += 1
                    metadata["candidate_transfers"] = transfer_count
                    target_id = by_necklace.get(audit.target)
                    if target_id is None:
                        raise ArithmeticError("RLL transfer left the complete necklace population")
                    target = vertices[target_id]
                    if audit.improves != (target.rho_min > source.rho_min):
                        raise ArithmeticError("transfer improvement and vertex potential disagree")
                    if audit.improves:
                        neighbor_donors[target_id].append(donor)
                    if transfer_count % checkpoint_every == 0:
                        _flush(handles)
                        _checkpoint(metadata, paths)
                        _check_limits(
                            started=started,
                            wall_seconds=wall_seconds,
                            output_ceiling_bytes=output_ceiling_bytes,
                            paths=paths,
                            deferred=deferred,
                        )
                    now = time.monotonic()
                    if out is not None and now - last_heartbeat >= heartbeat_seconds:
                        print(
                            f"[heartbeat] stage=graph vertices={source.vertex_id + 1}/{len(vertices)} "
                            f"transfers={transfer_count} edges={edge_id}",
                            file=out,
                            flush=True,
                        )
                        last_heartbeat = now
                for target_id, donors in sorted(neighbor_donors.items()):
                    edge_id += 1
                    donor_tuple = tuple(sorted(donors))
                    duplicate_improving_transfers += len(donor_tuple) - 1
                    adjacency_lists[source.vertex_id].append(target_id)
                    edge_donors[(source.vertex_id, target_id)] = donor_tuple
                    target = vertices[target_id]
                    edge_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "edge_id": edge_id,
                            "source_id": source.vertex_id,
                            "target_id": target_id,
                            "source_profile_index": source.profile_index,
                            "target_profile_index": target.profile_index,
                            "donors": _compact_json(donor_tuple),
                            "selected_donor": donor_tuple[0],
                            "source_rho_min": source.rho_min,
                            "target_rho_min": target.rho_min,
                        }
                    )
                metadata["improving_edges"] = edge_id

            adjacency = tuple(tuple(children) for children in adjacency_lists)
            mechanical = balanced_canonical(u, z)
            sink_id = by_necklace[mechanical]
            sinks = tuple(index for index, children in enumerate(adjacency) if not children)
            if sinks != (sink_id,):
                raise ArithmeticError("coprime RLL graph does not have the unique mechanical sink")
            nonincreasing = any(
                vertices[child].rho_min <= vertices[parent].rho_min
                for parent, children in enumerate(adjacency)
                for child in children
            )
            if nonincreasing:
                raise ArithmeticError("RLL graph contains a nonincreasing edge")
            metadata["c0_disposition"] = "FRLL-C0P"
            metadata["duplicate_improving_transfers"] = duplicate_improving_transfers
            metadata["mechanical_profile_index"] = vertices[sink_id].profile_index
            event_handle.write(
                _compact_json(
                    {
                        "event": "graph_complete",
                        "vertices": len(vertices),
                        "candidate_transfers": transfer_count,
                        "improving_edges": edge_id,
                        "duplicate_improving_transfers": duplicate_improving_transfers,
                        "sink_profile_index": vertices[sink_id].profile_index,
                    }
                )
                + "\n"
            )
            _flush(handles)
            _checkpoint(metadata, paths)

            metadata["stage"] = "ranks"
            depths, shortest_distances = compute_sink_ranks(vertices, adjacency, sink_id)
            depth_groups: dict[int, list[int]] = defaultdict(list)
            for vertex in vertices:
                depth_groups[depths[vertex.vertex_id]].append(vertex.vertex_id)
                rank_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "vertex_id": vertex.vertex_id,
                        "profile_index": vertex.profile_index,
                        "rho_min": vertex.rho_min,
                        "depth_rll": depths[vertex.vertex_id],
                        "shortest_sink_distance": shortest_distances[vertex.vertex_id],
                        "outdegree": len(adjacency[vertex.vertex_id]),
                        "end_residue": vertex.end_residue,
                        "flat_endpoint": vertex.flat_endpoint,
                    }
                )
            alias_depths = 0
            reconstructing_depths = 0
            for depth_value, members in sorted(depth_groups.items()):
                counts: dict[int, int] = defaultdict(int)
                for vertex_id in members:
                    counts[vertices[vertex_id].end_residue] += 1
                distinct = len(counts)
                alias_depths += int(distinct > 1)
                reconstructing_depths += int(len(members) == 1)
                depth_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "depth_rll": depth_value,
                        "vertices": len(members),
                        "distinct_endpoints": distinct,
                        "endpoint_collision_excess": len(members) - distinct,
                        "maximum_endpoint_multiplicity": max(counts.values()),
                        "word_reconstructing": int(len(members) == 1),
                        "endpoint_determining": int(distinct == 1),
                    }
                )
            if len(depth_groups) <= 1:
                depth_disposition = "FRLL-C1GN"
            elif alias_depths:
                depth_disposition = "FRLL-C1GA"
            else:
                depth_disposition = "FRLL-C1GR"
            metadata.update(
                {
                    "depth_disposition": depth_disposition,
                    "depth_values": len(depth_groups),
                    "maximum_depth": max(depth_groups),
                    "alias_depths": alias_depths,
                    "word_reconstructing_depths": reconstructing_depths,
                }
            )
            _flush(handles)
            _checkpoint(metadata, paths)

            metadata["stage"] = "collision_queries"
            containment_dispositions: set[str] = set()
            reachable_queries = 0
            collision_queries = 0
            for pair in collision_pairs:
                left_id = by_profile[pair.left_profile_index]
                right_id = by_profile[pair.right_profile_index]
                left = vertices[left_id]
                right = vertices[right_id]
                if left.flat_endpoint != right.flat_endpoint or left.end_residue != right.end_residue:
                    raise ArithmeticError("pinned collision lost endpoint equality")
                if left.flat_endpoint != pair.input_endpoint:
                    raise ArithmeticError("pinned collision endpoint changed")
                relation = ideal_relation(left.ideal, right.ideal)
                for source_id, target_id in ((left_id, right_id), (right_id, left_id)):
                    collision_queries += 1
                    path, reached = shortest_path(adjacency, source_id, target_id)
                    reachable = path is not None
                    reachable_queries += int(reachable)
                    containment_branch = ""
                    if reachable:
                        if relation == "incomparable":
                            containment_branch = "FRLL-C1DX"
                        else:
                            containment_branch = "FRLL-C1DC"
                        containment_dispositions.add(containment_branch)
                        witness = _path_witness(
                            pair_index=pair.pair_index,
                            path=path,
                            vertices=vertices,
                            edge_donors=edge_donors,
                            modulus=modulus,
                        )
                        witness_handle.write(_compact_json(witness) + "\n")
                        witness_handle.flush()
                    pair_writer.writerow(
                        {
                            "schema_version": SCHEMA_VERSION,
                            "pair_index": pair.pair_index,
                            "left_profile_index": pair.left_profile_index,
                            "right_profile_index": pair.right_profile_index,
                            "source_profile_index": vertices[source_id].profile_index,
                            "target_profile_index": vertices[target_id].profile_index,
                            "common_endpoint": left.end_residue,
                            "ideal_relation": relation,
                            "reachable": int(reachable),
                            "shortest_path_length": "" if path is None else len(path) - 1,
                            "reachable_vertices": reached,
                            "return_branch": "FRLL-C1R" if reachable else "FRLL-C1T",
                            "containment_branch": containment_branch,
                        }
                    )
                    pair_handle.flush()
            metadata["collision_queries"] = collision_queries
            metadata["reachable_queries"] = reachable_queries
            metadata["return_disposition"] = "FRLL-C1R" if reachable_queries else "FRLL-C1T"
            metadata["containment_dispositions"] = sorted(containment_dispositions)
            metadata["status"] = "complete"
            metadata["stage"] = "complete"
            metadata["completed_unix"] = time.time()
            event_handle.write(
                _compact_json(
                    {
                        "event": "complete",
                        "return_disposition": metadata["return_disposition"],
                        "containment_dispositions": metadata["containment_dispositions"],
                        "depth_disposition": depth_disposition,
                    }
                )
                + "\n"
            )
            _flush(handles)
            _checkpoint(metadata, paths)

        metadata["graph_hashes"] = {
            "vertices": sha256_file(paths.vertices),
            "edges": sha256_file(paths.edges),
            "ranks": sha256_file(paths.ranks),
            "depths": sha256_file(paths.depths),
            "pairs": sha256_file(paths.pairs),
        }
        _checkpoint(metadata, paths)
        if out is not None:
            print(
                f"[complete] vertices={metadata['profiles_accepted']} edges={metadata['improving_edges']} "
                f"return={metadata['return_disposition']} depth={metadata['depth_disposition']}",
                file=out,
                flush=True,
            )
        return metadata
    except ProbeStopped as exc:
        metadata["status"] = "partial"
        metadata["stopped_by"] = str(exc)
        metadata["stage"] = "stopped"
        _append_jsonl(paths.failures, {"event": "stopped", "reason": str(exc)})
        _checkpoint(metadata, paths)
        if out is not None:
            print(f"[stopped] reason={exc}", file=out, flush=True)
        return metadata
    except Exception as exc:
        metadata["status"] = "failed"
        metadata["c0_disposition"] = metadata.get("c0_disposition") or "FRLL-C0X"
        metadata["failure"] = f"{type(exc).__name__}: {exc}"
        metadata["stage"] = "failed"
        _append_jsonl(
            paths.failures,
            {"event": "failure", "type": type(exc).__name__, "message": str(exc)},
        )
        _checkpoint(metadata, paths)
        if out is not None:
            print(f"[failure] {type(exc).__name__}: {exc}", file=out, flush=True)
        raise
    finally:
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)


def parse_args(argv: Sequence[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--profiles-input",
        type=Path,
        default=Path("working_data/endpoint-image-tractability/EIS-circuits-01-profiles.csv"),
    )
    parser.add_argument(
        "--collisions-input",
        type=Path,
        default=Path("working_data/endpoint-image-tractability/EIS-circuits-01-collisions.csv"),
    )
    parser.add_argument(
        "--rows-input",
        type=Path,
        default=Path("working_data/endpoint-image-tractability/EIS-circuits-01-rows.csv"),
    )
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path("working_data/fiberwise-rll/FRLL-c01-01"),
    )
    parser.add_argument("--checkpoint-every", type=int, default=500)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=600.0)
    parser.add_argument("--output-ceiling-bytes", type=int, default=256 * (1 << 20))
    parser.add_argument("--session-name", default="frll_c01_01")
    parser.add_argument("--log-path", type=Path, default=Path("working_data/fiberwise-rll/FRLL-c01-01.log"))
    parser.add_argument("--command", default="")
    return parser.parse_args(argv)


def main(argv: Sequence[str] | None = None) -> int:
    args = parse_args(argv)
    command = args.command or shlex.join([sys.executable, *sys.argv])
    metadata = run_probe(
        profiles_input=args.profiles_input,
        collisions_input=args.collisions_input,
        rows_input=args.rows_input,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        output_ceiling_bytes=args.output_ceiling_bytes,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
        out=sys.stdout,
    )
    return 0 if metadata["status"] == "complete" else 2


if __name__ == "__main__":
    raise SystemExit(main())
