#!/usr/bin/env python3
"""Build the exact compressed TFT-0 target/hole atlas."""

from __future__ import annotations

import argparse
import bisect
import csv
import hashlib
import json
import math
import os
import shlex
import signal
import sys
import time
from collections import Counter
from collections.abc import Callable, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_ia11_endpoint_audit import factor_prime_powers
from tools.probe_ia142_ar0a import RowSpec
from tools.probe_ia142_ed1 import _profile_from_bridge
from tools.probe_ut_charged_bridge import legal_bridges

SCHEMA_VERSION = "tft-t0-v1"
DEFAULT_SMALL_ROWS = Path("working_data/endpoint-image-tractability/EIS-rowtrans-01-rows.csv")
DEFAULT_LARGE_PROFILES = Path("working_data/endpoint-image-tractability/IA14.2-ap2a-01-profiles.csv")
DEFAULT_LARGE_IMAGE = Path("working_data/endpoint-image-tractability/IA14.2-ap2a-01-image.csv")
EXPECTED_SMALL_HASH = "80e585717a76709c1db74f129af2bcc2fc44a1ad4a93502e4501696c5d530682"
EXPECTED_LARGE_PROFILES_HASH = "221a05bf6314590b58d1a2c71f8122c06fc9b67ac6bee86f5a633509075e8744"
EXPECTED_LARGE_IMAGE_HASH = "2cdbb5cc078901c751e06ed521813cc130306d810ff3fb21fcf18fa6d6a70473"


PROFILE_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "profile_index",
    "flat_endpoint",
    "source",
)
FIBER_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "endpoint",
    "multiplicity",
    "preceding_gap_length",
    "following_gap_length",
)
GAP_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "gap_index",
    "left_endpoint",
    "right_endpoint",
    "first_missing",
    "last_missing",
    "gap_length",
    "dense_length_rank",
    "contains_zero",
)
GCD_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "target_gcd",
    "quotient_modulus",
    "targets",
    "occupied",
    "missing",
    "unit_envelope_size",
    "unit_envelope_orbits",
)
ORBIT_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "target_gcd",
    "quotient_modulus",
    "orbit_representative",
    "orbit_size",
    "occupied",
    "missing",
    "contains_zero",
)
TARGET_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "target",
    "labels",
    "occupied",
    "multiplicity",
    "target_gcd",
    "quotient_modulus",
    "orbit_representative",
    "orbit_size",
    "orbit_occupied",
    "left_endpoint",
    "right_endpoint",
    "gap_length",
    "dense_length_rank",
    "left_distance",
    "right_distance",
    "edge_distance",
    "zero_signature_match",
)
ROW_FIELDS = (
    "schema_version",
    "row_index",
    "n",
    "u",
    "z",
    "denominator",
    "source",
    "profiles",
    "occupied_targets",
    "missing_targets",
    "collision_excess",
    "maximum_multiplicity",
    "gaps",
    "maximum_gap_length",
    "zero_gap_length",
    "zero_edge_distance",
    "zero_gap_rank",
    "zero_signature_targets",
    "nonzero_zero_signature_aliases",
    "zero_signature_fraction_of_missing",
    "gcd_classes",
    "unit_envelope_orbits",
    "row_disposition",
)


@dataclass(frozen=True)
class OutputPaths:
    profile_endpoints: Path
    fibers: Path
    gaps: Path
    gcd_types: Path
    orbits: Path
    targets: Path
    rows: Path
    events: Path
    failures: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return (
            self.profile_endpoints,
            self.fibers,
            self.gaps,
            self.gcd_types,
            self.orbits,
            self.targets,
            self.rows,
            self.events,
            self.failures,
        )

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


@dataclass
class DeferredSignal:
    name: str | None = None

    def request(self, signum: int, _frame: object) -> None:
        if self.name is None:
            self.name = signal.Signals(signum).name


class ProbeStopped(RuntimeError):
    """Cooperative stop requested by signal or wall limit."""


Progress = Callable[[str, int, int | None, bool], None]


def output_paths(prefix: Path) -> OutputPaths:
    return OutputPaths(
        profile_endpoints=prefix.with_name(prefix.name + "-profile-endpoints.csv"),
        fibers=prefix.with_name(prefix.name + "-fibers.csv"),
        gaps=prefix.with_name(prefix.name + "-gaps.csv"),
        gcd_types=prefix.with_name(prefix.name + "-gcd-types.csv"),
        orbits=prefix.with_name(prefix.name + "-orbits.csv"),
        targets=prefix.with_name(prefix.name + "-targets.csv"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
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


def _durable_flush(handle: TextIO) -> None:
    handle.flush()
    os.fsync(handle.fileno())


def _write_atomic(path: Path, value: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = value if isinstance(value, str) else json.dumps(value, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    temporary.replace(path)


def _write_jsonl(handle: TextIO, record: dict[str, object]) -> None:
    handle.write(json.dumps(record, sort_keys=True, separators=(",", ":")) + "\n")
    _durable_flush(handle)


def _phi(value: int) -> int:
    if value == 1:
        return 1
    answer = value
    for prime, _, _ in factor_prime_powers(value):
        answer -= answer // prime
    return answer


def _all_divisors(value: int) -> tuple[int, ...]:
    divisors = [1]
    for prime, exponent, _ in factor_prime_powers(value):
        divisors = [base * prime**power for base in divisors for power in range(exponent + 1)]
    return tuple(sorted(divisors))


def _unit_envelope(modulus: int, progress: Progress | None = None) -> tuple[int, ...]:
    """Return <2,3> modulo ``modulus``; this equals the adjacent-root envelope."""
    if modulus == 1:
        return (0,)
    seen = {1}
    stack = [1]
    attempts = 0
    while stack:
        value = stack.pop()
        for generator in (2, 3):
            candidate = value * generator % modulus
            if candidate not in seen:
                seen.add(candidate)
                stack.append(candidate)
        attempts += 1
        if progress is not None and attempts % 50_000 == 0:
            progress("unit_envelope", attempts, None, False)
    if any(math.gcd(value, modulus) != 1 for value in seen):
        raise ArithmeticError("unit envelope contains a nonunit")
    return tuple(sorted(seen))


def _small_specs(path: Path) -> tuple[tuple[RowSpec, int, int], ...]:
    values: list[tuple[RowSpec, int, int]] = []
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            denominator_text = row.get("denominator") or row.get("D")
            if denominator_text is None:
                raise ValueError("small-row source has no determinant column")
            spec = RowSpec(
                n=int(row["n"]),
                u=int(row["u"]),
                z=int(row["z"]),
                denominator=int(denominator_text),
                expected_profiles=int(row["profiles"]),
            )
            values.append((spec, int(row["occupied_canonical_fibers"]), int(row["canonical_zero_count"])))
    if not values:
        raise ValueError("small-row source is empty")
    return tuple(values)


def _regenerate_image(
    spec: RowSpec,
    *,
    row_index: int,
    writer: csv.DictWriter,
    handle: TextIO,
    progress: Progress,
) -> Counter[int]:
    fibers: Counter[int] = Counter()
    for profile_index, bridge in enumerate(legal_bridges(spec.u, spec.z), start=1):
        profile, _ = _profile_from_bridge(spec, profile_index, bridge)
        fibers[profile.endpoint] += 1
        writer.writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "row_index": row_index,
                "n": spec.n,
                "u": spec.u,
                "z": spec.z,
                "denominator": spec.denominator,
                "profile_index": profile_index,
                "flat_endpoint": profile.endpoint,
                "source": "regenerated_flat",
            }
        )
        if profile_index % 5_000 == 0:
            _durable_flush(handle)
            progress("regenerating_profiles", profile_index, spec.expected_profiles, True)
        else:
            progress("regenerating_profiles", profile_index, spec.expected_profiles, False)
    if sum(fibers.values()) != spec.expected_profiles:
        raise ArithmeticError("regenerated profile count failed its source gate")
    _durable_flush(handle)
    return fibers


def _load_large_image(
    spec: RowSpec,
    *,
    row_index: int,
    profiles_path: Path,
    image_path: Path,
    writer: csv.DictWriter,
    handle: TextIO,
    progress: Progress,
) -> Counter[int]:
    fibers: Counter[int] = Counter()
    with profiles_path.open(newline="", encoding="utf-8") as source:
        for count, row in enumerate(csv.DictReader(source), start=1):
            if (int(row["n"]), int(row["u"]), int(row["z"]), int(row["denominator"])) != (
                spec.n,
                spec.u,
                spec.z,
                spec.denominator,
            ):
                raise ArithmeticError("large profile row identity changed")
            endpoint = int(row["flat_endpoint"])
            if not 0 <= endpoint < spec.denominator:
                raise ArithmeticError("large flat endpoint is outside its modulus")
            fibers[endpoint] += 1
            writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "profile_index": int(row["profile_index"]),
                    "flat_endpoint": endpoint,
                    "source": "pinned_ap2a",
                }
            )
            if count % 5_000 == 0:
                _durable_flush(handle)
                progress("reading_large_profiles", count, spec.expected_profiles, True)
            else:
                progress("reading_large_profiles", count, spec.expected_profiles, False)
    if sum(fibers.values()) != spec.expected_profiles:
        raise ArithmeticError("large profile population failed its gate")
    with image_path.open(newline="", encoding="utf-8") as source:
        pinned = {int(row["endpoint_residue"]) for row in csv.DictReader(source)}
    if pinned != set(fibers):
        raise ArithmeticError("large profile and image files disagree")
    _durable_flush(handle)
    return fibers


def _gap_records(occupied: Sequence[int], denominator: int) -> list[dict[str, int]]:
    if not occupied:
        raise ArithmeticError("endpoint image is empty")
    raw: list[dict[str, int]] = []
    for index, left in enumerate(occupied):
        right = occupied[(index + 1) % len(occupied)]
        length = (right - left - 1) % denominator
        if length:
            raw.append(
                {
                    "left_endpoint": left,
                    "right_endpoint": right,
                    "first_missing": (left + 1) % denominator,
                    "last_missing": (right - 1) % denominator,
                    "gap_length": length,
                    "contains_zero": 0,
                }
            )
    # Zero has the sole numeric boundary special case in the cyclic interval.
    for record in raw:
        left = record["left_endpoint"]
        right = record["right_endpoint"]
        record["contains_zero"] = int(left > right and 0 not in (left, right))
    ranks = {length: rank for rank, length in enumerate(sorted({r["gap_length"] for r in raw}, reverse=True), start=1)}
    for record in raw:
        record["dense_length_rank"] = ranks[record["gap_length"]]
    return raw


def _missing_geometry(
    target: int,
    occupied: Sequence[int],
    denominator: int,
    rank_by_length: dict[int, int],
) -> dict[str, int]:
    position = bisect.bisect_left(occupied, target)
    if position < len(occupied) and occupied[position] == target:
        left_gap = (target - occupied[position - 1] - 1) % denominator
        right_gap = (occupied[(position + 1) % len(occupied)] - target - 1) % denominator
        return {
            "left_endpoint": target,
            "right_endpoint": target,
            "gap_length": 0,
            "dense_length_rank": 0,
            "left_distance": 0,
            "right_distance": 0,
            "edge_distance": 0,
            "preceding_gap_length": left_gap,
            "following_gap_length": right_gap,
        }
    left = occupied[position - 1]
    right = occupied[position % len(occupied)]
    left_distance = (target - left) % denominator
    right_distance = (right - target) % denominator
    length = left_distance + right_distance - 1
    return {
        "left_endpoint": left,
        "right_endpoint": right,
        "gap_length": length,
        "dense_length_rank": rank_by_length[length],
        "left_distance": left_distance,
        "right_distance": right_distance,
        "edge_distance": min(left_distance, right_distance),
        "preceding_gap_length": 0,
        "following_gap_length": 0,
    }


def _signature_targets(gaps: Sequence[dict[str, int]], denominator: int, length: int, edge: int) -> list[int]:
    targets: set[int] = set()
    for gap in gaps:
        if gap["gap_length"] != length or edge < 1 or edge > (length + 1) // 2:
            continue
        left = gap["left_endpoint"]
        targets.add((left + edge) % denominator)
        targets.add((left + length + 1 - edge) % denominator)
    return sorted(targets)


def _target_labels(
    spec: RowSpec,
    occupied: Sequence[int],
    gaps: Sequence[dict[str, int]],
    zero_aliases: Sequence[int],
) -> dict[int, set[str]]:
    labels: dict[int, set[str]] = {}

    def add(value: int, label: str) -> None:
        labels.setdefault(value % spec.denominator, set()).add(label)

    add(0, "zero")
    add(1, "empty_or_mechanical_anchor")
    for value in range(1, 9):
        add(value, f"literal_plus_{value}")
        add(-value, f"literal_minus_{value}")
    for numerator in range(8):
        add((numerator * spec.denominator) // 8, f"normalized_{numerator}_of_8")
    for alias in zero_aliases[:32]:
        add(alias, "zero_signature_alias_low")
    for alias in zero_aliases[-32:]:
        add(alias, "zero_signature_alias_high")
    if gaps:
        maximum = max(gap["gap_length"] for gap in gaps)
        for gap in gaps:
            if gap["gap_length"] == maximum:
                left = gap["left_endpoint"]
                add((left + 1) % spec.denominator, "maximum_gap_first")
                add((left + maximum) % spec.denominator, "maximum_gap_last")
                add((left + (maximum + 1) // 2) % spec.denominator, "maximum_gap_midpoint")
    zero_position = bisect.bisect_left(occupied, 0)
    for offset in range(1, 5):
        add(occupied[(zero_position - offset) % len(occupied)], f"zero_near_occupied_left_{offset}")
        add(occupied[(zero_position + offset - 1) % len(occupied)], f"zero_near_occupied_right_{offset}")
    return labels


def _orbit_facts(
    target: int,
    denominator: int,
    occupied_set: set[int],
    groups: dict[int, tuple[int, ...]],
) -> tuple[int, int, int]:
    common = math.gcd(target, denominator)
    modulus = denominator // common
    if modulus == 1:
        return 0, 1, int(0 in occupied_set)
    group = groups[modulus]
    unit = target // common
    values = {common * (unit * multiplier % modulus) for multiplier in group}
    return min(values), len(values), sum(value in occupied_set for value in values)


def _write_orbits(  # noqa: C901
    *,
    spec: RowSpec,
    row_index: int,
    occupied_set: set[int],
    gcd_writer: csv.DictWriter,
    orbit_writer: csv.DictWriter,
    gcd_handle: TextIO,
    orbit_handle: TextIO,
    progress: Progress,
) -> tuple[int, int, dict[int, tuple[int, ...]]]:
    target_total = 0
    orbit_total = 0
    groups: dict[int, tuple[int, ...]] = {}
    for common in _all_divisors(spec.denominator):
        modulus = spec.denominator // common
        if modulus == 1:
            group = (0,)
            orbit_data = [(0, 1, int(0 in occupied_set))]
        else:
            group = _unit_envelope(modulus, progress)
            groups[modulus] = group
            visited = bytearray(modulus)
            orbit_data: list[tuple[int, int, int]] = []
            scanned = 0
            for unit in range(1, modulus):
                if visited[unit] or math.gcd(unit, modulus) != 1:
                    continue
                coset = tuple(unit * multiplier % modulus for multiplier in group)
                if len(set(coset)) != len(group):
                    raise ArithmeticError("unit coset changed orbit size")
                for value in coset:
                    visited[value] = 1
                representative = common * min(coset)
                occupied_count = sum(common * value in occupied_set for value in coset)
                orbit_data.append((representative, len(coset), occupied_count))
                scanned += len(coset)
                if scanned % 50_000 < len(coset):
                    progress("partitioning_unit_orbits", scanned, _phi(modulus), True)
            if scanned != _phi(modulus):
                raise ArithmeticError("unit cosets failed to partition their gcd class")
        class_targets = sum(item[1] for item in orbit_data)
        expected_targets = _phi(modulus)
        if class_targets != expected_targets:
            raise ArithmeticError("orbit target count failed its gcd-class gate")
        class_occupied = sum(item[2] for item in orbit_data)
        actual_occupied = sum(math.gcd(value, spec.denominator) == common for value in occupied_set)
        if class_occupied != actual_occupied:
            raise ArithmeticError("orbit occupancy failed its gcd-class gate")
        gcd_writer.writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "row_index": row_index,
                "n": spec.n,
                "u": spec.u,
                "z": spec.z,
                "denominator": spec.denominator,
                "target_gcd": common,
                "quotient_modulus": modulus,
                "targets": class_targets,
                "occupied": class_occupied,
                "missing": class_targets - class_occupied,
                "unit_envelope_size": len(group),
                "unit_envelope_orbits": len(orbit_data),
            }
        )
        for representative, size, occupied_count in orbit_data:
            orbit_writer.writerow(
                {
                    "schema_version": SCHEMA_VERSION,
                    "row_index": row_index,
                    "n": spec.n,
                    "u": spec.u,
                    "z": spec.z,
                    "denominator": spec.denominator,
                    "target_gcd": common,
                    "quotient_modulus": modulus,
                    "orbit_representative": representative,
                    "orbit_size": size,
                    "occupied": occupied_count,
                    "missing": size - occupied_count,
                    "contains_zero": int(modulus == 1),
                }
            )
            orbit_total += 1
        target_total += class_targets
        _durable_flush(gcd_handle)
        _durable_flush(orbit_handle)
        progress("partitioning_unit_orbits", target_total, spec.denominator, True)
    if target_total != spec.denominator:
        raise ArithmeticError("gcd/orbit partition does not cover every target")
    return len(_all_divisors(spec.denominator)), orbit_total, groups


def _analyze_row(  # noqa: C901, PLR0913, PLR0915
    *,
    spec: RowSpec,
    row_index: int,
    source: str,
    fibers: Counter[int],
    writers: dict[str, csv.DictWriter],
    handles: dict[str, TextIO],
    progress: Progress,
) -> dict[str, object]:
    if not fibers or any(not 0 <= value < spec.denominator for value in fibers):
        raise ArithmeticError("flat endpoint image is invalid")
    if fibers.get(0, 0):
        raise ArithmeticError("zero endpoint found in TFT-0 input")
    occupied = sorted(fibers)
    occupied_set = set(occupied)
    gaps = _gap_records(occupied, spec.denominator)
    if sum(gap["gap_length"] for gap in gaps) + len(occupied) != spec.denominator:
        raise ArithmeticError("fiber and gap tables do not cover the target circle")
    gap_by_left = {gap["left_endpoint"]: gap for gap in gaps}
    rank_by_length = {gap["gap_length"]: gap["dense_length_rank"] for gap in gaps}
    for index, endpoint in enumerate(occupied):
        preceding_left = occupied[index - 1]
        writers["fibers"].writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "row_index": row_index,
                "n": spec.n,
                "u": spec.u,
                "z": spec.z,
                "denominator": spec.denominator,
                "endpoint": endpoint,
                "multiplicity": fibers[endpoint],
                "preceding_gap_length": gap_by_left.get(preceding_left, {}).get("gap_length", 0),
                "following_gap_length": gap_by_left.get(endpoint, {}).get("gap_length", 0),
            }
        )
        if (index + 1) % 5_000 == 0:
            _durable_flush(handles["fibers"])
            progress("writing_fibers", index + 1, len(occupied), True)
    for gap_index, gap in enumerate(gaps, start=1):
        writers["gaps"].writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "row_index": row_index,
                "n": spec.n,
                "u": spec.u,
                "z": spec.z,
                "denominator": spec.denominator,
                "gap_index": gap_index,
                **gap,
            }
        )
        if gap_index % 5_000 == 0:
            _durable_flush(handles["gaps"])
            progress("writing_gaps", gap_index, len(gaps), True)
    _durable_flush(handles["fibers"])
    _durable_flush(handles["gaps"])

    zero_geometry = _missing_geometry(0, occupied, spec.denominator, rank_by_length)
    zero_signature_targets = _signature_targets(
        gaps,
        spec.denominator,
        zero_geometry["gap_length"],
        zero_geometry["edge_distance"],
    )
    if 0 not in zero_signature_targets:
        raise ArithmeticError("zero is absent from its own gap signature")
    aliases = [target for target in zero_signature_targets if target != 0]
    labels = _target_labels(spec, occupied, gaps, aliases)

    gcd_classes, orbit_count, groups = _write_orbits(
        spec=spec,
        row_index=row_index,
        occupied_set=occupied_set,
        gcd_writer=writers["gcd_types"],
        orbit_writer=writers["orbits"],
        gcd_handle=handles["gcd_types"],
        orbit_handle=handles["orbits"],
        progress=progress,
    )
    for target in sorted(labels):
        geometry = _missing_geometry(target, occupied, spec.denominator, rank_by_length)
        representative, orbit_size, orbit_occupied = _orbit_facts(
            target,
            spec.denominator,
            occupied_set,
            groups,
        )
        common = math.gcd(target, spec.denominator)
        writers["targets"].writerow(
            {
                "schema_version": SCHEMA_VERSION,
                "row_index": row_index,
                "n": spec.n,
                "u": spec.u,
                "z": spec.z,
                "denominator": spec.denominator,
                "target": target,
                "labels": ";".join(sorted(labels[target])),
                "occupied": int(target in occupied_set),
                "multiplicity": fibers.get(target, 0),
                "target_gcd": common,
                "quotient_modulus": spec.denominator // common,
                "orbit_representative": representative,
                "orbit_size": orbit_size,
                "orbit_occupied": orbit_occupied,
                "left_endpoint": geometry["left_endpoint"],
                "right_endpoint": geometry["right_endpoint"],
                "gap_length": geometry["gap_length"],
                "dense_length_rank": geometry["dense_length_rank"],
                "left_distance": geometry["left_distance"],
                "right_distance": geometry["right_distance"],
                "edge_distance": geometry["edge_distance"],
                "zero_signature_match": int(
                    target not in occupied_set
                    and (geometry["gap_length"], geometry["edge_distance"])
                    == (zero_geometry["gap_length"], zero_geometry["edge_distance"])
                ),
            }
        )
    _durable_flush(handles["targets"])
    signature_fraction = len(zero_signature_targets) / (spec.denominator - len(occupied))
    if signature_fraction >= 0.25:
        disposition = "TFT-0N"
    elif aliases:
        disposition = "TFT-0G"
    else:
        disposition = "TFT-0U"
    row_record: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "row_index": row_index,
        "n": spec.n,
        "u": spec.u,
        "z": spec.z,
        "denominator": spec.denominator,
        "source": source,
        "profiles": sum(fibers.values()),
        "occupied_targets": len(occupied),
        "missing_targets": spec.denominator - len(occupied),
        "collision_excess": sum(fibers.values()) - len(occupied),
        "maximum_multiplicity": max(fibers.values()),
        "gaps": len(gaps),
        "maximum_gap_length": max(gap["gap_length"] for gap in gaps),
        "zero_gap_length": zero_geometry["gap_length"],
        "zero_edge_distance": zero_geometry["edge_distance"],
        "zero_gap_rank": zero_geometry["dense_length_rank"],
        "zero_signature_targets": len(zero_signature_targets),
        "nonzero_zero_signature_aliases": len(aliases),
        "zero_signature_fraction_of_missing": f"{signature_fraction:.17g}",
        "gcd_classes": gcd_classes,
        "unit_envelope_orbits": orbit_count,
        "row_disposition": disposition,
    }
    writers["rows"].writerow(row_record)
    _durable_flush(handles["rows"])
    return row_record


def _summary_text(state: dict[str, object], paths: OutputPaths) -> str:
    return f"""# TFT-0 Complete Target/Hole Atlas 01 — Operational Manifest

Status: {state["status"]}

Panel disposition: `{state.get("panel_disposition", "not_reached")}`

Exact domain: {state.get("rows_expected", 0)} complete coprime positive rows;
canonical flat endpoint coordinates only.

Counters: rows completed {state.get("rows_completed", 0)}, profiles
processed {state.get("profiles_processed", 0)}, occupied targets
{state.get("occupied_targets", 0)}, missing targets
{state.get("missing_targets", 0)}, unit-envelope orbits
{state.get("unit_envelope_orbits", 0)}.

Artifacts:

- `{paths.profile_endpoints}`
- `{paths.fibers}`
- `{paths.gaps}`
- `{paths.gcd_types}`
- `{paths.orbits}`
- `{paths.targets}`
- `{paths.rows}`
- `{paths.events}`
- `{paths.failures}`
- `{paths.checkpoint}`

Command: `{state.get("command", "")}`

Session: `{state.get("session", "")}`

Log: `{state.get("log_path", "")}`

The fiber/gap and gcd/orbit tables are exact compressed partitions of every
ambient target. Image-derived coordinates are calibration answers, not
admissible primitive observations for a later certificate. No finite-row
pattern is extrapolated.
"""


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    small_rows_path: Path,
    large_profiles_path: Path | None,
    large_image_path: Path | None,
    output_prefix: Path,
    expected_small_hash: str | None,
    expected_large_profiles_hash: str | None,
    expected_large_image_hash: str | None,
    expected_small_profiles: int | None,
    heartbeat_seconds: float,
    wall_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite {existing[0]}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    hashes = {"small_rows": sha256_file(small_rows_path)}
    if expected_small_hash is not None and hashes["small_rows"] != expected_small_hash:
        raise ArithmeticError("small-row source hash failed")
    if (large_profiles_path is None) != (large_image_path is None):
        raise ValueError("large profiles and image must be supplied together")
    if large_profiles_path is not None and large_image_path is not None:
        hashes["large_profiles"] = sha256_file(large_profiles_path)
        hashes["large_image"] = sha256_file(large_image_path)
        if expected_large_profiles_hash is not None and hashes["large_profiles"] != expected_large_profiles_hash:
            raise ArithmeticError("large profile source hash failed")
        if expected_large_image_hash is not None and hashes["large_image"] != expected_large_image_hash:
            raise ArithmeticError("large image source hash failed")
    small_rows = _small_specs(small_rows_path)
    actual_small_profiles = sum(spec.expected_profiles for spec, _, _ in small_rows)
    if expected_small_profiles is not None and actual_small_profiles != expected_small_profiles:
        raise ArithmeticError("small-row profile total failed")
    row_inputs: list[tuple[RowSpec, str, int]] = [
        (spec, "regenerated_flat", source_zero_count) for spec, _, source_zero_count in small_rows
    ]
    if large_profiles_path is not None:
        row_inputs.append((RowSpec(27, 17, 10, 5_077_565, 312_455), "pinned_ap2a", 0))

    handles: dict[str, TextIO] = {}
    writers: dict[str, csv.DictWriter] = {}
    field_map = {
        "profile_endpoints": PROFILE_FIELDS,
        "fibers": FIBER_FIELDS,
        "gaps": GAP_FIELDS,
        "gcd_types": GCD_FIELDS,
        "orbits": ORBIT_FIELDS,
        "targets": TARGET_FIELDS,
        "rows": ROW_FIELDS,
    }
    for name, fields in field_map.items():
        handle = getattr(paths, name).open("x", newline="", encoding="utf-8")
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        _durable_flush(handle)
        handles[name] = handle
        writers[name] = writer
    events_handle = paths.events.open("x", encoding="utf-8")
    failures_handle = paths.failures.open("x", encoding="utf-8")
    handles["events"] = events_handle
    handles["failures"] = failures_handle

    started = time.monotonic()
    last_heartbeat = started
    stopper = DeferredSignal()
    previous_handlers: dict[int, object] = {}
    for signum in (signal.SIGINT, signal.SIGTERM):
        previous_handlers[signum] = signal.signal(signum, stopper.request)
    state: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "status": "running",
        "stage": "initializing",
        "rows_expected": len(row_inputs),
        "rows_completed": 0,
        "profiles_processed": 0,
        "occupied_targets": 0,
        "missing_targets": 0,
        "unit_envelope_orbits": 0,
        "current_row": None,
        "current_progress": 0,
        "current_total": None,
        "source_hashes": hashes,
        "command": command,
        "session": session_name,
        "log_path": str(log_path),
    }

    def persist() -> None:
        state["elapsed_seconds"] = round(time.monotonic() - started, 6)
        _write_atomic(paths.checkpoint, state)
        _write_atomic(paths.summary, _summary_text(state, paths))

    def progress(stage: str, current: int, total: int | None, force: bool) -> None:
        nonlocal last_heartbeat
        state["stage"] = stage
        state["current_progress"] = current
        state["current_total"] = total
        now = time.monotonic()
        if stopper.name is not None:
            persist()
            raise ProbeStopped(f"stopped by {stopper.name}")
        if now - started > wall_seconds:
            persist()
            raise ProbeStopped("wall ceiling reached")
        if force or now - last_heartbeat >= heartbeat_seconds:
            persist()
            print(
                f"[heartbeat] row={state['current_row']} stage={stage} progress={current}/{total} "
                f"elapsed={now - started:.1f}s",
                file=out,
                flush=True,
            )
            last_heartbeat = now

    _write_jsonl(
        events_handle,
        {
            "schema_version": SCHEMA_VERSION,
            "event": "start",
            "rows": [asdict(item[0]) for item in row_inputs],
            "hashes": hashes,
            "command": command,
            "session": session_name,
        },
    )
    persist()
    print(f"[start] rows={len(row_inputs)}", file=out, flush=True)
    row_records: list[dict[str, object]] = []
    try:
        for row_index, (spec, source, source_zero_count) in enumerate(row_inputs, start=1):
            state["current_row"] = f"{spec.n}:{spec.u}"
            if source_zero_count != 0:
                raise ArithmeticError("source reported a canonical zero endpoint")
            if source == "regenerated_flat":
                fibers = _regenerate_image(
                    spec,
                    row_index=row_index,
                    writer=writers["profile_endpoints"],
                    handle=handles["profile_endpoints"],
                    progress=progress,
                )
            else:
                if large_profiles_path is None or large_image_path is None:
                    raise AssertionError("large input paths disappeared")
                fibers = _load_large_image(
                    spec,
                    row_index=row_index,
                    profiles_path=large_profiles_path,
                    image_path=large_image_path,
                    writer=writers["profile_endpoints"],
                    handle=handles["profile_endpoints"],
                    progress=progress,
                )
                if len(fibers) != 307_338:
                    raise ArithmeticError("large image size failed its pinned gate")
            record = _analyze_row(
                spec=spec,
                row_index=row_index,
                source=source,
                fibers=fibers,
                writers=writers,
                handles=handles,
                progress=progress,
            )
            row_records.append(record)
            state["rows_completed"] = row_index
            state["profiles_processed"] = int(state["profiles_processed"]) + int(record["profiles"])
            state["occupied_targets"] = int(state["occupied_targets"]) + int(record["occupied_targets"])
            state["missing_targets"] = int(state["missing_targets"]) + int(record["missing_targets"])
            state["unit_envelope_orbits"] = int(state["unit_envelope_orbits"]) + int(record["unit_envelope_orbits"])
            _write_jsonl(events_handle, {"schema_version": SCHEMA_VERSION, "event": "row_complete", **record})
            progress("row_complete", row_index, len(row_inputs), True)
        if all(record["row_disposition"] == "TFT-0N" for record in row_records):
            panel = "TFT-0N"
        elif any(record["row_disposition"] == "TFT-0U" for record in row_records):
            panel = "TFT-0U"
        else:
            panel = "TFT-0G"
        state["panel_disposition"] = panel
        state["row_disposition_counts"] = dict(Counter(str(record["row_disposition"]) for record in row_records))
        state["status"] = "complete"
        state["stage"] = "complete"
        state["current_progress"] = len(row_inputs)
        state["current_total"] = len(row_inputs)
        persist()
        _write_jsonl(events_handle, {"schema_version": SCHEMA_VERSION, "event": "complete", **state})
        print(f"[complete] disposition={panel} rows={len(row_records)}", file=out, flush=True)
    except ProbeStopped as error:
        state["status"] = "stopped"
        state["stop_reason"] = str(error)
        persist()
        _write_jsonl(events_handle, {"schema_version": SCHEMA_VERSION, "event": "stopped", **state})
        print(f"[stopped] {error}", file=out, flush=True)
    except Exception as error:
        state["status"] = "failed"
        state["failure"] = f"{type(error).__name__}: {error}"
        persist()
        _write_jsonl(failures_handle, {"schema_version": SCHEMA_VERSION, "event": "failure", **state})
        print(f"[failed] {state['failure']}", file=out, flush=True)
        raise
    finally:
        for signum, handler in previous_handlers.items():
            signal.signal(signum, handler)
        for handle in handles.values():
            handle.close()
    return state


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--small-rows-path", type=Path, default=DEFAULT_SMALL_ROWS)
    parser.add_argument("--large-profiles-path", type=Path, default=DEFAULT_LARGE_PROFILES)
    parser.add_argument("--large-image-path", type=Path, default=DEFAULT_LARGE_IMAGE)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--expected-small-hash", default=EXPECTED_SMALL_HASH)
    parser.add_argument("--expected-large-profiles-hash", default=EXPECTED_LARGE_PROFILES_HASH)
    parser.add_argument("--expected-large-image-hash", default=EXPECTED_LARGE_IMAGE_HASH)
    parser.add_argument("--expected-small-profiles", type=int, default=216_245)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--wall-seconds", type=float, default=3_600.0)
    parser.add_argument("--session-name", default="tft_t0_01")
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = _parser()
    args = parser.parse_args(argv)
    command = shlex.join([sys.executable, *sys.argv])
    state = run_probe(
        small_rows_path=args.small_rows_path,
        large_profiles_path=args.large_profiles_path,
        large_image_path=args.large_image_path,
        output_prefix=args.output_prefix,
        expected_small_hash=args.expected_small_hash,
        expected_large_profiles_hash=args.expected_large_profiles_hash,
        expected_large_image_hash=args.expected_large_image_hash,
        expected_small_profiles=args.expected_small_profiles,
        heartbeat_seconds=args.heartbeat_seconds,
        wall_seconds=args.wall_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=command,
    )
    return 0 if state["status"] == "complete" else 2


if __name__ == "__main__":
    raise SystemExit(main())
