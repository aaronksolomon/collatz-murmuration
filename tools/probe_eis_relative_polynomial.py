#!/usr/bin/env python3
"""Calibrate the EIS-R30 signed legal-polynomial lattice on pinned wraps."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
import time
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence, TextIO

from sympy import ZZ, Matrix
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

SCHEMA_VERSION = 1
N = 21
U = 13
Z = 8
D = 2**N - 3**U
INPUT_IDENTITIES = {
    "masses": ("5820777af074f579062bd8c61bf262b610c8c9d2edbfa2064b0f76da74e7429d", 216_246),
    "wraps": ("639820595e1c23c607f643e55b24c857f900ff0301b81ce8a005f60d3821632a", 3),
}


@dataclass(frozen=True)
class InputPaths:
    masses: Path
    wraps: Path


@dataclass(frozen=True)
class OutputPaths:
    matrix: Path
    sources: Path
    invariants: Path
    totals: Path
    events: Path
    checkpoint: Path
    summary: Path

    def all_paths(self) -> tuple[Path, ...]:
        return (
            self.matrix,
            self.sources,
            self.invariants,
            self.totals,
            self.events,
            self.checkpoint,
            self.summary,
        )


def output_paths(prefix: Path) -> OutputPaths:
    """Return all output paths for one calibration run."""
    return OutputPaths(
        matrix=prefix.with_name(prefix.name + "-matrix.jsonl"),
        sources=prefix.with_name(prefix.name + "-sources.jsonl"),
        invariants=prefix.with_name(prefix.name + "-invariants.json"),
        totals=prefix.with_name(prefix.name + "-totals.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def file_identity(path: Path) -> tuple[str, int]:
    """Return SHA-256 and physical line count."""
    digest = hashlib.sha256()
    lines = 0
    with path.open("rb") as handle:
        for line in handle:
            digest.update(line)
            lines += 1
    return digest.hexdigest(), lines


def legal_cells(u: int = U, z: int = Z) -> tuple[tuple[int, int, int, int], ...]:
    """Return lexicographic ``(a,b,gap,mass)`` legal Frobenius cells."""
    cells = []
    for a in range(1, z):
        for b in range(1, u):
            gap = u * z - a * u - b * z
            if gap <= 0:
                continue
            weighted = 2 ** (u + a - b) * 3**b
            if weighted % 24:
                raise ArithmeticError("cell evaluation is not divisible by 24")
            cells.append((a, b, gap, weighted // 24))
    expected = (u - 1) * (z - 1) // 2
    if len(cells) != expected:
        raise ArithmeticError("legal cell count mismatch")
    return tuple(cells)


def pascal_column(a: int, b: int, n: int = N, u: int = U) -> tuple[int, ...]:
    """Return coefficients of ``X^(u+a-b)(X+1)^b`` through degree ``n-1``."""
    coefficients = [0] * n
    base = u + a - b
    if base < 0 or base + b >= n:
        raise ArithmeticError("legal cell polynomial is outside the root chart")
    for index in range(b + 1):
        coefficients[base + index] = math.comb(b, index)
    return tuple(coefficients)


def evaluate(coefficients: Sequence[int], value: int) -> int:
    """Evaluate a coefficient vector at one integer."""
    return sum(coefficient * value**degree for degree, coefficient in enumerate(coefficients))


def legal_matrix(cells: Sequence[tuple[int, int, int, int]]) -> Matrix:
    """Return the EIS-R30 coefficient matrix with cells as columns."""
    columns = [pascal_column(a, b) for a, b, _, _ in cells]
    return Matrix(N, len(columns), lambda row, column: columns[column][row])


def primitive_integer_vector(vector: Matrix) -> tuple[int, ...]:
    """Clear denominators and return a primitive integer vector."""
    denominator = math.lcm(*(int(value.q) for value in vector))
    integers = [int(value * denominator) for value in vector]
    divisor = math.gcd(*integers)
    if divisor:
        integers = [value // divisor for value in integers]
    first = next((value for value in integers if value), 1)
    if first < 0:
        integers = [-value for value in integers]
    return tuple(integers)


def lattice_certificate(
    source: Sequence[int],
    *,
    hermite: Matrix,
    left_nullspace: Sequence[tuple[int, ...]],
) -> dict[str, object]:
    """Return an exact HNF membership or nonmembership certificate."""
    source_column = Matrix(source)
    for functional in left_nullspace:
        value = sum(functional[index] * int(source[index]) for index in range(N))
        if value:
            return {
                "member": 0,
                "certificate_type": "free_functional",
                "functional": functional,
                "functional_value": value,
            }
    solution = hermite.gauss_jordan_solve(source_column)[0]
    coordinates = tuple(solution)
    nonintegral = [(index, int(value.p), int(value.q)) for index, value in enumerate(coordinates) if int(value.q) != 1]
    if nonintegral:
        return {
            "member": 0,
            "certificate_type": "hnf_fractional_coordinate",
            "hnf_coordinates": tuple(str(value) for value in coordinates),
            "nonintegral_coordinates": nonintegral,
        }
    return {
        "member": 1,
        "certificate_type": "hnf_integer_coordinates",
        "hnf_coordinates": tuple(int(value) for value in coordinates),
    }


def _write_json_line(handle: TextIO, payload: dict[str, object]) -> None:
    handle.write(json.dumps(payload, sort_keys=True, separators=(",", ":")) + "\n")
    handle.flush()


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def _checkpoint(
    path: Path,
    *,
    status: str,
    sources: int,
    members: int,
    nonmembers: int,
    command: str,
    session_name: str,
) -> None:
    _write_json_atomic(
        path,
        {
            "schema_version": SCHEMA_VERSION,
            "status": status,
            "sources": sources,
            "members": members,
            "nonmembers": nonmembers,
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def _load_wraps(path: Path) -> list[dict[str, object]]:
    with path.open(newline="", encoding="utf-8") as handle:
        records = list(csv.DictReader(handle))
    if len(records) != 2:
        raise ArithmeticError("expected exactly two certified wraps")
    result = []
    for index, record in enumerate(records, start=1):
        if tuple(int(record[key]) for key in ("n", "u", "z", "denominator")) != (N, U, Z, D):
            raise ArithmeticError("wrap row mismatch")
        if int(record["wrap_number"]) != 1 or int(record["mass_difference"]) != D:
            raise ArithmeticError("wrap normalization mismatch")
        result.append(
            {
                "wrap_id": index,
                "left_ordinal": int(record["left_ordinal"]),
                "right_ordinal": int(record["right_ordinal"]),
                "left_mass": int(record["left_mass"]),
                "right_mass": int(record["right_mass"]),
                "component_cells": tuple(tuple(values) for values in json.loads(record["component_cells"])),
                "component_signs": tuple(int(value) for value in json.loads(record["component_signs"])),
            }
        )
    return result


def _load_ideals(path: Path, wraps: Sequence[dict[str, object]]) -> dict[int, tuple[tuple[int, ...], int]]:
    needed = {int(record[key]) for record in wraps for key in ("left_ordinal", "right_ordinal")}
    found = {}
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        required = {"n", "u", "z", "denominator", "profile_index", "ideal", "positive_mass"}
        if not required <= set(reader.fieldnames or ()):
            raise ValueError("mass input schema mismatch")
        for record in reader:
            if (int(record["n"]), int(record["u"])) != (N, U):
                continue
            ordinal = int(record["profile_index"])
            if ordinal in needed:
                found[ordinal] = (
                    tuple(int(value) for value in json.loads(record["ideal"])),
                    int(record["positive_mass"]),
                )
    if set(found) != needed:
        raise ArithmeticError("certified wrap ideals are absent from mass stream")
    return found


def _wrap_source(
    wrap: dict[str, object],
    ideals: dict[int, tuple[tuple[int, ...], int]],
    cells: Sequence[tuple[int, int, int, int]],
    matrix: Matrix,
) -> tuple[tuple[int, ...], tuple[int, ...]]:
    gap_index = {gap: index for index, (_, _, gap, _) in enumerate(cells)}
    left_cells, left_mass = ideals[int(wrap["left_ordinal"])]
    right_cells, right_mass = ideals[int(wrap["right_ordinal"])]
    if (left_mass, right_mass) != (int(wrap["left_mass"]), int(wrap["right_mass"])):
        raise ArithmeticError("wrap ideal masses do not reconcile")
    cell_coefficients = [0] * len(cells)
    for gap in left_cells:
        cell_coefficients[gap_index[gap]] += 1
    for gap in right_cells:
        cell_coefficients[gap_index[gap]] -= 1
    component_coefficients = [0] * len(cells)
    for component, sign in zip(
        wrap["component_cells"],
        wrap["component_signs"],
        strict=True,
    ):
        for gap in component:
            component_coefficients[gap_index[int(gap)]] += int(sign)
    if component_coefficients != cell_coefficients:
        raise ArithmeticError("whole-ideal and component source coefficients differ")
    source = tuple(int(value) for value in matrix * Matrix(cell_coefficients))
    if evaluate(source, 2) != 24 * D:
        raise ArithmeticError("certified source fails F(2)=24D")
    return source, tuple(cell_coefficients)


def _summary_text(
    *,
    status: str,
    inputs: InputPaths,
    paths: OutputPaths,
    rank: int,
    free_rank: int,
    sources: int,
    members: int,
    nonmembers: int,
    command: str,
    session_name: str,
) -> str:
    return f"""# EIS Relative Polynomial 01 — Operational Manifest

Status: {status}

## Exact Domain

- row: $(n,u,z)=({N},{U},{Z})$, $D={D}$
- legal cells: 42
- matrix rank: {rank}
- quotient free rank: {free_rank}
- certified legal wraps: 2
- same-evaluation adversarial controls: 40
- total sources: {sources}
- signed members/nonmembers: {members}/{nonmembers}
- rooted-source gate: unavailable

## Inputs

- `{inputs.masses}` — SHA-256 `{INPUT_IDENTITIES["masses"][0]}`, {INPUT_IDENTITIES["masses"][1]} physical lines
- `{inputs.wraps}` — SHA-256 `{INPUT_IDENTITIES["wraps"][0]}`, {INPUT_IDENTITIES["wraps"][1]} physical lines

## Execution

- session: `{session_name}`
- command: `{command}`

## Artifacts

- matrix columns: `{paths.matrix}`
- source certificates: `{paths.sources}`
- exact invariants: `{paths.invariants}`
- totals: `{paths.totals}`
- events: `{paths.events}`
- checkpoint: `{paths.checkpoint}`

## Scope

This calibrates only the signed EIS-R30 lattice on known legal wraps and
synthetic same-evaluation controls. It does not supply a rooted source or
enter any positive, incidence, containment, decoding, or categorical layer.
"""


def run_probe(  # noqa: C901
    *,
    inputs: InputPaths,
    output_prefix: Path,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Run the exact signed-lattice calibration."""
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    for name, identity in INPUT_IDENTITIES.items():
        if file_identity(getattr(inputs, name)) != identity:
            raise ArithmeticError(f"{name} input identity mismatch")
    cells = legal_cells()
    matrix = legal_matrix(cells)
    rank = int(matrix.rank())
    hermite = hermite_normal_form(matrix)
    smith = smith_normal_form(matrix, domain=ZZ)
    smith_factors = tuple(abs(int(smith[index, index])) for index in range(min(smith.shape)) if smith[index, index])
    if rank != hermite.cols or rank != len(smith_factors):
        raise ArithmeticError("HNF/SNF/rational ranks disagree")
    left_nullspace = tuple(primitive_integer_vector(vector) for vector in matrix.T.nullspace())
    if len(left_nullspace) != N - rank:
        raise ArithmeticError("left-nullspace dimension mismatch")
    wraps = _load_wraps(inputs.wraps)
    ideals = _load_ideals(inputs.masses, wraps)
    status = "running"
    source_count = 0
    members = 0
    nonmembers = 0
    certified_sources = []
    with (
        paths.matrix.open("x", encoding="utf-8") as matrix_handle,
        paths.sources.open("x", encoding="utf-8") as source_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
    ):
        try:
            _write_json_line(event_handle, {"event": "start", "time": time.time(), "command": command})
            for index, (a, b, gap, mass) in enumerate(cells):
                coefficients = tuple(int(matrix[row, index]) for row in range(N))
                if evaluate(coefficients, 2) != 24 * mass:
                    raise ArithmeticError("matrix column evaluation mismatch")
                certificate = lattice_certificate(
                    coefficients,
                    hermite=hermite,
                    left_nullspace=left_nullspace,
                )
                if not certificate["member"]:
                    raise ArithmeticError("legal generator failed HNF membership")
                _write_json_line(
                    matrix_handle,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "column": index,
                        "a": a,
                        "b": b,
                        "gap": gap,
                        "mass": mass,
                        "coefficients": coefficients,
                    },
                )
            _write_json_atomic(
                paths.invariants,
                {
                    "schema_version": SCHEMA_VERSION,
                    "n": N,
                    "u": U,
                    "z": Z,
                    "D": D,
                    "matrix_shape": matrix.shape,
                    "rank": rank,
                    "free_rank": N - rank,
                    "smith_factors": smith_factors,
                    "hermite_columns": [
                        [int(hermite[row, column]) for row in range(N)] for column in range(hermite.cols)
                    ],
                    "primitive_left_nullspace": left_nullspace,
                    "rooted_source_gate": "unavailable",
                },
            )
            for wrap in wraps:
                source, cell_coefficients = _wrap_source(wrap, ideals, cells, matrix)
                certified_sources.append(source)
                certificate = lattice_certificate(
                    source,
                    hermite=hermite,
                    left_nullspace=left_nullspace,
                )
                if not certificate["member"]:
                    raise ArithmeticError("certified legal wrap failed membership")
                record = {
                    "schema_version": SCHEMA_VERSION,
                    "source_id": f"wrap-{wrap['wrap_id']}",
                    "source_type": "certified_legal_wrap",
                    "wrap_id": wrap["wrap_id"],
                    "coefficients": source,
                    "cell_coefficients": cell_coefficients,
                    "evaluation_at_2": evaluate(source, 2),
                    "mass_wrap": 1,
                    **certificate,
                }
                _write_json_line(source_handle, record)
                source_count += 1
                members += 1
                _checkpoint(
                    paths.checkpoint,
                    status=status,
                    sources=source_count,
                    members=members,
                    nonmembers=nonmembers,
                    command=command,
                    session_name=session_name,
                )
            for wrap_index, source in enumerate(certified_sources, start=1):
                for degree in range(N - 1):
                    adversarial = list(source)
                    adversarial[degree] -= 2
                    adversarial[degree + 1] += 1
                    if evaluate(adversarial, 2) != 24 * D:
                        raise ArithmeticError("adversarial control changed scalar evaluation")
                    certificate = lattice_certificate(
                        adversarial,
                        hermite=hermite,
                        left_nullspace=left_nullspace,
                    )
                    source_count += 1
                    members += int(certificate["member"])
                    nonmembers += int(not certificate["member"])
                    _write_json_line(
                        source_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "source_id": f"wrap-{wrap_index}-adv-{degree}",
                            "source_type": "same_evaluation_perturbation",
                            "parent_wrap": wrap_index,
                            "perturbation_degree": degree,
                            "coefficients": tuple(adversarial),
                            "evaluation_at_2": evaluate(adversarial, 2),
                            "mass_wrap": 1,
                            **certificate,
                        },
                    )
                    _checkpoint(
                        paths.checkpoint,
                        status=status,
                        sources=source_count,
                        members=members,
                        nonmembers=nonmembers,
                        command=command,
                        session_name=session_name,
                    )
                    print(
                        f"[progress] source={source_count}/42 members={members} nonmembers={nonmembers}",
                        file=out,
                        flush=True,
                    )
            totals = {
                "schema_version": SCHEMA_VERSION,
                "n": N,
                "u": U,
                "z": Z,
                "D": D,
                "cells": len(cells),
                "rank": rank,
                "free_rank": N - rank,
                "smith_nonunit_factors": sum(factor != 1 for factor in smith_factors),
                "certified_wraps": len(certified_sources),
                "adversarial_controls": 2 * (N - 1),
                "sources": source_count,
                "members": members,
                "nonmembers": nonmembers,
                "distinct_certified_polynomials": len(set(certified_sources)),
                "rooted_sources": 0,
            }
            with paths.totals.open("x", newline="", encoding="utf-8") as handle:
                writer = csv.DictWriter(handle, fieldnames=tuple(totals))
                writer.writeheader()
                writer.writerow(totals)
            status = "complete"
            _write_json_line(event_handle, {"event": "complete", "time": time.time(), **totals})
            _checkpoint(
                paths.checkpoint,
                status=status,
                sources=source_count,
                members=members,
                nonmembers=nonmembers,
                command=command,
                session_name=session_name,
            )
        except BaseException as error:
            _write_json_line(event_handle, {"event": "failure", "time": time.time(), "error": repr(error)})
            _checkpoint(
                paths.checkpoint,
                status="failed",
                sources=source_count,
                members=members,
                nonmembers=nonmembers,
                command=command,
                session_name=session_name,
            )
            raise
    paths.summary.write_text(
        _summary_text(
            status=status,
            inputs=inputs,
            paths=paths,
            rank=rank,
            free_rank=N - rank,
            sources=source_count,
            members=members,
            nonmembers=nonmembers,
            command=command,
            session_name=session_name,
        ),
        encoding="utf-8",
    )
    print(
        f"[complete] sources={source_count} members={members} nonmembers={nonmembers}",
        file=out,
        flush=True,
    )
    return {
        "status": status,
        "sources": source_count,
        "members": members,
        "nonmembers": nonmembers,
        "rank": rank,
        "free_rank": N - rank,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--masses", type=Path, required=True)
    parser.add_argument("--wraps", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--session-name", default="eis_relpoly_01")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    run_probe(
        inputs=InputPaths(args.masses, args.wraps),
        output_prefix=args.output_prefix,
        session_name=args.session_name,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
