#!/usr/bin/env python3
"""Build the prime-local two-Knight obstruction table.

The unit of observation is one legal two-Knight cap and one prime power
``p**e || D``.  Each record compares the exact Knight evaluation depth with
the two complementary-resultant depths.  This separates direct Knight hits,
clean resultant killers, partial root switching, and switch-filled prime
powers without extending the underlying E1 candidate population.

Cap and prime-power rows stream to CSV by bounded chunks.  Modulus-relevant
overcount witnesses stream to JSONL, while progress and the single multi-run
summary are refreshed throughout the run.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import time
from concurrent.futures import FIRST_COMPLETED, Future, ProcessPoolExecutor, wait
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterator, TextIO

import sympy as sp

try:
    from tools.probe_two_knight_resultants import (
        RowSpec,
        cap_metrics,
        two_intervals,
        valid_rows,
    )
except ModuleNotFoundError:
    from probe_two_knight_resultants import (
        RowSpec,
        cap_metrics,
        two_intervals,
        valid_rows,
    )

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.wall_unification import knight_unit  # noqa: E402

PRIME_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "cap_index",
    "a1",
    "b1",
    "a2",
    "b2",
    "prime",
    "exponent",
    "prime_index",
    "prime_count",
    "order_two",
    "order_three",
    "prime_divides_u",
    "prime_divides_n",
    "direct_depth",
    "resultant_two_depth",
    "resultant_three_depth",
    "shared_depth",
    "norm_overcount_depth",
    "resultant_deficiency",
    "category",
)

CAP_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "cap_index",
    "a1",
    "b1",
    "a2",
    "b2",
    "prime_count",
    "knight_residue",
    "knight_gcd",
    "resultant_two_divisible_by_D",
    "resultant_three_divisible_by_D",
    "shared_resultant_divisible_by_D",
    "direct_killer_count",
    "resultant_two_killer_count",
    "resultant_three_killer_count",
    "shared_killer_count",
    "clean_killer_count",
    "partial_switch_killer_count",
    "switch_filled_count",
    "max_norm_overcount_depth",
    "smallest_prime",
    "smallest_prime_category",
    "largest_prime",
    "largest_prime_category",
)


@dataclass(frozen=True)
class PrimeContext:
    prime: int
    exponent: int
    order_two: int
    order_three: int


@dataclass(frozen=True)
class RowPlan:
    row: RowSpec
    unit: int
    primes: tuple[PrimeContext, ...]
    cap_count: int


@dataclass(frozen=True)
class ChunkSpec:
    row: RowSpec
    unit: int
    primes: tuple[PrimeContext, ...]
    candidates: tuple[tuple[int, tuple[tuple[int, int], tuple[int, int]]], ...]


@dataclass(frozen=True)
class ChunkResult:
    cap_records: tuple[dict[str, object], ...]
    prime_records: tuple[dict[str, object], ...]
    witnesses: tuple[dict[str, object], ...]
    category_counts: dict[str, int]
    single_resultant_two_failures: int
    single_resultant_three_failures: int
    shared_failures: int


@dataclass(frozen=True)
class RunScope:
    rows_total: int
    caps_expected: int
    prime_records_expected: int
    chunks_expected: int
    started: float


@dataclass
class RunState:
    caps_completed: int = 0
    prime_records_completed: int = 0
    chunks_completed: int = 0
    witness_count: int = 0
    category_counts: dict[str, int] = field(
        default_factory=lambda: {
            "exact_hit": 0,
            "clean_killer": 0,
            "partial_switch_killer": 0,
            "switch_filled": 0,
        }
    )
    cap_counts: dict[str, int] = field(
        default_factory=lambda: {
            "resultant_two_divisible_by_D": 0,
            "resultant_three_divisible_by_D": 0,
            "shared_resultant_divisible_by_D": 0,
        }
    )


def factor_prime_powers(value: int) -> tuple[tuple[int, int], ...]:
    """Return the increasing prime-power factorization of positive ``value``."""
    if value <= 0:
        raise ValueError("value must be positive")
    return tuple(sorted((int(prime), int(exponent)) for prime, exponent in sp.factorint(value).items()))


def capped_valuation(value: int, prime: int, exponent: int) -> int:
    """Return ``min(v_prime(value), exponent)``, treating zero as full depth."""
    if prime <= 1:
        raise ValueError("prime must exceed one")
    if exponent <= 0:
        raise ValueError("exponent must be positive")
    if value == 0:
        return exponent
    depth = 0
    while depth < exponent and value % prime == 0:
        value //= prime
        depth += 1
    return depth


def depth_category(*, direct: int, shared: int, exponent: int) -> str:
    """Classify one exact-versus-resultant prime-power comparison."""
    if not 0 <= direct <= shared <= exponent:
        raise ValueError("expected 0 <= direct <= shared <= exponent")
    if direct == exponent:
        return "exact_hit"
    if shared == direct:
        return "clean_killer"
    if shared < exponent:
        return "partial_switch_killer"
    return "switch_filled"


def build_row_plans(n_min: int, n_max: int) -> tuple[RowPlan, ...]:
    """Return factored row plans for the declared finite domain."""
    plans: list[RowPlan] = []
    for row in valid_rows(n_min, n_max):
        primes = tuple(
            PrimeContext(
                prime=prime,
                exponent=exponent,
                order_two=int(sp.n_order(2, prime)),
                order_three=int(sp.n_order(3, prime)),
            )
            for prime, exponent in factor_prime_powers(row.denominator)
        )
        plans.append(
            RowPlan(
                row=row,
                unit=knight_unit(row.n, row.u, row.denominator),
                primes=primes,
                cap_count=math.comb(row.z, 4),
            )
        )
    return tuple(plans)


def iter_chunk_specs(plans: tuple[RowPlan, ...], chunk_size: int) -> Iterator[ChunkSpec]:
    """Yield bounded deterministic cap chunks from each row plan."""
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    for plan in plans:
        indexed = enumerate(two_intervals(plan.row.z - 1))
        while candidates := tuple(itertools.islice(indexed, chunk_size)):
            yield ChunkSpec(
                row=plan.row,
                unit=plan.unit,
                primes=plan.primes,
                candidates=candidates,
            )


def _prime_record(
    *,
    row: RowSpec,
    cap_index: int,
    intervals: tuple[tuple[int, int], tuple[int, int]],
    context: PrimeContext,
    prime_index: int,
    prime_count: int,
    knight_residue: int,
    resultant_two: int,
    resultant_three: int,
) -> dict[str, object]:
    direct = capped_valuation(knight_residue, context.prime, context.exponent)
    two_depth = capped_valuation(resultant_two, context.prime, context.exponent)
    three_depth = capped_valuation(resultant_three, context.prime, context.exponent)
    shared = min(two_depth, three_depth)
    category = depth_category(direct=direct, shared=shared, exponent=context.exponent)
    (a1, b1), (a2, b2) = intervals
    return {
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "denominator": row.denominator,
        "cap_index": cap_index,
        "a1": a1,
        "b1": b1,
        "a2": a2,
        "b2": b2,
        "prime": context.prime,
        "exponent": context.exponent,
        "prime_index": prime_index,
        "prime_count": prime_count,
        "order_two": context.order_two,
        "order_three": context.order_three,
        "prime_divides_u": int(row.u % context.prime == 0),
        "prime_divides_n": int(row.n % context.prime == 0),
        "direct_depth": direct,
        "resultant_two_depth": two_depth,
        "resultant_three_depth": three_depth,
        "shared_depth": shared,
        "norm_overcount_depth": shared - direct,
        "resultant_deficiency": context.exponent - shared,
        "category": category,
    }


def prime_local_cap_records(
    row: RowSpec,
    intervals: tuple[tuple[int, int], tuple[int, int]],
    cap_index: int,
    primes: tuple[PrimeContext, ...],
    unit: int,
) -> tuple[dict[str, object], tuple[dict[str, object], ...], tuple[dict[str, object], ...]]:
    """Return cap, prime-power, and switch-witness records for one cap."""
    metrics = cap_metrics(row, intervals, unit)
    prime_records = tuple(
        _prime_record(
            row=row,
            cap_index=cap_index,
            intervals=intervals,
            context=context,
            prime_index=index,
            prime_count=len(primes),
            knight_residue=metrics.knight_residue,
            resultant_two=metrics.resultant_two,
            resultant_three=metrics.resultant_three,
        )
        for index, context in enumerate(primes)
    )
    categories = [str(record["category"]) for record in prime_records]
    two_killers = sum(int(record["resultant_two_depth"]) < int(record["exponent"]) for record in prime_records)
    three_killers = sum(int(record["resultant_three_depth"]) < int(record["exponent"]) for record in prime_records)
    shared_killers = sum(int(record["shared_depth"]) < int(record["exponent"]) for record in prime_records)
    direct_killers = sum(int(record["direct_depth"]) < int(record["exponent"]) for record in prime_records)
    two_divisible = metrics.resultant_two % row.denominator == 0
    three_divisible = metrics.resultant_three % row.denominator == 0
    shared_divisible = metrics.common_gcd % row.denominator == 0
    if two_divisible != (two_killers == 0):
        raise ArithmeticError("prime-local depths disagree with D | resultant_two")
    if three_divisible != (three_killers == 0):
        raise ArithmeticError("prime-local depths disagree with D | resultant_three")
    if shared_divisible != (shared_killers == 0):
        raise ArithmeticError("prime-local depths disagree with D | gcd(resultants)")
    if (metrics.knight_residue == 0) != (direct_killers == 0):
        raise ArithmeticError("prime-local depths disagree with exact Knight divisibility")
    (a1, b1), (a2, b2) = intervals
    cap_record: dict[str, object] = {
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "denominator": row.denominator,
        "cap_index": cap_index,
        "a1": a1,
        "b1": b1,
        "a2": a2,
        "b2": b2,
        "prime_count": len(primes),
        "knight_residue": metrics.knight_residue,
        "knight_gcd": metrics.knight_gcd,
        "resultant_two_divisible_by_D": int(two_divisible),
        "resultant_three_divisible_by_D": int(three_divisible),
        "shared_resultant_divisible_by_D": int(shared_divisible),
        "direct_killer_count": direct_killers,
        "resultant_two_killer_count": two_killers,
        "resultant_three_killer_count": three_killers,
        "shared_killer_count": shared_killers,
        "clean_killer_count": categories.count("clean_killer"),
        "partial_switch_killer_count": categories.count("partial_switch_killer"),
        "switch_filled_count": categories.count("switch_filled"),
        "max_norm_overcount_depth": max(int(record["norm_overcount_depth"]) for record in prime_records),
        "smallest_prime": prime_records[0]["prime"],
        "smallest_prime_category": prime_records[0]["category"],
        "largest_prime": prime_records[-1]["prime"],
        "largest_prime_category": prime_records[-1]["category"],
    }
    witnesses: list[dict[str, object]] = []
    for record in prime_records:
        if int(record["norm_overcount_depth"]) == 0:
            continue
        witness = dict(record)
        witness.update(
            {
                "kind": "prime_local_norm_overcount",
                "terms": metrics.terms,
                "resultant_two": metrics.resultant_two,
                "resultant_three": metrics.resultant_three,
                "common_gcd": metrics.common_gcd,
                "knight_residue": metrics.knight_residue,
                "knight_gcd": metrics.knight_gcd,
            }
        )
        witnesses.append(witness)
    return cap_record, prime_records, tuple(witnesses)


def scan_chunk(spec: ChunkSpec) -> ChunkResult:
    """Compute one bounded cap chunk without retaining data beyond the chunk."""
    cap_records: list[dict[str, object]] = []
    prime_records: list[dict[str, object]] = []
    witnesses: list[dict[str, object]] = []
    category_counts = {
        "exact_hit": 0,
        "clean_killer": 0,
        "partial_switch_killer": 0,
        "switch_filled": 0,
    }
    two_failures = 0
    three_failures = 0
    shared_failures = 0
    for cap_index, intervals in spec.candidates:
        cap_record, local_records, local_witnesses = prime_local_cap_records(
            spec.row,
            intervals,
            cap_index,
            spec.primes,
            spec.unit,
        )
        cap_records.append(cap_record)
        prime_records.extend(local_records)
        witnesses.extend(local_witnesses)
        for record in local_records:
            category_counts[str(record["category"])] += 1
        two_failures += int(cap_record["resultant_two_divisible_by_D"])
        three_failures += int(cap_record["resultant_three_divisible_by_D"])
        shared_failures += int(cap_record["shared_resultant_divisible_by_D"])
    return ChunkResult(
        cap_records=tuple(cap_records),
        prime_records=tuple(prime_records),
        witnesses=tuple(witnesses),
        category_counts=category_counts,
        single_resultant_two_failures=two_failures,
        single_resultant_three_failures=three_failures,
        shared_failures=shared_failures,
    )


def _json_arguments(args: argparse.Namespace) -> dict[str, object]:
    return {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def _write_summary(
    path: Path,
    *,
    status: str,
    rows_total: int,
    caps_completed: int,
    caps_expected: int,
    prime_records_completed: int,
    prime_records_expected: int,
    chunks_completed: int,
    chunks_expected: int,
    category_counts: dict[str, int],
    cap_counts: dict[str, int],
    witness_count: int,
    args: argparse.Namespace,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "# Two-Knight Prime-Local Coordination Summary\n\n"
        f"Status: {status} exact finite run.\n\n"
        f"- declared rows: `{rows_total}`\n"
        f"- caps completed: `{caps_completed}/{caps_expected}`\n"
        f"- prime-power records: `{prime_records_completed}/{prime_records_expected}`\n"
        f"- chunks completed: `{chunks_completed}/{chunks_expected}`\n"
        f"- prime categories: `{json.dumps(category_counts, sort_keys=True)}`\n"
        f"- cap predicates: `{json.dumps(cap_counts, sort_keys=True)}`\n"
        f"- norm-overcount witnesses: `{witness_count}`\n"
        f"- cap rows: `{args.cap_output}`\n"
        f"- prime-power rows: `{args.prime_output}`\n"
        f"- witness rows: `{args.witness_output}`\n"
        f"- progress: `{args.progress}`\n"
        f"- detached session: `{args.session_name}`\n"
        f"- launch script: `{args.launch_script}`\n"
        f"- stdout log: `{args.stdout_log}`\n"
        f"- stderr log: `{args.stderr_log}`\n"
        f"- command arguments: `{json.dumps(_json_arguments(args), sort_keys=True)}`\n\n"
        "The run uses exact integer resultants and exact factorization of each "
        "declared row modulus. Valuations are capped at the exponent in "
        "$p^e\\parallel D$. This summary reports finite data only and chooses "
        "no proof architecture.\n"
    )


def _checkpoint_payload(
    *,
    status: str,
    rows_total: int,
    caps_completed: int,
    caps_expected: int,
    prime_records_completed: int,
    prime_records_expected: int,
    chunks_completed: int,
    chunks_expected: int,
    category_counts: dict[str, int],
    cap_counts: dict[str, int],
    witness_count: int,
    started: float,
    args: argparse.Namespace,
) -> dict[str, object]:
    return {
        "status": status,
        "rows_total": rows_total,
        "caps_completed": caps_completed,
        "caps_expected": caps_expected,
        "prime_records_completed": prime_records_completed,
        "prime_records_expected": prime_records_expected,
        "chunks_completed": chunks_completed,
        "chunks_expected": chunks_expected,
        "category_counts": category_counts,
        "cap_counts": cap_counts,
        "witness_count": witness_count,
        "elapsed_seconds": time.monotonic() - started,
        "arguments": _json_arguments(args),
    }


def _checkpoint(
    *,
    status: str,
    scope: RunScope,
    state: RunState,
    args: argparse.Namespace,
) -> None:
    payload = _checkpoint_payload(
        status=status,
        rows_total=scope.rows_total,
        caps_completed=state.caps_completed,
        caps_expected=scope.caps_expected,
        prime_records_completed=state.prime_records_completed,
        prime_records_expected=scope.prime_records_expected,
        chunks_completed=state.chunks_completed,
        chunks_expected=scope.chunks_expected,
        category_counts=state.category_counts,
        cap_counts=state.cap_counts,
        witness_count=state.witness_count,
        started=scope.started,
        args=args,
    )
    _write_json(args.progress, payload)
    _write_summary(
        args.summary,
        status=status,
        rows_total=scope.rows_total,
        caps_completed=state.caps_completed,
        caps_expected=scope.caps_expected,
        prime_records_completed=state.prime_records_completed,
        prime_records_expected=scope.prime_records_expected,
        chunks_completed=state.chunks_completed,
        chunks_expected=scope.chunks_expected,
        category_counts=state.category_counts,
        cap_counts=state.cap_counts,
        witness_count=state.witness_count,
        args=args,
    )


def _submit_next(
    *,
    executor: ProcessPoolExecutor,
    pending: dict[Future[ChunkResult], ChunkSpec],
    chunk_iterator: Iterator[ChunkSpec],
) -> bool:
    try:
        spec = next(chunk_iterator)
    except StopIteration:
        return False
    pending[executor.submit(scan_chunk, spec)] = spec
    return True


def _write_chunk_result(
    result: ChunkResult,
    *,
    cap_writer: csv.DictWriter,
    prime_writer: csv.DictWriter,
    cap_handle: TextIO,
    prime_handle: TextIO,
    witness_handle: TextIO,
    state: RunState,
) -> None:
    cap_writer.writerows(result.cap_records)
    prime_writer.writerows(result.prime_records)
    for witness in result.witnesses:
        witness_handle.write(json.dumps(witness, separators=(",", ":")) + "\n")
    cap_handle.flush()
    prime_handle.flush()
    witness_handle.flush()
    state.caps_completed += len(result.cap_records)
    state.prime_records_completed += len(result.prime_records)
    state.chunks_completed += 1
    state.witness_count += len(result.witnesses)
    for category, count in result.category_counts.items():
        state.category_counts[category] += count
    state.cap_counts["resultant_two_divisible_by_D"] += result.single_resultant_two_failures
    state.cap_counts["resultant_three_divisible_by_D"] += result.single_resultant_three_failures
    state.cap_counts["shared_resultant_divisible_by_D"] += result.shared_failures


def _run_chunks(
    *,
    plans: tuple[RowPlan, ...],
    scope: RunScope,
    state: RunState,
    args: argparse.Namespace,
    executor: ProcessPoolExecutor,
    cap_writer: csv.DictWriter,
    prime_writer: csv.DictWriter,
    cap_handle: TextIO,
    prime_handle: TextIO,
    witness_handle: TextIO,
) -> None:
    chunk_iterator = iter(iter_chunk_specs(plans, args.chunk_size))
    pending: dict[Future[ChunkResult], ChunkSpec] = {}
    for _ in range(min(args.workers * 2, scope.chunks_expected)):
        _submit_next(executor=executor, pending=pending, chunk_iterator=chunk_iterator)
    last_report = scope.started
    while pending:
        done, _ = wait(pending, timeout=3, return_when=FIRST_COMPLETED)
        if not done:
            _checkpoint(status="running", scope=scope, state=state, args=args)
            print(
                f"[heartbeat] caps={state.caps_completed}/{scope.caps_expected} "
                f"prime_rows={state.prime_records_completed}/{scope.prime_records_expected} "
                f"pending_chunks={len(pending)} "
                f"elapsed={time.monotonic() - scope.started:.1f}s",
                flush=True,
            )
            last_report = time.monotonic()
            continue
        for future in done:
            pending.pop(future)
            _write_chunk_result(
                future.result(),
                cap_writer=cap_writer,
                prime_writer=prime_writer,
                cap_handle=cap_handle,
                prime_handle=prime_handle,
                witness_handle=witness_handle,
                state=state,
            )
            _checkpoint(status="running", scope=scope, state=state, args=args)
            _submit_next(executor=executor, pending=pending, chunk_iterator=chunk_iterator)
        if time.monotonic() - last_report >= 2 or not pending:
            print(
                f"[progress] chunks={state.chunks_completed}/{scope.chunks_expected} "
                f"caps={state.caps_completed}/{scope.caps_expected} "
                f"prime_rows={state.prime_records_completed}/{scope.prime_records_expected} "
                f"witnesses={state.witness_count}",
                flush=True,
            )
            last_report = time.monotonic()


def run(args: argparse.Namespace) -> None:
    """Run the detached-friendly chunked prime-local census."""
    plans = build_row_plans(args.n_min, args.n_max)
    scope = RunScope(
        rows_total=len(plans),
        caps_expected=sum(plan.cap_count for plan in plans),
        prime_records_expected=sum(plan.cap_count * len(plan.primes) for plan in plans),
        chunks_expected=sum(math.ceil(plan.cap_count / args.chunk_size) for plan in plans),
        started=time.monotonic(),
    )
    state = RunState()
    for path in (args.cap_output, args.prime_output, args.witness_output):
        path.parent.mkdir(parents=True, exist_ok=True)
    executor = ProcessPoolExecutor(max_workers=args.workers)
    try:
        with (
            args.cap_output.open("w", newline="") as cap_handle,
            args.prime_output.open("w", newline="") as prime_handle,
            args.witness_output.open("w") as witness_handle,
        ):
            cap_writer = csv.DictWriter(cap_handle, fieldnames=CAP_FIELDS)
            prime_writer = csv.DictWriter(prime_handle, fieldnames=PRIME_FIELDS)
            cap_writer.writeheader()
            prime_writer.writeheader()
            cap_handle.flush()
            prime_handle.flush()
            _checkpoint(status="running", scope=scope, state=state, args=args)
            _run_chunks(
                plans=plans,
                scope=scope,
                state=state,
                args=args,
                executor=executor,
                cap_writer=cap_writer,
                prime_writer=prime_writer,
                cap_handle=cap_handle,
                prime_handle=prime_handle,
                witness_handle=witness_handle,
            )
        _checkpoint(status="complete", scope=scope, state=state, args=args)
        print(
            f"[complete] caps={state.caps_completed} "
            f"prime_rows={state.prime_records_completed} witnesses={state.witness_count}",
            flush=True,
        )
    except BaseException:
        _checkpoint(status="failed", scope=scope, state=state, args=args)
        raise
    finally:
        executor.shutdown(wait=True, cancel_futures=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-min", type=int, default=2)
    parser.add_argument("--n-max", type=int, default=60)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--chunk-size", type=int, default=250)
    parser.add_argument("--cap-output", type=Path, required=True)
    parser.add_argument("--prime-output", type=Path, required=True)
    parser.add_argument("--witness-output", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--launch-script", type=Path, required=True)
    parser.add_argument("--stdout-log", type=Path, required=True)
    parser.add_argument("--stderr-log", type=Path, required=True)
    args = parser.parse_args()
    if args.n_min < 2 or args.n_max < args.n_min:
        parser.error("expected 2 <= n_min <= n_max")
    if args.workers <= 0:
        parser.error("workers must be positive")
    if args.chunk_size <= 0:
        parser.error("chunk-size must be positive")
    return args


if __name__ == "__main__":
    run(parse_args())
