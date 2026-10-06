#!/usr/bin/env python3
"""Enumerate exact local CTF-R5 bounded-carry excursions on legal bridges."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import sys
import time
from collections.abc import Iterable, Iterator, Sequence
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402


@dataclass(frozen=True)
class DigitPath:
    """One exact local dense-repayment path and its CTF-R5 digits."""

    eta: tuple[int, ...]
    low: tuple[int, ...]
    high: tuple[int, ...]
    carries: tuple[int, ...]


@dataclass(frozen=True)
class Excursion:
    """One primitive positive component of a zero-boundary high-digit path."""

    start: int
    stop: int
    high: tuple[int, ...]

    @property
    def elementary(self) -> bool:
        """Return whether the high-state trace is exactly ``0,1,0``."""
        return self.high == (0, 1, 0)


def parse_depths(value: str) -> tuple[int, ...]:
    """Parse a comma-separated list of distinct positive digit depths."""
    depths = tuple(dict.fromkeys(int(item) for item in value.split(",")))
    if not depths or any(depth < 1 for depth in depths):
        raise argparse.ArgumentTypeError("digit depths must be positive")
    return depths


def parse_offsets(value: str) -> tuple[int, ...]:
    """Parse distinct nonnegative height-relative digit-depth offsets."""
    offsets = tuple(dict.fromkeys(int(item) for item in value.split(",")))
    if not offsets or any(offset < 0 for offset in offsets):
        raise argparse.ArgumentTypeError("height offsets must be nonnegative")
    return offsets


def _open_csv(path: Path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", newline="", encoding="utf-8")
    return path.open("r", newline="", encoding="utf-8")


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _valuation_two(value: int) -> int:
    if value <= 0:
        raise ValueError("2-adic valuation requires a positive integer")
    return (value & -value).bit_length() - 1


def top_entrances(bridge: Sequence[int]) -> tuple[int, ...]:
    """Return phases entering the cyclic top set."""
    if len(bridge) < 2 or bridge[0] != bridge[-1]:
        raise ValueError("bridge must include matching cyclic endpoints")
    levels = bridge[:-1]
    height = max(levels)
    if height == 0:
        return ()
    top = tuple(level == height for level in levels)
    return tuple(index for index in range(len(levels)) if not top[index] and top[(index + 1) % len(levels)])


def interval_phases(*, start: int, stop: int, period: int) -> tuple[int, ...]:
    """Return the nonempty cyclic phase interval ``[start, stop)``."""
    if period < 1 or not 0 <= start < period or not 0 <= stop < period:
        raise ValueError("invalid cyclic interval")
    phases: list[int] = []
    phase = start
    while phase != stop or not phases:
        phases.append(phase)
        phase = (phase + 1) % period
    return tuple(phases)


def _composed_interval(
    phases: Sequence[int],
    *,
    increments: Sequence[int],
    source: Sequence[int],
) -> tuple[int, int, int]:
    dyadic = 1
    ternary = 1
    residual = 0
    for phase in phases:
        residual = 3 * residual + dyadic * source[phase]
        dyadic *= 1 << (increments[phase] + 1)
        ternary *= 3
    return dyadic, ternary, residual


def candidate_starts(
    phases: Sequence[int],
    *,
    increments: Sequence[int],
    source: Sequence[int],
    base: int,
) -> Iterator[int]:
    """Yield every positive sub-base start with an integral interval endpoint."""
    if base < 2:
        raise ValueError("base must be at least two")
    dyadic, ternary, residual = _composed_interval(phases, increments=increments, source=source)
    residue = -residual * pow(ternary, -1, dyadic) % dyadic
    start = residue or dyadic
    while start < base:
        yield start
        start += dyadic


def trace_digit_path(
    start: int,
    phases: Sequence[int],
    *,
    increments: Sequence[int],
    source: Sequence[int],
    codistances: Sequence[int],
    base: int,
) -> DigitPath | None:
    """Trace and validate one exact local CTF-R5 digit path."""
    if start < 1 or start >= base:
        raise ValueError("start must be positive and below the digit base")
    values = [start]
    for phase in phases:
        divisor = 1 << (increments[phase] + 1)
        next_value, remainder = divmod(3 * values[-1] + source[phase], divisor)
        if remainder or next_value <= 0:
            return None
        values.append(next_value)
    endpoint_phases = (*phases, (phases[-1] + 1) % len(increments))
    if any(_valuation_two(value) != codistances[phase] for value, phase in zip(values, endpoint_phases, strict=True)):
        return None
    if values[-1] >= base:
        return None
    low = tuple(value % base for value in values)
    high = tuple(value // base for value in values)
    carries = tuple(
        (1 << (increments[phase] + 1)) * high[index + 1] - 3 * high[index] for index, phase in enumerate(phases)
    )
    if any(carry < -3 or carry > 3 for carry in carries):
        return None
    for index, phase in enumerate(phases):
        numerator = source[phase] - (1 << (increments[phase] + 1)) * low[index + 1] + 3 * low[index]
        quotient, remainder = divmod(numerator, base)
        if remainder or quotient != carries[index]:
            raise ArithmeticError("CTF-R5 low-digit equation failed")
    return DigitPath(tuple(values), low, high, carries)


def primitive_excursions(high: Sequence[int]) -> tuple[Excursion, ...]:
    """Split a nonnegative zero-boundary path into primitive excursions."""
    if len(high) < 2 or high[0] != 0 or high[-1] != 0 or any(value < 0 for value in high):
        raise ValueError("high path must be nonnegative with zero boundary")
    excursions: list[Excursion] = []
    index = 0
    while index + 1 < len(high):
        if high[index] != 0 or high[index + 1] == 0:
            index += 1
            continue
        stop = index + 1
        while stop < len(high) and high[stop] > 0:
            stop += 1
        if stop == len(high):
            raise ArithmeticError("positive component has no zero return")
        excursions.append(Excursion(index, stop, tuple(high[index : stop + 1])))
        index = stop
    return tuple(excursions)


def _summary(metadata: dict[str, object]) -> str:
    return rf"""# CTF-R5 Local Digit-Excursion Probe

Date: 2026-07-28
Status: {metadata["status"]}

- input records: `{metadata["input_path"]}`
- input SHA-256: `{metadata["input_sha256"]}`
- fixed digit depths: `{metadata["digit_depths"]}`
- height-relative digit depths \(B=H+c\): `{metadata["height_offsets"]}`
- bridges scanned: `{metadata["bridges_scanned"]}`
- top-to-top intervals tested: `{metadata["intervals_tested"]}`
- integral endpoint start classes tested: `{metadata["starts_tested"]}`
- exact bounded-carry local paths: `{metadata["local_paths"]}`
- primitive excursions: `{metadata["primitive_excursions"]}`
- elementary excursions: `{metadata["elementary_excursions"]}`
- non-elementary excursions: `{metadata["non_elementary_excursions"]}`
- maximum excursion length: `{metadata["maximum_excursion_length"]}`
- maximum high state: `{metadata["maximum_high_state"]}`
- interval statistics: [`{Path(str(metadata["interval_path"])).name}`]({Path(str(metadata["interval_path"])).name})
- excursion records: [`{Path(str(metadata["excursion_path"])).name}`]({Path(str(metadata["excursion_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

On each actual legal top-to-top bridge interval \(I\), the probe enumerates
every sub-\(2^B\) starting value in the exact endpoint-integrality class and
retains precisely the paths satisfying

```math
2^{{a_t+1}}\eta_{{t+1}}-3\eta_t=v_t^{{\mathrm{{temp}}}}(L),
\qquad
\nu_2(\eta_t)=H-L_t,
```

together with zero high-digit boundary and
\(-3\le q_{{\mathrm{{dig}},t}}^{{(B)}}\le3\).  A primitive excursion is a
positive component of the resulting nonnegative high-digit path; elementary
means the trace \((0,1,0)\).

This is an exact local relaxation.  It preserves the bridge word, source,
valuation law, low-digit equation, and bounded carry, but it does not impose
one global cyclic dense repayment, full obstruction zero, canonical rooting
after removal, or cap-primitivity after removal.  The supplied \(B\) values
are declared probe parameters, not a claim that they equal
\(B_{{\mathrm{{dig}}}}\).
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    input_path: Path,
    digit_depths: tuple[int, ...],
    height_offsets: tuple[int, ...],
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    max_records: int,
    stop_after_non_elementary: bool,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the exact finite local CTF-R5 excursion census."""
    if not digit_depths and not height_offsets:
        raise ValueError("at least one fixed depth or height offset is required")
    if checkpoint_every < 1 or progress_seconds <= 0 or max_records < 0:
        raise ValueError("invalid checkpoint, progress, or record limit")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    interval_path = output_prefix.with_name(output_prefix.name + "_intervals.csv")
    excursion_path = output_prefix.with_name(output_prefix.name + "_excursions.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (interval_path, excursion_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "input_path": str(input_path),
        "input_sha256": _sha256(input_path),
        "digit_depths": list(digit_depths),
        "height_offsets": list(height_offsets),
        "max_records": max_records,
        "stop_after_non_elementary": stop_after_non_elementary,
        "bridges_scanned": 0,
        "intervals_tested": 0,
        "starts_tested": 0,
        "local_paths": 0,
        "primitive_excursions": 0,
        "elementary_excursions": 0,
        "non_elementary_excursions": 0,
        "maximum_excursion_length": 0,
        "maximum_high_state": 0,
        "interval_path": str(interval_path),
        "excursion_path": str(excursion_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "started_unix": started,
    }

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary(metadata), encoding="utf-8")

    fields = (
        "ordinal",
        "n",
        "u",
        "height",
        "digit_depth",
        "interval_index",
        "interval_length",
        "candidate_starts",
        "local_paths",
        "primitive_excursions",
        "elementary_excursions",
        "non_elementary_excursions",
        "maximum_excursion_length",
        "maximum_high_state",
    )
    last_progress = started
    stop_requested = False
    checkpoint()
    with (
        _open_csv(input_path) as input_handle,
        interval_path.open("x", newline="", encoding="utf-8") as interval_handle,
        excursion_path.open("x", encoding="utf-8") as excursion_handle,
    ):
        reader = csv.DictReader(input_handle)
        required = {"n", "u", "bridge"}
        if not required.issubset(reader.fieldnames or ()):
            raise ValueError("input does not contain the CTF bridge fields")
        writer = csv.DictWriter(interval_handle, fieldnames=fields)
        writer.writeheader()
        interval_handle.flush()

        for ordinal, row in enumerate(reader, start=1):
            if max_records and ordinal > max_records:
                break
            n, u = int(row["n"]), int(row["u"])
            bridge = tuple(int(value) for value in json.loads(row["bridge"]))
            if len(bridge) != u + 1 or bridge[0] != bridge[-1]:
                raise ValueError("input bridge has incompatible dimension or endpoints")
            height = max(bridge)
            increments = mechanical_increments(u, n - u)
            source = tuple(1 << (height - level) for level in bridge[:-1])
            codistances = tuple(height - level for level in bridge[:-1])
            entrances = top_entrances(bridge)
            metadata["bridges_scanned"] = ordinal
            depths = tuple(
                dict.fromkeys(
                    (
                        *digit_depths,
                        *(height + offset for offset in height_offsets),
                    )
                )
            )
            for depth in depths:
                base = 1 << depth
                for interval_index, start_phase in enumerate(entrances):
                    stop_phase = entrances[(interval_index + 1) % len(entrances)]
                    phases = interval_phases(start=start_phase, stop=stop_phase, period=u)
                    interval_counts = {
                        "candidate_starts": 0,
                        "local_paths": 0,
                        "primitive_excursions": 0,
                        "elementary_excursions": 0,
                        "non_elementary_excursions": 0,
                        "maximum_excursion_length": 0,
                        "maximum_high_state": 0,
                    }
                    metadata["intervals_tested"] = int(metadata["intervals_tested"]) + 1
                    for start_value in candidate_starts(
                        phases,
                        increments=increments,
                        source=source,
                        base=base,
                    ):
                        interval_counts["candidate_starts"] += 1
                        metadata["starts_tested"] = int(metadata["starts_tested"]) + 1
                        path = trace_digit_path(
                            start_value,
                            phases,
                            increments=increments,
                            source=source,
                            codistances=codistances,
                            base=base,
                        )
                        if path is None:
                            continue
                        excursions = primitive_excursions(path.high)
                        interval_counts["local_paths"] += 1
                        metadata["local_paths"] = int(metadata["local_paths"]) + 1
                        for excursion_index, excursion in enumerate(excursions):
                            length = excursion.stop - excursion.start
                            maximum = max(excursion.high)
                            elementary = excursion.elementary
                            interval_counts["primitive_excursions"] += 1
                            interval_counts["elementary_excursions" if elementary else "non_elementary_excursions"] += 1
                            interval_counts["maximum_excursion_length"] = max(
                                interval_counts["maximum_excursion_length"], length
                            )
                            interval_counts["maximum_high_state"] = max(interval_counts["maximum_high_state"], maximum)
                            metadata["primitive_excursions"] = int(metadata["primitive_excursions"]) + 1
                            metadata["elementary_excursions" if elementary else "non_elementary_excursions"] = (
                                int(metadata["elementary_excursions" if elementary else "non_elementary_excursions"])
                                + 1
                            )
                            metadata["maximum_excursion_length"] = max(
                                int(metadata["maximum_excursion_length"]), length
                            )
                            metadata["maximum_high_state"] = max(int(metadata["maximum_high_state"]), maximum)
                            excursion_handle.write(
                                json.dumps(
                                    {
                                        "ordinal": ordinal,
                                        "n": n,
                                        "u": u,
                                        "height": height,
                                        "bridge": bridge,
                                        "digit_depth": depth,
                                        "interval_index": interval_index,
                                        "phases": phases,
                                        "start_value": start_value,
                                        "eta": path.eta,
                                        "low": path.low,
                                        "high": path.high,
                                        "carries": path.carries,
                                        "excursion_index": excursion_index,
                                        "excursion_start": excursion.start,
                                        "excursion_stop": excursion.stop,
                                        "excursion_high": excursion.high,
                                        "elementary": elementary,
                                    },
                                    separators=(",", ":"),
                                )
                                + "\n"
                            )
                            excursion_handle.flush()
                            if not elementary and stop_after_non_elementary:
                                stop_requested = True
                                break
                        if stop_requested:
                            break
                    writer.writerow(
                        {
                            "ordinal": ordinal,
                            "n": n,
                            "u": u,
                            "height": height,
                            "digit_depth": depth,
                            "interval_index": interval_index,
                            "interval_length": len(phases),
                            **interval_counts,
                        }
                    )
                    interval_handle.flush()
                    if stop_requested:
                        break
                if stop_requested:
                    break
            now = time.time()
            if ordinal % checkpoint_every == 0 or now - last_progress >= progress_seconds or stop_requested:
                checkpoint()
                print(
                    f"[excursions] records={ordinal} intervals={metadata['intervals_tested']} "
                    f"starts={metadata['starts_tested']} paths={metadata['local_paths']} "
                    f"non_elementary={metadata['non_elementary_excursions']} "
                    f"elapsed={now - started:.1f}s",
                    flush=True,
                )
                last_progress = now
            if stop_requested:
                break

    metadata["status"] = "complete / stopped at first non-elementary witness" if stop_requested else "complete"
    checkpoint()
    print(
        f"[complete] records={metadata['bridges_scanned']} paths={metadata['local_paths']} "
        f"excursions={metadata['primitive_excursions']} "
        f"non_elementary={metadata['non_elementary_excursions']} "
        f"elapsed={time.time() - started:.1f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-path", type=Path, required=True)
    parser.add_argument("--digit-depths", type=parse_depths, default=())
    parser.add_argument("--height-offsets", type=parse_offsets, default=())
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=10_000)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--max-records", type=int, default=0)
    parser.add_argument("--stop-after-non-elementary", action="store_true")
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        input_path=args.input_path,
        digit_depths=args.digit_depths,
        height_offsets=args.height_offsets,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        max_records=args.max_records,
        stop_after_non_elementary=args.stop_after_non_elementary,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
