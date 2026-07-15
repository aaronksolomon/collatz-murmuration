#!/usr/bin/env python3
"""Adversarially test weak ordinal RLL exchange on large mixed rows.

Candidate pairs emphasize close rho ranks, both rho tails, opposite tails,
relative cyclic alignments, random controls, and prior strong-failure
witnesses.  Every candidate is resolved exactly: one successful reciprocal
exchange proves the weak condition for that pair, while a reported failure is
emitted only after every eligible donor/recipient exchange has failed.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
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

from tools.probe_rll_exchange_convexity import canonical_rotation  # noqa: E402, I001
from tools.probe_rll_ordinal_large_n import (  # noqa: E402, I001
    LargeWord,
    OrdinalFailure,
    audit_large_word,
    generate_candidate,
    near_critical_mixed_z,
    ordinal_exchange_passes,
)


CSV_FIELDS = (
    "event",
    "elapsed_seconds",
    "seed",
    "u",
    "z",
    "n",
    "attempts",
    "pool_size",
    "candidate_pairs",
    "pairs_checked",
    "weak_failures",
    "screen_hard_pairs",
    "max_exchanges_checked",
    "kind",
    "exchanges_checked",
    "eligible_exchanges",
    "failed_prefix",
    "x",
    "y",
    "i",
    "j",
    "R_x",
    "R_y",
    "R_x_exchange",
    "R_y_exchange",
    "delta_x",
    "delta_y",
    "note",
)


@dataclass(frozen=True)
class PairCandidate:
    x: LargeWord
    y: LargeWord
    kind: str


@dataclass(frozen=True)
class WeakAudit:
    passes: bool
    exchanges_checked: int
    eligible_exchanges: int
    failed_prefix: int
    witness: OrdinalFailure


@dataclass(frozen=True)
class RowResult:
    u: int
    z: int
    attempts: int
    pool_size: int
    candidate_pairs: int
    pairs_checked: int
    weak_failures: int
    screen_hard_pairs: int
    max_exchanges_checked: int
    hardest: PairCandidate | None
    hardest_audit: WeakAudit | None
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


def rotate_word(word: LargeWord, shift: int) -> LargeWord:
    size = len(word.g)
    shift %= size
    g = word.g[shift:] + word.g[:shift]
    return LargeWord(
        g=g,
        r_value=word.r_value,
        q=(word.q - shift) % size,
        plateau_improves=word.plateau_improves,
        mode=f"{word.mode}:rot{shift}",
    )


def exact_weak_audit(
    candidate: PairCandidate,
    *,
    rng: random.Random,
    screen_prefix: int,
) -> WeakAudit:
    x, y = candidate.x, candidate.y
    moves = [(i, j) for i in range(len(x.g)) if x.g[i] > y.g[i] for j in range(len(x.g)) if x.g[j] < y.g[j]]
    if not moves:
        raise ValueError("distinct fixed-row words must have an eligible exchange")
    rng.shuffle(moves)
    closest_failure: OrdinalFailure | None = None
    for checked, (i, j) in enumerate(moves, start=1):
        passes, witness = ordinal_exchange_passes(x, y, i, j)
        if passes:
            return WeakAudit(
                passes=True,
                exchanges_checked=checked,
                eligible_exchanges=len(moves),
                failed_prefix=min(checked - 1, screen_prefix),
                witness=witness,
            )
        if closest_failure is None or witness.unavoidable_loss < closest_failure.unavoidable_loss:
            closest_failure = witness
    if closest_failure is None:
        raise RuntimeError("weak failure lacks a representative exchange")
    return WeakAudit(
        passes=False,
        exchanges_checked=len(moves),
        eligible_exchanges=len(moves),
        failed_prefix=min(len(moves), screen_prefix),
        witness=closest_failure,
    )


def build_pool(
    u: int,
    z: int,
    *,
    rng: random.Random,
    target: int,
    max_attempts: int,
    heartbeat_seconds: float,
    writer: StreamWriter,
) -> tuple[list[LargeWord], int]:
    pool: list[LargeWord] = []
    seen: set[tuple[int, ...]] = set()
    attempts = 0
    last_heartbeat = time.monotonic()
    while len(pool) < target and attempts < max_attempts:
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
        checkpoint = word is not None and len(pool) % 8 == 0
        if checkpoint or now - last_heartbeat >= heartbeat_seconds:
            print(
                f"POOL row=({u},{z}) accepted={len(pool)}/{target} attempts={attempts}",
                flush=True,
            )
            writer.emit(
                event="pool_checkpoint",
                u=u,
                z=z,
                n=u + z,
                attempts=attempts,
                pool_size=len(pool),
            )
            last_heartbeat = now
    if len(pool) < 2:
        raise RuntimeError(f"row ({u},{z}) produced fewer than two mixed words")
    return pool, attempts


def load_witness_pairs(path: Path, u: int, z: int) -> list[PairCandidate]:
    if not path.exists():
        return []
    candidates: list[PairCandidate] = []
    with path.open(newline="") as handle:
        for row in csv.DictReader(handle):
            if row["event"] != "witness" or int(row["u"]) != u or int(row["z"]) != z:
                continue
            x = audit_large_word(tuple(json.loads(row["x"])), "strong_witness")
            y = audit_large_word(tuple(json.loads(row["y"])), "strong_witness")
            if x is not None and y is not None and x.g != y.g:
                candidates.append(PairCandidate(x, y, "strong_witness"))
            for left_name, right_name in (("x_exchange", "y"), ("x", "y_exchange")):
                left = audit_large_word(tuple(json.loads(row[left_name])), "strong_witness_neighbor")
                right = audit_large_word(tuple(json.loads(row[right_name])), "strong_witness_neighbor")
                if left is not None and right is not None and left.g != right.g:
                    candidates.append(PairCandidate(left, right, "strong_witness_neighbor"))
    return candidates


def _base_pairs(
    pool: list[LargeWord],
    *,
    rng: random.Random,
    rank_window: int,
    tail_size: int,
    random_pairs: int,
) -> list[PairCandidate]:
    ranked = sorted(pool, key=lambda word: (word.r_value, word.g))
    pairs: list[PairCandidate] = []
    for gap in range(1, min(rank_window, len(ranked) - 1) + 1):
        pairs.extend(
            PairCandidate(ranked[index], ranked[index + gap], "near_r_rank") for index in range(len(ranked) - gap)
        )
    tail = min(tail_size, len(ranked))
    pairs.extend(PairCandidate(x, y, "low_r_tail") for x, y in itertools.combinations(ranked[:tail], 2))
    pairs.extend(PairCandidate(x, y, "high_r_tail") for x, y in itertools.combinations(ranked[-tail:], 2))
    pairs.extend(
        PairCandidate(ranked[index], ranked[-1 - index], "opposite_r_tails")
        for index in range(tail)
        if ranked[index].g != ranked[-1 - index].g
    )
    maximum = len(pool) * (len(pool) - 1) // 2
    seen: set[tuple[int, int]] = set()
    while len(seen) < min(random_pairs, maximum):
        first, second = sorted(rng.sample(range(len(pool)), 2))
        if (first, second) not in seen:
            seen.add((first, second))
            pairs.append(PairCandidate(pool[first], pool[second], "random_control"))
    return pairs


def adversarial_candidates(
    pool: list[LargeWord],
    witness_pairs: list[PairCandidate],
    *,
    rng: random.Random,
    rank_window: int,
    tail_size: int,
    random_pairs: int,
) -> list[PairCandidate]:
    bases = _base_pairs(
        pool,
        rng=rng,
        rank_window=rank_window,
        tail_size=tail_size,
        random_pairs=random_pairs,
    )
    bases.extend(witness_pairs)
    candidates: list[PairCandidate] = []
    seen: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
    for base in bases:
        size = len(base.x.g)
        align = (base.y.q - base.x.q) % size
        shifts = {0, align, (align - 1) % size, (align + 1) % size, size // 2}
        for shift in shifts:
            y = rotate_word(base.y, shift)
            if base.x.g == y.g:
                continue
            key = tuple(sorted((base.x.g, y.g)))
            if key in seen:
                continue
            seen.add(key)
            candidates.append(PairCandidate(base.x, y, f"{base.kind}:shift{shift}"))
    rng.shuffle(candidates)
    return candidates


def _audit_values(candidate: PairCandidate, audit: WeakAudit) -> dict[str, object]:
    witness = audit.witness
    return {
        "kind": candidate.kind,
        "exchanges_checked": audit.exchanges_checked,
        "eligible_exchanges": audit.eligible_exchanges,
        "failed_prefix": audit.failed_prefix,
        "x": json.dumps(candidate.x.g),
        "y": json.dumps(candidate.y.g),
        "i": witness.i,
        "j": witness.j,
        "R_x": candidate.x.r_value,
        "R_y": candidate.y.r_value,
        "R_x_exchange": witness.r_x_exchange,
        "R_y_exchange": witness.r_y_exchange,
        "delta_x": witness.delta_x,
        "delta_y": witness.delta_y,
    }


def audit_row(  # noqa: C901
    u: int,
    *,
    rng: random.Random,
    pool_target: int,
    max_attempts: int,
    rank_window: int,
    tail_size: int,
    random_pairs: int,
    screen_prefix: int,
    witness_csv: Path,
    heartbeat_seconds: float,
    writer: StreamWriter,
) -> RowResult:
    z = near_critical_mixed_z(u)
    started = time.monotonic()
    pool, attempts = build_pool(
        u,
        z,
        rng=rng,
        target=pool_target,
        max_attempts=max_attempts,
        heartbeat_seconds=heartbeat_seconds,
        writer=writer,
    )
    witness_pairs = load_witness_pairs(witness_csv, u, z)
    candidates = adversarial_candidates(
        pool,
        witness_pairs,
        rng=rng,
        rank_window=rank_window,
        tail_size=tail_size,
        random_pairs=random_pairs,
    )
    print(
        f"CANDIDATES row=({u},{z}) total={len(candidates)} witnesses={len(witness_pairs)}",
        flush=True,
    )
    writer.emit(
        event="candidate_summary",
        u=u,
        z=z,
        n=u + z,
        attempts=attempts,
        pool_size=len(pool),
        candidate_pairs=len(candidates),
        note=f"witness_bases={len(witness_pairs)}",
    )
    failures = 0
    screen_hard = 0
    maximum_checked = 0
    hardest: PairCandidate | None = None
    hardest_audit: WeakAudit | None = None
    last_heartbeat = time.monotonic()
    for ordinal, candidate in enumerate(candidates, start=1):
        audit = exact_weak_audit(candidate, rng=rng, screen_prefix=screen_prefix)
        is_screen_hard = audit.failed_prefix >= min(screen_prefix, audit.eligible_exchanges)
        screen_hard += is_screen_hard
        if audit.exchanges_checked > maximum_checked:
            maximum_checked = audit.exchanges_checked
            hardest = candidate
            hardest_audit = audit
            writer.emit(
                event="hard_case",
                u=u,
                z=z,
                n=u + z,
                attempts=attempts,
                pool_size=len(pool),
                candidate_pairs=len(candidates),
                pairs_checked=ordinal,
                weak_failures=failures,
                screen_hard_pairs=screen_hard,
                max_exchanges_checked=maximum_checked,
                **_audit_values(candidate, audit),
            )
        if not audit.passes:
            failures += 1
            writer.emit(
                event="weak_failure",
                u=u,
                z=z,
                n=u + z,
                attempts=attempts,
                pool_size=len(pool),
                candidate_pairs=len(candidates),
                pairs_checked=ordinal,
                weak_failures=failures,
                screen_hard_pairs=screen_hard,
                max_exchanges_checked=maximum_checked,
                **_audit_values(candidate, audit),
            )
        now = time.monotonic()
        if ordinal % 100 == 0 or now - last_heartbeat >= heartbeat_seconds:
            print(
                f"AUDIT row=({u},{z}) checked={ordinal}/{len(candidates)} "
                f"weak_fail={failures} screen_hard={screen_hard} max_checked={maximum_checked}",
                flush=True,
            )
            writer.emit(
                event="pair_checkpoint",
                u=u,
                z=z,
                n=u + z,
                attempts=attempts,
                pool_size=len(pool),
                candidate_pairs=len(candidates),
                pairs_checked=ordinal,
                weak_failures=failures,
                screen_hard_pairs=screen_hard,
                max_exchanges_checked=maximum_checked,
            )
            last_heartbeat = now
    return RowResult(
        u=u,
        z=z,
        attempts=attempts,
        pool_size=len(pool),
        candidate_pairs=len(candidates),
        pairs_checked=len(candidates),
        weak_failures=failures,
        screen_hard_pairs=screen_hard,
        max_exchanges_checked=maximum_checked,
        hardest=hardest,
        hardest_audit=hardest_audit,
        elapsed_seconds=time.monotonic() - started,
    )


def write_markdown(
    results: list[RowResult],
    path: Path,
    *,
    status: str,
    seed: int,
    output_csv: Path,
    log_path: Path,
    session_name: str,
    command: str,
    elapsed_seconds: float,
) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# Adversarial Weak-Ordinal RLL Round",
        "",
        f"Date: {date.today().isoformat()}  ",
        f"Status: {status}",
        "",
        "## Metadata",
        "",
        f"- Seed: `{seed}`",
        f"- Session: `{session_name}`",
        f"- Command: `{command}`",
        f"- CSV: [`{output_csv.name}`](./{output_csv.name})",
        f"- Log: [`{log_path.name}`](./{log_path.name})",
        f"- Elapsed seconds: `{elapsed_seconds:.6f}`",
        "",
        "Pairs combine near-$R$ ranks, low/high tails, opposite tails, relative "
        "cyclic alignments, random controls, and prior strong-failure witnesses. "
        "Every pair is resolved exactly for weak ordinal exchange.",
        "",
        "## Results",
        "",
        "| $(u,z)$ | $n$ | pool | candidates | weak failures | prefix-hard | max exchanges before success | seconds |",
        "|---|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for result in results:
        lines.append(
            f"| $({result.u},{result.z})$ | {result.u + result.z} | "
            f"{result.pool_size} | {result.candidate_pairs} | "
            f"{result.weak_failures} | {result.screen_hard_pairs} | "
            f"{result.max_exchanges_checked} | {result.elapsed_seconds:.3f} |"
        )
    total_pairs = sum(result.pairs_checked for result in results)
    total_failures = sum(result.weak_failures for result in results)
    lines.extend(
        [
            "",
            "## Interpretation",
            "",
            f"Audited `{total_pairs}` adversarially selected pairs; exact weak failures: `{total_failures}`.",
        ]
    )
    if results and total_failures == 0:
        lines.append(
            "Weak ordinal exchange survives this adversarial round. This is "
            "data-supported structural evidence, not a proof."
        )
    path.write_text("\n".join(lines) + "\n")


def parse_args() -> argparse.Namespace:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--u-values", default="32,64,128,256,512")
    parser.add_argument("--pool-size", type=int, default=64)
    parser.add_argument("--max-attempts", type=int, default=200000)
    parser.add_argument("--rank-window", type=int, default=4)
    parser.add_argument("--tail-size", type=int, default=12)
    parser.add_argument("--random-pairs", type=int, default=128)
    parser.add_argument("--screen-prefix", type=int, default=16)
    parser.add_argument("--seed", type=int, default=20260715)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--witness-csv",
        type=Path,
        default=Path("working_data/local_ladder/rll_ordinal_large_n_20260714.csv"),
    )
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/local_ladder/rll_ordinal_adversarial_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/local_ladder/rll_ordinal_adversarial_{today}.md"),
    )
    parser.add_argument("--session-name", default="")
    parser.add_argument("--log-path", type=Path, default=Path(""))
    parser.add_argument("--command", default="")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    u_values = [int(value) for value in args.u_values.split(",") if value]
    rng = random.Random(args.seed)
    started = time.monotonic()
    command = args.command or " ".join(sys.argv)
    writer = StreamWriter(args.output_csv, seed=args.seed, started=started)
    writer.emit(event="metadata", note=command)
    results: list[RowResult] = []
    status = "running"
    try:
        for u in u_values:
            z = near_critical_mixed_z(u)
            print(f"ROW start u={u} z={z} n={u + z}", flush=True)
            result = audit_row(
                u,
                rng=rng,
                pool_target=args.pool_size,
                max_attempts=args.max_attempts,
                rank_window=args.rank_window,
                tail_size=args.tail_size,
                random_pairs=args.random_pairs,
                screen_prefix=args.screen_prefix,
                witness_csv=args.witness_csv,
                heartbeat_seconds=args.heartbeat_seconds,
                writer=writer,
            )
            results.append(result)
            writer.emit(
                event="row_summary",
                u=result.u,
                z=result.z,
                n=result.u + result.z,
                attempts=result.attempts,
                pool_size=result.pool_size,
                candidate_pairs=result.candidate_pairs,
                pairs_checked=result.pairs_checked,
                weak_failures=result.weak_failures,
                screen_hard_pairs=result.screen_hard_pairs,
                max_exchanges_checked=result.max_exchanges_checked,
            )
            write_markdown(
                results,
                args.output_md,
                status="partial; run in progress",
                seed=args.seed,
                output_csv=args.output_csv,
                log_path=args.log_path,
                session_name=args.session_name,
                command=command,
                elapsed_seconds=time.monotonic() - started,
            )
            print(
                f"ROW done u={u} candidates={result.candidate_pairs} "
                f"weak_fail={result.weak_failures} max_checked={result.max_exchanges_checked}",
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
            output_csv=args.output_csv,
            log_path=args.log_path,
            session_name=args.session_name,
            command=command,
            elapsed_seconds=time.monotonic() - started,
        )
        writer.emit(event="final", note=status)
        writer.close()
    print(f"DONE rows={len(results)} elapsed={time.monotonic() - started:.3f}", flush=True)


if __name__ == "__main__":
    main()
