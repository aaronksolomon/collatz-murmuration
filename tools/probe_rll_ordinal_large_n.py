#!/usr/bin/env python3
"""Sample ordinal RLL exchange behavior in large near-critical rows.

The exact small-row audit found that global ordinal concavity fails, while
strong and weak ordinal exchange had no failures on pairs where both words
were primitive mixed zero-return.  This probe targets that structural stratum
at much larger row lengths.  For each requested odd count, it uses the nearest
positive-denominator row with nontrivial ``gcd(u, z)``, since coprime rows do
not contain the mixed zero-return regime.

For sampled same-row pairs, each selected strong donor is checked against
every deficit coordinate, so a reported strong failure is exact for that
donor.  Weak failures are reported only after every donor/deficit exchange has
been exhausted.  Absence of failures remains sampled evidence, not a proof.
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import random
import sys
import time
from dataclasses import dataclass
from datetime import date
from pathlib import Path

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_local_ladder_chain_charging import (  # noqa: E402, I001
    balanced_canonical,
    centered_walk,
    compute_profile,
    find_extremal_pair_plateau,
)
from tools.probe_rll_exchange_convexity import (  # noqa: E402, I001
    canonical_rotation,
    exchange,
    is_primitive,
    rho_min_gap,
    rho_profile_gap,
)


CSV_FIELDS = (
    "event",
    "elapsed_seconds",
    "seed",
    "u",
    "z",
    "n",
    "D",
    "attempts",
    "pool_size",
    "pairs_checked",
    "strong_donors_checked",
    "strong_failures",
    "weak_failures",
    "plateau_failures",
    "event_kind",
    "x",
    "y",
    "i",
    "j",
    "x_exchange",
    "y_exchange",
    "R_x",
    "R_y",
    "R_x_exchange",
    "R_y_exchange",
    "delta_x",
    "delta_y",
    "unavoidable_loss",
    "mode",
    "note",
)


@dataclass(frozen=True)
class LargeWord:
    g: tuple[int, ...]
    r_value: int
    q: int
    plateau_improves: bool
    mode: str


@dataclass(frozen=True)
class OrdinalFailure:
    x: LargeWord
    y: LargeWord
    i: int
    j: int
    x_exchange: tuple[int, ...]
    y_exchange: tuple[int, ...]
    r_x_exchange: int
    r_y_exchange: int

    @property
    def delta_x(self) -> int:
        return self.r_x_exchange - self.x.r_value

    @property
    def delta_y(self) -> int:
        return self.r_y_exchange - self.y.r_value

    @property
    def unavoidable_loss(self) -> int:
        return -(self.delta_x + self.delta_y)


@dataclass(frozen=True)
class RowSampleResult:
    u: int
    z: int
    denominator: int
    attempts: int
    pool_size: int
    pairs_checked: int
    strong_donors_checked: int
    strong_failures: int
    weak_failures: int
    plateau_failures: int
    first_strong: OrdinalFailure | None
    worst_strong: OrdinalFailure | None
    first_weak: OrdinalFailure | None
    worst_weak: OrdinalFailure | None
    elapsed_seconds: float


class StreamWriter:
    def __init__(self, path: Path, *, seed: int, started: float) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        self.seed = seed
        self.started = started
        self.handle = path.open("w", newline="")
        self.writer = csv.DictWriter(self.handle, fieldnames=CSV_FIELDS)
        self.writer.writeheader()
        self.handle.flush()

    def emit(self, **values: object) -> None:
        row = {field: "" for field in CSV_FIELDS}
        row.update(
            event=values.pop("event", "checkpoint"),
            elapsed_seconds=f"{time.monotonic() - self.started:.6f}",
            seed=self.seed,
        )
        row.update(values)
        self.writer.writerow(row)
        self.handle.flush()

    def close(self) -> None:
        self.handle.flush()
        self.handle.close()


def near_critical_z(u: int) -> int:
    """Return the least zero count giving positive denominator."""
    z = math.floor((math.log2(3.0) - 1.0) * u) + 1
    while 2 ** (u + z) <= 3**u:
        z += 1
    return z


def near_critical_mixed_z(u: int) -> int:
    """Return the least positive-denominator zero count with a nontrivial row gcd."""
    z = near_critical_z(u)
    while math.gcd(u, z) == 1:
        z += 1
    return z


def random_composition(rng: random.Random, u: int, z: int) -> tuple[int, ...]:
    values = [0] * u
    for _ in range(z):
        values[rng.randrange(u)] += 1
    return tuple(values)


def perturb_balanced(rng: random.Random, u: int, z: int) -> tuple[int, ...]:
    values = list(balanced_canonical(u, z))
    steps = rng.randint(1, max(2, min(12, z)))
    for _ in range(steps):
        donors = [index for index, value in enumerate(values) if value > 0]
        donor = rng.choice(donors)
        recipient = rng.randrange(u - 1)
        if recipient >= donor:
            recipient += 1
        values[donor] -= 1
        values[recipient] += 1
    shift = rng.randrange(u)
    return tuple(values[shift:] + values[:shift])


def generate_candidate(rng: random.Random, u: int, z: int) -> tuple[str, tuple[int, ...]]:
    if rng.random() < 0.55:
        return "balanced_perturb", perturb_balanced(rng, u, z)
    return "random", random_composition(rng, u, z)


def audit_large_word(g: tuple[int, ...], mode: str) -> LargeWord | None:
    if not is_primitive(g):
        return None
    profile = rho_profile_gap(g)
    b_value = 3 ** (len(g) - 1)
    a_values = [value - b_value for value in profile]
    walk = centered_walk(g)
    q, r = find_extremal_pair_plateau(g, a_values, walk)
    delta, _weights, _p_q, _p_r = compute_profile(g, q, r)
    mixed = any(value == 0 for value in delta) and any(value >= 2 for value in delta)
    if not mixed:
        return None
    r_value = min(profile)
    plateau_improves = g[q] > 0 and rho_min_gap(exchange(g, q, (q - 1) % len(g))) > r_value
    return LargeWord(g, r_value, q, plateau_improves, mode)


def ordinal_exchange_passes(
    x: LargeWord,
    y: LargeWord,
    i: int,
    j: int,
) -> tuple[bool, OrdinalFailure]:
    x_exchange = exchange(x.g, i, j)
    y_exchange = exchange(y.g, j, i)
    r_x_exchange = rho_min_gap(x_exchange)
    r_y_exchange = rho_min_gap(y_exchange)
    failure = OrdinalFailure(
        x=x,
        y=y,
        i=i,
        j=j,
        x_exchange=x_exchange,
        y_exchange=y_exchange,
        r_x_exchange=r_x_exchange,
        r_y_exchange=r_y_exchange,
    )
    passes = failure.delta_x > 0 or failure.delta_y > 0 or (failure.delta_x == 0 and failure.delta_y == 0)
    return passes, failure


def audit_donor(
    x: LargeWord,
    y: LargeWord,
    i: int,
    rng: random.Random,
) -> tuple[bool, OrdinalFailure | None]:
    """Exhaust every deficit coordinate for one donor."""
    deficits = [j for j in range(len(x.g)) if x.g[j] < y.g[j]]
    rng.shuffle(deficits)
    best_failure: OrdinalFailure | None = None
    for j in deficits:
        passes, failure = ordinal_exchange_passes(x, y, i, j)
        if passes:
            return True, None
        if best_failure is None or failure.unavoidable_loss < best_failure.unavoidable_loss:
            best_failure = failure
    return False, best_failure


def _failure_values(failure: OrdinalFailure) -> dict[str, object]:
    return {
        "x": json.dumps(failure.x.g),
        "y": json.dumps(failure.y.g),
        "i": failure.i,
        "j": failure.j,
        "x_exchange": json.dumps(failure.x_exchange),
        "y_exchange": json.dumps(failure.y_exchange),
        "R_x": failure.x.r_value,
        "R_y": failure.y.r_value,
        "R_x_exchange": failure.r_x_exchange,
        "R_y_exchange": failure.r_y_exchange,
        "delta_x": failure.delta_x,
        "delta_y": failure.delta_y,
        "unavoidable_loss": failure.unavoidable_loss,
        "mode": f"{failure.x.mode}+{failure.y.mode}",
    }


def _sample_pairs(rng: random.Random, size: int, count: int) -> list[tuple[int, int]]:
    maximum = size * (size - 1) // 2
    target = min(count, maximum)
    pairs: set[tuple[int, int]] = set()
    while len(pairs) < target:
        first, second = rng.sample(range(size), 2)
        pairs.add((min(first, second), max(first, second)))
    return sorted(pairs)


def sample_row(  # noqa: C901
    u: int,
    *,
    rng: random.Random,
    pool_target: int,
    pair_target: int,
    donors_per_pair: int,
    max_attempts: int,
    heartbeat_seconds: float,
    writer: StreamWriter,
) -> RowSampleResult:
    z = near_critical_mixed_z(u)
    denominator = 2 ** (u + z) - 3**u
    started = time.monotonic()
    last_heartbeat = started
    pool: list[LargeWord] = []
    seen: set[tuple[int, ...]] = set()
    attempts = 0
    while len(pool) < pool_target and attempts < max_attempts:
        attempts += 1
        mode, candidate = generate_candidate(rng, u, z)
        canonical = canonical_rotation(candidate)
        word = None
        if canonical not in seen:
            seen.add(canonical)
            word = audit_large_word(candidate, mode)
            if word is not None:
                pool.append(word)
        now = time.monotonic()
        accepted_checkpoint = word is not None and len(pool) % 8 == 0
        if accepted_checkpoint or now - last_heartbeat >= heartbeat_seconds:
            print(
                f"POOL row=({u},{z}) accepted={len(pool)}/{pool_target} attempts={attempts}",
                flush=True,
            )
            writer.emit(
                event="pool_checkpoint",
                u=u,
                z=z,
                n=u + z,
                D=denominator,
                attempts=attempts,
                pool_size=len(pool),
                plateau_failures=sum(not item.plateau_improves for item in pool),
            )
            last_heartbeat = now
    if len(pool) < 2:
        raise RuntimeError(f"row ({u},{z}) produced fewer than two primitive mixed words")

    pairs = _sample_pairs(rng, len(pool), pair_target)
    strong_donors_checked = 0
    strong_failures = 0
    weak_failures = 0
    first_strong = worst_strong = first_weak = worst_weak = None
    for pair_ordinal, (first_index, second_index) in enumerate(pairs, start=1):
        x = pool[first_index]
        y = pool[second_index]
        if rng.randrange(2):
            x, y = y, x
        excess = [i for i in range(u) if x.g[i] > y.g[i]]
        rng.shuffle(excess)
        sampled_donors = excess[: min(donors_per_pair, len(excess))]
        weak_passes = False
        tested: set[int] = set()
        pair_best_failure: OrdinalFailure | None = None
        for i in sampled_donors:
            tested.add(i)
            strong_donors_checked += 1
            passes, failure = audit_donor(x, y, i, rng)
            if passes:
                weak_passes = True
                continue
            if failure is None:
                raise RuntimeError("failed donor lacks exact witness")
            strong_failures += 1
            first_strong = first_strong or failure
            if pair_best_failure is None or failure.unavoidable_loss < pair_best_failure.unavoidable_loss:
                pair_best_failure = failure
            if worst_strong is None or failure.unavoidable_loss > worst_strong.unavoidable_loss:
                worst_strong = failure
                writer.emit(
                    event="witness",
                    event_kind="new_worst_strong",
                    u=u,
                    z=z,
                    n=u + z,
                    D=denominator,
                    attempts=attempts,
                    pool_size=len(pool),
                    pairs_checked=pair_ordinal,
                    strong_donors_checked=strong_donors_checked,
                    strong_failures=strong_failures,
                    weak_failures=weak_failures,
                    **_failure_values(failure),
                )

        if not weak_passes:
            best_weak_failure: OrdinalFailure | None = None
            for i in excess:
                if i in tested:
                    continue
                passes, failure = audit_donor(x, y, i, rng)
                if passes:
                    weak_passes = True
                    break
                if failure is not None and (
                    best_weak_failure is None or failure.unavoidable_loss < best_weak_failure.unavoidable_loss
                ):
                    best_weak_failure = failure
            if not weak_passes:
                candidate_failure = best_weak_failure or pair_best_failure
                if candidate_failure is None:
                    raise RuntimeError("weak ordinal failure lacks witness")
                weak_failures += 1
                first_weak = first_weak or candidate_failure
                if worst_weak is None or candidate_failure.unavoidable_loss > worst_weak.unavoidable_loss:
                    worst_weak = candidate_failure
                    writer.emit(
                        event="witness",
                        event_kind="new_worst_weak",
                        u=u,
                        z=z,
                        n=u + z,
                        D=denominator,
                        attempts=attempts,
                        pool_size=len(pool),
                        pairs_checked=pair_ordinal,
                        strong_donors_checked=strong_donors_checked,
                        strong_failures=strong_failures,
                        weak_failures=weak_failures,
                        **_failure_values(candidate_failure),
                    )

        now = time.monotonic()
        if pair_ordinal % 25 == 0 or now - last_heartbeat >= heartbeat_seconds:
            print(
                f"PAIRS row=({u},{z}) checked={pair_ordinal}/{len(pairs)} "
                f"strong_fail={strong_failures} weak_fail={weak_failures}",
                flush=True,
            )
            writer.emit(
                event="pair_checkpoint",
                u=u,
                z=z,
                n=u + z,
                D=denominator,
                attempts=attempts,
                pool_size=len(pool),
                pairs_checked=pair_ordinal,
                strong_donors_checked=strong_donors_checked,
                strong_failures=strong_failures,
                weak_failures=weak_failures,
                plateau_failures=sum(not item.plateau_improves for item in pool),
            )
            last_heartbeat = now

    return RowSampleResult(
        u=u,
        z=z,
        denominator=denominator,
        attempts=attempts,
        pool_size=len(pool),
        pairs_checked=len(pairs),
        strong_donors_checked=strong_donors_checked,
        strong_failures=strong_failures,
        weak_failures=weak_failures,
        plateau_failures=sum(not item.plateau_improves for item in pool),
        first_strong=first_strong,
        worst_strong=worst_strong,
        first_weak=first_weak,
        worst_weak=worst_weak,
        elapsed_seconds=time.monotonic() - started,
    )


def write_markdown(
    results: list[RowSampleResult],
    path: Path,
    *,
    status: str,
    seed: int,
    pool_target: int,
    pair_target: int,
    donors_per_pair: int,
    output_csv: Path,
    session_name: str,
    log_path: str,
    command: str,
    elapsed_seconds: float,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Large-$n$ RLL Ordinal Exchange Sample",
        "",
        f"Date: {date.today().isoformat()}  ",
        f"Status: {status}",
        "",
        "## Run Metadata",
        "",
        f"- Seed: `{seed}`",
        f"- Primitive mixed pool target per row: `{pool_target}`",
        f"- Pair target per row: `{pair_target}`",
        f"- Strong donors sampled per pair: `{donors_per_pair}`",
        "- Row selection: least positive-denominator $z$ with $\\gcd(u,z)>1$",
        f"- Session: `{session_name}`",
        f"- Command: `{command}`",
        f"- CSV: [`{output_csv.name}`](./{output_csv.name})",
        f"- Log: [`{Path(log_path).name}`](./{Path(log_path).name})",
        f"- Elapsed seconds: `{elapsed_seconds:.6f}`",
        "",
        "Every input word is primitive and mixed zero-return.  Each sampled "
        "strong donor is tested against every deficit coordinate.  A weak "
        "failure is emitted only after all reciprocal exchanges for the pair "
        "have been exhausted.",
        "",
        "## Row Results",
        "",
        "| $(u,z)$ | $n$ | $D$ | attempts | pool | pairs | exact strong donors "
        "| strong failures | weak failures | plateau failures | seconds |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for result in results:
        lines.append(
            f"| $({result.u},{result.z})$ | {result.u + result.z} | "
            f"{result.denominator} | {result.attempts} | {result.pool_size} | "
            f"{result.pairs_checked} | {result.strong_donors_checked} | "
            f"{result.strong_failures} | {result.weak_failures} | "
            f"{result.plateau_failures} | {result.elapsed_seconds:.3f} |"
        )
    lines.extend(["", "## Interpretation", ""])
    if any(result.weak_failures for result in results):
        lines.append("Weak ordinal exchange is falsified in the sampled primitive mixed stratum.")
    elif results:
        lines.append("No weak ordinal failure was found. This is sampled large-$n$ evidence, not proof.")
    if any(result.strong_failures for result in results):
        lines.append(
            "At least one sampled donor has no ordinally successful reciprocal exchange, "
            "so the strong conditional form is falsified."
        )
    elif results:
        lines.append("No exact strong-donor failure was found among the sampled obligations.")
    if results and not any(result.plateau_failures for result in results):
        lines.append("Every accepted primitive mixed word retained plateau-selected improvement.")
    path.write_text("\n".join(lines) + "\n")


def parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--u-values", default="32,64,128,256,512")
    parser.add_argument("--pool-size", type=int, default=64)
    parser.add_argument("--pairs-per-row", type=int, default=256)
    parser.add_argument("--donors-per-pair", type=int, default=4)
    parser.add_argument("--max-attempts", type=int, default=200000)
    parser.add_argument("--seed", type=int, default=20260714)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/local_ladder/rll_ordinal_large_n_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/local_ladder/rll_ordinal_large_n_{today}.md"),
    )
    parser.add_argument("--session-name", default="")
    parser.add_argument("--log-path", default="")
    parser.add_argument("--command", default="")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    u_values = [int(value) for value in args.u_values.split(",") if value]
    if not u_values or any(value < 2 for value in u_values):
        raise SystemExit("--u-values must contain integers at least 2")
    rng = random.Random(args.seed)
    started = time.monotonic()
    command = args.command or " ".join(sys.argv)
    writer = StreamWriter(args.output_csv, seed=args.seed, started=started)
    writer.emit(event="metadata", note=command)
    results: list[RowSampleResult] = []
    status = "running"
    try:
        for u in u_values:
            z = near_critical_mixed_z(u)
            print(f"ROW start u={u} z={z} n={u + z}", flush=True)
            result = sample_row(
                u,
                rng=rng,
                pool_target=args.pool_size,
                pair_target=args.pairs_per_row,
                donors_per_pair=args.donors_per_pair,
                max_attempts=args.max_attempts,
                heartbeat_seconds=args.heartbeat_seconds,
                writer=writer,
            )
            results.append(result)
            writer.emit(
                event="row_summary",
                u=result.u,
                z=result.z,
                n=result.u + result.z,
                D=result.denominator,
                attempts=result.attempts,
                pool_size=result.pool_size,
                pairs_checked=result.pairs_checked,
                strong_donors_checked=result.strong_donors_checked,
                strong_failures=result.strong_failures,
                weak_failures=result.weak_failures,
                plateau_failures=result.plateau_failures,
            )
            write_markdown(
                results,
                args.output_md,
                status="partial; run in progress",
                seed=args.seed,
                pool_target=args.pool_size,
                pair_target=args.pairs_per_row,
                donors_per_pair=args.donors_per_pair,
                output_csv=args.output_csv,
                session_name=args.session_name,
                log_path=args.log_path,
                command=command,
                elapsed_seconds=time.monotonic() - started,
            )
            print(
                f"ROW done u={u} pool={result.pool_size} pairs={result.pairs_checked} "
                f"strong_fail={result.strong_failures} weak_fail={result.weak_failures} "
                f"plateau_fail={result.plateau_failures}",
                flush=True,
            )
        status = "complete"
    except KeyboardInterrupt:
        status = "interrupted; durable CSV contains partial checkpoints"
        writer.emit(event="interrupted", note=status)
        raise
    finally:
        write_markdown(
            results,
            args.output_md,
            status=status,
            seed=args.seed,
            pool_target=args.pool_size,
            pair_target=args.pairs_per_row,
            donors_per_pair=args.donors_per_pair,
            output_csv=args.output_csv,
            session_name=args.session_name,
            log_path=args.log_path,
            command=command,
            elapsed_seconds=time.monotonic() - started,
        )
        writer.emit(event="final", note=status)
        writer.close()

    print("=" * 72, flush=True)
    print(f"Rows processed: {len(results)}", flush=True)
    print(f"Elapsed seconds: {time.monotonic() - started:.3f}", flush=True)
    print(f"Wrote CSV:      {args.output_csv}", flush=True)
    print(f"Wrote markdown: {args.output_md}", flush=True)


if __name__ == "__main__":
    main()
