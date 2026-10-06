#!/usr/bin/env python3
"""Audit the exact global CTF response at wall and top-adaptive digit scales."""

from __future__ import annotations

import argparse
import csv
import gzip
import hashlib
import json
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_adversarial_admissibility_deficit import mechanical_increments  # noqa: E402
from tools.probe_ctf_digit_excursions import (  # noqa: E402
    interval_phases,
    primitive_excursions,
    top_entrances,
)


@dataclass(frozen=True)
class GlobalScaleAnalysis:
    """Exact response and carry diagnostics for one legal bridge."""

    denominator: int
    response_numerators: tuple[int, ...]
    wall_depth: int
    wall_carry: tuple[int, ...]
    top_depth: int
    top_high: tuple[int, ...]
    top_carry: tuple[int, ...]
    overshoot: bool
    primitive_excursions: int
    elementary_excursions: int
    non_elementary_excursions: int
    decorated_011_atoms: int
    maximum_excursion_length: int
    maximum_high_state: int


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


def response_numerators(
    increments: Sequence[int],
    source: Sequence[int],
) -> tuple[int, ...]:
    """Return numerators ``N_t`` in the exact cyclic response ``y_t=N_t/D``."""
    if not increments or len(increments) != len(source):
        raise ValueError("increments and source must have the same positive length")
    period = len(increments)
    numerators: list[int] = []
    for start in range(period):
        dyadic = 1
        numerator = 0
        for offset in range(period):
            phase = (start + offset) % period
            numerator = 3 * numerator + dyadic * source[phase]
            dyadic *= 1 << (increments[phase] + 1)
        numerators.append(numerator)
    return tuple(numerators)


def strict_dyadic_depth(numerator: int, denominator: int) -> int:
    """Return the least ``B >= 0`` with ``numerator/denominator < 2^B``."""
    if numerator <= 0 or denominator <= 0:
        raise ValueError("dyadic depth requires positive integers")
    return (numerator // denominator).bit_length()


def modular_wall_carry(
    *,
    increments: Sequence[int],
    source: Sequence[int],
    denominator: int,
    response: Sequence[int],
    depth: int,
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """Return the modular low code and its exact signed wall carry."""
    if depth < 1:
        raise ValueError("wall depth must be positive")
    if not increments or len(increments) != len(source) or len(source) != len(response):
        raise ValueError("wall vectors have incompatible dimensions")
    base = 1 << depth
    inverse = pow(denominator, -1, base)
    low = tuple((numerator * inverse) % base for numerator in response)
    carry: list[int] = []
    for phase, increment in enumerate(increments):
        next_phase = (phase + 1) % len(increments)
        raw = source[phase] - (1 << (increment + 1)) * low[next_phase] + 3 * low[phase]
        quotient, remainder = divmod(raw, base)
        if remainder:
            raise ArithmeticError("modular wall carry is not integral")
        carry.append(quotient)
    return low, tuple(carry)


def _excursion_statistics(
    *,
    entrances: Sequence[int],
    increments: Sequence[int],
    source: Sequence[int],
    high_state: Sequence[int],
) -> tuple[int, int, int, int, int, int]:
    primitive_count = 0
    elementary_count = 0
    non_elementary_count = 0
    decorated_011_count = 0
    maximum_length = 0
    maximum_state = 0
    period = len(increments)
    for interval_index, start in enumerate(entrances):
        stop = entrances[(interval_index + 1) % len(entrances)]
        phases = interval_phases(start=start, stop=stop, period=period)
        high = tuple(high_state[phase] for phase in (*phases, stop))
        excursions = primitive_excursions(high)
        primitive_count += len(excursions)
        for excursion in excursions:
            length = excursion.stop - excursion.start
            elementary_count += int(excursion.elementary)
            non_elementary_count += int(not excursion.elementary)
            maximum_length = max(maximum_length, length)
            maximum_state = max(maximum_state, max(excursion.high))
            atom_phases = phases[excursion.start : excursion.stop]
            if (
                excursion.high == (0, 1, 1, 0)
                and tuple(increments[phase] for phase in atom_phases) == (0, 1, 1)
                and tuple(source[phase] for phase in atom_phases) == (1, 1, 1)
            ):
                decorated_011_count += 1
    return (
        primitive_count,
        elementary_count,
        non_elementary_count,
        decorated_011_count,
        maximum_length,
        maximum_state,
    )


def analyze_global_scale(
    *,
    n: int,
    u: int,
    bridge: Sequence[int],
) -> GlobalScaleAnalysis:
    """Analyze one bridge using only exact integer arithmetic."""
    if len(bridge) != u + 1 or bridge[0] != bridge[-1]:
        raise ValueError("bridge has incompatible dimension or endpoints")
    height = max(bridge)
    if height < 1:
        raise ValueError("bridge must be nonzero")
    increments = mechanical_increments(u, n - u)
    source = tuple(1 << (height - level) for level in bridge[:-1])
    denominator = (1 << n) - 3**u
    if denominator <= 0:
        raise ValueError("row must have positive determinant")
    response = response_numerators(increments, source)
    if any(numerator <= 0 for numerator in response):
        raise ArithmeticError("positive source produced a nonpositive global response")

    wall_scale_numerator = max((1 << height) * denominator, max(response))
    wall_depth = strict_dyadic_depth(wall_scale_numerator, denominator)
    _, wall_carry = modular_wall_carry(
        increments=increments,
        source=source,
        denominator=denominator,
        response=response,
        depth=wall_depth,
    )

    entrances = top_entrances(tuple(bridge))
    if not entrances:
        raise ArithmeticError("nonzero canonical bridge has no top entrance")
    maximum_top_numerator = max(response[phase] for phase in entrances)
    top_scale_numerator = max((1 << height) * denominator, maximum_top_numerator)
    top_depth = strict_dyadic_depth(top_scale_numerator, denominator)
    top_base_denominator = denominator << top_depth
    top_high = tuple(numerator // top_base_denominator for numerator in response)
    if any(top_high[phase] for phase in entrances):
        raise ArithmeticError("top-adaptive depth did not clear every top entrance")
    top_carry = tuple(
        (1 << (increment + 1)) * top_high[(phase + 1) % u] - 3 * top_high[phase]
        for phase, increment in enumerate(increments)
    )
    if any(carry < -3 or carry > 3 for carry in top_carry):
        raise ArithmeticError("top-adaptive carry escaped the seven-symbol alphabet")
    if any(increment == 0 and carry < -1 for increment, carry in zip(increments, top_carry, strict=True)):
        raise ArithmeticError("a=0 carry escaped its improved lower bound")

    (
        primitive_count,
        elementary_count,
        non_elementary_count,
        decorated_011_count,
        maximum_excursion_length,
        maximum_high_state,
    ) = _excursion_statistics(
        entrances=entrances,
        increments=increments,
        source=source,
        high_state=top_high,
    )

    return GlobalScaleAnalysis(
        denominator=denominator,
        response_numerators=response,
        wall_depth=wall_depth,
        wall_carry=wall_carry,
        top_depth=top_depth,
        top_high=top_high,
        top_carry=top_carry,
        overshoot=max(response) >= top_base_denominator,
        primitive_excursions=primitive_count,
        elementary_excursions=elementary_count,
        non_elementary_excursions=non_elementary_count,
        decorated_011_atoms=decorated_011_count,
        maximum_excursion_length=maximum_excursion_length,
        maximum_high_state=maximum_high_state,
    )


def _summary(metadata: dict[str, object]) -> str:
    header = rf"""# CTF Global Scale and Modular-Wall Probe

Date: 2026-07-28
Status: {metadata["status"]}

- input records: `{metadata["input_path"]}`
- input SHA-256: `{metadata["input_sha256"]}`
- bridges scanned: `{metadata["bridges_scanned"]}`
- input full-zero bridges: `{metadata["input_full_zero"]}`
- zero modular-wall carries: `{metadata["zero_wall_carries"]}`
- wall/full-zero predicate mismatches: `{metadata["wall_predicate_mismatches"]}`
- top-adaptive overshoot bridges: `{metadata["overshoot_bridges"]}`
- bridges with primitive excursions: `{metadata["bridges_with_excursions"]}`
- primitive excursions: `{metadata["primitive_excursions"]}`
- elementary excursions: `{metadata["elementary_excursions"]}`
- non-elementary excursions: `{metadata["non_elementary_excursions"]}`
- decorated \(011\) atoms: `{metadata["decorated_011_atoms"]}`
- maximum excursion length: `{metadata["maximum_excursion_length"]}`
- maximum high state: `{metadata["maximum_high_state"]}`
- row-height statistics: [`{Path(str(metadata["row_path"])).name}`]({Path(str(metadata["row_path"])).name})
- overshoot records: [`{Path(str(metadata["overshoot_path"])).name}`]({Path(str(metadata["overshoot_path"])).name})
- non-elementary witnesses: [`{Path(str(metadata["witness_path"])).name}`]({Path(str(metadata["witness_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`
"""

    definitions = r"""
For each legal bridge, the probe computes the unique positive global rational
repayment exactly as

```math
y_t=\frac{N_t}D,
\qquad
\mathsf A_a^{\mathrm{br}}y=v^{\mathrm{temp}}(L).
```

At the exact response-adaptive wall depth

```math
B_{\mathrm{wall}}
=
1+\left\lfloor
\log_2\max\left\{2^H,\max_t y_t\right\}
\right\rfloor,
```

it computes the modular code \(P_B\) and signed carry

```math
Q_B
=
\frac{v^{\mathrm{temp}}(L)
-\mathsf A_a^{\mathrm{br}}P_B}{2^B}.
```

The exact predicate \(Q_B=0\) is compared with the input full-obstruction-zero
flag.  The second question uses

```math
B_{\mathrm{top}}
=
1+\left\lfloor
\log_2
\max\left\{2^H,\max_i y_{t_i^{\mathrm{top}}}\right\}
\right\rfloor
```

and tests the globally glued rational overshoot
\(\max_t y_t\ge2^{B_{\mathrm{top}}}\).  Only on this branch can the
top-zero, seven-symbol ordered-excursion coordinate be nontrivial at the
repaired adaptive scale.

All response, threshold, carry, and predicate calculations are exact integer
arithmetic.  The census says nothing beyond the bridges in the cited input.
Its rational responses preserve the full cyclic bridge and positive source
but do not satisfy integral admissibility unless \(Q_B=0\).
"""
    return header + definitions


def run_probe(  # noqa: C901, PLR0915
    *,
    input_path: Path,
    output_prefix: Path,
    checkpoint_every: int,
    progress_seconds: float,
    max_records: int,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the exact global response, wall, and adaptive-scale census."""
    if checkpoint_every < 1 or progress_seconds <= 0 or max_records < 0:
        raise ValueError("invalid checkpoint, progress, or record limit")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    overshoot_path = output_prefix.with_name(output_prefix.name + "_overshoots.csv")
    witness_path = output_prefix.with_name(output_prefix.name + "_witnesses.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (row_path, overshoot_path, witness_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "input_path": str(input_path),
        "input_sha256": _sha256(input_path),
        "max_records": max_records,
        "bridges_scanned": 0,
        "input_full_zero": 0,
        "zero_wall_carries": 0,
        "wall_predicate_mismatches": 0,
        "overshoot_bridges": 0,
        "bridges_with_excursions": 0,
        "primitive_excursions": 0,
        "elementary_excursions": 0,
        "non_elementary_excursions": 0,
        "decorated_011_atoms": 0,
        "maximum_excursion_length": 0,
        "maximum_high_state": 0,
        "wall_carry_histogram": {},
        "row_path": str(row_path),
        "overshoot_path": str(overshoot_path),
        "witness_path": str(witness_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "started_unix": started,
    }
    row_stats: dict[tuple[int, int, int], Counter[str]] = defaultdict(Counter)
    wall_carry_histogram: Counter[int] = Counter()

    def checkpoint() -> None:
        metadata["elapsed_seconds"] = time.time() - started
        metadata["wall_carry_histogram"] = {str(carry): count for carry, count in sorted(wall_carry_histogram.items())}
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary(metadata), encoding="utf-8")
        with row_path.open("w", newline="", encoding="utf-8") as handle:
            fields = (
                "n",
                "u",
                "height",
                "bridges",
                "full_zero",
                "wall_zero",
                "wall_mismatch",
                "overshoot",
                "with_excursions",
                "excursions",
                "elementary",
                "non_elementary",
                "decorated_011",
            )
            writer = csv.DictWriter(handle, fieldnames=fields)
            writer.writeheader()
            for (n, u, height), counts in sorted(row_stats.items()):
                writer.writerow({"n": n, "u": u, "height": height, **counts})

    overshoot_fields = (
        "ordinal",
        "n",
        "u",
        "height",
        "bridge",
        "denominator",
        "top_depth",
        "maximum_response_numerator",
        "maximum_top_numerator",
        "maximum_high_state",
        "primitive_excursions",
        "elementary_excursions",
        "non_elementary_excursions",
        "decorated_011_atoms",
    )
    checkpoint()
    last_progress = started
    with (
        _open_csv(input_path) as input_handle,
        overshoot_path.open("x", newline="", encoding="utf-8") as overshoot_handle,
        witness_path.open("x", encoding="utf-8") as witness_handle,
    ):
        reader = csv.DictReader(input_handle)
        required = {"n", "u", "height", "bridge", "full_zero"}
        if not required.issubset(reader.fieldnames or ()):
            raise ValueError("input does not contain the CTF bridge fields")
        overshoot_writer = csv.DictWriter(overshoot_handle, fieldnames=overshoot_fields)
        overshoot_writer.writeheader()
        overshoot_handle.flush()
        for ordinal, row in enumerate(reader, start=1):
            if max_records and ordinal > max_records:
                break
            n, u, height = int(row["n"]), int(row["u"]), int(row["height"])
            bridge = tuple(int(value) for value in json.loads(row["bridge"]))
            full_zero = bool(int(row["full_zero"]))
            analysis = analyze_global_scale(n=n, u=u, bridge=bridge)
            wall_zero = not any(analysis.wall_carry)
            mismatch = wall_zero != full_zero
            stats = row_stats[(n, u, height)]
            stats["bridges"] += 1
            stats["full_zero"] += int(full_zero)
            stats["wall_zero"] += int(wall_zero)
            stats["wall_mismatch"] += int(mismatch)
            stats["overshoot"] += int(analysis.overshoot)
            stats["with_excursions"] += int(analysis.primitive_excursions > 0)
            stats["excursions"] += analysis.primitive_excursions
            stats["elementary"] += analysis.elementary_excursions
            stats["non_elementary"] += analysis.non_elementary_excursions
            stats["decorated_011"] += analysis.decorated_011_atoms
            metadata["bridges_scanned"] = ordinal
            metadata["input_full_zero"] = int(metadata["input_full_zero"]) + int(full_zero)
            metadata["zero_wall_carries"] = int(metadata["zero_wall_carries"]) + int(wall_zero)
            metadata["wall_predicate_mismatches"] = int(metadata["wall_predicate_mismatches"]) + int(mismatch)
            metadata["overshoot_bridges"] = int(metadata["overshoot_bridges"]) + int(analysis.overshoot)
            metadata["bridges_with_excursions"] = int(metadata["bridges_with_excursions"]) + int(
                analysis.primitive_excursions > 0
            )
            metadata["primitive_excursions"] = int(metadata["primitive_excursions"]) + analysis.primitive_excursions
            metadata["elementary_excursions"] = int(metadata["elementary_excursions"]) + analysis.elementary_excursions
            metadata["non_elementary_excursions"] = (
                int(metadata["non_elementary_excursions"]) + analysis.non_elementary_excursions
            )
            metadata["decorated_011_atoms"] = int(metadata["decorated_011_atoms"]) + analysis.decorated_011_atoms
            metadata["maximum_excursion_length"] = max(
                int(metadata["maximum_excursion_length"]),
                analysis.maximum_excursion_length,
            )
            metadata["maximum_high_state"] = max(
                int(metadata["maximum_high_state"]),
                analysis.maximum_high_state,
            )
            wall_carry_histogram.update(analysis.wall_carry)

            if analysis.overshoot:
                entrances = top_entrances(bridge)
                overshoot_writer.writerow(
                    {
                        "ordinal": ordinal,
                        "n": n,
                        "u": u,
                        "height": height,
                        "bridge": json.dumps(bridge, separators=(",", ":")),
                        "denominator": analysis.denominator,
                        "top_depth": analysis.top_depth,
                        "maximum_response_numerator": max(analysis.response_numerators),
                        "maximum_top_numerator": max(analysis.response_numerators[phase] for phase in entrances),
                        "maximum_high_state": analysis.maximum_high_state,
                        "primitive_excursions": analysis.primitive_excursions,
                        "elementary_excursions": analysis.elementary_excursions,
                        "non_elementary_excursions": analysis.non_elementary_excursions,
                        "decorated_011_atoms": analysis.decorated_011_atoms,
                    }
                )
                overshoot_handle.flush()
            if mismatch or analysis.non_elementary_excursions:
                witness_handle.write(
                    json.dumps(
                        {
                            "ordinal": ordinal,
                            "n": n,
                            "u": u,
                            "height": height,
                            "bridge": bridge,
                            "full_zero": full_zero,
                            "wall_depth": analysis.wall_depth,
                            "wall_carry": analysis.wall_carry,
                            "top_depth": analysis.top_depth,
                            "response_numerators": analysis.response_numerators,
                            "top_high": analysis.top_high,
                            "top_carry": analysis.top_carry,
                            "primitive_excursions": analysis.primitive_excursions,
                            "non_elementary_excursions": analysis.non_elementary_excursions,
                            "decorated_011_atoms": analysis.decorated_011_atoms,
                        },
                        separators=(",", ":"),
                    )
                    + "\n"
                )
                witness_handle.flush()

            now = time.time()
            if ordinal % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                checkpoint()
                print(
                    f"[global-scale] records={ordinal} wall_zero={metadata['zero_wall_carries']} "
                    f"overshoot={metadata['overshoot_bridges']} "
                    f"non_elementary={metadata['non_elementary_excursions']} "
                    f"elapsed={now - started:.1f}s",
                    flush=True,
                )
                last_progress = now

    metadata["status"] = "complete"
    checkpoint()
    print(
        f"[complete] records={metadata['bridges_scanned']} "
        f"wall_mismatch={metadata['wall_predicate_mismatches']} "
        f"overshoot={metadata['overshoot_bridges']} "
        f"non_elementary={metadata['non_elementary_excursions']} "
        f"elapsed={time.time() - started:.1f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-path", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-every", type=int, default=10_000)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--max-records", type=int, default=0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        input_path=args.input_path,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        max_records=args.max_records,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
