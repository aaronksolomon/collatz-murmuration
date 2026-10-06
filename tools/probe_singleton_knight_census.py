"""Exact coprime singleton Knight-congruence census on positive AB rows.

For ``D = 2^n - 3^u > 0`` and ``gcd(n, u) = 1``, choose ``q, k`` with
``q*u - k*n = 1`` and set ``gamma = 2^q * 3^(-k) (mod D)``.  Legal singleton
phases biject with ``delta = 1, ..., z - 1`` and integer admissibility requires

    gamma^(delta + 1) - gamma + 1 == 0 (mod D).

The probe streams one durable CSV record per row, every congruence hit to
JSONL, periodic metadata checkpoints, and progress to stdout.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterator


@dataclass(frozen=True)
class KnightRowResult:
    n: int
    u: int
    z: int
    denominator: int
    q: int
    k: int
    gamma: int
    phases_checked: int
    hit_deltas: tuple[int, ...]


def iter_coprime_ab_rows(max_n: int) -> Iterator[tuple[int, int]]:
    """Yield ``(n, u)`` with ``z <= u < 2z``, positive D, and coprime row."""
    if max_n < 2:
        raise ValueError("max_n must be at least 2")
    for n in range(2, max_n + 1):
        for u in range(1, n):
            z = n - u
            if not (z <= u < 2 * z):
                continue
            if (1 << n) <= 3**u or math.gcd(n, u) != 1:
                continue
            if z <= 1:
                continue
            yield n, u


def knight_unit(n: int, u: int, denominator: int) -> tuple[int, int, int]:
    """Return ``(q, k, gamma)`` for the canonical Bezout monomial unit."""
    if denominator <= 1 or denominator % 6 == 0:
        raise ValueError("denominator must be greater than one and coprime to six")
    if math.gcd(n, u) != 1:
        raise ValueError("n and u must be coprime")
    q = pow(u, -1, n)
    k = (q * u - 1) // n
    gamma = pow(2, q, denominator) * pow(pow(3, k, denominator), -1, denominator)
    return q, k, gamma % denominator


def scan_row(n: int, u: int) -> KnightRowResult:
    """Check every legal singleton remainder in one coprime AB row."""
    z = n - u
    denominator = (1 << n) - 3**u
    q, k, gamma = knight_unit(n, u, denominator)
    power = gamma * gamma % denominator
    hits: list[int] = []
    for delta in range(1, z):
        if (power - gamma + 1) % denominator == 0:
            hits.append(delta)
        power = power * gamma % denominator
    return KnightRowResult(
        n=n,
        u=u,
        z=z,
        denominator=denominator,
        q=q,
        k=k,
        gamma=gamma,
        phases_checked=z - 1,
        hit_deltas=tuple(hits),
    )


def bridge_laurent_residues(n: int, u: int, bridge: tuple[int, ...]) -> tuple[int, int]:
    """Return direct and R47 Laurent residues for a rooted bridge."""
    if len(bridge) != u or any(height < 0 for height in bridge):
        raise ValueError("bridge must contain u nonnegative heights")
    z = n - u
    denominator = (1 << n) - 3**u
    _, _, gamma = knight_unit(n, u, denominator)
    numerator = 0
    laurent = 0
    for t, height in enumerate(bridge):
        mechanical_prefix = t * z // u
        prefix = mechanical_prefix - height
        if prefix < 0:
            raise ValueError("bridge produces a negative zero prefix")
        numerator += 2 ** (t + prefix) * 3 ** (u - 1 - t)
        remainder = t * z - u * mechanical_prefix
        laurent += pow(gamma, -(remainder + u * height), denominator)
    direct_residue = numerator % denominator
    scaled_laurent_residue = (pow(gamma, n * (u - 1), denominator) * laurent) % denominator
    return direct_residue, scaled_laurent_residue


def _write_metadata(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def run_census(max_n: int, output_prefix: Path, *, progress_seconds: float = 2.0) -> dict[str, object]:
    """Run the census with row-level streaming and resumable partial artifacts."""
    if progress_seconds <= 0:
        raise ValueError("progress_seconds must be positive")
    rows_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    hits_path = output_prefix.with_name(output_prefix.name + "_hits.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    for path in (rows_path, hits_path, metadata_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    started = time.time()
    row_count = 0
    phase_count = 0
    hit_count = 0
    last_progress = started
    status = "running"
    metadata: dict[str, object] = {
        "status": status,
        "max_n": max_n,
        "rows_checked": row_count,
        "phases_checked": phase_count,
        "hits": hit_count,
        "rows_path": str(rows_path),
        "hits_path": str(hits_path),
        "started_unix": started,
    }
    _write_metadata(metadata_path, metadata)

    fieldnames = [
        "n",
        "u",
        "z",
        "denominator",
        "q",
        "k",
        "gamma",
        "phases_checked",
        "hit_count",
    ]
    try:
        with (
            rows_path.open("x", newline="", encoding="utf-8") as rows_file,
            hits_path.open("x", encoding="utf-8") as hits_file,
        ):
            writer = csv.DictWriter(rows_file, fieldnames=fieldnames)
            writer.writeheader()
            rows_file.flush()
            for n, u in iter_coprime_ab_rows(max_n):
                result = scan_row(n, u)
                writer.writerow(
                    {
                        "n": result.n,
                        "u": result.u,
                        "z": result.z,
                        "denominator": result.denominator,
                        "q": result.q,
                        "k": result.k,
                        "gamma": result.gamma,
                        "phases_checked": result.phases_checked,
                        "hit_count": len(result.hit_deltas),
                    }
                )
                rows_file.flush()
                for delta in result.hit_deltas:
                    hits_file.write(json.dumps({**asdict(result), "delta": delta}) + "\n")
                    hits_file.flush()
                row_count += 1
                phase_count += result.phases_checked
                hit_count += len(result.hit_deltas)
                now = time.time()
                if now - last_progress >= progress_seconds:
                    elapsed = now - started
                    print(
                        f"[progress] rows={row_count} phases={phase_count} hits={hit_count} "
                        f"n={n} elapsed={elapsed:.1f}s",
                        flush=True,
                    )
                    metadata.update(
                        rows_checked=row_count,
                        phases_checked=phase_count,
                        hits=hit_count,
                        current_n=n,
                        elapsed_seconds=elapsed,
                    )
                    _write_metadata(metadata_path, metadata)
                    last_progress = now
        status = "complete"
    except BaseException:
        status = "interrupted"
        raise
    finally:
        finished = time.time()
        metadata.update(
            status=status,
            rows_checked=row_count,
            phases_checked=phase_count,
            hits=hit_count,
            elapsed_seconds=finished - started,
            finished_unix=finished,
        )
        _write_metadata(metadata_path, metadata)
        print(
            f"[summary] status={status} rows={row_count} phases={phase_count} "
            f"hits={hit_count} elapsed={finished - started:.1f}s",
            flush=True,
        )
    return metadata


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-n", type=int, default=1000)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--progress-seconds", type=float, default=2.0)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    try:
        run_census(args.max_n, args.output_prefix, progress_seconds=args.progress_seconds)
    except (FileExistsError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr, flush=True)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
