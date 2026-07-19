#!/usr/bin/env python3
"""Factor the two Knight binomials at each row's largest prime divisor.

The finite domain is the PLC-E1 row population.  Each row record gives the
irreducible factor-degree profile of ``X**u - 2`` and ``X**n - 3`` over the
largest prime field dividing ``D`` and evaluates the corresponding row-wide
factor-degree gates.  Worker results stream to CSV while the parent emits
heartbeats and refreshes durable progress.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
import warnings
from collections import Counter
from concurrent.futures import FIRST_COMPLETED, Future, ProcessPoolExecutor, wait
from pathlib import Path

import sympy as sp
from sympy.utilities.exceptions import SymPyDeprecationWarning

try:
    from tools.probe_two_knight_prime_local import build_row_plans
except ModuleNotFoundError:
    from probe_two_knight_prime_local import build_row_plans

X = sp.symbols("x")

warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)

FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "largest_prime",
    "largest_prime_exponent",
    "tame",
    "wild_reason",
    "two_factor_profile",
    "three_factor_profile",
    "two_distinct_factor_degrees",
    "three_distinct_factor_degrees",
    "two_min_factor_degree",
    "three_min_factor_degree",
    "two_factor_count_with_multiplicity",
    "three_factor_count_with_multiplicity",
    "two_row_degree_gate",
    "three_row_degree_gate",
    "exceptional_row_37_21",
    "elapsed_seconds",
)


def factor_profile(poly: sp.Poly) -> tuple[str, str, int, int]:
    """Return encoded factors, distinct degrees, minimum degree, and count."""
    _, factors = sp.factor_list(poly)
    entries = sorted((factor.degree(), int(multiplicity)) for factor, multiplicity in factors)
    if not entries:
        raise ArithmeticError("nonconstant polynomial has no factor profile")
    encoded = ";".join(f"{degree}^{multiplicity}" for degree, multiplicity in entries)
    distinct_degrees = ";".join(str(degree) for degree in sorted({degree for degree, _ in entries}))
    minimum = min(degree for degree, _ in entries)
    factor_count = sum(multiplicity for _, multiplicity in entries)
    return encoded, distinct_degrees, minimum, factor_count


def classify_row(plan: object) -> dict[str, object]:
    """Return the largest-prime factor profile for one row plan."""
    started = time.monotonic()
    row = plan.row
    context = plan.primes[-1]
    prime = context.prime
    two = factor_profile(sp.Poly(X**row.u - 2, X, modulus=prime))
    three = factor_profile(sp.Poly(X**row.n - 3, X, modulus=prime))
    wild_reasons = []
    if row.u % prime == 0:
        wild_reasons.append("p_divides_u")
    if row.n % prime == 0:
        wild_reasons.append("p_divides_n")
    return {
        "n": row.n,
        "u": row.u,
        "z": row.z,
        "denominator": row.denominator,
        "largest_prime": prime,
        "largest_prime_exponent": context.exponent,
        "tame": int(not wild_reasons),
        "wild_reason": ";".join(wild_reasons),
        "two_factor_profile": two[0],
        "three_factor_profile": three[0],
        "two_distinct_factor_degrees": two[1],
        "three_distinct_factor_degrees": three[1],
        "two_min_factor_degree": two[2],
        "three_min_factor_degree": three[2],
        "two_factor_count_with_multiplicity": two[3],
        "three_factor_count_with_multiplicity": three[3],
        "two_row_degree_gate": int(two[2] > row.z),
        "three_row_degree_gate": int(three[2] > row.z),
        "exceptional_row_37_21": int((row.n, row.u) == (37, 21)),
        "elapsed_seconds": time.monotonic() - started,
    }


def _arguments(args: argparse.Namespace) -> dict[str, object]:
    return {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def _checkpoint(
    *,
    status: str,
    completed: int,
    expected: int,
    counts: Counter[str],
    exceptional: dict[str, object] | None,
    started: float,
    args: argparse.Namespace,
) -> None:
    payload = {
        "status": status,
        "completed": completed,
        "expected": expected,
        "counts": dict(counts),
        "exceptional_row": exceptional,
        "elapsed_seconds": time.monotonic() - started,
        "arguments": _arguments(args),
    }
    _write_json(args.progress, payload)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(
        "# Largest-Prime Binomial-Factor Summary\n\n"
        f"Status: {status} exact finite classifier.\n\n"
        f"- completed rows: `{completed}/{expected}`\n"
        f"- classifier counts: `{json.dumps(dict(counts), sort_keys=True)}`\n"
        f"- exceptional row $(37,21)$: `{json.dumps(exceptional, sort_keys=True)}`\n"
        f"- profile rows: `{args.output}`\n"
        f"- progress: `{args.progress}`\n"
        f"- detached session: `{args.session_name}`\n"
        f"- launch script: `{args.launch_script}`\n"
        f"- stdout log: `{args.stdout_log}`\n"
        f"- stderr log: `{args.stderr_log}`\n"
        f"- arguments: `{json.dumps(_arguments(args), sort_keys=True)}`\n\n"
        "Factorization is exact over the largest prime field in each declared "
        "row. A row degree gate means the least irreducible factor degree is "
        "strictly greater than the cap-degree ceiling $z$. The classifier is "
        "finite and selects no canonical prime theorem.\n"
    )


def run(args: argparse.Namespace) -> None:
    """Run the detached-friendly largest-prime factor classifier."""
    plans = build_row_plans(args.n_min, args.n_max)
    expected = len(plans)
    started = time.monotonic()
    completed = 0
    counts: Counter[str] = Counter()
    exceptional: dict[str, object] | None = None
    args.output.parent.mkdir(parents=True, exist_ok=True)
    executor = ProcessPoolExecutor(max_workers=args.workers)
    futures: dict[Future[dict[str, object]], object] = {executor.submit(classify_row, plan): plan for plan in plans}
    try:
        with args.output.open("w", newline="") as output_handle:
            writer = csv.DictWriter(output_handle, fieldnames=FIELDS)
            writer.writeheader()
            output_handle.flush()
            _checkpoint(
                status="running",
                completed=completed,
                expected=expected,
                counts=counts,
                exceptional=exceptional,
                started=started,
                args=args,
            )
            while futures:
                done, _ = wait(futures, timeout=3, return_when=FIRST_COMPLETED)
                if not done:
                    _checkpoint(
                        status="running",
                        completed=completed,
                        expected=expected,
                        counts=counts,
                        exceptional=exceptional,
                        started=started,
                        args=args,
                    )
                    print(
                        f"[heartbeat] rows={completed}/{expected} "
                        f"pending={len(futures)} elapsed={time.monotonic() - started:.1f}s",
                        flush=True,
                    )
                    continue
                for future in done:
                    futures.pop(future)
                    record = future.result()
                    writer.writerow(record)
                    output_handle.flush()
                    completed += 1
                    counts["tame" if record["tame"] else "wild"] += 1
                    counts["two_row_degree_gate"] += int(record["two_row_degree_gate"])
                    counts["three_row_degree_gate"] += int(record["three_row_degree_gate"])
                    if record["exceptional_row_37_21"]:
                        exceptional = record
                    _checkpoint(
                        status="running",
                        completed=completed,
                        expected=expected,
                        counts=counts,
                        exceptional=exceptional,
                        started=started,
                        args=args,
                    )
                    print(
                        f"[progress] rows={completed}/{expected} n={record['n']} "
                        f"u={record['u']} p={record['largest_prime']}",
                        flush=True,
                    )
        _checkpoint(
            status="complete",
            completed=completed,
            expected=expected,
            counts=counts,
            exceptional=exceptional,
            started=started,
            args=args,
        )
        print(f"[complete] rows={completed}", flush=True)
    except BaseException:
        _checkpoint(
            status="failed",
            completed=completed,
            expected=expected,
            counts=counts,
            exceptional=exceptional,
            started=started,
            args=args,
        )
        raise
    finally:
        executor.shutdown(wait=True, cancel_futures=True)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-min", type=int, default=2)
    parser.add_argument("--n-max", type=int, default=60)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--launch-script", type=Path, required=True)
    parser.add_argument("--stdout-log", type=Path, required=True)
    parser.add_argument("--stderr-log", type=Path, required=True)
    args = parser.parse_args()
    if args.n_min < 2 or args.n_max < args.n_min:
        parser.error("expected 2 <= n-min <= n-max")
    if args.workers <= 0:
        parser.error("workers must be positive")
    return args


if __name__ == "__main__":
    run(parse_args())
