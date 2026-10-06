"""Replay uniform DX controls and sample exact conditional legal completions.

The conditioned population is chosen before sampling: longest accepted root
prefix with the declared completion floor, breaking ties lexicographically.
Sampling is uniform within that prefix family, with replacement. Endpoint
phase is audited only; it is not a rejection predicate.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
import sys
import time
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Any

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_dx_family_lab import Row, Stream, validate_bridge, word_from_bridge
from tools.probe_dx_prefix_cover import completion_table, legal_prefix
from tools.probe_dx_small_atlas import cylinder_filters

PANEL = (Row(149, 94), Row(485, 306), Row(997, 629))


def prefix_state(row: Row, prefix: str, counts: list[list[int]]) -> tuple[int, int]:
    weight = 0
    for depth, symbol in enumerate(prefix, 1):
        if symbol not in "01":
            raise ValueError("binary prefix required")
        weight += int(symbol)
        if not legal_prefix(row.n, row.u, depth, weight):
            raise ValueError("prefix is not canonical legal")
    if len(prefix) > row.n or counts[len(prefix)][weight] == 0:
        raise ValueError("prefix has no legal completion")
    return len(prefix), weight


def completion_weights(row: Row, depth: int, weight: int, counts: list[list[int]]) -> tuple[int, int]:
    if depth >= row.n:
        raise ValueError("cannot extend a complete word")
    zero = counts[depth + 1][weight]
    one = counts[depth + 1][weight + 1] if weight < row.u else 0
    if zero + one != counts[depth][weight] or zero + one == 0:
        raise ArithmeticError("conditional completion recurrence mismatch")
    return zero, one


def sample_completion(row: Row, prefix: str, counts: list[list[int]], rng: random.Random) -> tuple[int, ...]:
    """Uniform completion: child weights telescope to reciprocal family size."""
    depth, weight = prefix_state(row, prefix, counts)
    word = [int(symbol) for symbol in prefix]
    while depth < row.n:
        zero, one = completion_weights(row, depth, weight, counts)
        bit = int(rng.randrange(zero + one) >= zero)
        word.append(bit)
        weight += bit
        depth += 1
    if weight != row.u:
        raise ArithmeticError("conditional sampler ended at wrong weight")
    return tuple(word)


def bridge_from_word(row: Row, word: tuple[int, ...]) -> tuple[int, ...]:
    if len(word) != row.n or any(bit not in (0, 1) for bit in word) or sum(word) != row.u:
        raise ValueError("word dimensions, alphabet or weight invalid")
    positions = [index for index, bit in enumerate(word) if bit]
    bridge = tuple(canonical - actual for canonical, actual in zip(row.positions, positions, strict=True)) + (0,)
    validate_bridge(row, bridge)
    return bridge


def conditional_probability(row: Row, prefix: str, word: tuple[int, ...], counts: list[list[int]]) -> Fraction:
    """Exact path probability for focused sampler verification, not a run statistic."""
    depth, weight = prefix_state(row, prefix, counts)
    if tuple(int(symbol) for symbol in prefix) != word[:depth] or len(word) != row.n:
        raise ValueError("word does not extend the declared prefix")
    probability = Fraction(1)
    while depth < row.n:
        zero, one = completion_weights(row, depth, weight, counts)
        bit = word[depth]
        child = one if bit else zero
        if child == 0:
            return Fraction(0)
        probability *= Fraction(child, zero + one)
        weight += bit
        depth += 1
    return probability


def choose_prefixes(path: Path, rows: tuple[Row, ...], minimum: int) -> dict[Row, dict[str, str]]:
    """Longest accepted prefix; lexicographically least among equal depths."""
    wanted = {(row.n, row.u): row for row in rows}
    chosen: dict[Row, dict[str, str]] = {}
    with path.open() as handle:
        for record in csv.DictReader(handle):
            row = wanted.get((int(record["n"]), int(record["u"])))
            if row is None or int(record["candidate_count"]) < 1 or int(record["completion_count"]) < minimum:
                continue
            if record.get("kind", "survivor") != "survivor":
                continue
            prefix = record["prefix"]
            if int(record["depth"]) != len(prefix) or any(symbol not in "01" for symbol in prefix):
                raise ArithmeticError("source prefix/depth mismatch")
            previous = chosen.get(row)
            if previous is None or (-len(prefix), prefix) < (-len(previous["prefix"]), previous["prefix"]):
                chosen[row] = record
    return chosen


def require_completed_prefix_source(path: Path) -> None:
    terminal = None
    with (path.parent / "events.jsonl").open() as handle:
        for line in handle:
            if line.strip():
                terminal = json.loads(line)
    if terminal is None or terminal.get("kind") != "complete":
        raise ValueError("conditioned sampling requires a completed prefix-cover source")


def input_survival(record: dict[str, str]) -> bool | None:
    def boolean(field: str) -> bool:
        value = record[field].strip().lower()
        if value not in ("true", "false", "1", "0"):
            raise ValueError(f"invalid boolean field {field}")
        return value in ("true", "1")

    if record.get("old_survive", ""):
        return boolean("old_survive")
    if record.get("strengthened_reject", ""):
        return not boolean("strengthened_reject")
    if record.get("joint_reject", "") and record.get("local_reject", ""):
        return not (boolean("joint_reject") or boolean("local_reject"))
    return None


class ControlOutput:
    def __init__(self, path: Path, args: dict[str, Any]):
        self.stream = Stream(path, args)
        self.accepted = (path / "accepted.jsonl").open("x")
        self.chosen = (path / "chosen.jsonl").open("x")
        self.summaries = (path / "summary.jsonl").open("x")
        self.counts: dict[tuple[int, int, str], Counter[str]] = defaultdict(Counter)
        self.distinct: dict[tuple[int, int, str], set[tuple[int, ...]]] = defaultdict(set)

    def evaluate(
        self,
        row: Row,
        bridge: tuple[int, ...],
        *,
        mode: str,
        draw: int,
        seed: int | None,
        max_length: int,
        prefix: str = "",
        source: dict[str, str] | None = None,
    ) -> None:
        word = word_from_bridge(row, bridge)
        metadata = dict(
            n=row.n,
            u=row.u,
            mode=mode,
            draw=draw,
            seed=seed,
            bridge=json.dumps(bridge),
            word="".join(map(str, word)),
            chosen_prefix=prefix,
            chosen_depth=len(prefix),
            source_family=source.get("family", "") if source else "",
            old_survive=input_survival(source) if source else None,
        )
        self.accepted.write(json.dumps(metadata) + "\n")
        self.accepted.flush()
        rho = 0
        for t, position in enumerate(row.positions):
            rho = 3 * rho + (1 << (position - bridge[t]))
        filters = cylinder_filters(row, bridge, max_length)
        record = dict(
            **metadata,
            height=max(bridge),
            support=sum(height > 0 for height in bridge),
            rho=str(rho),
            residue=str(rho % row.d),
            integral_zero=rho % row.d == 0,
            **filters,
        )
        self.stream.emit(record)
        key = (row.n, row.u, mode)
        counters = self.counts[key]
        counters["draws"] += 1
        self.distinct[key].add(bridge)
        counters["zero_audits"] += record["integral_zero"]
        for field in ("root_depth", "cylinder_depth", "capacity_depth"):
            counters[f"{field}_survivors"] += filters[field] == 0
            counters[f"{field}_{filters[field]}"] += 1
        counters["capacity_strictly_earlier"] += bool(
            filters["capacity_depth"]
            and (not filters["cylinder_depth"] or filters["capacity_depth"] < filters["cylinder_depth"])
        )
        if metadata["old_survive"] is not None:
            counters["old_labeled"] += 1
            counters["old_survivors"] += metadata["old_survive"]
        if record["integral_zero"]:
            self.stream.event("apparent_zero", n=row.n, u=row.u, mode=mode, draw=draw, seed=seed)
            raise ArithmeticError("durable apparent-zero witness requires independent audit")

    def close(self, status: str) -> None:
        for key, counters in sorted(self.counts.items()):
            n, u, mode = key
            summary = dict(n=n, u=u, mode=mode, distinct=len(self.distinct[key]), counts=dict(counters), status=status)
            self.summaries.write(json.dumps(summary) + "\n")
            self.summaries.flush()
            self.stream.event("row_summary", **summary)
        self.accepted.close()
        self.chosen.close()
        self.summaries.close()
        self.stream.close(status)


def replay(path: Path, rows: tuple[Row, ...], output: ControlOutput, deadline: float, max_length: int) -> bool:
    wanted = {(row.n, row.u): row for row in rows}
    counts: Counter[Row] = Counter()
    with path.open() as handle:
        for source in csv.DictReader(handle):
            if time.monotonic() >= deadline:
                return False
            row = wanted.get((int(source["n"]), int(source["u"])))
            if row is None:
                continue
            if not counts[row]:
                output.stream.event("row_start", n=row.n, u=row.u, mode="replay")
            bridge = tuple(int(value) for value in json.loads(source["bridge"]))
            seed = int(source["seed"]) if source.get("seed", "") else None
            output.evaluate(
                row,
                bridge,
                mode="replay",
                draw=counts[row],
                seed=seed,
                max_length=max_length,
                source=source,
            )
            counts[row] += 1
    missing = [row for row in rows if not counts[row]]
    if missing:
        output.stream.event("missing_replay_rows", rows=[(row.n, row.u) for row in missing])
        raise ArithmeticError("replay source omits declared rows")
    return True


def conditioned(  # noqa: C901 -- source, resource and sample gates remain explicit
    path: Path,
    rows: tuple[Row, ...],
    output: ControlOutput,
    *,
    deadline: float,
    samples: int,
    seed: int,
    minimum: int,
    max_length: int,
    max_dp_cells: int,
) -> bool:
    require_completed_prefix_source(path)
    chosen = choose_prefixes(path, rows, minimum)
    for row in rows:
        if time.monotonic() >= deadline:
            return False
        output.stream.event("row_start", n=row.n, u=row.u, mode="conditioned")
        if row not in chosen:
            output.stream.event("no_eligible_prefix", n=row.n, u=row.u, minimum=minimum)
            continue
        record = chosen[row]
        output.chosen.write(json.dumps(dict(n=row.n, u=row.u, source=record)) + "\n")
        output.chosen.flush()
        if (row.n + 1) * (row.u + 1) > max_dp_cells:
            output.stream.event("dp_cell_cap", n=row.n, u=row.u)
            return False

        def check_time() -> None:
            if time.monotonic() >= deadline:
                raise TimeoutError("conditional completion time ceiling")

        try:
            counts = completion_table(row, check_time)
        except TimeoutError:
            return False
        prefix = record["prefix"]
        depth, weight = prefix_state(row, prefix, counts)
        if counts[depth][weight] != int(record["completion_count"]):
            raise ArithmeticError("selected source family count disagrees with completion DP")
        output.stream.event(
            "chosen_prefix",
            n=row.n,
            u=row.u,
            prefix=prefix,
            completion_count=counts[depth][weight],
            candidate_count=int(record["candidate_count"]),
        )
        for draw in range(samples):
            if time.monotonic() >= deadline:
                return False
            draw_seed = seed + 100000 * row.n + draw
            word = sample_completion(row, prefix, counts, random.Random(draw_seed))
            bridge = bridge_from_word(row, word)
            output.evaluate(
                row,
                bridge,
                mode="conditioned",
                draw=draw,
                seed=draw_seed,
                max_length=max_length,
                prefix=prefix,
            )
    return True


def main() -> None:  # noqa: C901 -- explicit two-phase authorization and terminal statuses
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode", choices=("replay", "conditioned", "both"), default="both")
    parser.add_argument("--input", type=Path)
    parser.add_argument("--prefix-input", type=Path)
    parser.add_argument("--rows", default="149:94,485:306,997:629")
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--samples", type=int, default=32)
    parser.add_argument("--seed", type=int, default=20260912)
    parser.add_argument("--min-completions", type=int, default=256)
    parser.add_argument("--max-length", type=int, default=32)
    parser.add_argument("--max-dp-cells", type=int, default=2000000)
    parser.add_argument("--seconds", type=float, default=900)
    args = parser.parse_args()
    if (
        not 1 <= args.max_length <= 32
        or min(args.samples, args.min_completions, args.max_dp_cells) < 1
        or args.seconds <= 0
    ):
        parser.error("invalid sample, horizon or resource ceiling")
    if args.mode in ("replay", "both") and args.input is None:
        parser.error("--input required for replay")
    if args.mode in ("conditioned", "both") and args.prefix_input is None:
        parser.error("--prefix-input required for conditional sampling")
    rows = tuple(dict.fromkeys(Row(*(int(value) for value in item.split(":"))) for item in args.rows.split(",")))
    if any(row not in PANEL for row in rows):
        parser.error("only the declared 149:94,485:306,997:629 control rows are in scope")
    output = ControlOutput(
        args.output, {key: str(value) if isinstance(value, Path) else value for key, value in vars(args).items()}
    )
    deadline = time.monotonic() + args.seconds
    status = "complete"
    try:
        if args.mode in ("replay", "both"):
            if not replay(args.input, rows, output, deadline, args.max_length):
                status = "partial"
        if args.mode in ("conditioned", "both") and status == "complete":
            if not conditioned(
                args.prefix_input,
                rows,
                output,
                deadline=deadline,
                samples=args.samples,
                seed=args.seed,
                minimum=args.min_completions,
                max_length=args.max_length,
                max_dp_cells=args.max_dp_cells,
            ):
                status = "partial"
    except KeyboardInterrupt:
        status = "interrupted"
    except Exception:
        status = "failed"
        raise
    finally:
        output.close(status)


if __name__ == "__main__":
    main()
