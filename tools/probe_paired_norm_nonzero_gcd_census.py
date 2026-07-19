#!/usr/bin/env python3
"""Census every nonzero residue-field gcd in the finite PLC-E1 population.

The source is the canonical prime-power table.  Records for which either
resultant has positive p-depth are reconstructed and classified over F_p.
Accepted profiles stream to CSV, while a progress checkpoint and one factual
summary are refreshed throughout the run so interrupted output remains useful.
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

warnings.filterwarnings("ignore", category=SymPyDeprecationWarning)

try:
    from tools.probe_paired_norm_switch_profiles import X, factor_degrees
    from tools.probe_two_knight_resultants import cap_terms
except ModuleNotFoundError:
    from probe_paired_norm_switch_profiles import X, factor_degrees
    from probe_two_knight_resultants import cap_terms

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from collatz.wall_unification import knight_unit  # noqa: E402

IDENTITY_FIELDS = (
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
)

FIELDS = IDENTITY_FIELDS + (
    "tame",
    "wild_reason",
    "direct_depth",
    "resultant_two_depth",
    "resultant_three_depth",
    "resultant_two_layer",
    "resultant_three_layer",
    "diagonal_flag",
    "q_singular",
    "q_singularity_degree",
    "g2_degree",
    "g3_degree",
    "shared_gcd_degree",
    "g2_factor_degrees",
    "g3_factor_degrees",
    "g2_off_factor_degrees",
    "g3_off_factor_degrees",
)


def _as_int(record: dict[str, str], field: str) -> int:
    return int(record[field])


def depth_layer(depth: int, exponent: int) -> str:
    """Classify a capped resultant depth at one prime power."""
    if not 0 <= depth <= exponent:
        raise ValueError("expected 0 <= depth <= exponent")
    if depth == 0:
        return "mod_p_killer"
    if depth < exponent:
        return "hensel_depth_killer"
    return "full_prime_power_depth"


def polynomial_from_record(record: dict[str, str], prime: int) -> sp.Poly:
    """Reconstruct the canonical cap polynomial over ``F_prime``."""
    intervals = (
        ((_as_int(record, "a1"), _as_int(record, "b1"))),
        ((_as_int(record, "a2"), _as_int(record, "b2"))),
    )
    expression = sum(coefficient * X**exponent for exponent, coefficient in cap_terms(intervals))
    return sp.Poly(expression, X, modulus=prime)


def _encoded(values: tuple[int, ...]) -> str:
    return ";".join(str(value) for value in values)


def _remove_diagonal(gcd_poly: sp.Poly, *, gamma: int, diagonal: bool) -> sp.Poly:
    if not diagonal:
        return gcd_poly
    prime = int(gcd_poly.get_modulus())
    quotient, remainder = sp.div(gcd_poly, sp.Poly(X - gamma, X, modulus=prime))
    if not remainder.is_zero:
        raise ArithmeticError("declared diagonal factor does not divide the gcd")
    return quotient


def classify_record(record: dict[str, str]) -> dict[str, object]:
    """Return the exact finite-field profile of one accepted source row."""
    n = _as_int(record, "n")
    u = _as_int(record, "u")
    denominator = _as_int(record, "denominator")
    prime = _as_int(record, "prime")
    exponent = _as_int(record, "exponent")
    direct = _as_int(record, "direct_depth")
    two_depth = _as_int(record, "resultant_two_depth")
    three_depth = _as_int(record, "resultant_three_depth")
    if two_depth == 0 and three_depth == 0:
        raise ValueError("census records require a nonzero resultant depth")

    q_poly = polynomial_from_record(record, prime)
    g2 = sp.gcd(q_poly, sp.Poly(X**u - 2, X, modulus=prime)).monic()
    g3 = sp.gcd(q_poly, sp.Poly(X**n - 3, X, modulus=prime)).monic()
    if (g2.degree() > 0) != (two_depth > 0):
        raise ArithmeticError("R2 gcd disagrees with the canonical depth")
    if (g3.degree() > 0) != (three_depth > 0):
        raise ArithmeticError("R3 gcd disagrees with the canonical depth")

    gamma = knight_unit(n, u, denominator) % prime
    diagonal = q_poly.eval(gamma) % prime == 0
    if diagonal != (direct > 0):
        raise ArithmeticError("diagonal flag disagrees with direct Knight depth")
    derivative_gcd = sp.gcd(q_poly, q_poly.diff()).monic()
    g2_off = _remove_diagonal(g2, gamma=gamma, diagonal=diagonal)
    g3_off = _remove_diagonal(g3, gamma=gamma, diagonal=diagonal)
    wild_reasons = []
    if u % prime == 0:
        wild_reasons.append("p_divides_u")
    if n % prime == 0:
        wild_reasons.append("p_divides_n")

    output: dict[str, object] = {field: _as_int(record, field) for field in IDENTITY_FIELDS}
    output.update(
        {
            "tame": int(not wild_reasons),
            "wild_reason": ";".join(wild_reasons),
            "direct_depth": direct,
            "resultant_two_depth": two_depth,
            "resultant_three_depth": three_depth,
            "resultant_two_layer": depth_layer(two_depth, exponent),
            "resultant_three_layer": depth_layer(three_depth, exponent),
            "diagonal_flag": int(diagonal),
            "q_singular": int(derivative_gcd.degree() > 0),
            "q_singularity_degree": max(0, derivative_gcd.degree()),
            "g2_degree": g2.degree(),
            "g3_degree": g3.degree(),
            "shared_gcd_degree": sp.gcd(g2, g3).degree(),
            "g2_factor_degrees": _encoded(factor_degrees(g2)),
            "g3_factor_degrees": _encoded(factor_degrees(g3)),
            "g2_off_factor_degrees": _encoded(factor_degrees(g2_off)),
            "g3_off_factor_degrees": _encoded(factor_degrees(g3_off)),
        }
    )
    return output


def classify_batch(records: list[dict[str, str]]) -> list[dict[str, object]]:
    """Classify a bounded batch in one worker process."""
    return [classify_record(record) for record in records]


def _arguments(args: argparse.Namespace) -> dict[str, object]:
    return {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}


def _write_json(path: Path, payload: dict[str, object]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    temporary.replace(path)


def _summary_text(
    *,
    status: str,
    scanned: int,
    completed: int,
    counts: Counter[str],
    started: float,
    args: argparse.Namespace,
) -> str:
    return (
        "# Paired-Norm Nonzero-GCD Census Summary\n\n"
        f"Status: {status} exact finite classifier.\n\n"
        f"- source prime-power records scanned: `{scanned}`\n"
        f"- nonzero-depth profile rows completed: `{completed}`\n"
        f"- classifier counts: `{json.dumps(dict(sorted(counts.items())), sort_keys=True)}`\n"
        f"- elapsed seconds: `{time.monotonic() - started:.3f}`\n"
        f"- source table: `{args.prime_input}`\n"
        f"- profile rows: `{args.output}`\n"
        f"- progress: `{args.progress}`\n"
        f"- detached session: `{args.session_name}`\n"
        f"- launch script: `{args.launch_script}`\n"
        f"- stdout log: `{args.stdout_log}`\n"
        f"- stderr log: `{args.stderr_log}`\n"
        f"- arguments: `{json.dumps(_arguments(args), sort_keys=True)}`\n\n"
        "Every output row belongs to the canonical PLC-E1 n<=60 prime-power "
        "population and has positive mod-p depth for at least one resultant. "
        "Polynomial gcds and irreducible factor degrees are computed over the "
        "displayed prime field. No claim is made outside the source domain.\n"
    )


def _checkpoint(
    *,
    status: str,
    scanned: int,
    completed: int,
    counts: Counter[str],
    started: float,
    args: argparse.Namespace,
) -> None:
    payload = {
        "status": status,
        "source_records_scanned": scanned,
        "profile_rows_completed": completed,
        "counts": dict(sorted(counts.items())),
        "elapsed_seconds": time.monotonic() - started,
        "arguments": _arguments(args),
    }
    _write_json(args.progress, payload)
    args.summary.parent.mkdir(parents=True, exist_ok=True)
    args.summary.write_text(
        _summary_text(
            status=status,
            scanned=scanned,
            completed=completed,
            counts=counts,
            started=started,
            args=args,
        )
    )


def _count_profile(record: dict[str, object], counts: Counter[str]) -> None:
    counts["tame" if record["tame"] else "wild"] += 1
    counts["diagonal" if record["diagonal_flag"] else "off_diagonal"] += 1
    counts["q_singular" if record["q_singular"] else "q_squarefree"] += 1
    counts[f"g2_degree_{record['g2_degree']}"] += 1
    counts[f"g3_degree_{record['g3_degree']}"] += 1
    counts[f"shared_gcd_degree_{record['shared_gcd_degree']}"] += 1
    counts[f"g2_layer_{record['resultant_two_layer']}"] += 1
    counts[f"g3_layer_{record['resultant_three_layer']}"] += 1


def _count_source(record: dict[str, str], counts: Counter[str]) -> bool:
    exponent = _as_int(record, "exponent")
    two_depth = _as_int(record, "resultant_two_depth")
    three_depth = _as_int(record, "resultant_three_depth")
    counts[f"source_g2_layer_{depth_layer(two_depth, exponent)}"] += 1
    counts[f"source_g3_layer_{depth_layer(three_depth, exponent)}"] += 1
    accepted = two_depth > 0 or three_depth > 0
    counts["source_nonzero_union" if accepted else "source_both_zero"] += 1
    return accepted


def run(args: argparse.Namespace) -> None:  # noqa: C901 - streamed orchestration keeps checkpoint state together
    """Stream the complete nonzero-depth finite-field census."""
    started = time.monotonic()
    scanned = 0
    completed = 0
    counts: Counter[str] = Counter()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    pending: set[Future[list[dict[str, object]]]] = set()
    batch: list[dict[str, str]] = []

    def record_completed(future: Future[list[dict[str, object]]], writer: csv.DictWriter, handle: object) -> None:
        nonlocal completed
        for profile in future.result():
            writer.writerow(profile)
            _count_profile(profile, counts)
            completed += 1
        handle.flush()  # type: ignore[attr-defined]

    try:
        with (
            args.prime_input.open(newline="") as source,
            args.output.open("w", newline="") as output_handle,
            ProcessPoolExecutor(max_workers=args.workers) as executor,
        ):
            reader = csv.DictReader(source)
            writer = csv.DictWriter(output_handle, fieldnames=FIELDS)
            writer.writeheader()
            output_handle.flush()
            _checkpoint(
                status="running",
                scanned=scanned,
                completed=completed,
                counts=counts,
                started=started,
                args=args,
            )
            last_report = time.monotonic()
            last_checkpoint_completed = 0
            for source_record in reader:
                scanned += 1
                if _count_source(source_record, counts):
                    batch.append(source_record)
                if len(batch) >= args.batch_size:
                    pending.add(executor.submit(classify_batch, batch))
                    batch = []
                if len(pending) >= args.max_pending:
                    done, pending = wait(pending, return_when=FIRST_COMPLETED)
                    for future in done:
                        record_completed(future, writer, output_handle)
                now = time.monotonic()
                if completed and (
                    completed - last_checkpoint_completed >= args.checkpoint_every or now - last_report >= 3.0
                ):
                    _checkpoint(
                        status="running",
                        scanned=scanned,
                        completed=completed,
                        counts=counts,
                        started=started,
                        args=args,
                    )
                    print(
                        f"[progress] scanned={scanned} profiles={completed} elapsed={now - started:.2f}s",
                        flush=True,
                    )
                    last_report = now
                    last_checkpoint_completed = completed
            if batch:
                pending.add(executor.submit(classify_batch, batch))
            while pending:
                done, pending = wait(pending, return_when=FIRST_COMPLETED)
                for future in done:
                    record_completed(future, writer, output_handle)
                now = time.monotonic()
                if pending and (
                    completed - last_checkpoint_completed >= args.checkpoint_every or now - last_report >= 3.0
                ):
                    _checkpoint(
                        status="running",
                        scanned=scanned,
                        completed=completed,
                        counts=counts,
                        started=started,
                        args=args,
                    )
                    print(
                        f"[progress] scanned={scanned} profiles={completed} elapsed={now - started:.2f}s",
                        flush=True,
                    )
                    last_report = now
                    last_checkpoint_completed = completed
        if completed != counts["source_nonzero_union"]:
            raise ArithmeticError("completed profile count disagrees with accepted source records")
        _checkpoint(
            status="complete",
            scanned=scanned,
            completed=completed,
            counts=counts,
            started=started,
            args=args,
        )
        print(f"[complete] scanned={scanned} profiles={completed}", flush=True)
    except BaseException:
        _checkpoint(
            status="failed",
            scanned=scanned,
            completed=completed,
            counts=counts,
            started=started,
            args=args,
        )
        raise


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prime-input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--progress", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--batch-size", type=int, default=20)
    parser.add_argument("--max-pending", type=int, default=32)
    parser.add_argument("--checkpoint-every", type=int, default=500)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--launch-script", type=Path, required=True)
    parser.add_argument("--stdout-log", type=Path, required=True)
    parser.add_argument("--stderr-log", type=Path, required=True)
    args = parser.parse_args()
    for name in ("workers", "batch_size", "max_pending", "checkpoint_every"):
        if getattr(args, name) <= 0:
            parser.error(f"--{name.replace('_', '-')} must be positive")
    return args


if __name__ == "__main__":
    run(parse_args())
