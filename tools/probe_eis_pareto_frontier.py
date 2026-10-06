#!/usr/bin/env python3
"""Construct exact Phase-02 Pareto frontiers from the EIS necklace atlas."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import signal
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Sequence, TextIO

PINNED_INPUT_SHA256 = "3cee0a809e77e61872ffa1ee802b42175db4e9488ad1a024e6b558632bd618a6"
PINNED_INPUT_RECORDS = 124_462
SCHEMA_VERSION = 1

STRATA_FIELDS = (
    "schema_version",
    "stratum",
    "input_records",
    "provisional_additions",
    "coordinate_equivalences",
    "dominance_rejections",
    "provisional_removals",
    "final_classes",
    "final_class_members",
    "verified_records",
    "status",
)


@dataclass(frozen=True)
class Coordinates:
    """Six exact Pareto coordinates, with every rational pair reduced."""

    cofactor: int
    gap_num: int
    gap_den: int
    fiber_max_num: int
    fiber_max_den: int
    fiber_exc_num: int
    fiber_exc_den: int
    type_max_num: int
    type_max_den: int
    type_count_num: int
    type_count_den: int


@dataclass
class FrontierEntry:
    """One nondominated coordinate class and its retained representative."""

    record_index: int
    n: int
    u: int
    z: int
    determinant: int
    necklace: str
    coordinates: Coordinates
    class_members: int = 1


@dataclass
class SkylineCounters:
    input_records: int = 0
    additions: int = 0
    equivalences: int = 0
    rejections: int = 0
    removals: int = 0
    verified_records: int = 0


@dataclass(frozen=True)
class OutputPaths:
    events: Path
    frontier: Path
    strata: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.events, self.frontier, self.strata

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


def output_paths(prefix: Path) -> OutputPaths:
    """Return durable paths for a frontier output prefix."""
    return OutputPaths(
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        frontier=prefix.with_name(prefix.name + "-frontier.jsonl"),
        strata=prefix.with_name(prefix.name + "-strata.csv"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def reduced_pair(numerator: int, denominator: int) -> tuple[int, int]:
    """Return a reduced nonnegative rational pair with positive denominator."""
    if numerator < 0 or denominator <= 0:
        raise ValueError("require a nonnegative numerator and positive denominator")
    divisor = math.gcd(numerator, denominator)
    return numerator // divisor, denominator // divisor


def is_prime(value: int) -> bool:
    """Decide primality exactly by deterministic trial division."""
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2
    candidate = 3
    while candidate * candidate <= value:
        if value % candidate == 0:
            return False
        candidate += 2
    return True


def coordinates_from_record(record: dict[str, object]) -> Coordinates:
    """Derive the preregistered exact coordinates from one atlas record."""
    n = int(record["n"])
    z = int(record["z"])
    determinant = int(record["D"])
    numerators = tuple(int(value) for value in record["rho"])
    residues = tuple(int(value) for value in record["residue"])
    multiplicities = tuple(int(value) for value in record["fiber_multiplicity"])
    critical_reuse = tuple(int(value) for value in record["critical_reuse"].values())
    if not (
        n > 0
        and z >= 0
        and determinant > 1
        and len(numerators) == n
        and len(residues) == n
        and len(multiplicities) == n
        and critical_reuse
        and sum(critical_reuse) == n
    ):
        raise ArithmeticError("atlas record has inconsistent dimensions")
    gcd_values = {math.gcd(determinant, numerator) for numerator in numerators}
    if len(gcd_values) != 1:
        raise ArithmeticError("atlas target gcd is not root-independent")
    gcd_value = gcd_values.pop()
    cofactor = determinant // gcd_value
    if int(record["gcd_D_rho"]) != gcd_value or int(record["target_cofactor"]) != cofactor:
        raise ArithmeticError("stored target cofactor does not match exact numerators")
    if any(not 0 < multiplicity for multiplicity in multiplicities):
        raise ArithmeticError("fiber multiplicities must be positive")
    if any(not 0 <= residue < determinant for residue in residues):
        raise ArithmeticError("residue is outside the determinant range")

    gap = min(min(residue, determinant - residue) for residue in residues)
    gap_num, gap_den = reduced_pair(gap, determinant)
    fiber_max_num, fiber_max_den = reduced_pair(max(multiplicities), n)
    fiber_exc_num, fiber_exc_den = reduced_pair(sum(value - 1 for value in multiplicities), n)
    type_max_num, type_max_den = reduced_pair(max(critical_reuse), n)
    type_count_num, type_count_den = reduced_pair(len(critical_reuse), z + 1)
    return Coordinates(
        cofactor=cofactor,
        gap_num=gap_num,
        gap_den=gap_den,
        fiber_max_num=fiber_max_num,
        fiber_max_den=fiber_max_den,
        fiber_exc_num=fiber_exc_num,
        fiber_exc_den=fiber_exc_den,
        type_max_num=type_max_num,
        type_max_den=type_max_den,
        type_count_num=type_count_num,
        type_count_den=type_count_den,
    )


def _leq(a_num: int, a_den: int, b_num: int, b_den: int) -> bool:
    return a_num * b_den <= b_num * a_den


def _geq(a_num: int, a_den: int, b_num: int, b_den: int) -> bool:
    return a_num * b_den >= b_num * a_den


def dominates(left: Coordinates, right: Coordinates) -> bool:
    """Return whether ``left`` is no worse everywhere and better somewhere."""
    no_worse = (
        left.cofactor <= right.cofactor
        and _leq(left.gap_num, left.gap_den, right.gap_num, right.gap_den)
        and _geq(
            left.fiber_max_num,
            left.fiber_max_den,
            right.fiber_max_num,
            right.fiber_max_den,
        )
        and _geq(
            left.fiber_exc_num,
            left.fiber_exc_den,
            right.fiber_exc_num,
            right.fiber_exc_den,
        )
        and _geq(
            left.type_max_num,
            left.type_max_den,
            right.type_max_num,
            right.type_max_den,
        )
        and _leq(
            left.type_count_num,
            left.type_count_den,
            right.type_count_num,
            right.type_count_den,
        )
    )
    return no_worse and left != right


class Skyline:
    """Incremental exact skyline with coordinate-class collapse."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.entries: list[FrontierEntry] = []
        self.counters = SkylineCounters()

    def add(self, candidate: FrontierEntry) -> tuple[str, FrontierEntry | None, tuple[FrontierEntry, ...]]:
        """Add one candidate and return action, witness, and removed entries."""
        self.counters.input_records += 1
        for entry in self.entries:
            if entry.coordinates == candidate.coordinates:
                entry.class_members += 1
                self.counters.equivalences += 1
                return "equivalent", entry, ()
            if dominates(entry.coordinates, candidate.coordinates):
                self.counters.rejections += 1
                return "dominated", entry, ()

        removed = tuple(entry for entry in self.entries if dominates(candidate.coordinates, entry.coordinates))
        if removed:
            removed_ids = {id(entry) for entry in removed}
            self.entries = [entry for entry in self.entries if id(entry) not in removed_ids]
            self.counters.removals += len(removed)
        self.entries.append(candidate)
        self.counters.additions += 1
        return "added", None, removed


def record_strata(record: dict[str, object]) -> tuple[str, str, str]:
    """Return global, primality, and row stratum names for a record."""
    n = int(record["n"])
    u = int(record["u"])
    determinant = int(record["D"])
    return "all", "prime_D" if is_prime(determinant) else "composite_D", f"row_{n}_{u}"


def file_identity(path: Path) -> tuple[str, int]:
    """Return SHA-256 and line count for an input file."""
    digest = hashlib.sha256()
    records = 0
    with path.open("rb") as handle:
        for line in handle:
            digest.update(line)
            records += 1
    return digest.hexdigest(), records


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
    pass_number: int,
    processed: int,
    expected_records: int,
    skylines: dict[str, Skyline],
    command: str,
    session_name: str,
) -> None:
    _write_json_atomic(
        path,
        {
            "schema_version": SCHEMA_VERSION,
            "status": status,
            "pass": pass_number,
            "processed": processed,
            "expected_records": expected_records,
            "skyline_sizes": {name: len(skyline.entries) for name, skyline in sorted(skylines.items())},
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def _summary_text(
    *,
    status: str,
    input_path: Path,
    input_sha256: str,
    input_records: int,
    verified_records: int,
    skylines: dict[str, Skyline],
    command: str,
    session_name: str,
    paths: OutputPaths,
) -> str:
    log_path = paths.summary.with_name(paths.summary.name.removesuffix("-summary.md") + ".log")
    sizes = ", ".join(f"{name}={len(value.entries)}" for name, value in sorted(skylines.items()))
    return f"""# EIS Hard-Survivor Frontier 01 Operational Manifest

Status: {status}

- Input: `{input_path}`
- Input SHA-256: `{input_sha256}`
- Input records: {input_records}
- Second-pass verified records: {verified_records}
- Final frontier classes: {sizes}
- Session: `{session_name}`
- Command: `{command}`
- Log: `{log_path}`
- Status checks: `screen -ls`; `tail -n 30 {log_path}`
- Provisional event stream: `{paths.events}`
- Final frontier: `{paths.frontier}`
- Stratum table: `{paths.strata}`
- Terminal checkpoint: `{paths.checkpoint}`

This is an exact finite Phase-02 classification under the six preregistered
coordinates. It has no asymptotic, empirical-result, or theorem status.
"""


def _candidate(record: dict[str, object], record_index: int) -> FrontierEntry:
    return FrontierEntry(
        record_index=record_index,
        n=int(record["n"]),
        u=int(record["u"]),
        z=int(record["z"]),
        determinant=int(record["D"]),
        necklace=str(record["necklace"]),
        coordinates=coordinates_from_record(record),
    )


def _event_payload(
    *,
    stratum: str,
    action: str,
    candidate: FrontierEntry,
    witness: FrontierEntry | None,
    removed: Iterable[FrontierEntry],
) -> dict[str, object]:
    return {
        "event": action,
        "stratum": stratum,
        "record_index": candidate.record_index,
        "necklace": candidate.necklace,
        "coordinates": asdict(candidate.coordinates),
        "witness_record_index": None if witness is None else witness.record_index,
        "removed_record_indices": [entry.record_index for entry in removed],
    }


def _validate_skyline(skyline: Skyline) -> None:
    for index, left in enumerate(skyline.entries):
        for right in skyline.entries[index + 1 :]:
            if left.coordinates == right.coordinates:
                raise ArithmeticError(f"duplicate coordinate classes in {skyline.name}")
            if dominates(left.coordinates, right.coordinates) or dominates(right.coordinates, left.coordinates):
                raise ArithmeticError(f"dominated final classes in {skyline.name}")
    counters = skyline.counters
    if counters.additions - counters.removals != len(skyline.entries):
        raise ArithmeticError(f"frontier event counts do not reconcile in {skyline.name}")
    if counters.additions + counters.equivalences + counters.rejections != counters.input_records:
        raise ArithmeticError(f"input action counts do not reconcile in {skyline.name}")


def _covered(candidate: Coordinates, skyline: Skyline) -> bool:
    return any(entry.coordinates == candidate or dominates(entry.coordinates, candidate) for entry in skyline.entries)


def run_probe(  # noqa: C901, PLR0915 - streamed two-pass orchestration
    *,
    input_path: Path,
    output_prefix: Path,
    checkpoint_records: int,
    heartbeat_seconds: float,
    expected_sha256: str,
    expected_records: int,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Build and verify every preregistered exact Pareto frontier."""
    if checkpoint_records <= 0 or heartbeat_seconds <= 0 or expected_records <= 0:
        raise ValueError("checkpoint, heartbeat, and expected record values must be positive")
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing output: {existing[0]}")
    input_sha256, input_records = file_identity(input_path)
    if input_sha256 != expected_sha256 or input_records != expected_records:
        raise ValueError(f"input identity mismatch: sha={input_sha256} records={input_records}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    skylines: dict[str, Skyline] = {
        "all": Skyline("all"),
        "prime_D": Skyline("prime_D"),
        "composite_D": Skyline("composite_D"),
    }
    status = "running"
    pass1_processed = 0
    pass2_processed = 0
    last_report = time.monotonic()
    started = time.monotonic()

    with (
        paths.events.open("x", encoding="utf-8") as event_handle,
        paths.frontier.open("x", encoding="utf-8") as frontier_handle,
        paths.strata.open("x", newline="", encoding="utf-8") as strata_handle,
    ):
        strata_writer = csv.DictWriter(strata_handle, fieldnames=STRATA_FIELDS)
        strata_writer.writeheader()
        strata_handle.flush()
        _write_json_line(
            event_handle,
            {
                "event": "start",
                "input": str(input_path),
                "input_sha256": input_sha256,
                "input_records": input_records,
                "command": command,
                "session_name": session_name,
            },
        )
        event_handle.flush()
        _checkpoint(
            paths.checkpoint,
            status=status,
            pass_number=1,
            processed=0,
            expected_records=expected_records,
            skylines=skylines,
            command=command,
            session_name=session_name,
        )

        try:
            with input_path.open(encoding="utf-8") as input_handle:
                for record_index, line in enumerate(input_handle, start=1):
                    record = json.loads(line)
                    candidate = _candidate(record, record_index)
                    strata = record_strata(record)
                    row_stratum = strata[2]
                    if row_stratum not in skylines:
                        skylines[row_stratum] = Skyline(row_stratum)
                    if len(set(strata)) != 3:
                        raise ArithmeticError("record did not enter three distinct strata")
                    for stratum in strata:
                        skyline = skylines[stratum]
                        action, witness, removed = skyline.add(
                            FrontierEntry(
                                record_index=candidate.record_index,
                                n=candidate.n,
                                u=candidate.u,
                                z=candidate.z,
                                determinant=candidate.determinant,
                                necklace=candidate.necklace,
                                coordinates=candidate.coordinates,
                            )
                        )
                        _write_json_line(
                            event_handle,
                            _event_payload(
                                stratum=stratum,
                                action=action,
                                candidate=candidate,
                                witness=witness,
                                removed=removed,
                            ),
                        )
                    pass1_processed = record_index
                    now = time.monotonic()
                    if record_index % checkpoint_records == 0 or now - last_report >= heartbeat_seconds:
                        event_handle.flush()
                        _checkpoint(
                            paths.checkpoint,
                            status=status,
                            pass_number=1,
                            processed=record_index,
                            expected_records=expected_records,
                            skylines=skylines,
                            command=command,
                            session_name=session_name,
                        )
                        sizes = ", ".join(f"{name}:{len(value.entries)}" for name, value in sorted(skylines.items()))
                        print(
                            f"[progress] pass=1 records={record_index}/{expected_records} frontiers={{{sizes}}}",
                            file=out,
                            flush=True,
                        )
                        last_report = now
            if pass1_processed != expected_records:
                raise ArithmeticError("first pass did not cover the pinned record count")
            for skyline in skylines.values():
                _validate_skyline(skyline)

            for stratum, skyline in sorted(skylines.items()):
                for entry in sorted(
                    skyline.entries,
                    key=lambda item: (item.n, item.u, item.necklace),
                ):
                    _write_json_line(
                        frontier_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "stratum": stratum,
                            "record_index": entry.record_index,
                            "n": entry.n,
                            "u": entry.u,
                            "z": entry.z,
                            "D": entry.determinant,
                            "necklace": entry.necklace,
                            "class_members": entry.class_members,
                            "coordinates": asdict(entry.coordinates),
                        },
                    )
            frontier_handle.flush()
            _write_json_line(event_handle, {"event": "pass_complete", "pass": 1})
            event_handle.flush()
            print(
                f"[pass-complete] pass=1 records={pass1_processed} strata={len(skylines)}",
                file=out,
                flush=True,
            )

            last_report = time.monotonic()
            with input_path.open(encoding="utf-8") as input_handle:
                for record_index, line in enumerate(input_handle, start=1):
                    record = json.loads(line)
                    coordinates = coordinates_from_record(record)
                    for stratum in record_strata(record):
                        if not _covered(coordinates, skylines[stratum]):
                            raise ArithmeticError(f"final frontier does not cover record {record_index} in {stratum}")
                        skylines[stratum].counters.verified_records += 1
                    pass2_processed = record_index
                    now = time.monotonic()
                    if record_index % checkpoint_records == 0 or now - last_report >= heartbeat_seconds:
                        event_handle.flush()
                        _checkpoint(
                            paths.checkpoint,
                            status=status,
                            pass_number=2,
                            processed=record_index,
                            expected_records=expected_records,
                            skylines=skylines,
                            command=command,
                            session_name=session_name,
                        )
                        _write_json_line(
                            event_handle,
                            {"event": "verification_progress", "records": record_index},
                        )
                        print(
                            f"[progress] pass=2 records={record_index}/{expected_records}",
                            file=out,
                            flush=True,
                        )
                        last_report = now
            if pass2_processed != expected_records:
                raise ArithmeticError("second pass did not cover the pinned record count")

            for stratum, skyline in sorted(skylines.items()):
                counters = skyline.counters
                if counters.verified_records != counters.input_records:
                    raise ArithmeticError(f"verification count mismatch in {stratum}")
                strata_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "stratum": stratum,
                        "input_records": counters.input_records,
                        "provisional_additions": counters.additions,
                        "coordinate_equivalences": counters.equivalences,
                        "dominance_rejections": counters.rejections,
                        "provisional_removals": counters.removals,
                        "final_classes": len(skyline.entries),
                        "final_class_members": sum(entry.class_members for entry in skyline.entries),
                        "verified_records": counters.verified_records,
                        "status": "complete",
                    }
                )
            strata_handle.flush()
            status = "complete"
        except BaseException as error:
            status = "interrupted" if isinstance(error, KeyboardInterrupt) else "failed"
            _write_json_line(event_handle, {"event": status, "error": repr(error)})
            event_handle.flush()
            _checkpoint(
                paths.checkpoint,
                status=status,
                pass_number=1 if pass1_processed < expected_records else 2,
                processed=pass1_processed if pass1_processed < expected_records else pass2_processed,
                expected_records=expected_records,
                skylines=skylines,
                command=command,
                session_name=session_name,
            )
            paths.summary.write_text(
                _summary_text(
                    status=status,
                    input_path=input_path,
                    input_sha256=input_sha256,
                    input_records=pass1_processed,
                    verified_records=pass2_processed,
                    skylines=skylines,
                    command=command,
                    session_name=session_name,
                    paths=paths,
                ),
                encoding="utf-8",
            )
            raise

        _write_json_line(
            event_handle,
            {"event": "complete", "pass1_records": pass1_processed, "pass2_records": pass2_processed},
        )
        event_handle.flush()
        _checkpoint(
            paths.checkpoint,
            status=status,
            pass_number=2,
            processed=pass2_processed,
            expected_records=expected_records,
            skylines=skylines,
            command=command,
            session_name=session_name,
        )

    paths.summary.write_text(
        _summary_text(
            status=status,
            input_path=input_path,
            input_sha256=input_sha256,
            input_records=pass1_processed,
            verified_records=pass2_processed,
            skylines=skylines,
            command=command,
            session_name=session_name,
            paths=paths,
        ),
        encoding="utf-8",
    )
    print(
        f"[complete] pass1={pass1_processed} pass2={pass2_processed} strata={len(skylines)}",
        file=out,
        flush=True,
    )
    return {
        "status": status,
        "pass1_records": pass1_processed,
        "pass2_records": pass2_processed,
        "strata": len(skylines),
        "frontier_classes": {name: len(value.entries) for name, value in sorted(skylines.items())},
        "elapsed_seconds": time.monotonic() - started,
    }


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-records", type=int, default=1_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--expected-sha256", default=PINNED_INPUT_SHA256)
    parser.add_argument("--expected-records", type=int, default=PINNED_INPUT_RECORDS)
    parser.add_argument("--session-name", default="eis_frontier_01")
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
        input_path=arguments.input,
        output_prefix=arguments.output_prefix,
        checkpoint_records=arguments.checkpoint_records,
        heartbeat_seconds=arguments.heartbeat_seconds,
        expected_sha256=arguments.expected_sha256,
        expected_records=arguments.expected_records,
        session_name=arguments.session_name,
        command=arguments.command,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
