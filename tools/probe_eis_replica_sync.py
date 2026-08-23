#!/usr/bin/env python3
"""Analyze exact replica and synchronization signatures on the EIS frontier."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import signal
import sys
import time
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from itertools import combinations
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_eis_pareto_frontier import Coordinates, coordinates_from_record

ATLAS_SHA256 = "3cee0a809e77e61872ffa1ee802b42175db4e9488ad1a024e6b558632bd618a6"
ATLAS_RECORDS = 124_462
FRONTIER_SHA256 = "f7c4e058e3bdede41f01409b78710676b57e1ea84a8e35329616a067e061764c"
FRONTIER_RECORDS = 869
GLOBAL_CLASSES = 244
GLOBAL_MEMBERS = 245
SCHEMA_VERSION = 1

ROW_FIELDS = (
    "schema_version",
    "n",
    "u",
    "D",
    "frontier_necklaces",
    "frontier_roots",
    "touched_fibers",
    "singleton_fibers",
    "multiple_fibers",
    "indexed_fiber_roots",
    "pairs",
    "triples",
    "cyclic_reuse_pairs",
    "critical_reuse_pairs",
    "critical_fresh_pairs",
    "periodic_difference_pairs",
    "same_critical_triples",
    "same_necklace_triples",
    "max_fiber_size",
    "min_hamming_support",
    "max_common_cyclic_arc",
    "min_difference_period",
    "status",
)


@dataclass(frozen=True)
class RootRecord:
    """One exact rooted word reconstructed from the Phase-01 atlas."""

    n: int
    u: int
    determinant: int
    necklace: str
    shift: int
    word: str
    numerator: int
    residue: int
    critical_sigma: int
    critical_k: int
    critical_weight: int
    prefix_residue: int
    suffix_residue: int

    @property
    def identity(self) -> str:
        return f"{self.n}:{self.u}:{self.necklace}:{self.shift}"

    @property
    def critical_type(self) -> tuple[int, int]:
        return self.critical_sigma, self.critical_k


@dataclass(frozen=True)
class OutputPaths:
    population: Path
    fibers: Path
    pairs: Path
    triples: Path
    rows: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.population, self.fibers, self.pairs, self.triples, self.rows, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


def output_paths(prefix: Path) -> OutputPaths:
    """Return durable output paths for a replica probe prefix."""
    return OutputPaths(
        population=prefix.with_name(prefix.name + "-population.jsonl"),
        fibers=prefix.with_name(prefix.name + "-fibers.jsonl"),
        pairs=prefix.with_name(prefix.name + "-pairs.jsonl"),
        triples=prefix.with_name(prefix.name + "-triples.jsonl"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def file_identity(path: Path) -> tuple[str, int]:
    """Return SHA-256 and line count for a file."""
    digest = hashlib.sha256()
    records = 0
    with path.open("rb") as handle:
        for line in handle:
            digest.update(line)
            records += 1
    return digest.hexdigest(), records


def rotate(word: str, shift: int) -> str:
    """Return the left cyclic rotation by ``shift``."""
    return word[shift:] + word[:shift]


def roots_from_atlas(record: dict[str, object]) -> tuple[RootRecord, ...]:
    """Reconstruct every typed root from one atlas necklace record."""
    n = int(record["n"])
    u = int(record["u"])
    determinant = int(record["D"])
    necklace = str(record["necklace"])
    numerators = tuple(int(value) for value in record["rho"])
    residues = tuple(int(value) for value in record["residue"])
    critical = tuple(record["critical"])
    if not (len(necklace) == len(numerators) == len(residues) == len(critical) == n):
        raise ArithmeticError("atlas root arrays have inconsistent lengths")
    roots: list[RootRecord] = []
    for shift, (numerator, residue, values) in enumerate(zip(numerators, residues, critical, strict=True)):
        sigma, k, weight, prefix_residue, suffix_residue = (int(value) for value in values)
        roots.append(
            RootRecord(
                n=n,
                u=u,
                determinant=determinant,
                necklace=necklace,
                shift=shift,
                word=rotate(necklace, shift),
                numerator=numerator,
                residue=residue,
                critical_sigma=sigma,
                critical_k=k,
                critical_weight=weight,
                prefix_residue=prefix_residue,
                suffix_residue=suffix_residue,
            )
        )
    if len({root.word for root in roots}) != n:
        raise ArithmeticError("selected primitive necklace did not produce n distinct roots")
    return tuple(roots)


def longest_common_prefix(left: str, right: str) -> int:
    """Return the exact rooted longest-common-prefix length."""
    return next((index for index, pair in enumerate(zip(left, right, strict=True)) if pair[0] != pair[1]), len(left))


def longest_common_suffix(left: str, right: str) -> int:
    """Return the exact rooted longest-common-suffix length."""
    return longest_common_prefix(left[::-1], right[::-1])


def longest_cyclic_run(mask: Sequence[bool], value: bool) -> int:
    """Return the longest cyclic run equal to ``value``."""
    n = len(mask)
    if n == 0:
        raise ValueError("mask must be nonempty")
    if all(bit == value for bit in mask):
        return n
    best = 0
    current = 0
    for bit in tuple(mask) * 2:
        if bit == value:
            current = min(n, current + 1)
            best = max(best, current)
        else:
            current = 0
    return best


def cyclic_support_runs(mask: Sequence[bool]) -> int:
    """Count nonempty cyclic runs in a Boolean support mask."""
    if not mask or not any(mask):
        return 0
    if all(mask):
        return 1
    return sum(bit and not mask[index - 1] for index, bit in enumerate(mask))


def least_period(values: Sequence[int]) -> int:
    """Return the least cyclic period dividing the sequence length."""
    n = len(values)
    if n == 0:
        raise ValueError("values must be nonempty")
    for period in range(1, n + 1):
        if n % period == 0 and all(values[index] == values[index % period] for index in range(n)):
            return period
    raise ArithmeticError("finite sequence had no period")


def pair_signature(left: RootRecord, right: RootRecord, pair_id: int) -> dict[str, object]:
    """Return every preregistered exact signature for one unordered pair."""
    if (left.n, left.u, left.determinant, left.residue) != (
        right.n,
        right.u,
        right.determinant,
        right.residue,
    ):
        raise ArithmeticError("pair roots do not share one exact fiber")
    numerator_difference = right.numerator - left.numerator
    quotient, remainder = divmod(numerator_difference, left.determinant)
    if remainder:
        raise ArithmeticError("fiber collision did not have an integral wrap quotient")
    support = tuple(a != b for a, b in zip(left.word, right.word, strict=True))
    signed_difference = tuple(int(b) - int(a) for a, b in zip(left.word, right.word, strict=True))
    hamming = sum(support)
    zero_run = longest_cyclic_run(support, False)
    common_arc = zero_run
    difference_period = least_period(signed_difference)
    same_type = left.critical_type == right.critical_type
    same_necklace = left.necklace == right.necklace
    return {
        "schema_version": SCHEMA_VERSION,
        "pair_id": pair_id,
        "n": left.n,
        "u": left.u,
        "D": left.determinant,
        "residue": left.residue,
        "left_id": left.identity,
        "right_id": right.identity,
        "left_word": left.word,
        "right_word": right.word,
        "left_rho": left.numerator,
        "right_rho": right.numerator,
        "wrap_quotient": quotient,
        "same_necklace": same_necklace,
        "same_critical_type": same_type,
        "critical_prefix_equal": same_type and left.word[: left.critical_k] == right.word[: right.critical_k],
        "critical_suffix_equal": same_type and left.word[left.critical_k :] == right.word[right.critical_k :],
        "lcp": longest_common_prefix(left.word, right.word),
        "lcs": longest_common_suffix(left.word, right.word),
        "hamming_support": hamming,
        "support_runs": cyclic_support_runs(support),
        "difference_arc": 0 if hamming == 0 else left.n - zero_run,
        "longest_common_cyclic_arc": common_arc,
        "difference_period": difference_period,
        "periodic_difference": difference_period < left.n,
        "reuse_class": ("cyclic_reuse" if same_necklace else "critical_reuse" if same_type else "critical_type_fresh"),
    }


def _write_json_line(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, separators=(",", ":"), sort_keys=True) + "\n")


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _checkpoint(
    path: Path,
    *,
    status: str,
    phase: str,
    processed: int,
    atlas_records: int,
    selected_necklaces: int,
    selected_roots: int,
    touched_fibers: int,
    indexed_roots: int,
    pairs: int,
    triples: int,
    command: str,
    session_name: str,
) -> None:
    _write_json_atomic(
        path,
        {
            "schema_version": SCHEMA_VERSION,
            "status": status,
            "phase": phase,
            "processed": processed,
            "atlas_records": atlas_records,
            "selected_necklaces": selected_necklaces,
            "selected_roots": selected_roots,
            "touched_fibers": touched_fibers,
            "indexed_roots": indexed_roots,
            "pairs": pairs,
            "triples": triples,
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def _summary_text(
    *,
    status: str,
    atlas_path: Path,
    frontier_path: Path,
    selected_necklaces: int,
    selected_roots: int,
    touched_fibers: int,
    indexed_roots: int,
    pairs: int,
    triples: int,
    command: str,
    session_name: str,
    paths: OutputPaths,
) -> str:
    log_path = paths.summary.with_name(paths.summary.name.removesuffix("-summary.md") + ".log")
    return f"""# EIS Replica Synchronization 01 Operational Manifest

Status: {status}

- Atlas input: `{atlas_path}`
- Frontier input: `{frontier_path}`
- Selected frontier necklaces: {selected_necklaces}
- Selected frontier roots: {selected_roots}
- Complete touched fibers: {touched_fibers}
- Indexed roots in touched fibers: {indexed_roots}
- Emitted unordered pairs: {pairs}
- Emitted unordered triples: {triples}
- Session: `{session_name}`
- Command: `{command}`
- Log: `{log_path}`
- Status checks: `screen -ls`; `tail -n 30 {log_path}`
- Population: `{paths.population}`
- Fibers: `{paths.fibers}`
- Pairs: `{paths.pairs}`
- Triples: `{paths.triples}`
- Row table: `{paths.rows}`
- Events: `{paths.events}`
- Terminal checkpoint: `{paths.checkpoint}`

This is an exact finite Phase-03 replica census on the pinned frontier-touched
fibers. It has no asymptotic, empirical-result, or theorem status.
"""


def _event(handle: TextIO, event: str, **payload: object) -> None:
    _write_json_line(handle, {"event": event, "time": time.time(), **payload})
    handle.flush()


def _frontier_classes(path: Path) -> tuple[dict[Coordinates, int], int]:
    classes: dict[Coordinates, int] = {}
    records = 0
    with path.open(encoding="utf-8") as handle:
        for line in handle:
            records += 1
            record = json.loads(line)
            if record["stratum"] != "all":
                continue
            coordinates = Coordinates(**record["coordinates"])
            if coordinates in classes:
                raise ArithmeticError("duplicate global coordinate class in frontier input")
            classes[coordinates] = int(record["class_members"])
    return classes, records


def run_probe(  # noqa: C901, PLR0915 - streamed three-phase orchestration
    *,
    atlas_path: Path,
    frontier_path: Path,
    output_prefix: Path,
    checkpoint_records: int,
    heartbeat_seconds: float,
    expected_atlas_sha256: str,
    expected_atlas_records: int,
    expected_frontier_sha256: str,
    expected_frontier_records: int,
    expected_global_classes: int,
    expected_global_members: int,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Recover frontier-touched fibers and emit exact pair/triple signatures."""
    if checkpoint_records <= 0 or heartbeat_seconds <= 0:
        raise ValueError("checkpoint and heartbeat values must be positive")
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing output: {existing[0]}")
    atlas_identity = file_identity(atlas_path)
    frontier_identity = file_identity(frontier_path)
    if atlas_identity != (expected_atlas_sha256, expected_atlas_records):
        raise ValueError(f"atlas input identity mismatch: {atlas_identity}")
    if frontier_identity != (expected_frontier_sha256, expected_frontier_records):
        raise ValueError(f"frontier input identity mismatch: {frontier_identity}")
    frontier_classes, frontier_records = _frontier_classes(frontier_path)
    if frontier_records != expected_frontier_records:
        raise ArithmeticError("frontier record count changed during read")
    if len(frontier_classes) != expected_global_classes:
        raise ArithmeticError("global frontier class count mismatch")
    if sum(frontier_classes.values()) != expected_global_members:
        raise ArithmeticError("global frontier member count mismatch")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    selected_records: list[dict[str, object]] = []
    selected_roots: dict[str, RootRecord] = {}
    selected_class_counts: Counter[Coordinates] = Counter()
    query_keys: set[tuple[int, int, int]] = set()
    expected_fiber_sizes: dict[tuple[int, int, int], int] = {}
    fiber_index: defaultdict[tuple[int, int, int], list[RootRecord]] = defaultdict(list)
    row_stats: defaultdict[tuple[int, int, int], Counter[str]] = defaultdict(Counter)
    status = "running"
    processed = 0
    indexed_roots = 0
    pair_count = 0
    triple_count = 0
    last_report = time.monotonic()
    started = time.monotonic()

    with (
        paths.population.open("x", encoding="utf-8") as population_handle,
        paths.fibers.open("x", encoding="utf-8") as fiber_handle,
        paths.pairs.open("x", encoding="utf-8") as pair_handle,
        paths.triples.open("x", encoding="utf-8") as triple_handle,
        paths.rows.open("x", newline="", encoding="utf-8") as row_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
    ):
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        row_writer.writeheader()
        row_handle.flush()
        _event(
            event_handle,
            "start",
            atlas=str(atlas_path),
            frontier=str(frontier_path),
            atlas_sha256=atlas_identity[0],
            frontier_sha256=frontier_identity[0],
            command=command,
            session_name=session_name,
        )
        _checkpoint(
            paths.checkpoint,
            status=status,
            phase="population",
            processed=0,
            atlas_records=expected_atlas_records,
            selected_necklaces=0,
            selected_roots=0,
            touched_fibers=0,
            indexed_roots=0,
            pairs=0,
            triples=0,
            command=command,
            session_name=session_name,
        )

        try:
            with atlas_path.open(encoding="utf-8") as atlas_handle:
                for record_index, line in enumerate(atlas_handle, start=1):
                    record = json.loads(line)
                    coordinates = coordinates_from_record(record)
                    if coordinates in frontier_classes:
                        roots = roots_from_atlas(record)
                        selected_records.append(record)
                        selected_class_counts[coordinates] += 1
                        _write_json_line(
                            population_handle,
                            {
                                "schema_version": SCHEMA_VERSION,
                                "atlas_record_index": record_index,
                                "class_members": frontier_classes[coordinates],
                                "coordinates": asdict(coordinates),
                                "record": record,
                            },
                        )
                        for root, stored_size in zip(roots, record["fiber_multiplicity"], strict=True):
                            if root.identity in selected_roots:
                                raise ArithmeticError("duplicate selected root identity")
                            selected_roots[root.identity] = root
                            key = (root.n, root.u, root.residue)
                            query_keys.add(key)
                            size = int(stored_size)
                            if key in expected_fiber_sizes and expected_fiber_sizes[key] != size:
                                raise ArithmeticError("selected roots disagree on stored fiber size")
                            expected_fiber_sizes[key] = size
                        row_key = (int(record["n"]), int(record["u"]), int(record["D"]))
                        row_stats[row_key]["frontier_necklaces"] += 1
                        row_stats[row_key]["frontier_roots"] += int(record["n"])
                    processed = record_index
                    now = time.monotonic()
                    if record_index % checkpoint_records == 0 or now - last_report >= heartbeat_seconds:
                        population_handle.flush()
                        _checkpoint(
                            paths.checkpoint,
                            status=status,
                            phase="population",
                            processed=record_index,
                            atlas_records=expected_atlas_records,
                            selected_necklaces=len(selected_records),
                            selected_roots=len(selected_roots),
                            touched_fibers=len(query_keys),
                            indexed_roots=0,
                            pairs=0,
                            triples=0,
                            command=command,
                            session_name=session_name,
                        )
                        print(
                            f"[progress] phase=population records={record_index}/{expected_atlas_records} "
                            f"necklaces={len(selected_records)} roots={len(selected_roots)}",
                            file=out,
                            flush=True,
                        )
                        last_report = now
            population_handle.flush()
            if processed != expected_atlas_records:
                raise ArithmeticError("population pass did not cover the atlas")
            if len(selected_records) != expected_global_members:
                raise ArithmeticError("recovered global frontier population has wrong size")
            if selected_class_counts != Counter(frontier_classes):
                raise ArithmeticError("recovered coordinate-class multiplicities do not reconcile")
            _event(
                event_handle,
                "population_complete",
                necklaces=len(selected_records),
                roots=len(selected_roots),
                fibers=len(query_keys),
            )

            processed = 0
            last_report = time.monotonic()
            with atlas_path.open(encoding="utf-8") as atlas_handle:
                for record_index, line in enumerate(atlas_handle, start=1):
                    record = json.loads(line)
                    for root in roots_from_atlas(record):
                        key = (root.n, root.u, root.residue)
                        if key in query_keys:
                            fiber_index[key].append(root)
                            indexed_roots += 1
                    processed = record_index
                    now = time.monotonic()
                    if record_index % checkpoint_records == 0 or now - last_report >= heartbeat_seconds:
                        _checkpoint(
                            paths.checkpoint,
                            status=status,
                            phase="index",
                            processed=record_index,
                            atlas_records=expected_atlas_records,
                            selected_necklaces=len(selected_records),
                            selected_roots=len(selected_roots),
                            touched_fibers=len(query_keys),
                            indexed_roots=indexed_roots,
                            pairs=0,
                            triples=0,
                            command=command,
                            session_name=session_name,
                        )
                        _event(
                            event_handle,
                            "index_progress",
                            records=record_index,
                            indexed_roots=indexed_roots,
                        )
                        print(
                            f"[progress] phase=index records={record_index}/{expected_atlas_records} "
                            f"indexed_roots={indexed_roots}",
                            file=out,
                            flush=True,
                        )
                        last_report = now
            if processed != expected_atlas_records or set(fiber_index) != query_keys:
                raise ArithmeticError("fiber-index pass did not cover every query")
            _event(event_handle, "index_complete", roots=indexed_roots, fibers=len(fiber_index))

            selected_fiber_assignments = 0
            for fiber_number, key in enumerate(sorted(fiber_index), start=1):
                n, u, residue = key
                roots = sorted(fiber_index[key], key=lambda root: (root.necklace, root.shift))
                if len(roots) != expected_fiber_sizes[key]:
                    raise ArithmeticError("indexed fiber size disagrees with Phase-01 multiplicity")
                if len({root.identity for root in roots}) != len(roots):
                    raise ArithmeticError("fiber index contains a duplicate root")
                if any((root.n, root.u, root.residue) != key for root in roots):
                    raise ArithmeticError("fiber index contains a mistyped root")
                selected_in_fiber = [root for root in roots if root.identity in selected_roots]
                selected_fiber_assignments += len(selected_in_fiber)
                determinant = roots[0].determinant
                row_key = (n, u, determinant)
                stats = row_stats[row_key]
                stats["touched_fibers"] += 1
                stats["singleton_fibers" if len(roots) == 1 else "multiple_fibers"] += 1
                stats["indexed_fiber_roots"] += len(roots)
                stats["max_fiber_size"] = max(stats["max_fiber_size"], len(roots))
                critical_histogram = Counter(f"{root.critical_sigma}:{root.critical_k}" for root in roots)
                necklace_histogram = Counter(root.necklace for root in roots)
                fiber_pair_ids: dict[tuple[str, str], int] = {}
                fiber_pairs = 0
                fiber_triples = 0

                for left, right in combinations(roots, 2):
                    pair_count += 1
                    fiber_pairs += 1
                    signature = pair_signature(left, right, pair_count)
                    pair_key = tuple(sorted((left.identity, right.identity)))
                    fiber_pair_ids[pair_key] = pair_count
                    _write_json_line(pair_handle, signature)
                    stats["pairs"] += 1
                    reuse_class = str(signature["reuse_class"])
                    stats[f"{reuse_class}_pairs"] += 1
                    stats["periodic_difference_pairs"] += int(signature["periodic_difference"])
                    hamming = int(signature["hamming_support"])
                    common_arc = int(signature["longest_common_cyclic_arc"])
                    difference_period = int(signature["difference_period"])
                    if not stats["min_hamming_support"] or hamming < stats["min_hamming_support"]:
                        stats["min_hamming_support"] = hamming
                    stats["max_common_cyclic_arc"] = max(stats["max_common_cyclic_arc"], common_arc)
                    if not stats["min_difference_period"] or difference_period < stats["min_difference_period"]:
                        stats["min_difference_period"] = difference_period

                for first, second, third in combinations(roots, 3):
                    triple_count += 1
                    fiber_triples += 1
                    identities = (first.identity, second.identity, third.identity)
                    pair_ids = tuple(
                        fiber_pair_ids[tuple(sorted((left, right)))] for left, right in combinations(identities, 2)
                    )
                    distinct_necklaces = len({first.necklace, second.necklace, third.necklace})
                    distinct_types = len({first.critical_type, second.critical_type, third.critical_type})
                    same_type = distinct_types == 1
                    same_necklace = distinct_necklaces == 1
                    _write_json_line(
                        triple_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "triple_id": triple_count,
                            "n": n,
                            "u": u,
                            "D": determinant,
                            "residue": residue,
                            "root_ids": identities,
                            "pair_ids": pair_ids,
                            "distinct_necklaces": distinct_necklaces,
                            "distinct_critical_types": distinct_types,
                            "same_critical_type": same_type,
                            "same_necklace": same_necklace,
                        },
                    )
                    stats["triples"] += 1
                    stats["same_critical_triples"] += int(same_type)
                    stats["same_necklace_triples"] += int(same_necklace)

                if fiber_pairs != math.comb(len(roots), 2) or fiber_triples != math.comb(len(roots), 3):
                    raise ArithmeticError("fiber pair/triple emission count failed")
                _write_json_line(
                    fiber_handle,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "fiber_id": fiber_number,
                        "n": n,
                        "u": u,
                        "D": determinant,
                        "residue": residue,
                        "fiber_size": len(roots),
                        "selected_roots": len(selected_in_fiber),
                        "root_ids": [root.identity for root in roots],
                        "necklace_histogram": dict(sorted(necklace_histogram.items())),
                        "critical_histogram": dict(sorted(critical_histogram.items())),
                        "pair_count": fiber_pairs,
                        "triple_count": fiber_triples,
                    },
                )
                fiber_handle.flush()
                pair_handle.flush()
                triple_handle.flush()
                _checkpoint(
                    paths.checkpoint,
                    status=status,
                    phase="analyze",
                    processed=fiber_number,
                    atlas_records=expected_atlas_records,
                    selected_necklaces=len(selected_records),
                    selected_roots=len(selected_roots),
                    touched_fibers=len(query_keys),
                    indexed_roots=indexed_roots,
                    pairs=pair_count,
                    triples=triple_count,
                    command=command,
                    session_name=session_name,
                )
                if fiber_number % 100 == 0 or fiber_number == len(fiber_index):
                    _event(
                        event_handle,
                        "analysis_progress",
                        fibers=fiber_number,
                        pairs=pair_count,
                        triples=triple_count,
                    )
                    print(
                        f"[progress] phase=analyze fibers={fiber_number}/{len(fiber_index)} "
                        f"pairs={pair_count} triples={triple_count}",
                        file=out,
                        flush=True,
                    )
            if selected_fiber_assignments != len(selected_roots):
                raise ArithmeticError("selected roots do not reconcile across fibers")

            for (n, u, determinant), stats in sorted(row_stats.items()):
                if stats["pairs"]:
                    classified_pairs = (
                        stats["cyclic_reuse_pairs"] + stats["critical_reuse_pairs"] + stats["critical_type_fresh_pairs"]
                    )
                    if classified_pairs != stats["pairs"]:
                        raise ArithmeticError("pair reuse classes do not reconcile")
                row_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": n,
                        "u": u,
                        "D": determinant,
                        "frontier_necklaces": stats["frontier_necklaces"],
                        "frontier_roots": stats["frontier_roots"],
                        "touched_fibers": stats["touched_fibers"],
                        "singleton_fibers": stats["singleton_fibers"],
                        "multiple_fibers": stats["multiple_fibers"],
                        "indexed_fiber_roots": stats["indexed_fiber_roots"],
                        "pairs": stats["pairs"],
                        "triples": stats["triples"],
                        "cyclic_reuse_pairs": stats["cyclic_reuse_pairs"],
                        "critical_reuse_pairs": stats["critical_reuse_pairs"],
                        "critical_fresh_pairs": stats["critical_type_fresh_pairs"],
                        "periodic_difference_pairs": stats["periodic_difference_pairs"],
                        "same_critical_triples": stats["same_critical_triples"],
                        "same_necklace_triples": stats["same_necklace_triples"],
                        "max_fiber_size": stats["max_fiber_size"],
                        "min_hamming_support": stats["min_hamming_support"],
                        "max_common_cyclic_arc": stats["max_common_cyclic_arc"],
                        "min_difference_period": stats["min_difference_period"],
                        "status": "complete",
                    }
                )
            row_handle.flush()
            status = "complete"
        except BaseException as error:
            status = "interrupted" if isinstance(error, KeyboardInterrupt) else "failed"
            _event(event_handle, status, error=repr(error))
            _checkpoint(
                paths.checkpoint,
                status=status,
                phase="failed",
                processed=processed,
                atlas_records=expected_atlas_records,
                selected_necklaces=len(selected_records),
                selected_roots=len(selected_roots),
                touched_fibers=len(query_keys),
                indexed_roots=indexed_roots,
                pairs=pair_count,
                triples=triple_count,
                command=command,
                session_name=session_name,
            )
            paths.summary.write_text(
                _summary_text(
                    status=status,
                    atlas_path=atlas_path,
                    frontier_path=frontier_path,
                    selected_necklaces=len(selected_records),
                    selected_roots=len(selected_roots),
                    touched_fibers=len(query_keys),
                    indexed_roots=indexed_roots,
                    pairs=pair_count,
                    triples=triple_count,
                    command=command,
                    session_name=session_name,
                    paths=paths,
                ),
                encoding="utf-8",
            )
            raise

        _event(
            event_handle,
            "complete",
            selected_necklaces=len(selected_records),
            selected_roots=len(selected_roots),
            fibers=len(query_keys),
            pairs=pair_count,
            triples=triple_count,
        )
        _checkpoint(
            paths.checkpoint,
            status=status,
            phase="complete",
            processed=len(query_keys),
            atlas_records=expected_atlas_records,
            selected_necklaces=len(selected_records),
            selected_roots=len(selected_roots),
            touched_fibers=len(query_keys),
            indexed_roots=indexed_roots,
            pairs=pair_count,
            triples=triple_count,
            command=command,
            session_name=session_name,
        )

    paths.summary.write_text(
        _summary_text(
            status=status,
            atlas_path=atlas_path,
            frontier_path=frontier_path,
            selected_necklaces=len(selected_records),
            selected_roots=len(selected_roots),
            touched_fibers=len(query_keys),
            indexed_roots=indexed_roots,
            pairs=pair_count,
            triples=triple_count,
            command=command,
            session_name=session_name,
            paths=paths,
        ),
        encoding="utf-8",
    )
    print(
        f"[complete] necklaces={len(selected_records)} roots={len(selected_roots)} "
        f"fibers={len(query_keys)} pairs={pair_count} triples={triple_count}",
        file=out,
        flush=True,
    )
    return {
        "status": status,
        "selected_necklaces": len(selected_records),
        "selected_roots": len(selected_roots),
        "touched_fibers": len(query_keys),
        "indexed_roots": indexed_roots,
        "pairs": pair_count,
        "triples": triple_count,
        "elapsed_seconds": time.monotonic() - started,
    }


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--atlas", type=Path, required=True)
    parser.add_argument("--frontier", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-records", type=int, default=1_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--expected-atlas-sha256", default=ATLAS_SHA256)
    parser.add_argument("--expected-atlas-records", type=int, default=ATLAS_RECORDS)
    parser.add_argument("--expected-frontier-sha256", default=FRONTIER_SHA256)
    parser.add_argument("--expected-frontier-records", type=int, default=FRONTIER_RECORDS)
    parser.add_argument("--expected-global-classes", type=int, default=GLOBAL_CLASSES)
    parser.add_argument("--expected-global-members", type=int, default=GLOBAL_MEMBERS)
    parser.add_argument("--session-name", default="eis_replica_01")
    parser.add_argument("--command", default="")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line probe."""
    arguments = build_parser().parse_args(argv)

    def interrupt(_signum: int, _frame: object) -> None:
        raise KeyboardInterrupt

    signal.signal(signal.SIGTERM, interrupt)
    signal.signal(signal.SIGINT, interrupt)
    run_probe(
        atlas_path=arguments.atlas,
        frontier_path=arguments.frontier,
        output_prefix=arguments.output_prefix,
        checkpoint_records=arguments.checkpoint_records,
        heartbeat_seconds=arguments.heartbeat_seconds,
        expected_atlas_sha256=arguments.expected_atlas_sha256,
        expected_atlas_records=arguments.expected_atlas_records,
        expected_frontier_sha256=arguments.expected_frontier_sha256,
        expected_frontier_records=arguments.expected_frontier_records,
        expected_global_classes=arguments.expected_global_classes,
        expected_global_members=arguments.expected_global_members,
        session_name=arguments.session_name,
        command=arguments.command,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
