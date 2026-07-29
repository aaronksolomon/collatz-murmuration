#!/usr/bin/env python3
"""Screen exact reduced rows against the block-free RT-R16 scalar conditions."""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
import time
from collections.abc import Iterable
from dataclasses import asdict, dataclass
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_constrained_rho_floor_loss import mechanical_weights  # noqa: E402


@dataclass(frozen=True)
class ScalarCandidate:
    """One fixed lift and its strongest RT-R16.6c period candidate."""

    lift: int
    effective_source: int
    period_upper: int
    best_period: int | None
    multiplied_margin: int | None
    survives: bool


def _write_json_atomic(path: Path, payload: dict[str, object]) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def scalar_margin(
    *,
    capital_u: int,
    capital_v: int,
    effective_source: int,
    period: int,
) -> int:
    """Return RT-R16.6c after multiplication by ``period-1``."""
    if period < 2 or capital_u <= capital_v:
        raise ValueError("invalid period or reduced multipliers")
    denominator = capital_u - capital_v
    return period * (period - 1) * (effective_source - denominator * (2 * period + 1)) - 4 * (capital_u + capital_v) * (
        2 * period - 3
    )


def _peak_period_candidates(
    *,
    capital_u: int,
    capital_v: int,
    effective_source: int,
    period_upper: int,
) -> tuple[int, ...]:
    """Return all integer locations needed to maximize the cubic margin."""
    if period_upper < 2:
        return ()
    denominator = capital_u - capital_v
    total = capital_u + capital_v
    discriminant = (effective_source + denominator) ** 2 - 6 * denominator * (
        effective_source - denominator + 8 * total
    )
    candidates = {2, period_upper}
    if discriminant >= 0:
        root_floor = (effective_source + denominator + math.isqrt(discriminant)) // (6 * denominator)
        candidates.update(range(root_floor - 3, root_floor + 4))
    return tuple(sorted(period for period in candidates if 2 <= period <= period_upper))


def best_scalar_candidate(
    *,
    capital_u: int,
    capital_v: int,
    rho_mech: int,
    lift: int,
) -> ScalarCandidate:
    """Return the exact strongest RT-R16.6c candidate at one fixed lift."""
    denominator = capital_u - capital_v
    effective_source = rho_mech - capital_u * denominator * lift
    if effective_source < 7 * capital_u - 3 * capital_v:
        return ScalarCandidate(lift, effective_source, 1, None, None, False)
    period_upper = (effective_source - 4 * capital_v + denominator) // (4 * denominator)
    periods = _peak_period_candidates(
        capital_u=capital_u,
        capital_v=capital_v,
        effective_source=effective_source,
        period_upper=period_upper,
    )
    if not periods:
        return ScalarCandidate(lift, effective_source, period_upper, None, None, False)
    best_period = max(
        periods,
        key=lambda period: scalar_margin(
            capital_u=capital_u,
            capital_v=capital_v,
            effective_source=effective_source,
            period=period,
        ),
    )
    margin = scalar_margin(
        capital_u=capital_u,
        capital_v=capital_v,
        effective_source=effective_source,
        period=best_period,
    )
    return ScalarCandidate(lift, effective_source, period_upper, best_period, margin, margin >= 0)


def lift_upper(*, capital_u: int, capital_v: int, rho_mech: int) -> int:
    """Return the joint RT-R16.3/RT-R16.6d nonnegative lift ceiling."""
    denominator = capital_u - capital_v
    from_mechanical_ceiling = (rho_mech - 3 * denominator) // (capital_u * denominator)
    from_minimum_gate = (rho_mech - (7 * capital_u - 3 * capital_v)) // (capital_u * denominator)
    return min(from_mechanical_ceiling, from_minimum_gate)


def _summary(metadata: dict[str, object]) -> str:
    return rf"""# RT-R16 Block-Free Scalar Sieve

Date: 2026-07-28
Status: {metadata["status"]}

- input rows: `{metadata["input_path"]}`
- rows scanned: `{metadata["rows_scanned"]}`
- directly evaluated mechanical numerators: `{metadata["direct_rho_rows"]}`
- supplied mechanical numerators: `{metadata["supplied_rho_rows"]}`
- rows with no nonnegative fixed lift: `{metadata["no_lift_rows"]}`
- fixed lifts tested: `{metadata["lifts_tested"]}`
- scalar-surviving fixed lifts: `{metadata["surviving_lifts"]}`
- rows with at least one scalar survivor: `{metadata["surviving_rows"]}`
- row records: [`{Path(str(metadata["row_path"])).name}`]({Path(str(metadata["row_path"])).name})
- survivor records: [`{Path(str(metadata["survivor_path"])).name}`]({Path(str(metadata["survivor_path"])).name})
- metadata: [`{Path(str(metadata["metadata_path"])).name}`]({Path(str(metadata["metadata_path"])).name})
- log: [`{Path(str(metadata["log_path"])).name}`]({Path(str(metadata["log_path"])).name})
- command: `{metadata["command"]}`
- detached session: `{metadata["session_name"]}`

For each declared coprime reduced row, the probe tests

```math
P(n_0,u_0,\bar k,p)
\iff
\text{{RT-R16.3 and RT-R16.6a--RT-R16.6c hold}}.
```

The period search is exact: after RT-R16.6b supplies a finite upper bound,
the maximum of the multiplied RT-R16.6c margin is attained at an endpoint or
beside the larger critical point of its cubic polynomial.

A scalar survivor is only a failure of these necessary conditions to exclude
the displayed \((n_0,u_0,\bar k)\); it is not a legal block tuple or a cycle.
Rows exceeding `direct_u_limit` must supply the exact decimal integer
`rho_mech`.  This probe does not provide the missing fast all-row evaluator.
"""


def run_probe(  # noqa: C901, PLR0915
    *,
    input_path: Path,
    output_prefix: Path,
    direct_u_limit: int,
    checkpoint_every: int,
    progress_seconds: float,
    session_name: str,
    log_path: Path,
    command: str,
) -> dict[str, object]:
    """Run the exact finite RT-R16 scalar sieve."""
    if direct_u_limit < 0 or checkpoint_every < 1 or progress_seconds <= 0:
        raise ValueError("invalid direct limit, checkpoint, or progress interval")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    survivor_path = output_prefix.with_name(output_prefix.name + "_survivors.jsonl")
    metadata_path = output_prefix.with_name(output_prefix.name + "_metadata.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (row_path, survivor_path, metadata_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite {path}")

    started = time.time()
    metadata: dict[str, object] = {
        "status": "running / partial",
        "input_path": str(input_path),
        "direct_u_limit": direct_u_limit,
        "rows_scanned": 0,
        "direct_rho_rows": 0,
        "supplied_rho_rows": 0,
        "no_lift_rows": 0,
        "lifts_tested": 0,
        "surviving_lifts": 0,
        "surviving_rows": 0,
        "row_path": str(row_path),
        "survivor_path": str(survivor_path),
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
        "n0",
        "u0",
        "rho_source",
        "rho_mech",
        "lift_upper",
        "lifts_tested",
        "surviving_lifts",
        "best_lift",
        "best_period",
        "best_multiplied_margin",
    )
    last_progress = started
    checkpoint()
    with (
        input_path.open("r", newline="", encoding="utf-8") as input_handle,
        row_path.open("x", newline="", encoding="utf-8") as row_handle,
        survivor_path.open("x", encoding="utf-8") as survivor_handle,
    ):
        reader = csv.DictReader(input_handle)
        if not {"n0", "u0"}.issubset(reader.fieldnames or ()):
            raise ValueError("input requires n0 and u0 columns")
        writer = csv.DictWriter(row_handle, fieldnames=fields)
        writer.writeheader()
        row_handle.flush()
        for ordinal, row in enumerate(reader, start=1):
            n0, u0 = int(row["n0"]), int(row["u0"])
            capital_u, capital_v = 1 << n0, 3**u0
            if not (1 <= u0 < n0 < 2 * u0) or math.gcd(n0, u0) != 1 or capital_u <= capital_v:
                raise ValueError(f"row {(n0, u0)} is not a coprime positive-D reduced row")
            supplied = (row.get("rho_mech") or "").strip()
            if supplied:
                rho_mech = int(supplied)
                rho_source = "supplied"
                metadata["supplied_rho_rows"] = int(metadata["supplied_rho_rows"]) + 1
            elif u0 <= direct_u_limit:
                rho_mech = sum(mechanical_weights(u0, n0 - u0))
                rho_source = "direct"
                metadata["direct_rho_rows"] = int(metadata["direct_rho_rows"]) + 1
            else:
                raise ValueError(f"row {(n0, u0)} exceeds direct_u_limit={direct_u_limit} without rho_mech")
            if rho_mech <= 0:
                raise ValueError("rho_mech must be positive")
            maximum_lift = lift_upper(
                capital_u=capital_u,
                capital_v=capital_v,
                rho_mech=rho_mech,
            )
            candidates: list[ScalarCandidate] = []
            if maximum_lift < 0:
                metadata["no_lift_rows"] = int(metadata["no_lift_rows"]) + 1
            else:
                for lift in range(maximum_lift + 1):
                    candidate = best_scalar_candidate(
                        capital_u=capital_u,
                        capital_v=capital_v,
                        rho_mech=rho_mech,
                        lift=lift,
                    )
                    candidates.append(candidate)
                    metadata["lifts_tested"] = int(metadata["lifts_tested"]) + 1
                    if candidate.survives:
                        metadata["surviving_lifts"] = int(metadata["surviving_lifts"]) + 1
                        survivor_handle.write(
                            json.dumps(
                                {
                                    "ordinal": ordinal,
                                    "n0": n0,
                                    "u0": u0,
                                    "rho_mech": rho_mech,
                                    **asdict(candidate),
                                },
                                separators=(",", ":"),
                            )
                            + "\n"
                        )
                        survivor_handle.flush()
            survivors = [candidate for candidate in candidates if candidate.survives]
            if survivors:
                metadata["surviving_rows"] = int(metadata["surviving_rows"]) + 1
            best = max(
                candidates,
                key=lambda candidate: candidate.multiplied_margin if candidate.multiplied_margin is not None else -1,
                default=None,
            )
            writer.writerow(
                {
                    "ordinal": ordinal,
                    "n0": n0,
                    "u0": u0,
                    "rho_source": rho_source,
                    "rho_mech": rho_mech,
                    "lift_upper": maximum_lift,
                    "lifts_tested": len(candidates),
                    "surviving_lifts": len(survivors),
                    "best_lift": best.lift if best is not None else "",
                    "best_period": best.best_period if best is not None else "",
                    "best_multiplied_margin": best.multiplied_margin if best is not None else "",
                }
            )
            metadata["rows_scanned"] = ordinal
            now = time.time()
            if ordinal % checkpoint_every == 0 or now - last_progress >= progress_seconds:
                row_handle.flush()
                checkpoint()
                print(
                    f"[rt-sieve] rows={ordinal} lifts={metadata['lifts_tested']} "
                    f"surviving_rows={metadata['surviving_rows']} elapsed={now - started:.1f}s",
                    flush=True,
                )
                last_progress = now

    metadata["status"] = "complete"
    checkpoint()
    print(
        f"[complete] rows={metadata['rows_scanned']} lifts={metadata['lifts_tested']} "
        f"surviving_rows={metadata['surviving_rows']} elapsed={time.time() - started:.1f}s",
        flush=True,
    )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-path", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--direct-u-limit", type=int, default=1_000_000)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main(argv: Iterable[str] | None = None) -> int:
    """CLI entry point."""
    args = _parser().parse_args(argv)
    run_probe(
        input_path=args.input_path,
        output_prefix=args.output_prefix,
        direct_u_limit=args.direct_u_limit,
        checkpoint_every=args.checkpoint_every,
        progress_seconds=args.progress_seconds,
        session_name=args.session_name,
        log_path=args.log_path,
        command=" ".join(sys.argv),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
