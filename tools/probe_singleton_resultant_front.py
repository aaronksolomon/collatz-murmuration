"""Locate the finite front of the proved singleton resultant size bounds.

The input is the streamed row census from ``probe_singleton_knight_census``.
For every legal ``delta``, this probe checks exactly whether either R43 upper
bound is already strictly smaller than ``D``.  It writes one durable row record
and every phase not excluded by size.  No floating-point arithmetic is used.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
from dataclasses import dataclass
from decimal import Decimal, localcontext
from pathlib import Path


@dataclass(frozen=True)
class PhaseSizeResult:
    delta: int
    m: int
    r_side_excludes: bool
    m_side_excludes: bool

    @property
    def excluded(self) -> bool:
        return self.r_side_excludes or self.m_side_excludes


def explicit_front_certificate(front: int = 3423) -> dict[str, Decimal | bool]:
    """Return high-precision checks for the R44 numerical front."""
    if front < 2:
        raise ValueError("front must be at least two")
    with localcontext() as context:
        context.prec = 80
        two = Decimal(2)
        log_two = two.ln()
        n = Decimal(front)
        lambda_ = Decimal(3).ln() / log_two
        log2_five = Decimal(5).ln() / log_two
        half_log2_seventeen = Decimal(17).ln() / (two * log_two)
        v_exponent_bound = (Decimal("2.322") * Decimal("0.134") + Decimal("2.044") * Decimal("0.585")) / Decimal(
            "1.5849"
        )
        m1_exponent_bound = Decimal("2.322") * Decimal("0.585") / Decimal("1.5849")
        rhin_constant = (-Decimal("13.3") * Decimal("0.46057")).exp()
        front_margin_bits = Decimal("0.049") * n - Decimal("13.3") * n.ln() / log_two - Decimal(3000).ln() / log_two
        derivative_lower = Decimal("0.049") - Decimal("13.3") / (n * log_two)
        return {
            "lambda": lambda_,
            "log2_five": log2_five,
            "half_log2_seventeen": half_log2_seventeen,
            "v_exponent_bound": v_exponent_bound,
            "m1_exponent_bound": m1_exponent_bound,
            "rhin_constant": rhin_constant,
            "front_margin_bits": front_margin_bits,
            "derivative_lower": derivative_lower,
            "certified": (
                Decimal("1.5849") < lambda_ < Decimal("1.585")
                and log2_five < Decimal("2.322")
                and half_log2_seventeen < Decimal("2.044")
                and v_exponent_bound < Decimal("0.951")
                and m1_exponent_bound < Decimal("0.858")
                and rhin_constant > Decimal("0.002")
                and front_margin_bits > Decimal("0.0203")
                and derivative_lower > 0
            ),
        }


def phase_size_result(n: int, u: int, delta: int) -> PhaseSizeResult:
    """Apply the exact squared R43 bounds to one legal phase."""
    z = n - u
    if not 1 <= delta < z:
        raise ValueError("delta must satisfy 1 <= delta < z")
    denominator = 2**n - 3**u
    if denominator <= 0:
        raise ValueError("row must have positive denominator")
    denominator_squared = denominator * denominator

    # |R_delta(u)| <= 3^(delta + 1 + u/2).
    r_side_excludes = 3 ** (2 * delta + 2 + u) < denominator_squared
    m = z - delta
    if m == 1:
        residual = 5**z - 3 * 2 ** (z - 1)
        m_side_excludes = 0 < residual < denominator
    else:
        # |V_m(z)| <= 5^m * 17^(z/2).
        m_side_excludes = 25**m * 17**z < denominator_squared
    return PhaseSizeResult(
        delta=delta,
        m=m,
        r_side_excludes=r_side_excludes,
        m_side_excludes=m_side_excludes,
    )


def run_front_scan(rows_path: Path, output_prefix: Path, *, progress_seconds: float = 2.0) -> dict[str, object]:
    """Scan a completed row census and checkpoint every row and survivor."""
    if progress_seconds <= 0:
        raise ValueError("progress_seconds must be positive")
    output_rows = output_prefix.with_name(output_prefix.name + "_rows.csv")
    survivors_path = output_prefix.with_name(output_prefix.name + "_survivors.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    for path in (output_rows, survivors_path, metadata_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)

    started = time.time()
    row_count = 0
    phase_count = 0
    survivor_count = 0
    last_survivor_n: int | None = None
    last_progress = started
    status = "running"

    def checkpoint() -> dict[str, object]:
        payload: dict[str, object] = {
            "status": status,
            "input_rows": str(rows_path),
            "rows_checked": row_count,
            "phases_checked": phase_count,
            "size_survivors": survivor_count,
            "last_survivor_n": last_survivor_n,
            "elapsed_seconds": time.time() - started,
        }
        temporary = metadata_path.with_suffix(".json.tmp")
        temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        temporary.replace(metadata_path)
        return payload

    checkpoint()
    try:
        with (
            rows_path.open(newline="", encoding="utf-8") as input_file,
            output_rows.open("x", newline="", encoding="utf-8") as output_file,
            survivors_path.open("x", encoding="utf-8") as survivors_file,
        ):
            reader = csv.DictReader(input_file)
            writer = csv.DictWriter(
                output_file,
                fieldnames=["n", "u", "z", "phases_checked", "size_survivors"],
            )
            writer.writeheader()
            output_file.flush()
            for row in reader:
                n = int(row["n"])
                u = int(row["u"])
                z = int(row["z"])
                row_survivors = 0
                for delta in range(1, z):
                    result = phase_size_result(n, u, delta)
                    phase_count += 1
                    if result.excluded:
                        continue
                    survivor = {
                        "n": n,
                        "u": u,
                        "z": z,
                        "denominator": row["denominator"],
                        "delta": delta,
                        "m": result.m,
                    }
                    survivors_file.write(json.dumps(survivor) + "\n")
                    survivors_file.flush()
                    row_survivors += 1
                    survivor_count += 1
                    last_survivor_n = n
                writer.writerow(
                    {
                        "n": n,
                        "u": u,
                        "z": z,
                        "phases_checked": z - 1,
                        "size_survivors": row_survivors,
                    }
                )
                output_file.flush()
                row_count += 1
                now = time.time()
                if now - last_progress >= progress_seconds:
                    print(
                        f"[progress] rows={row_count} phases={phase_count} "
                        f"survivors={survivor_count} last_n={last_survivor_n} elapsed={now - started:.1f}s",
                        flush=True,
                    )
                    checkpoint()
                    last_progress = now
        status = "complete"
    except BaseException:
        status = "interrupted"
        raise
    finally:
        payload = checkpoint()
        print(
            f"[summary] status={status} rows={row_count} phases={phase_count} "
            f"survivors={survivor_count} last_n={last_survivor_n}",
            flush=True,
        )
    return payload


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--progress-seconds", type=float, default=2.0)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_args(argv)
    run_front_scan(args.rows, args.output_prefix, progress_seconds=args.progress_seconds)


if __name__ == "__main__":
    main()
