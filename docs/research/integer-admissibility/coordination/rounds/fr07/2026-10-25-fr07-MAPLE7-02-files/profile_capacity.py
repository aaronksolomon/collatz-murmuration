#!/usr/bin/env python3
"""Fixed FR07 P2 native-residue capacity producer.

WRITE-ONLY preparation: publication/preregistration must precede execution.
The sole command-line argument is a new or empty output directory.

Domain: 56 original strict cells, exactly 1486 binary incoming-height
profiles per cell, 54 incoming edges, and source heights 0 through 9.
No root, literal-word, horizon, profile, or parameter expansion is supported.

Outputs are deterministic mathematical records.  This is an outer native
residue inventory, not an assertion of root/head/ARR occupancy or a cycle.
"""

from __future__ import annotations

import hashlib
import json
import math
from pathlib import Path
import resource
import signal
import sys
import time
from typing import Any, Iterable


N = 217976794617
U = 137528045312
Z = 80448749305
INCOMING_LENGTH = 54
CELL_COUNT = 56
PROFILE_COUNT = 1486
DESCRIPTION_COUNT = 83216
HEIGHTS = tuple(range(10))
WEIGHT_DENOMINATOR = 512
LOWER_X = 1 << 71
UPPER_X = 1 << 85
SOURCE_MODULUS = 3**54

WALL_SECONDS = 45
# Reserve a second for closing files and recording a controlled failure.
INTERNAL_DEADLINE_SECONDS = 44.0
ADDRESS_SPACE_BYTES = 256 * 1024 * 1024
OUTPUT_BYTES = 8 * 1024 * 1024
FAILURE_RESERVE_BYTES = 16 * 1024
SCHEMA_VERSION = "maple7-p2-capacity-v1"

COUNTER_KEYS = (
    "descriptions",
    "rejected_nonpositive_exponent",
    "rejected_incoming_nonreset",
    "rejected_source_not_reset",
    "rejected_source_cap",
    "accepted_descriptions",
    "duplicate_cell_source_descriptions",
    "distinct_cell_source_pairs",
)


class ProbeFailure(RuntimeError):
    """A controlled limit or fixed-domain invariant failure."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ProbeFailure(message)


def fresh_counters() -> dict[str, int]:
    return {key: 0 for key in COUNTER_KEYS}


def json_bytes(value: Any) -> bytes:
    return (
        json.dumps(value, ensure_ascii=True, sort_keys=True, indent=2) + "\n"
    ).encode("utf-8")


def compact_json_bytes(value: Any) -> bytes:
    return json.dumps(
        value, ensure_ascii=True, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


class Limits:
    def __init__(self) -> None:
        self.started = time.monotonic()

    @staticmethod
    def _alarm(_signum: int, _frame: Any) -> None:
        raise ProbeFailure("internal 44-second wall deadline reached")

    def install(self) -> None:
        soft, hard = resource.getrlimit(resource.RLIMIT_AS)
        finite = [ADDRESS_SPACE_BYTES]
        if soft != resource.RLIM_INFINITY:
            finite.append(soft)
        if hard != resource.RLIM_INFINITY:
            finite.append(hard)
        resource.setrlimit(resource.RLIMIT_AS, (min(finite), hard))
        signal.signal(signal.SIGALRM, self._alarm)
        signal.setitimer(signal.ITIMER_REAL, INTERNAL_DEADLINE_SECONDS)

    def check(self) -> None:
        if time.monotonic() - self.started >= INTERNAL_DEADLINE_SECONDS:
            raise ProbeFailure("internal 44-second wall deadline reached")

    @staticmethod
    def cancel_alarm() -> None:
        signal.setitimer(signal.ITIMER_REAL, 0.0)


class OutputBudget:
    def __init__(self, directory: Path, limits: Limits) -> None:
        self.directory = directory
        self.limits = limits
        self.bytes_written = 0

    def write_chunks(
        self, name: str, chunks: Iterable[bytes], *, failure: bool = False
    ) -> dict[str, Any]:
        limit = OUTPUT_BYTES if failure else OUTPUT_BYTES - FAILURE_RESERVE_BYTES
        digest = hashlib.sha256()
        size = 0
        # Exclusive creation preserves evidence and forbids overwriting a run.
        with (self.directory / name).open("xb") as stream:
            for chunk in chunks:
                if not failure:
                    self.limits.check()
                if self.bytes_written + len(chunk) > limit:
                    raise ProbeFailure("registered total output-byte ceiling reached")
                stream.write(chunk)
                self.bytes_written += len(chunk)
                size += len(chunk)
                digest.update(chunk)
        return {"sha256": digest.hexdigest(), "bytes": size}

    def write_json(self, name: str, value: Any) -> dict[str, Any]:
        return self.write_chunks(name, (json_bytes(value),))


def fixed_profiles() -> list[tuple[int, ...]]:
    # Cardinality followed by lexicographic order is the witness convention.
    profiles: list[tuple[int, ...]] = [()]
    profiles.extend((j,) for j in range(INCOMING_LENGTH))
    profiles.extend(
        (j, k)
        for j in range(INCOMING_LENGTH)
        for k in range(j + 1, INCOMING_LENGTH)
    )
    require(len(profiles) == PROFILE_COUNT, "profile count is not 1486")
    return profiles


def fixed_cells() -> list[tuple[int, int, int, tuple[int, ...]]]:
    require(N == U + Z, "fixed row does not satisfy n=u+z")
    require(math.gcd(U, Z) == 1, "fixed row does not have coprime u,z")
    cuts = sorted({(-Z) % U} | {(j * Z) % U for j in range(55)})
    require(len(cuts) == CELL_COUNT, "strict-cell count is not 56")
    require(cuts[0] == 0, "strict-cell cut list must start at zero")
    cells = []
    for cell in range(CELL_COUNT):
        left = cuts[cell]
        right = cuts[cell + 1] if cell + 1 < CELL_COUNT else U
        q = left + 1
        require(left < q < right, "left+1 is not inside a strict cell")
        # j=0 is edge s-54; j=53 is edge s-1. Python // is floor,
        # including the negative numerators in these backward phases.
        sigma = tuple(
            (q - (53 - j) * Z) // U - (q - (54 - j) * Z) // U
            for j in range(INCOMING_LENGTH)
        )
        require(all(bit in (0, 1) for bit in sigma), "nonbinary mechanical word")
        require(sum(sigma) in (31, 32), "unexpected incoming mechanical count")
        cells.append((left, right, q, sigma))
    return cells


def evaluate(output: OutputBudget, limits: Limits, progress: dict[str, int]) -> None:
    profiles = fixed_profiles()
    domain_cells = fixed_cells()
    inverse_two = {
        exponent: pow(1 << exponent, -1, SOURCE_MODULUS)
        for exponent in (85, 86, 87)
    }
    lower_by_height = tuple(1 << (h + 71) for h in HEIGHTS)
    upper_by_height = tuple(1 << (h + 76) for h in HEIGHTS)

    total = fresh_counters()
    cell_counters: list[dict[str, int]] = []
    cell_records: list[dict[str, Any]] = []
    candidates_by_cell: list[dict[int, tuple[int, ...]]] = []
    global_sources: set[int] = set()

    for cell, (left, right, q, sigma) in enumerate(domain_cells):
        limits.check()
        counters = fresh_counters()
        witnesses: dict[int, tuple[int, ...]] = {}

        for profile in profiles:
            if counters["descriptions"] % 64 == 0:
                limits.check()
            counters["descriptions"] += 1
            progress["descriptions_processed"] += 1

            prefix_exponent = 0
            numerator = 0
            last_exponent = 0
            valid = True
            for j in range(INCOMING_LENGTH):
                b_j = int(j in profile)
                b_next = int(j + 1 in profile)  # b_54=0 automatically.
                exponent = 1 + sigma[j] + b_j - b_next
                if exponent < 1:
                    valid = False
                    break
                # C_{j+1}=3 C_j+2^{e_0+...+e_{j-1}}.
                numerator = 3 * numerator + (1 << prefix_exponent)
                prefix_exponent += exponent
                last_exponent = exponent

            if not valid:
                counters["rejected_nonpositive_exponent"] += 1
                continue
            if last_exponent < 2:
                counters["rejected_incoming_nonreset"] += 1
                continue

            require(prefix_exponent in inverse_two, "unexpected total exponent")
            require(
                prefix_exponent == INCOMING_LENGTH + sum(sigma) + int(0 in profile),
                "profile exponent telescope failed",
            )
            source = (numerator * inverse_two[prefix_exponent]) % SOURCE_MODULUS
            # This is an invariant, not an additional source filter.
            require(source % 3 != 0, "incoming residue unexpectedly divisible by three")
            if source % 4 != 3:
                counters["rejected_source_not_reset"] += 1
                continue
            if not (LOWER_X < source < UPPER_X):
                counters["rejected_source_cap"] += 1
                continue

            counters["accepted_descriptions"] += 1
            if source in witnesses:
                counters["duplicate_cell_source_descriptions"] += 1
            else:
                witnesses[source] = profile

        counters["distinct_cell_source_pairs"] = len(witnesses)
        require(counters["descriptions"] == PROFILE_COUNT, "incomplete cell domain")
        require(
            counters["descriptions"]
            == counters["rejected_nonpositive_exponent"]
            + counters["rejected_incoming_nonreset"]
            + counters["rejected_source_not_reset"]
            + counters["rejected_source_cap"]
            + counters["accepted_descriptions"],
            "stage counters do not partition the descriptions",
        )
        require(
            counters["accepted_descriptions"]
            == counters["distinct_cell_source_pairs"]
            + counters["duplicate_cell_source_descriptions"],
            "cell deduplication counters disagree",
        )

        counts = [
            sum(lower_by_height[h] < source < upper_by_height[h] for source in witnesses)
            for h in HEIGHTS
        ]
        units = [counts[h] * (1 << (9 - h)) for h in HEIGHTS]
        cell_records.append(
            {
                "cell": cell,
                "left": str(left),
                "right": str(right),
                "q_sample": str(q),
                "sigma": list(sigma),
                "counts": counts,
                "weight_units512": units,
                "candidate_count": len(witnesses),
            }
        )
        cell_counters.append({"cell": cell, **counters})
        candidates_by_cell.append(witnesses)
        global_sources.update(witnesses)
        for key in COUNTER_KEYS:
            total[key] += counters[key]
        progress["cells_completed"] += 1

    require(total["descriptions"] == DESCRIPTION_COUNT, "domain is not 83216 descriptions")
    require(len(cell_records) == CELL_COUNT, "not all 56 cells were completed")

    eta_units = max(
        record["weight_units512"][h] for record in cell_records for h in HEIGHTS
    )
    maximizers = [
        {
            "cell": record["cell"],
            "height": h,
            "count": record["counts"][h],
            "weight_units512": eta_units,
        }
        for record in cell_records
        for h in HEIGHTS
        if record["weight_units512"][h] == eta_units
    ]

    global_hmin_counts = [0] * 10
    for source in global_sources:
        h_min = max(0, source.bit_length() - 76)
        require(h_min in HEIGHTS, "global minimum admissible height is outside0..9")
        require(
            lower_by_height[h_min] < source < upper_by_height[h_min],
            "global minimum-height source interval failed",
        )
        global_hmin_counts[h_min] += 1
    global_weight_units = sum(
        global_hmin_counts[h] * (1 << (9 - h)) for h in HEIGHTS
    )
    table = [
        [record["cell"], record["counts"], record["weight_units512"]]
        for record in cell_records
    ]
    table_sha256 = hashlib.sha256(compact_json_bytes(table)).hexdigest()

    summary = {
        "schema_version": SCHEMA_VERSION,
        "status": "COMPLETE",
        "constants": {
            "n": str(N),
            "u": str(U),
            "z": str(Z),
            "incoming_length": INCOMING_LENGTH,
            "cell_count": CELL_COUNT,
            "profiles_per_cell": PROFILE_COUNT,
            "description_count_expected": DESCRIPTION_COUNT,
            "height_min": 0,
            "height_max": 9,
            "weight_denominator": WEIGHT_DENOMINATOR,
            "global_source_lower_exclusive": str(LOWER_X),
            "global_source_upper_exclusive": str(UPPER_X),
            "source_modulus": str(SOURCE_MODULUS),
        },
        "limits": {
            "wall_seconds": WALL_SECONDS,
            "address_space_bytes": ADDRESS_SPACE_BYTES,
            "output_bytes": OUTPUT_BYTES,
        },
        "description_count_processed": total["descriptions"],
        "counters": total,
        "cell_counters": cell_counters,
        "eta_units512": eta_units,
        "eta_le_5": eta_units <= 5 * WEIGHT_DENOMINATOR,
        "eta_maximizers": maximizers,
        "global_count": len(global_sources),
        "global_weight_units512": global_weight_units,
        "global_hmin_counts": global_hmin_counts,
        "global_min_x": str(min(global_sources)) if global_sources else None,
        "global_max_x": str(max(global_sources)) if global_sources else None,
        "table_sha256": table_sha256,
    }

    def candidate_lines() -> Iterable[bytes]:
        for cell, witnesses in enumerate(candidates_by_cell):
            for source in sorted(witnesses):
                yield compact_json_bytes(
                    {"cell": cell, "x": str(source), "profile": list(witnesses[source])}
                ) + b"\n"

    file_hashes = {
        "candidates.jsonl": output.write_chunks("candidates.jsonl", candidate_lines()),
        "cells.json": output.write_json("cells.json", cell_records),
        "summary.json": output.write_json("summary.json", summary),
    }
    producer_source = Path(__file__).resolve().read_bytes()
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "status": "COMPLETE",
        "producer": {
            "name": Path(__file__).name,
            "sha256": hashlib.sha256(producer_source).hexdigest(),
            "bytes": len(producer_source),
        },
        "files": file_hashes,
    }
    manifest_record = output.write_json("manifest.json", manifest)
    limits.check()
    print(
        compact_json_bytes(
            {
                "status": "COMPLETE",
                "descriptions": DESCRIPTION_COUNT,
                "global_count": len(global_sources),
                "eta_units512": eta_units,
                "global_weight_units512": global_weight_units,
                "manifest_sha256": manifest_record["sha256"],
            }
        ).decode("utf-8")
    )


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: profile_capacity.py OUTPUT_DIRECTORY", file=sys.stderr)
        return 2
    output_directory = Path(sys.argv[1])
    try:
        if output_directory.exists():
            require(output_directory.is_dir(), "output path is not a directory")
            require(not any(output_directory.iterdir()), "output directory must be empty")
        else:
            output_directory.mkdir(parents=True, exist_ok=False)
    except (OSError, ProbeFailure) as error:
        print(f"output setup failed: {error}", file=sys.stderr)
        return 2

    limits = Limits()
    output = OutputBudget(output_directory, limits)
    progress = {"descriptions_processed": 0, "cells_completed": 0}
    try:
        limits.install()
        evaluate(output, limits, progress)
    except BaseException as error:
        limits.cancel_alarm()
        failure = {
            "schema_version": SCHEMA_VERSION,
            "status": "INCOMPLETE",
            "error_type": type(error).__name__,
            "reason": str(error),
            "description_count_expected": DESCRIPTION_COUNT,
            **progress,
        }
        try:
            output.write_chunks("failure.json", (json_bytes(failure),), failure=True)
        except BaseException:
            # Keep already written files untouched; never retry the domain.
            pass
        print(json.dumps(failure, sort_keys=True, separators=(",", ":")), file=sys.stderr)
        return 1
    finally:
        limits.cancel_alarm()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
