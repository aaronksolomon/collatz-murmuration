#!/usr/bin/env python3
"""Exhaust bounded noncoprime legal bridges against reduced and full SDP characters."""

from __future__ import annotations

import argparse
import csv
import json
import time
from collections import Counter
from collections.abc import Iterator, Sequence
from dataclasses import dataclass
from math import gcd
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.resonant_transfer import (  # noqa: E402
    boundary,
    evaluate,
    mechanical_increments,
    psi,
    scalar_character,
    sheet_parameters,
)

LaurentPolynomial = dict[int, int]


@dataclass(frozen=True)
class PanelRow:
    """One exhaustive height-capped noncoprime row."""

    n: int
    u: int
    height: int

    def __post_init__(self) -> None:
        if not 1 <= self.u < self.n:
            raise ValueError("a panel row requires 1 <= u < n")
        if gcd(self.n, self.u) <= 1:
            raise ValueError("a panel row must be noncoprime")
        if (1 << self.n) <= 3**self.u:
            raise ValueError("the current probe requires positive D")
        if self.height < 0:
            raise ValueError("height must be nonnegative")


DEFAULT_PANEL = (
    PanelRow(10, 6, 3),
    PanelRow(15, 9, 3),
    PanelRow(16, 10, 3),
    PanelRow(20, 12, 3),
    PanelRow(24, 15, 2),
    PanelRow(26, 16, 2),
)


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def legal_bridges(n: int, u: int, *, height: int) -> Iterator[tuple[int, ...]]:
    """Yield every endpoint-zero legal bridge with entries at most ``height``."""
    params = sheet_parameters(n, u)
    increments = mechanical_increments(params)
    path = [0]

    def visit(phase: int) -> Iterator[tuple[int, ...]]:
        if phase == u:
            if path[-1] == 0:
                yield tuple(path)
            return
        current = path[-1]
        for next_height in range(min(height, current + increments[phase]) + 1):
            path.append(next_height)
            yield from visit(phase + 1)
            path.pop()

    yield from visit(0)


def _trim(polynomial: LaurentPolynomial) -> LaurentPolynomial:
    return {exponent: coefficient for exponent, coefficient in polynomial.items() if coefficient}


def add_polynomials(*polynomials: LaurentPolynomial) -> LaurentPolynomial:
    """Return the sum of Laurent polynomials represented by sparse dictionaries."""
    result: LaurentPolynomial = {}
    for polynomial in polynomials:
        for exponent, coefficient in polynomial.items():
            result[exponent] = result.get(exponent, 0) + coefficient
    return _trim(result)


def multiply_by_bracket(polynomial: LaurentPolynomial, length: int) -> LaurentPolynomial:
    """Multiply by ``[length]_X`` exactly."""
    if length < 1:
        raise ValueError("bracket length must be positive")
    return add_polynomials(
        *({exponent + shift: coefficient for exponent, coefficient in polynomial.items()} for shift in range(length))
    )


def sheet_transversal(bridge: Sequence[int], *, n: int, u: int, sheet: int) -> LaurentPolynomial:
    """Return one reduced-residue transversal from a temporal sheet block."""
    d = gcd(n, u)
    u0 = u // d
    z0 = (n - u) // d
    if len(bridge) != u + 1 or not 0 <= sheet < d:
        raise ValueError("bridge or sheet does not match the row")
    polynomial: LaurentPolynomial = {}
    for offset in range(u0):
        phase = sheet * u0 + offset
        residue = (offset * z0) % u0
        exponent = -(u0 * bridge[phase] + residue)
        polynomial[exponent] = polynomial.get(exponent, 0) + 1
    return polynomial


def flat_transversal_core(transversal: LaurentPolynomial, modulus: int) -> LaurentPolynomial:
    """Divide a complete residue transversal by ``[modulus]_X`` via its ray boundary."""
    if modulus < 1 or len(transversal) != modulus or any(value != 1 for value in transversal.values()):
        raise ValueError("input must be a 0/1 complete residue transversal")
    thresholds: dict[int, int] = {}
    for exponent in transversal:
        residue = exponent % modulus
        if residue in thresholds:
            raise ValueError("transversal repeats a residue class")
        thresholds[residue] = exponent
    if len(thresholds) != modulus:
        raise ValueError("transversal omits a residue class")

    lower = min(thresholds.values())
    upper = max(thresholds.values()) + modulus

    def contains(exponent: int) -> int:
        return int(exponent >= thresholds[exponent % modulus])

    return _trim({exponent: contains(exponent) - contains(exponent - 1) for exponent in range(lower, upper + 1)})


def sheet_cores(bridge: Sequence[int], *, n: int, u: int) -> tuple[LaurentPolynomial, ...]:
    """Return the flat reduced core of every temporal sheet."""
    d = gcd(n, u)
    u0 = u // d
    return tuple(flat_transversal_core(sheet_transversal(bridge, n=n, u=u, sheet=sheet), u0) for sheet in range(d))


def evaluate_laurent(polynomial: LaurentPolynomial, value: int, modulus: int) -> int:
    """Evaluate one Laurent polynomial modulo an odd modulus."""
    return sum(coefficient * pow(value, exponent, modulus) for exponent, coefficient in polynomial.items()) % modulus


def reduced_core_obstruction(bridge: Sequence[int], *, n: int, u: int) -> int:
    """Return the augmented primitive-row core obstruction modulo ``D0``."""
    d = gcd(n, u)
    reduced = sheet_parameters(n // d, u // d)
    _, gamma, modulus = scalar_character(reduced)
    global_core = add_polynomials(*sheet_cores(bridge, n=n, u=u))
    return evaluate_laurent(global_core, gamma, modulus)


def dense_representative(bridge: Sequence[int], *, n: int, u: int) -> tuple[int, ...]:
    """Return the common-height RT representative of a legal bridge."""
    if len(bridge) != u + 1:
        raise ValueError("bridge length does not match row")
    maximum = max(bridge)
    dense = tuple(1 << (maximum - height) for height in bridge[:-1])
    return psi(sheet_parameters(n, u), dense)


def full_obstruction(bridge: Sequence[int], *, n: int, u: int) -> int:
    """Return the exact twisted-sheet obstruction modulo ``D``."""
    return evaluate(sheet_parameters(n, u), dense_representative(bridge, n=n, u=u))


def repeated_reduced_block(bridge: Sequence[int], *, n: int, u: int) -> bool:
    """Return whether the bridge is a literal repetition of its reduced block."""
    d = gcd(n, u)
    u0 = u // d
    values = tuple(bridge[:-1])
    first = values[:u0]
    return all(values[sheet * u0 : (sheet + 1) * u0] == first for sheet in range(1, d))


def descent_rank(bridge: Sequence[int], *, n: int, u: int) -> int:
    """Return the number of positive legal gaps."""
    increments = mechanical_increments(sheet_parameters(n, u))
    return sum(increments[phase] + bridge[phase] - bridge[phase + 1] > 0 for phase in range(u))


def audit_bridge(bridge: tuple[int, ...], *, n: int, u: int) -> dict[str, object]:
    """Return exact structural and obstruction data for one bridge."""
    params = sheet_parameters(n, u)
    d = params.d
    u0 = params.u0
    cores = sheet_cores(bridge, n=n, u=u)
    global_core = add_polynomials(*cores)
    transversals = tuple(sheet_transversal(bridge, n=n, u=u, sheet=sheet) for sheet in range(d))
    representative = dense_representative(bridge, n=n, u=u)
    _, outer_boundary = boundary(params, representative)
    repeated = repeated_reduced_block(bridge, n=n, u=u)
    reduced_obstruction = reduced_core_obstruction(bridge, n=n, u=u)
    exact_obstruction = evaluate(params, representative)
    flat_ok = all(
        set(core.values()) <= {-1, 1} and sum(core.values()) == 1 and multiply_by_bracket(core, u0) == transversal
        for core, transversal in zip(cores, transversals, strict=True)
    )
    coefficient_bound_ok = not global_core or max(abs(value) for value in global_core.values()) <= d
    outer_zero = not any(outer_boundary)
    return {
        "bridge": bridge,
        "rank": descent_rank(bridge, n=n, u=u),
        "height": max(bridge),
        "repeated": repeated,
        "outer_zero": outer_zero,
        "reduced_obstruction": reduced_obstruction,
        "full_obstruction": exact_obstruction,
        "reduced_zero": reduced_obstruction == 0,
        "full_zero": exact_obstruction == 0,
        "flat_ok": flat_ok,
        "coefficient_bound_ok": coefficient_bound_ok,
        "repeat_boundary_ok": repeated == outer_zero,
        "full_implies_reduced": exact_obstruction != 0 or reduced_obstruction == 0,
        "core_support": len(global_core),
        "core_coefficient_max": max((abs(value) for value in global_core.values()), default=0),
        "outer_boundary_l1": sum(abs(value) for value in outer_boundary),
    }


def _summary_text(metadata: dict[str, object]) -> str:
    return f"""# SDN Sheeted-Core Exhaustive Panel

Date: 2026-08-01  
Status: {metadata["status"]}

- panel: `{json.dumps(metadata["panel"], separators=(",", ":"))}`
- legal bridges: `{metadata["bridges"]}`
- reduced-modulus zero profiles: `{metadata["reduced_zero"]}`
- full-modulus zero profiles: `{metadata["full_zero"]}`
- heterogeneous reduced-zero profiles: `{metadata["heterogeneous_reduced_zero"]}`
- identity failures: `{metadata["failures"]}`
- row summaries: [`{Path(str(metadata["rows_path"])).name}`]({Path(str(metadata["rows_path"])).name})
- reduced-zero records: [`{Path(str(metadata["hits_path"])).name}`]({Path(str(metadata["hits_path"])).name})
- failures: [`{Path(str(metadata["failures_path"])).name}`]({Path(str(metadata["failures_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

The panel exhausts every endpoint-zero legal bridge satisfying the displayed
row-specific height cap. Arithmetic is exact. The reduced test evaluates the
sum of the sheetwise flat cores modulo the primitive determinant $D_0$; the
full test evaluates the RT-R2 twisted-sheet character modulo $D$.

This computation measures the gap between primitive-row cancellation and the
full sheet cofactor. It does not claim anything beyond the displayed rows and
height caps, and a zero profile is not asserted to be a least-period cycle.
"""


def run_probe(  # noqa: C901
    *,
    panel: Sequence[PanelRow],
    output_prefix: Path,
    checkpoint_every: int,
    session_name: str,
    command: str,
    log_path: Path,
) -> dict[str, object]:
    """Run the exact bounded sheet-core panel with durable checkpoints."""
    if checkpoint_every < 1:
        raise ValueError("checkpoint interval must be positive")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    rows_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    hits_path = output_prefix.with_name(output_prefix.name + "_reduced_zero.jsonl")
    failures_path = output_prefix.with_name(output_prefix.name + "_failures.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (rows_path, hits_path, failures_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    metadata: dict[str, object] = {
        "status": "running",
        "panel": [{"n": row.n, "u": row.u, "height": row.height} for row in panel],
        "bridges": 0,
        "reduced_zero": 0,
        "full_zero": 0,
        "heterogeneous_reduced_zero": 0,
        "failures": 0,
        "rows_path": str(rows_path),
        "hits_path": str(hits_path),
        "failures_path": str(failures_path),
        "metadata_path": str(metadata_path),
        "summary_path": str(summary_path),
        "log_path": str(log_path),
        "session_name": session_name,
        "command": command,
        "started_unix": time.time(),
    }
    row_counts: Counter[str] = Counter()

    def checkpoint() -> None:
        metadata["row_counts"] = dict(row_counts)
        _write_json_atomic(metadata_path, metadata)
        summary_path.write_text(_summary_text(metadata), encoding="utf-8")

    fields = (
        "n",
        "u",
        "d",
        "n0",
        "u0",
        "height_cap",
        "bridges",
        "repeated",
        "reduced_zero",
        "full_zero",
        "heterogeneous_reduced_zero",
        "max_rank",
        "max_core_coefficient",
    )
    with (
        rows_path.open("x", newline="", encoding="utf-8") as rows_handle,
        hits_path.open("x", encoding="utf-8") as hits_handle,
        failures_path.open("x", encoding="utf-8") as failures_handle,
    ):
        writer = csv.DictWriter(rows_handle, fieldnames=fields)
        writer.writeheader()
        checkpoint()
        for row in panel:
            params = sheet_parameters(row.n, row.u)
            counts: Counter[str] = Counter()
            max_rank = 0
            max_core_coefficient = 0
            for ordinal, bridge in enumerate(legal_bridges(row.n, row.u, height=row.height), start=1):
                record = audit_bridge(bridge, n=row.n, u=row.u)
                counts["bridges"] += 1
                counts["repeated"] += int(record["repeated"])
                counts["reduced_zero"] += int(record["reduced_zero"])
                counts["full_zero"] += int(record["full_zero"])
                heterogeneous_hit = bool(record["reduced_zero"] and not record["repeated"])
                counts["heterogeneous_reduced_zero"] += int(heterogeneous_hit)
                max_rank = max(max_rank, int(record["rank"]))
                max_core_coefficient = max(max_core_coefficient, int(record["core_coefficient_max"]))
                metadata["bridges"] = int(metadata["bridges"]) + 1
                metadata["reduced_zero"] = int(metadata["reduced_zero"]) + int(record["reduced_zero"])
                metadata["full_zero"] = int(metadata["full_zero"]) + int(record["full_zero"])
                metadata["heterogeneous_reduced_zero"] = int(metadata["heterogeneous_reduced_zero"]) + int(
                    heterogeneous_hit
                )
                if record["reduced_zero"]:
                    hit = {"n": row.n, "u": row.u, "ordinal": ordinal, **record}
                    hit["bridge"] = list(bridge)
                    hits_handle.write(json.dumps(hit, separators=(",", ":")) + "\n")
                checks = ("flat_ok", "coefficient_bound_ok", "repeat_boundary_ok", "full_implies_reduced")
                if not all(record[name] for name in checks):
                    metadata["failures"] = int(metadata["failures"]) + 1
                    failure = {"n": row.n, "u": row.u, "ordinal": ordinal, **record}
                    failure["bridge"] = list(bridge)
                    failures_handle.write(json.dumps(failure, separators=(",", ":")) + "\n")
                if int(metadata["bridges"]) % checkpoint_every == 0:
                    hits_handle.flush()
                    failures_handle.flush()
                    checkpoint()
                    print(
                        f"[progress] row=({row.n},{row.u}) ordinal={ordinal} "
                        f"bridges={metadata['bridges']} reduced_zero={metadata['reduced_zero']} "
                        f"full_zero={metadata['full_zero']} failures={metadata['failures']}",
                        flush=True,
                    )
            writer.writerow(
                {
                    "n": row.n,
                    "u": row.u,
                    "d": params.d,
                    "n0": params.n0,
                    "u0": params.u0,
                    "height_cap": row.height,
                    "bridges": counts["bridges"],
                    "repeated": counts["repeated"],
                    "reduced_zero": counts["reduced_zero"],
                    "full_zero": counts["full_zero"],
                    "heterogeneous_reduced_zero": counts["heterogeneous_reduced_zero"],
                    "max_rank": max_rank,
                    "max_core_coefficient": max_core_coefficient,
                }
            )
            rows_handle.flush()
            for key, value in counts.items():
                row_counts[f"{row.n}_{row.u}_{key}"] = value
            checkpoint()
            print(
                f"[row] row=({row.n},{row.u}) bridges={counts['bridges']} "
                f"reduced_zero={counts['reduced_zero']} full_zero={counts['full_zero']}",
                flush=True,
            )

    metadata["status"] = "complete exact bounded panel"
    metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
    checkpoint()
    print(
        f"[complete] bridges={metadata['bridges']} reduced_zero={metadata['reduced_zero']} "
        f"full_zero={metadata['full_zero']} failures={metadata['failures']}",
        flush=True,
    )
    return metadata


def main() -> None:
    """Parse arguments and run the declared default panel."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-prefix", required=True, type=Path)
    parser.add_argument("--checkpoint-every", type=int, default=1000)
    parser.add_argument("--session-name", default="direct")
    parser.add_argument("--log-path", required=True, type=Path)
    args = parser.parse_args()
    command = (
        "uv run python tools/probe_sdn_sheet_core.py "
        f"--output-prefix {args.output_prefix} --checkpoint-every {args.checkpoint_every} "
        f"--session-name {args.session_name} --log-path {args.log_path}"
    )
    run_probe(
        panel=DEFAULT_PANEL,
        output_prefix=args.output_prefix,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        command=command,
        log_path=args.log_path,
    )


if __name__ == "__main__":
    main()
