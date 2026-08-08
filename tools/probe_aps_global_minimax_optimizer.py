#!/usr/bin/env python3
"""Target larger APS rows with reproducible global-minimax optimization.

The probe has two stages.

1. Screen every coprime positive row at selected ``u`` values by exact uniform
   sampling from its finite legal-bridge set.
2. On the best rows for each ``u``, run a beam search using every legal
   one-cell bridge move plus fresh uniform immigrants.

Every evaluated inverse-top lift uses the actual APS nearest residual and the
exact global phase score from ``probe_aps_global_minimax.py``.  Coverage is
sampled and no row-level minimum is certified.  Random seed, improving
candidates, beams, counters, and checkpoints are flushed during the run.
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
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Iterator, Sequence, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_global_minimax import CANDIDATE_FIELDS, TARGET_SCORE, candidate_key, candidate_record
from tools.probe_aps_snap_lift_collisions import inverse_top_pair
from tools.probe_oac_variational_bottom_shapes import lower_mechanical_increments, row_denominator

OPTIMIZER_FIELDS = ["stage", "round", "candidate_ordinal", *CANDIDATE_FIELDS]

SCREEN_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "legal_bridge_count",
    "samples",
    "attempts",
    "minimum_sampled_score",
    "minimum_sampled_parent",
    "minimum_sampled_snap_residual_rank",
    "minimum_sampled_collision_source_rank",
]

SEARCH_FIELDS = [
    "n",
    "u",
    "z",
    "denominator",
    "rounds",
    "evaluated_unique_candidates",
    "stagnant_rounds",
    "initial_score",
    "final_score",
    "final_parent",
    "final_snap_residual_rank",
    "final_collision_source_rank",
    "beats_u12_floor",
    "exact_collision",
]


@dataclass(frozen=True)
class LegalBridgeSampler:
    u: int
    z: int
    increments: tuple[int, ...]

    @classmethod
    def build(cls, u: int, z: int) -> LegalBridgeSampler:
        return cls(u=u, z=z, increments=lower_mechanical_increments(u, z))

    @lru_cache(maxsize=None)
    def completion_count(self, phase: int, height: int) -> int:
        """Count legal suffixes from ``(phase,height)`` to rooted endpoint zero."""
        if phase == self.u:
            return int(height == 0)
        return sum(
            self.completion_count(phase + 1, next_height) for next_height in range(height + self.increments[phase] + 1)
        )

    @property
    def legal_bridge_count(self) -> int:
        return self.completion_count(0, 0)

    def sample(self, rng: random.Random) -> tuple[int, ...]:
        """Draw one legal rooted bridge exactly uniformly."""
        bridge = [0]
        height = 0
        for phase in range(self.u):
            choices = tuple(range(height + self.increments[phase] + 1))
            weights = tuple(self.completion_count(phase + 1, choice) for choice in choices)
            ticket = rng.randrange(sum(weights))
            for choice, weight in zip(choices, weights, strict=True):
                if ticket < weight:
                    height = choice
                    bridge.append(choice)
                    break
                ticket -= weight
            else:
                raise ArithmeticError("uniform legal-bridge sampler exhausted its ticket")
        if bridge[-1] != 0:
            raise ArithmeticError("sampled bridge did not return to the root")
        return tuple(bridge)


def parse_u_values(value: str) -> tuple[int, ...]:
    try:
        result = tuple(sorted({int(item) for item in value.split(",") if item.strip()}))
    except ValueError as exc:
        raise argparse.ArgumentTypeError("u-values must be comma-separated integers") from exc
    if not result or result[0] < 2:
        raise argparse.ArgumentTypeError("u-values must contain integers at least two")
    return result


def positive_coprime_rows(u_values: Sequence[int]) -> tuple[tuple[int, int, int], ...]:
    return tuple(
        (u, z, denominator)
        for u in u_values
        for z in range(1, u)
        if math.gcd(u, z) == 1 and (denominator := row_denominator(u, z)) > 1
    )


def legal_one_cell_neighbors(parent: tuple[int, ...], increments: Sequence[int]) -> Iterator[tuple[int, ...]]:
    """Yield every distinct legal bridge one coordinate away from ``parent``."""
    u = len(increments)
    seen: set[tuple[int, ...]] = set()
    for phase in range(1, u):
        for delta in (-1, 1):
            value = parent[phase] + delta
            if value < 0:
                continue
            candidate = list(parent)
            candidate[phase] = value
            result = tuple(candidate)
            if result in seen or max(result) == 0:
                continue
            if increments[phase - 1] + result[phase - 1] - result[phase] < 0:
                continue
            if increments[phase] + result[phase] - result[phase + 1] < 0:
                continue
            seen.add(result)
            yield result


def evaluate_parent(
    parent: tuple[int, ...],
    *,
    u: int,
    z: int,
    denominator: int,
    ordinal: int,
) -> dict[str, object]:
    child, top_set = inverse_top_pair(parent)
    return candidate_record(
        parent,
        child,
        top_set,
        u=u,
        z=z,
        denominator=denominator,
        lift_index=ordinal,
        target_score=TARGET_SCORE,
    )


def bounded_top(records: Sequence[dict[str, object]], maximum_size: int) -> list[dict[str, object]]:
    """Return the best distinct-parent records under the exact minimax key."""
    by_parent: dict[str, dict[str, object]] = {}
    for record in records:
        parent = str(record["parent_bridge"])
        old = by_parent.get(parent)
        if old is None or candidate_key(record) < candidate_key(old):
            by_parent[parent] = record
    return sorted(by_parent.values(), key=candidate_key)[:maximum_size]


def _write_candidate(
    writer: csv.DictWriter,
    handle: TextIO,
    record: dict[str, object],
    *,
    stage: str,
    round_index: int,
    ordinal: int,
) -> None:
    writer.writerow({"stage": stage, "round": round_index, "candidate_ordinal": ordinal, **record})
    handle.flush()


def _checkpoint(
    path: Path,
    *,
    status: str,
    stage: str,
    row: tuple[int, int] | None,
    counters: dict[str, int],
    current_top: Sequence[dict[str, object]],
    global_best: dict[str, object] | None,
    seed: int,
) -> None:
    path.write_text(
        json.dumps(
            {
                "status": status,
                "stage": stage,
                "row": row,
                "seed": seed,
                "counters": counters,
                "current_top": current_top,
                "global_best": global_best,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def _write_summary(
    path: Path,
    *,
    args: argparse.Namespace,
    status: str,
    counters: dict[str, int],
    global_best: dict[str, object] | None,
) -> None:
    session_name = args.session_name or "not supplied"
    log_path = str(args.log_path) if args.log_path else "not supplied"
    lines = [
        "# APS Targeted Larger-Row Global-Minimax Optimizer",
        "",
        f"Status: {status}",
        "",
        f"- target odd-step sizes: `{','.join(str(value) for value in args.u_values)}`",
        f"- random seed: `{args.seed}`",
        f"- uniform screen samples per row: `{args.screen_samples}`",
        f"- selected rows per $u$: `{args.rows_per_u}`",
        f"- beam size / rounds / immigrants: `{args.beam_size}` / `{args.rounds}` / `{args.immigrants}`",
        f"- rows screened: `{counters['rows_screened']}`",
        f"- screen candidates evaluated: `{counters['screen_evaluated']}`",
        f"- rows optimized: `{counters['rows_optimized']}`",
        f"- unique search candidates evaluated: `{counters['search_evaluated']}`",
        f"- candidates beating $u\\le12$ floor: `{counters['beats']}`",
        f"- exact collisions: `{counters['exact']}`",
        f"- screen rows: `{args.output_prefix}_screen_rows.csv`",
        f"- search rows: `{args.output_prefix}_search_rows.csv`",
        f"- improving/final candidates: `{args.output_prefix}_candidates.csv`",
        f"- streaming events: `{args.output_prefix}_events.jsonl`",
        f"- live checkpoint: `{args.output_prefix}_checkpoint.json`",
        f"- detached session: `{session_name}`",
        f"- combined log: `{log_path}`",
        f"- status check: `screen -ls | rg {session_name}`",
        "",
        "Every candidate score is exact. Coverage is sampled and optimized,",
        "not exhaustive; no row-level minimum is certified.",
    ]
    if global_best is not None:
        ranks = f"`{global_best['snap_residual_rank']}` / `{global_best['collision_source_rank']}`"
        lines.extend(
            [
                "",
                "## Best Candidate So Far",
                "",
                f"- row: `({global_best['u']},{global_best['z']})`",
                f"- score: `{global_best['global_minimax_score']}`",
                f"- parent: `{global_best['parent_bridge']}`",
                f"- snap/source ranks: {ranks}",
            ]
        )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_arg_parser() -> argparse.ArgumentParser:
    today = date.today().isoformat().replace("-", "")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--u-values", type=parse_u_values, default=(20, 30, 40, 60))
    parser.add_argument("--seed", type=int, default=20260805)
    parser.add_argument("--screen-samples", type=int, default=200)
    parser.add_argument("--rows-per-u", type=int, default=2)
    parser.add_argument("--screen-top", type=int, default=20)
    parser.add_argument("--beam-size", type=int, default=20)
    parser.add_argument("--rounds", type=int, default=50)
    parser.add_argument("--immigrants", type=int, default=10)
    parser.add_argument("--checkpoint-interval", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--session-name", default="")
    parser.add_argument("--log-path", type=Path)
    parser.add_argument(
        "--output-prefix",
        type=Path,
        default=Path(f"working_data/adversarial_pseudocycle/aps_global_optimizer_{today}"),
    )
    return parser


def run_probe(args: argparse.Namespace, out: TextIO | None) -> dict[str, int]:  # noqa: C901
    for name in (
        "screen_samples",
        "rows_per_u",
        "screen_top",
        "beam_size",
        "rounds",
        "checkpoint_interval",
    ):
        if getattr(args, name) < 1:
            raise ValueError(f"{name.replace('_', '-')} must be positive")
    if args.immigrants < 0:
        raise ValueError("immigrants must be nonnegative")
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    paths = {
        "screen": Path(f"{prefix}_screen_rows.csv"),
        "search": Path(f"{prefix}_search_rows.csv"),
        "candidates": Path(f"{prefix}_candidates.csv"),
        "events": Path(f"{prefix}_events.jsonl"),
        "checkpoint": Path(f"{prefix}_checkpoint.json"),
        "summary": Path(f"{prefix}_summary.md"),
    }
    rng = random.Random(args.seed)
    counters = {
        "rows_screened": 0,
        "screen_evaluated": 0,
        "rows_optimized": 0,
        "search_evaluated": 0,
        "beats": 0,
        "exact": 0,
    }
    global_best: dict[str, object] | None = None
    screened_top: dict[tuple[int, int], list[dict[str, object]]] = {}
    screen_rows: list[dict[str, object]] = []
    _write_summary(paths["summary"], args=args, status="running", counters=counters, global_best=None)
    _checkpoint(
        paths["checkpoint"],
        status="running",
        stage="screen",
        row=None,
        counters=counters,
        current_top=(),
        global_best=None,
        seed=args.seed,
    )
    last_heartbeat = time.monotonic()
    with (
        paths["screen"].open("w", newline="", encoding="utf-8") as screen_handle,
        paths["search"].open("w", newline="", encoding="utf-8") as search_handle,
        paths["candidates"].open("w", newline="", encoding="utf-8") as candidate_handle,
        paths["events"].open("w", encoding="utf-8") as event_handle,
    ):
        screen_writer = csv.DictWriter(screen_handle, fieldnames=SCREEN_FIELDS)
        search_writer = csv.DictWriter(search_handle, fieldnames=SEARCH_FIELDS)
        candidate_writer = csv.DictWriter(candidate_handle, fieldnames=OPTIMIZER_FIELDS)
        screen_writer.writeheader()
        search_writer.writeheader()
        candidate_writer.writeheader()
        event_handle.write(json.dumps({"event": "start", "arguments": vars(args)}, default=str) + "\n")
        for handle in (screen_handle, search_handle, candidate_handle, event_handle):
            handle.flush()

        ordinal = 0
        for u, z, denominator in positive_coprime_rows(args.u_values):
            sampler = LegalBridgeSampler.build(u, z)
            row_top: list[dict[str, object]] = []
            attempts = accepted = 0
            while accepted < args.screen_samples:
                attempts += 1
                parent = sampler.sample(rng)
                if max(parent) == 0:
                    continue
                ordinal += 1
                accepted += 1
                record = evaluate_parent(parent, u=u, z=z, denominator=denominator, ordinal=ordinal)
                counters["screen_evaluated"] += 1
                counters["beats"] += int(record["beats_u12_floor"])
                counters["exact"] += int(record["exact_collision"])
                previous = row_top[0] if row_top else None
                row_top = bounded_top((*row_top, record), args.screen_top)
                if previous is None or candidate_key(row_top[0]) < candidate_key(previous):
                    _write_candidate(
                        candidate_writer,
                        candidate_handle,
                        row_top[0],
                        stage="screen_improvement",
                        round_index=0,
                        ordinal=ordinal,
                    )
                    event_handle.write(json.dumps({"event": "screen_best", **row_top[0]}) + "\n")
                    event_handle.flush()
                if global_best is None or candidate_key(record) < candidate_key(global_best):
                    global_best = record
                    event_handle.write(json.dumps({"event": "global_best", "stage": "screen", **record}) + "\n")
                    event_handle.flush()
                if accepted % args.checkpoint_interval == 0:
                    _checkpoint(
                        paths["checkpoint"],
                        status="running",
                        stage="screen",
                        row=(u, z),
                        counters=counters,
                        current_top=row_top,
                        global_best=global_best,
                        seed=args.seed,
                    )
                now = time.monotonic()
                if out is not None and now - last_heartbeat >= args.heartbeat_seconds:
                    print(
                        f"[heartbeat] stage=screen row=({u},{z}) accepted={accepted} "
                        f"best={row_top[0]['global_minimax_score']}",
                        file=out,
                        flush=True,
                    )
                    last_heartbeat = now
            screened_top[(u, z)] = row_top
            screen_row = {
                "n": u + z,
                "u": u,
                "z": z,
                "denominator": denominator,
                "legal_bridge_count": sampler.legal_bridge_count,
                "samples": accepted,
                "attempts": attempts,
                "minimum_sampled_score": row_top[0]["global_minimax_score"],
                "minimum_sampled_parent": row_top[0]["parent_bridge"],
                "minimum_sampled_snap_residual_rank": row_top[0]["snap_residual_rank"],
                "minimum_sampled_collision_source_rank": row_top[0]["collision_source_rank"],
            }
            screen_rows.append(screen_row)
            screen_writer.writerow(screen_row)
            screen_handle.flush()
            counters["rows_screened"] += 1
            if out is not None:
                print(
                    f"[screen-row] ({u},{z}) samples={accepted} best={row_top[0]['global_minimax_score']}",
                    file=out,
                    flush=True,
                )

        selected: list[tuple[int, int, int]] = []
        for u in args.u_values:
            u_rows = sorted(
                (row for row in screen_rows if int(row["u"]) == u),
                key=lambda row: Fraction(str(row["minimum_sampled_score"])),
            )
            selected.extend((u, int(row["z"]), int(row["denominator"])) for row in u_rows[: args.rows_per_u])
        event_handle.write(json.dumps({"event": "selected_rows", "rows": selected}) + "\n")
        event_handle.flush()

        for u, z, denominator in selected:
            sampler = LegalBridgeSampler.build(u, z)
            beam = list(screened_top[(u, z)][: args.beam_size])
            initial_score = str(beam[0]["global_minimax_score"])
            best = beam[0]
            seen = {str(record["parent_bridge"]) for record in beam}
            stagnant_rounds = 0
            evaluated = 0
            for round_index in range(1, args.rounds + 1):
                pool = list(beam)
                for record in beam:
                    parent = tuple(json.loads(str(record["parent_bridge"])))
                    for neighbor in legal_one_cell_neighbors(parent, sampler.increments):
                        key = json.dumps(neighbor)
                        if key in seen:
                            continue
                        seen.add(key)
                        ordinal += 1
                        evaluated += 1
                        candidate = evaluate_parent(neighbor, u=u, z=z, denominator=denominator, ordinal=ordinal)
                        pool.append(candidate)
                        counters["search_evaluated"] += 1
                        counters["beats"] += int(candidate["beats_u12_floor"])
                        counters["exact"] += int(candidate["exact_collision"])
                immigrants_added = 0
                while immigrants_added < args.immigrants:
                    parent = sampler.sample(rng)
                    key = json.dumps(parent)
                    if max(parent) == 0 or key in seen:
                        continue
                    seen.add(key)
                    ordinal += 1
                    evaluated += 1
                    immigrants_added += 1
                    candidate = evaluate_parent(parent, u=u, z=z, denominator=denominator, ordinal=ordinal)
                    pool.append(candidate)
                    counters["search_evaluated"] += 1
                    counters["beats"] += int(candidate["beats_u12_floor"])
                    counters["exact"] += int(candidate["exact_collision"])
                beam = bounded_top(pool, args.beam_size)
                if candidate_key(beam[0]) < candidate_key(best):
                    best = beam[0]
                    stagnant_rounds = 0
                    _write_candidate(
                        candidate_writer,
                        candidate_handle,
                        best,
                        stage="search_improvement",
                        round_index=round_index,
                        ordinal=ordinal,
                    )
                    event_handle.write(json.dumps({"event": "search_best", "round": round_index, **best}) + "\n")
                    event_handle.flush()
                else:
                    stagnant_rounds += 1
                if global_best is None or candidate_key(best) < candidate_key(global_best):
                    global_best = best
                    event_handle.write(
                        json.dumps({"event": "global_best", "stage": "search", "round": round_index, **best}) + "\n"
                    )
                    event_handle.flush()
                _checkpoint(
                    paths["checkpoint"],
                    status="running",
                    stage="search",
                    row=(u, z),
                    counters=counters,
                    current_top=beam,
                    global_best=global_best,
                    seed=args.seed,
                )
                now = time.monotonic()
                if out is not None and now - last_heartbeat >= args.heartbeat_seconds:
                    print(
                        f"[heartbeat] stage=search row=({u},{z}) round={round_index} "
                        f"evaluated={evaluated} best={best['global_minimax_score']}",
                        file=out,
                        flush=True,
                    )
                    last_heartbeat = now
            for record in beam:
                ordinal += 1
                _write_candidate(
                    candidate_writer,
                    candidate_handle,
                    record,
                    stage="final_beam",
                    round_index=args.rounds,
                    ordinal=ordinal,
                )
            search_row = {
                "n": u + z,
                "u": u,
                "z": z,
                "denominator": denominator,
                "rounds": args.rounds,
                "evaluated_unique_candidates": evaluated,
                "stagnant_rounds": stagnant_rounds,
                "initial_score": initial_score,
                "final_score": best["global_minimax_score"],
                "final_parent": best["parent_bridge"],
                "final_snap_residual_rank": best["snap_residual_rank"],
                "final_collision_source_rank": best["collision_source_rank"],
                "beats_u12_floor": best["beats_u12_floor"],
                "exact_collision": best["exact_collision"],
            }
            search_writer.writerow(search_row)
            search_handle.flush()
            counters["rows_optimized"] += 1
            if out is not None:
                print(
                    f"[search-row] ({u},{z}) initial={initial_score} final={best['global_minimax_score']} "
                    f"evaluated={evaluated}",
                    file=out,
                    flush=True,
                )

    _checkpoint(
        paths["checkpoint"],
        status="completed",
        stage="complete",
        row=None,
        counters=counters,
        current_top=(),
        global_best=global_best,
        seed=args.seed,
    )
    _write_summary(paths["summary"], args=args, status="completed", counters=counters, global_best=global_best)
    if out is not None:
        print(f"[completed] {counters}", file=out, flush=True)
    return counters


def main() -> None:
    run_probe(build_arg_parser().parse_args(), out=sys.stdout)


if __name__ == "__main__":
    main()
