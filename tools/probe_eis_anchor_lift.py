#!/usr/bin/env python3
"""Compute exact Phase-04 anchored polynomial projections on EIS pairs."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
import time
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_eis_replica_sync import roots_from_atlas

POPULATION_SHA256 = "2862825b8ceabdf51147896a5d582187a4406068a4cfc512b2e124b16d720e38"
POPULATION_RECORDS = 245
PAIR_SHA256 = "18b9997f5a874c16e7f6bb0052901fb020edfbe3092c62689073719955db9e5c"
PAIR_RECORDS = 3_622
SELECTED_ROOTS = 5_034
SCHEMA_VERSION = 1

ROW_FIELDS = (
    "schema_version",
    "n",
    "u",
    "D",
    "pairs",
    "selected_endpoint_0",
    "selected_endpoint_1",
    "selected_endpoint_2",
    "carry_positive",
    "carry_nonnegative",
    "carry_negative",
    "carry_nonpositive",
    "carry_mixed",
    "distinct_carry_cores",
    "max_carry_core_multiplicity",
    "min_carry_core_support",
    "max_carry_core_support",
    "min_carry_core_span",
    "max_carry_core_span",
    "min_jet_first_difference",
    "max_jet_first_difference",
    "status",
)


@dataclass(frozen=True)
class OutputPaths:
    roots: Path
    pairs: Path
    cores: Path
    rows: Path
    events: Path
    checkpoint: Path
    summary: Path

    def streams(self) -> tuple[Path, ...]:
        return self.roots, self.pairs, self.cores, self.rows, self.events

    def all_paths(self) -> tuple[Path, ...]:
        return self.streams() + (self.checkpoint, self.summary)


def output_paths(prefix: Path) -> OutputPaths:
    """Return durable output paths for an anchored-lift prefix."""
    return OutputPaths(
        roots=prefix.with_name(prefix.name + "-roots.jsonl"),
        pairs=prefix.with_name(prefix.name + "-pairs.jsonl"),
        cores=prefix.with_name(prefix.name + "-cores.jsonl"),
        rows=prefix.with_name(prefix.name + "-rows.csv"),
        events=prefix.with_name(prefix.name + "-events.jsonl"),
        checkpoint=prefix.with_name(prefix.name + "-checkpoint.json"),
        summary=prefix.with_name(prefix.name + "-summary.md"),
    )


def file_identity(path: Path) -> tuple[str, int]:
    """Return a file's SHA-256 digest and line count."""
    digest = hashlib.sha256()
    records = 0
    with path.open("rb") as handle:
        for line in handle:
            digest.update(line)
            records += 1
    return digest.hexdigest(), records


def numerator_coefficients(word: str) -> tuple[int, ...]:
    """Return little-endian coefficients of ``Num_w`` through degree n-1."""
    n = len(word)
    coefficients = [0] * n
    suffix_ones = 0
    for index in range(n - 1, -1, -1):
        if word[index] == "1":
            for offset in range(suffix_ones + 1):
                coefficients[index + offset] += math.comb(suffix_ones, offset)
            suffix_ones += 1
        elif word[index] != "0":
            raise ValueError("word must be binary")
    return tuple(coefficients)


def determinant_coefficients(n: int, u: int) -> tuple[int, ...]:
    """Return little-endian coefficients of X^n-(X+1)^u."""
    coefficients = [-math.comb(u, index) if index <= u else 0 for index in range(n + 1)]
    coefficients[n] += 1
    return tuple(coefficients)


def evaluate(coefficients: Sequence[int], value: int) -> int:
    """Evaluate a little-endian integer polynomial exactly."""
    result = 0
    for coefficient in reversed(coefficients):
        result = result * value + coefficient
    return result


def subtract(left: Sequence[int], right: Sequence[int], scale: int = 1) -> tuple[int, ...]:
    """Return ``left - scale * right`` with zero padding."""
    size = max(len(left), len(right))
    return tuple(
        (left[index] if index < len(left) else 0) - scale * (right[index] if index < len(right) else 0)
        for index in range(size)
    )


def multiply_two_minus_x(coefficients: Sequence[int]) -> tuple[int, ...]:
    """Multiply a polynomial by 2-X."""
    result = [0] * (len(coefficients) + 1)
    for index, coefficient in enumerate(coefficients):
        result[index] += 2 * coefficient
        result[index + 1] -= coefficient
    return tuple(result)


def divide_two_minus_x(coefficients: Sequence[int]) -> tuple[int, ...]:
    """Divide exactly by 2-X, rejecting a nonzero remainder."""
    if len(coefficients) < 2:
        raise ValueError("dividend must have positive degree")
    quotient: list[int] = []
    previous = 0
    for index in range(len(coefficients) - 1):
        numerator = coefficients[index] + previous
        value, remainder = divmod(numerator, 2)
        if remainder:
            raise ArithmeticError("polynomial is not integral after division by 2-X")
        quotient.append(value)
        previous = value
    if coefficients[-1] != -previous:
        raise ArithmeticError("polynomial has nonzero remainder at X=2")
    return tuple(quotient)


def primitive_core(coefficients: Sequence[int]) -> tuple[int, ...]:
    """Strip exterior zeros and positive content from a nonzero vector."""
    nonzero = [index for index, value in enumerate(coefficients) if value]
    if not nonzero:
        return ()
    interior = tuple(coefficients[index] for index in range(nonzero[0], nonzero[-1] + 1))
    content = math.gcd(*(abs(value) for value in interior))
    return tuple(value // content for value in interior)


def polynomial_stats(coefficients: Sequence[int]) -> dict[str, object]:
    """Return exact support, span, sign, content, and primitive-core data."""
    nonzero_indices = [index for index, value in enumerate(coefficients) if value]
    nonzero_values = [coefficients[index] for index in nonzero_indices]
    if not nonzero_values:
        return {
            "coefficients": list(coefficients),
            "support": 0,
            "span": 0,
            "l1": 0,
            "max_abs": 0,
            "sign_changes": 0,
            "content": 0,
            "core": [],
        }
    content = math.gcd(*(abs(value) for value in nonzero_values))
    core = primitive_core(coefficients)
    signs = [value > 0 for value in nonzero_values]
    return {
        "coefficients": list(coefficients),
        "support": len(nonzero_values),
        "span": nonzero_indices[-1] - nonzero_indices[0] + 1,
        "l1": sum(abs(value) for value in nonzero_values),
        "max_abs": max(abs(value) for value in nonzero_values),
        "sign_changes": sum(left != right for left, right in zip(signs, signs[1:])),
        "content": content,
        "core": list(core),
    }


def sign_class(coefficients: Sequence[int]) -> str:
    """Classify the signs of a nonzero coefficient vector."""
    if not any(coefficients):
        return "zero"
    if all(value > 0 for value in coefficients):
        return "positive"
    if all(value >= 0 for value in coefficients):
        return "nonnegative"
    if all(value < 0 for value in coefficients):
        return "negative"
    if all(value <= 0 for value in coefficients):
        return "nonpositive"
    return "mixed"


def core_key(n: int, u: int, core: Sequence[int]) -> str:
    """Return a stable row-typed digest for one primitive core."""
    payload = json.dumps([n, u, list(core)], separators=(",", ":"))
    return hashlib.sha256(payload.encode()).hexdigest()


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
    selected_roots: int,
    pairs: int,
    core_classes: int,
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
            "selected_roots": selected_roots,
            "pairs": pairs,
            "core_classes": core_classes,
            "command": command,
            "session_name": session_name,
            "updated_at": time.time(),
        },
    )


def _summary_text(
    *,
    status: str,
    population_path: Path,
    pair_path: Path,
    selected_roots: int,
    pairs: int,
    core_classes: int,
    command: str,
    session_name: str,
    paths: OutputPaths,
) -> str:
    log_path = paths.summary.with_name(paths.summary.name.removesuffix("-summary.md") + ".log")
    return f"""# EIS Anchored Projection 01 Operational Manifest

Status: {status}

- Population input: `{population_path}`
- Pair input: `{pair_path}`
- Selected roots: {selected_roots}
- Anchored collision pairs: {pairs}
- Distinct row-typed primitive carry cores: {core_classes}
- Session: `{session_name}`
- Command: `{command}`
- Log: `{log_path}`
- Status checks: `screen -ls`; `tail -n 30 {log_path}`
- Root projections: `{paths.roots}`
- Pair projections: `{paths.pairs}`
- Primitive core classes: `{paths.cores}`
- Row table: `{paths.rows}`
- Events: `{paths.events}`
- Terminal checkpoint: `{paths.checkpoint}`

This is an exact finite Phase-04 anchored projection census on nonzero target
fibers. Positive closure carry and legal ideal coordinates remain typed null.
It has no asymptotic, empirical-result, or theorem status.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    population_path: Path,
    pair_path: Path,
    output_prefix: Path,
    checkpoint_records: int,
    heartbeat_seconds: float,
    expected_population_sha256: str,
    expected_population_records: int,
    expected_pair_sha256: str,
    expected_pair_records: int,
    expected_selected_roots: int,
    session_name: str,
    command: str,
    out: TextIO = sys.stdout,
) -> dict[str, object]:
    """Stream exact rooted and pair-anchored polynomial projections."""
    if checkpoint_records <= 0 or heartbeat_seconds <= 0:
        raise ValueError("checkpoint and heartbeat values must be positive")
    paths = output_paths(output_prefix)
    existing = [path for path in paths.all_paths() if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite existing output: {existing[0]}")
    population_identity = file_identity(population_path)
    pair_identity = file_identity(pair_path)
    if population_identity != (expected_population_sha256, expected_population_records):
        raise ValueError(f"population input identity mismatch: {population_identity}")
    if pair_identity != (expected_pair_sha256, expected_pair_records):
        raise ValueError(f"pair input identity mismatch: {pair_identity}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    selected_ids: set[str] = set()
    root_count = 0
    pair_count = 0
    core_counts: Counter[tuple[int, int, tuple[int, ...]]] = Counter()
    core_examples: dict[tuple[int, int, tuple[int, ...]], int] = {}
    row_stats: defaultdict[tuple[int, int, int], Counter[str]] = defaultdict(Counter)
    status = "running"
    last_report = time.monotonic()

    with (
        paths.roots.open("x", encoding="utf-8") as root_handle,
        paths.pairs.open("x", encoding="utf-8") as projection_handle,
        paths.cores.open("x", encoding="utf-8") as core_handle,
        paths.rows.open("x", newline="", encoding="utf-8") as row_handle,
        paths.events.open("x", encoding="utf-8") as event_handle,
    ):
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        row_writer.writeheader()
        row_handle.flush()
        _write_json_line(
            event_handle,
            {
                "event": "start",
                "time": time.time(),
                "population_sha256": population_identity[0],
                "pair_sha256": pair_identity[0],
                "command": command,
                "session_name": session_name,
            },
        )
        event_handle.flush()
        _checkpoint(
            paths.checkpoint,
            status=status,
            phase="roots",
            processed=0,
            selected_roots=0,
            pairs=0,
            core_classes=0,
            command=command,
            session_name=session_name,
        )

        try:
            with population_path.open(encoding="utf-8") as population_handle:
                for population_index, line in enumerate(population_handle, start=1):
                    envelope = json.loads(line)
                    for root in roots_from_atlas(envelope["record"]):
                        if root.identity in selected_ids:
                            raise ArithmeticError("duplicate selected root identity")
                        selected_ids.add(root.identity)
                        root_count += 1
                        numerator = numerator_coefficients(root.word)
                        reverse = tuple(reversed(numerator))
                        if evaluate(numerator, 2) != root.numerator:
                            raise ArithmeticError("rooted numerator evaluation failed")
                        _write_json_line(
                            root_handle,
                            {
                                "schema_version": SCHEMA_VERSION,
                                "root_id": root.identity,
                                "n": root.n,
                                "u": root.u,
                                "D": root.determinant,
                                "residue": root.residue,
                                "rho": root.numerator,
                                "word": root.word,
                                "num_coefficients": numerator,
                                "rev_coefficients": reverse,
                                "positive_closure_carry": None,
                                "positive_closure_carry_reason": "nonzero_target_fiber",
                                "legal_target_anchored_polynomial": None,
                                "legal_target_anchored_reason": "no_coordinate_correct_legal_ideal_map",
                            },
                        )
                    if population_index % checkpoint_records == 0:
                        root_handle.flush()
                        _checkpoint(
                            paths.checkpoint,
                            status=status,
                            phase="roots",
                            processed=population_index,
                            selected_roots=root_count,
                            pairs=0,
                            core_classes=0,
                            command=command,
                            session_name=session_name,
                        )
            root_handle.flush()
            if root_count != expected_selected_roots:
                raise ArithmeticError("selected root count mismatch")
            print(f"[progress] phase=roots selected_roots={root_count}", file=out, flush=True)

            with pair_path.open(encoding="utf-8") as pair_handle:
                for pair_index, line in enumerate(pair_handle, start=1):
                    source = json.loads(line)
                    pair_count = pair_index
                    n = int(source["n"])
                    u = int(source["u"])
                    determinant = int(source["D"])
                    left_word = str(source["left_word"])
                    right_word = str(source["right_word"])
                    left_rho = int(source["left_rho"])
                    right_rho = int(source["right_rho"])
                    if left_rho > right_rho:
                        plus_word, minus_word = left_word, right_word
                        plus_id, minus_id = str(source["left_id"]), str(source["right_id"])
                        plus_rho, minus_rho = left_rho, right_rho
                    else:
                        plus_word, minus_word = right_word, left_word
                        plus_id, minus_id = str(source["right_id"]), str(source["left_id"])
                        plus_rho, minus_rho = right_rho, left_rho
                    quotient, remainder = divmod(plus_rho - minus_rho, determinant)
                    if remainder or quotient <= 0 or quotient != abs(int(source["wrap_quotient"])):
                        raise ArithmeticError("oriented pair wrap failed")
                    plus_num = numerator_coefficients(plus_word)
                    minus_num = numerator_coefficients(minus_word)
                    if evaluate(plus_num, 2) != plus_rho or evaluate(minus_num, 2) != minus_rho:
                        raise ArithmeticError("pair numerator evaluation failed")
                    delta_num = subtract(plus_num, minus_num)
                    determinant_poly = determinant_coefficients(n, u)
                    residual = subtract(delta_num, determinant_poly, quotient)
                    if evaluate(residual, 2):
                        raise ArithmeticError("anchored residual did not vanish at X=2")
                    signed_carry = divide_two_minus_x(residual)
                    if multiply_two_minus_x(signed_carry) != residual:
                        raise ArithmeticError("signed carry reconstruction failed")
                    delta_reverse = tuple(reversed(delta_num))
                    reverse_from_words = subtract(tuple(reversed(plus_num)), tuple(reversed(minus_num)))
                    if delta_reverse != reverse_from_words:
                        raise ArithmeticError("reverse-run reciprocal identity failed")
                    first_jet = next((index for index, value in enumerate(delta_reverse) if value), n)
                    z = n - u
                    if first_jet > z:
                        raise ArithmeticError("complete reverse-run jet failed to distinguish pair")
                    carry_stats = polynomial_stats(signed_carry)
                    carry_core = tuple(int(value) for value in carry_stats["core"])
                    if not carry_core or primitive_core(carry_core) != carry_core:
                        raise ArithmeticError("primitive carry-core normalization failed")
                    key = (n, u, carry_core)
                    core_counts[key] += 1
                    core_examples.setdefault(key, pair_index)
                    carry_sign = sign_class(signed_carry)
                    selected_endpoints = int(plus_id in selected_ids) + int(minus_id in selected_ids)
                    row_key = (n, u, determinant)
                    stats = row_stats[row_key]
                    stats["pairs"] += 1
                    stats[f"selected_endpoint_{selected_endpoints}"] += 1
                    stats[f"carry_{carry_sign}"] += 1
                    stats["min_carry_core_support"] = (
                        min(stats["min_carry_core_support"], int(carry_stats["support"]))
                        if stats["min_carry_core_support"]
                        else int(carry_stats["support"])
                    )
                    stats["max_carry_core_support"] = max(stats["max_carry_core_support"], int(carry_stats["support"]))
                    stats["min_carry_core_span"] = (
                        min(stats["min_carry_core_span"], int(carry_stats["span"]))
                        if stats["min_carry_core_span"]
                        else int(carry_stats["span"])
                    )
                    stats["max_carry_core_span"] = max(stats["max_carry_core_span"], int(carry_stats["span"]))
                    stats["min_jet_first_difference"] = (
                        first_jet if stats["pairs"] == 1 else min(stats["min_jet_first_difference"], first_jet)
                    )
                    stats["max_jet_first_difference"] = max(stats["max_jet_first_difference"], first_jet)
                    _write_json_line(
                        projection_handle,
                        {
                            "schema_version": SCHEMA_VERSION,
                            "pair_id": pair_index,
                            "n": n,
                            "u": u,
                            "D": determinant,
                            "residue": int(source["residue"]),
                            "plus_id": plus_id,
                            "minus_id": minus_id,
                            "plus_word": plus_word,
                            "minus_word": minus_word,
                            "wrap_quotient": quotient,
                            "selected_endpoints": selected_endpoints,
                            "reuse_class": source["reuse_class"],
                            "delta_num": polynomial_stats(delta_num),
                            "anchored_residual": polynomial_stats(residual),
                            "signed_pair_carry": carry_stats,
                            "signed_pair_carry_sign": carry_sign,
                            "signed_pair_carry_core_id": core_key(n, u, carry_core),
                            "delta_reverse": polynomial_stats(delta_reverse),
                            "jet_equal_initial_coefficients": first_jet,
                            "jet_first_difference": first_jet,
                            "positive_closure_carry": None,
                            "positive_closure_carry_reason": "nonzero_target_fiber",
                            "legal_target_anchored_polynomial": None,
                            "legal_target_anchored_reason": "no_coordinate_correct_legal_ideal_map",
                        },
                    )
                    now = time.monotonic()
                    if pair_index % checkpoint_records == 0 or now - last_report >= heartbeat_seconds:
                        projection_handle.flush()
                        _checkpoint(
                            paths.checkpoint,
                            status=status,
                            phase="pairs",
                            processed=pair_index,
                            selected_roots=root_count,
                            pairs=pair_index,
                            core_classes=len(core_counts),
                            command=command,
                            session_name=session_name,
                        )
                        print(
                            f"[progress] phase=pairs pairs={pair_index}/{expected_pair_records} "
                            f"core_classes={len(core_counts)}",
                            file=out,
                            flush=True,
                        )
                        last_report = now
            projection_handle.flush()
            if pair_count != expected_pair_records:
                raise ArithmeticError("pair count mismatch")

            for core_number, (key, multiplicity) in enumerate(
                sorted(core_counts.items(), key=lambda item: (item[0][0], item[0][1], item[0][2])), start=1
            ):
                n, u, core = key
                _write_json_line(
                    core_handle,
                    {
                        "schema_version": SCHEMA_VERSION,
                        "core_number": core_number,
                        "core_id": core_key(n, u, core),
                        "n": n,
                        "u": u,
                        "coefficients": core,
                        "support": sum(value != 0 for value in core),
                        "span": len(core),
                        "multiplicity": multiplicity,
                        "example_pair_id": core_examples[key],
                    },
                )
            core_handle.flush()

            for (n, u, determinant), stats in sorted(row_stats.items()):
                row_core_counts = [
                    count for (core_n, core_u, _core), count in core_counts.items() if (core_n, core_u) == (n, u)
                ]
                if sum(row_core_counts) != stats["pairs"]:
                    raise ArithmeticError("row core counts do not reconcile")
                if sum(stats[f"selected_endpoint_{value}"] for value in range(3)) != stats["pairs"]:
                    raise ArithmeticError("selected-endpoint classes do not reconcile")
                if (
                    sum(
                        stats[f"carry_{value}"]
                        for value in ("positive", "nonnegative", "negative", "nonpositive", "mixed")
                    )
                    != stats["pairs"]
                ):
                    raise ArithmeticError("carry sign classes do not reconcile")
                row_writer.writerow(
                    {
                        "schema_version": SCHEMA_VERSION,
                        "n": n,
                        "u": u,
                        "D": determinant,
                        **{field: stats[field] for field in ROW_FIELDS[4:-6]},
                        "distinct_carry_cores": len(row_core_counts),
                        "max_carry_core_multiplicity": max(row_core_counts),
                        "min_carry_core_support": stats["min_carry_core_support"],
                        "max_carry_core_support": stats["max_carry_core_support"],
                        "min_carry_core_span": stats["min_carry_core_span"],
                        "max_carry_core_span": stats["max_carry_core_span"],
                        "min_jet_first_difference": stats["min_jet_first_difference"],
                        "max_jet_first_difference": stats["max_jet_first_difference"],
                        "status": "complete",
                    }
                )
            row_handle.flush()
            status = "complete"
        except BaseException as error:
            status = "failed"
            _write_json_line(event_handle, {"event": "failure", "time": time.time(), "error": repr(error)})
            event_handle.flush()
            _checkpoint(
                paths.checkpoint,
                status=status,
                phase="failed",
                processed=pair_count,
                selected_roots=root_count,
                pairs=pair_count,
                core_classes=len(core_counts),
                command=command,
                session_name=session_name,
            )
            raise

        _write_json_line(
            event_handle,
            {
                "event": "complete",
                "time": time.time(),
                "selected_roots": root_count,
                "pairs": pair_count,
                "core_classes": len(core_counts),
            },
        )
        event_handle.flush()
        _checkpoint(
            paths.checkpoint,
            status=status,
            phase="complete",
            processed=pair_count,
            selected_roots=root_count,
            pairs=pair_count,
            core_classes=len(core_counts),
            command=command,
            session_name=session_name,
        )

    paths.summary.write_text(
        _summary_text(
            status=status,
            population_path=population_path,
            pair_path=pair_path,
            selected_roots=root_count,
            pairs=pair_count,
            core_classes=len(core_counts),
            command=command,
            session_name=session_name,
            paths=paths,
        ),
        encoding="utf-8",
    )
    print(
        f"[complete] roots={root_count} pairs={pair_count} core_classes={len(core_counts)}",
        file=out,
        flush=True,
    )
    return {
        "status": status,
        "selected_roots": root_count,
        "pairs": pair_count,
        "core_classes": len(core_counts),
    }


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--population", type=Path, required=True)
    parser.add_argument("--pairs", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-records", type=int, default=250)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--expected-population-sha256", default=POPULATION_SHA256)
    parser.add_argument("--expected-population-records", type=int, default=POPULATION_RECORDS)
    parser.add_argument("--expected-pair-sha256", default=PAIR_SHA256)
    parser.add_argument("--expected-pair-records", type=int, default=PAIR_RECORDS)
    parser.add_argument("--expected-selected-roots", type=int, default=SELECTED_ROOTS)
    parser.add_argument("--session-name", default="eis_anchor_01")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command-line probe."""
    parser = build_parser()
    args = parser.parse_args(argv)
    command = " ".join(sys.argv)
    run_probe(
        population_path=args.population,
        pair_path=args.pairs,
        output_prefix=args.output_prefix,
        checkpoint_records=args.checkpoint_records,
        heartbeat_seconds=args.heartbeat_seconds,
        expected_population_sha256=args.expected_population_sha256,
        expected_population_records=args.expected_population_records,
        expected_pair_sha256=args.expected_pair_sha256,
        expected_pair_records=args.expected_pair_records,
        expected_selected_roots=args.expected_selected_roots,
        session_name=args.session_name,
        command=command,
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
