#!/usr/bin/env python3
"""Exhaust exact dyadic and real first-hit gates on canonical legal towers."""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import sys
import time
from collections import Counter, defaultdict
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aps_global_minimax import all_transfer_characters
from tools.probe_aps_unit_seam_two_phase_join import _nint
from tools.probe_aps_valuation_geometry import iter_legal_bridges
from tools.probe_oac_variational_bottom_shapes import (
    legal_gap_word,
    lower_mechanical_increments,
    row_denominator,
)
from tools.probe_sza_legal_spectrum import mechanical_weights, rooted_loss

BRIDGE_FIELDS = (
    "ordinal",
    "n",
    "u",
    "z",
    "denominator",
    "bridge",
    "height",
    "area",
    "real_first_hit_survivor",
    "first_real_failure_height",
    "terminal_residual",
    "terminal_residual_rank",
    "terminal_residual_maximum",
    "dyadic_survival_depth",
    "dyadic_survival_fraction",
    "terminal_hit",
    "rooted_loss_target_hit",
    "tower_residual_ranks",
    "tower_error_maximum_numerators",
    "survived_suffix_codes",
)

DEPTH_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "depth",
    "eligible_positive_bridges",
    "real_first_hit_eligible",
    "previous_depth_survivors_on_current_domain",
    "dyadic_survivors",
    "transition_ratio",
    "distinct_suffix_codes",
    "code_merges",
    "distinct_code_transitions",
)

ROW_FIELDS = (
    "n",
    "u",
    "z",
    "denominator",
    "legal_bridges",
    "positive_height_bridges",
    "maximum_height",
    "real_first_hit_survivors",
    "terminal_hits",
    "maximum_dyadic_survival_depth",
    "maximum_nonterminal_survival_fraction",
    "terminal_residual_rank_histogram",
    "height_histogram",
)


@dataclass(frozen=True)
class TowerLevel:
    """One exact APS-R17 truncation level."""

    height: int
    mask: tuple[int, ...]
    source: tuple[int, ...]
    shadow: tuple[int, ...]
    residual: tuple[int, ...]
    error_numerators: tuple[int, ...]


@dataclass(frozen=True)
class BridgeTower:
    """One complete exact canonical residual tower."""

    bridge: tuple[int, ...]
    levels: tuple[TowerLevel, ...]
    steps: tuple[tuple[int, ...], ...]

    @property
    def height(self) -> int:
        return len(self.levels) - 1


def parse_row(value: str) -> tuple[int, int]:
    try:
        n_text, u_text = value.split("/", 1)
        n, u = int(n_text), int(u_text)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("rows must have form n/u") from exc
    z = n - u
    if not (u > 0 and z > 0 and math.gcd(u, z) == 1 and 2 * z > u and 3 * z < 2 * u):
        raise argparse.ArgumentTypeError("row must be coprime and in the strict cycle-facing strip")
    if row_denominator(u, z) <= 1:
        raise argparse.ArgumentTypeError("row must have positive denominator greater than one")
    return n, u


def apply_transfer(vector: Sequence[int], increments: Sequence[int]) -> tuple[int, ...]:
    """Apply the cyclic transfer matrix ``A`` exactly."""
    if len(vector) != len(increments):
        raise ValueError("vector and increment word have different lengths")
    return tuple(
        (1 << (increments[phase] + 1)) * vector[(phase + 1) % len(vector)] - 3 * vector[phase]
        for phase in range(len(vector))
    )


def canonical_tower(bridge: Sequence[int], *, increments: Sequence[int], denominator: int) -> BridgeTower:
    """Construct and verify the exact APS-R17 tower of a legal bridge."""
    legal_gap_word(tuple(bridge), tuple(increments))
    u = len(increments)
    if len(bridge) != u + 1:
        raise ValueError("bridge must include both rooted endpoints")
    height = max(bridge)
    levels: list[TowerLevel] = []
    for truncation_height in range(height + 1):
        truncated = tuple(min(bridge[phase], truncation_height) for phase in range(u))
        mask = tuple(int(bridge[phase] >= truncation_height) for phase in range(u))
        source = tuple(1 << (truncation_height - truncated[phase]) for phase in range(u))
        characters = all_transfer_characters(source, increments, denominator)
        shadow = tuple(_nint(character, denominator) for character in characters)
        residual = tuple(value - source[phase] for phase, value in enumerate(apply_transfer(shadow, increments)))
        error_numerators = tuple(denominator * shadow[phase] - characters[phase] for phase in range(u))
        if any(2 * abs(value) >= denominator for value in error_numerators):
            raise ArithmeticError("canonical error escaped its open centered cell")
        if apply_transfer(error_numerators, increments) != tuple(denominator * value for value in residual):
            raise ArithmeticError("residual and centered-error presentations disagree")
        levels.append(
            TowerLevel(
                height=truncation_height,
                mask=mask,
                source=source,
                shadow=shadow,
                residual=residual,
                error_numerators=error_numerators,
            )
        )
    steps = tuple(
        tuple(2 * levels[h - 1].shadow[phase] - levels[h].shadow[phase] for phase in range(u))
        for h in range(1, height + 1)
    )
    for h in range(1, height + 1):
        previous = levels[h - 1]
        current = levels[h]
        if current.source != tuple(2 * value - current.mask[phase] for phase, value in enumerate(previous.source)):
            raise ArithmeticError("APS-R17 source recurrence failed")
        expected = tuple(
            current.mask[phase] + 2 * previous.residual[phase] - apply_transfer(steps[h - 1], increments)[phase]
            for phase in range(u)
        )
        if current.residual != expected:
            raise ArithmeticError("APS-R17 residual recurrence failed")
    return BridgeTower(tuple(bridge), tuple(levels), steps)


def real_first_hit_data(tower: BridgeTower, denominator: int) -> tuple[bool, int | None]:
    """Check the exact APS-R17a proper-level first-hit conditions."""
    for level in tower.levels[1:-1]:
        if not any(level.residual):
            return False, level.height
        if 59 * max(abs(value) for value in level.error_numerators) < 9 * denominator:
            return False, level.height
    return True, None


def suffix_code(mask_sum: Sequence[int], increments: Sequence[int], denominator: int, depth: int) -> tuple[int, ...]:
    """Return the unique ``A^-1 E`` class modulo ``2^depth``."""
    modulus = 1 << depth
    inverse_denominator = pow(denominator, -1, modulus)
    characters = all_transfer_characters(mask_sum, increments, denominator)
    code = tuple(character * inverse_denominator % modulus for character in characters)
    if tuple(value % modulus for value in apply_transfer(code, increments)) != tuple(
        value % modulus for value in mask_sum
    ):
        raise ArithmeticError("dyadic suffix code failed its transfer congruence")
    return code


def suffix_data(
    tower: BridgeTower, *, increments: Sequence[int], denominator: int
) -> tuple[int, tuple[tuple[int, ...], ...]]:
    """Return consecutive dyadic survival depth and the survived suffix codes."""
    terminal = tower.levels[-1].residual
    step_sum = [0] * len(increments)
    mask_sum = [0] * len(increments)
    codes: list[tuple[int, ...]] = []
    survival_depth = 0
    for depth in range(1, tower.height + 1):
        scale = 1 << (depth - 1)
        step = tower.steps[tower.height - depth]
        mask = tower.levels[tower.height - depth + 1].mask
        for phase in range(len(increments)):
            step_sum[phase] += scale * step[phase]
            mask_sum[phase] += scale * mask[phase]
        left = tuple(value - mask_sum[phase] for phase, value in enumerate(apply_transfer(step_sum, increments)))
        right = tuple(
            (1 << depth) * tower.levels[tower.height - depth].residual[phase] - terminal[phase]
            for phase in range(len(increments))
        )
        if left != right:
            raise ArithmeticError("SZA-R5 telescoping identity failed")
        modulus = 1 << depth
        congruence = all(value % modulus == 0 for value in left)
        residual_divisibility = all(value % modulus == 0 for value in terminal)
        if congruence != residual_divisibility:
            raise ArithmeticError("suffix congruence and terminal divisibility disagree")
        if not congruence:
            break
        survival_depth = depth
        codes.append(suffix_code(mask_sum, increments, denominator, depth))
    return survival_depth, tuple(codes)


def _write_json_atomic(path: Path, value: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    os.replace(temporary, path)


def _write_summary(path: Path, metadata: dict[str, object]) -> None:
    status = "complete" if metadata["status"] == "complete" else "running / partial"
    path.write_text(
        "\n".join(
            [
                "# SZA Staged Residual-Tower Census",
                "",
                f"Date: {metadata['date']}  ",
                f"Status: {status}",
                "",
                f"- rows: `{metadata['rows']}`",
                f"- completed rows: `{metadata['completed_rows']}`",
                f"- legal bridges streamed: `{metadata['legal_bridges']}`",
                f"- positive towers streamed: `{metadata['positive_towers']}`",
                f"- terminal hits: `{metadata['terminal_hits']}`",
                f"- bridge records: `{metadata['bridge_path']}`",
                f"- depth records: `{metadata['depth_path']}`",
                f"- row records: `{metadata['row_path']}`",
                f"- events: `{metadata['events_path']}`",
                f"- checkpoint: `{metadata['checkpoint_path']}`",
                f"- log: `{metadata['log_path']}`",
                f"- command: `{metadata['command']}`",
                f"- detached session: `{metadata['session_name']}`",
                "",
                "This is a finite route-assessment probe. Terminal emptiness is",
                "calibration only; dyadic divisibility is not by itself a",
                "multiscale transversality theorem.",
            ]
        )
        + "\n",
        encoding="utf-8",
    )


def _checkpoint(metadata: dict[str, object], summary_path: Path, checkpoint_path: Path) -> None:
    metadata["updated_unix"] = time.time()
    _write_json_atomic(checkpoint_path, metadata)
    _write_summary(summary_path, metadata)


def _counter_json(counter: Counter[int]) -> str:
    return json.dumps(dict(sorted(counter.items())), separators=(",", ":"))


def run_probe(  # noqa: C901, PLR0913, PLR0915
    *,
    rows: Sequence[tuple[int, int]],
    output_prefix: Path,
    heartbeat_seconds: float,
    checkpoint_every: int,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO | None = None,
) -> dict[str, object]:
    """Run the exhaustive streamed staged residual-tower census."""
    bridge_path = output_prefix.with_name(output_prefix.name + "_bridges.csv")
    depth_path = output_prefix.with_name(output_prefix.name + "_depths.csv")
    row_path = output_prefix.with_name(output_prefix.name + "_rows.csv")
    events_path = output_prefix.with_name(output_prefix.name + "_events.jsonl")
    checkpoint_path = output_prefix.with_name(output_prefix.name + "_checkpoint.json")
    summary_path = output_prefix.with_name(output_prefix.name + "_summary.md")
    for path in (bridge_path, depth_path, row_path, events_path, checkpoint_path, summary_path):
        if path.exists():
            raise FileExistsError(f"refusing to overwrite existing output: {path}")
    output_prefix.parent.mkdir(parents=True, exist_ok=True)
    metadata: dict[str, object] = {
        "date": time.strftime("%Y-%m-%d"),
        "status": "running",
        "rows": [list(row) for row in rows],
        "completed_rows": 0,
        "legal_bridges": 0,
        "positive_towers": 0,
        "terminal_hits": 0,
        "bridge_path": str(bridge_path),
        "depth_path": str(depth_path),
        "row_path": str(row_path),
        "events_path": str(events_path),
        "checkpoint_path": str(checkpoint_path),
        "log_path": str(log_path),
        "command": command,
        "session_name": session_name,
        "started_unix": time.time(),
        "current": None,
    }
    _checkpoint(metadata, summary_path, checkpoint_path)
    with (
        bridge_path.open("w", newline="", encoding="utf-8") as bridge_handle,
        depth_path.open("w", newline="", encoding="utf-8") as depth_handle,
        row_path.open("w", newline="", encoding="utf-8") as row_handle,
        events_path.open("w", encoding="utf-8") as event_handle,
    ):
        bridge_writer = csv.DictWriter(bridge_handle, fieldnames=BRIDGE_FIELDS)
        depth_writer = csv.DictWriter(depth_handle, fieldnames=DEPTH_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        bridge_writer.writeheader()
        depth_writer.writeheader()
        row_writer.writeheader()
        for handle in (bridge_handle, depth_handle, row_handle):
            handle.flush()
        for n, u in rows:
            z = n - u
            denominator = row_denominator(u, z)
            increments = lower_mechanical_increments(u, z)
            weights = mechanical_weights(u, z)
            target = sum(weights) % denominator
            if out is not None:
                print(f"[progress] row=({n},{u}) D={denominator} tower=start", file=out, flush=True)
            started = last_heartbeat = time.time()
            legal_count = positive_count = real_count = terminal_count = 0
            maximum_height = 0
            height_counts: Counter[int] = Counter()
            rank_counts: Counter[int] = Counter()
            records: list[dict[str, object]] = []
            depth_codes: dict[int, Counter[tuple[int, ...]]] = defaultdict(Counter)
            depth_transitions: dict[int, set[tuple[tuple[int, ...], tuple[int, ...]]]] = defaultdict(set)
            for legal_count, bridge in enumerate(iter_legal_bridges(u, z), start=1):
                metadata["legal_bridges"] = int(metadata["legal_bridges"]) + 1
                height = max(bridge)
                maximum_height = max(maximum_height, height)
                height_counts[height] += 1
                if height == 0:
                    continue
                positive_count += 1
                metadata["positive_towers"] = int(metadata["positive_towers"]) + 1
                tower = canonical_tower(bridge, increments=increments, denominator=denominator)
                real_survivor, first_real_failure = real_first_hit_data(tower, denominator)
                real_count += int(real_survivor)
                survival_depth, codes = suffix_data(tower, increments=increments, denominator=denominator)
                terminal_residual = tower.levels[-1].residual
                terminal_hit = not any(terminal_residual)
                target_hit = rooted_loss(bridge, weights) % denominator == target
                if terminal_hit != target_hit:
                    raise ArithmeticError("terminal residual and rooted-loss target disagree")
                terminal_count += int(terminal_hit)
                metadata["terminal_hits"] = int(metadata["terminal_hits"]) + int(terminal_hit)
                rank = sum(value != 0 for value in terminal_residual)
                rank_counts[rank] += 1
                if real_survivor:
                    previous_code: tuple[int, ...] = ()
                    for depth, code in enumerate(codes, start=1):
                        depth_codes[depth][code] += 1
                        depth_transitions[depth].add((previous_code, code))
                        previous_code = code
                record = {
                    "ordinal": legal_count,
                    "n": n,
                    "u": u,
                    "z": z,
                    "denominator": denominator,
                    "bridge": json.dumps(bridge, separators=(",", ":")),
                    "height": height,
                    "area": sum(bridge),
                    "real_first_hit_survivor": int(real_survivor),
                    "first_real_failure_height": "" if first_real_failure is None else first_real_failure,
                    "terminal_residual": json.dumps(terminal_residual, separators=(",", ":")),
                    "terminal_residual_rank": rank,
                    "terminal_residual_maximum": max(abs(value) for value in terminal_residual),
                    "dyadic_survival_depth": survival_depth,
                    "dyadic_survival_fraction": f"{survival_depth / height:.17g}",
                    "terminal_hit": int(terminal_hit),
                    "rooted_loss_target_hit": int(target_hit),
                    "tower_residual_ranks": json.dumps(
                        [sum(value != 0 for value in level.residual) for level in tower.levels],
                        separators=(",", ":"),
                    ),
                    "tower_error_maximum_numerators": json.dumps(
                        [max(abs(value) for value in level.error_numerators) for level in tower.levels],
                        separators=(",", ":"),
                    ),
                    "survived_suffix_codes": json.dumps(codes, separators=(",", ":")),
                }
                bridge_writer.writerow(record)
                records.append(record)
                if positive_count % checkpoint_every == 0:
                    bridge_handle.flush()
                    metadata["current"] = {
                        "row": [n, u],
                        "stage": "towers",
                        "positive_towers": positive_count,
                    }
                    _checkpoint(metadata, summary_path, checkpoint_path)
                now = time.time()
                if now - last_heartbeat >= heartbeat_seconds:
                    bridge_handle.flush()
                    if out is not None:
                        print(
                            f"[heartbeat] row=({n},{u}) legal={legal_count} positive={positive_count}",
                            file=out,
                            flush=True,
                        )
                    last_heartbeat = now
            expected = math.comb(n, u) // n
            if legal_count != expected:
                raise ArithmeticError("legal population disagrees with rational-Catalan count")
            bridge_handle.flush()
            for depth in range(1, maximum_height + 1):
                eligible_records = [
                    record
                    for record in records
                    if int(record["height"]) >= depth and int(record["real_first_hit_survivor"])
                ]
                previous = sum(int(record["dyadic_survival_depth"]) >= depth - 1 for record in eligible_records)
                survivors = sum(int(record["dyadic_survival_depth"]) >= depth for record in eligible_records)
                codes = depth_codes[depth]
                depth_writer.writerow(
                    {
                        "n": n,
                        "u": u,
                        "z": z,
                        "denominator": denominator,
                        "depth": depth,
                        "eligible_positive_bridges": sum(int(record["height"]) >= depth for record in records),
                        "real_first_hit_eligible": len(eligible_records),
                        "previous_depth_survivors_on_current_domain": previous,
                        "dyadic_survivors": survivors,
                        "transition_ratio": f"{survivors / previous if previous else 0.0:.17g}",
                        "distinct_suffix_codes": len(codes),
                        "code_merges": survivors - len(codes),
                        "distinct_code_transitions": len(depth_transitions[depth]),
                    }
                )
            depth_handle.flush()
            nonterminal = [record for record in records if not int(record["terminal_hit"])]
            ranked = sorted(
                records,
                key=lambda record: (
                    -float(record["dyadic_survival_fraction"]),
                    -int(record["dyadic_survival_depth"]),
                    int(record["terminal_residual_rank"]),
                    str(record["bridge"]),
                ),
            )[:16]
            for rank_index, record in enumerate(ranked, start=1):
                event_handle.write(json.dumps({"event": "long_survivor", "rank": rank_index, **record}) + "\n")
            event_handle.flush()
            maximum_nonterminal_fraction = max(
                (float(record["dyadic_survival_fraction"]) for record in nonterminal),
                default=0.0,
            )
            row_writer.writerow(
                {
                    "n": n,
                    "u": u,
                    "z": z,
                    "denominator": denominator,
                    "legal_bridges": legal_count,
                    "positive_height_bridges": positive_count,
                    "maximum_height": maximum_height,
                    "real_first_hit_survivors": real_count,
                    "terminal_hits": terminal_count,
                    "maximum_dyadic_survival_depth": max(
                        (int(record["dyadic_survival_depth"]) for record in records), default=0
                    ),
                    "maximum_nonterminal_survival_fraction": f"{maximum_nonterminal_fraction:.17g}",
                    "terminal_residual_rank_histogram": _counter_json(rank_counts),
                    "height_histogram": _counter_json(height_counts),
                }
            )
            row_handle.flush()
            metadata["completed_rows"] = int(metadata["completed_rows"]) + 1
            metadata["current"] = {"row": [n, u], "stage": "complete"}
            _checkpoint(metadata, summary_path, checkpoint_path)
            if out is not None:
                print(
                    f"[progress] row=({n},{u}) complete legal={legal_count} positive={positive_count} "
                    f"real={real_count} terminal={terminal_count} elapsed={time.time() - started:.2f}s",
                    file=out,
                    flush=True,
                )
    metadata["status"] = "complete"
    metadata["current"] = None
    metadata["elapsed_seconds"] = time.time() - float(metadata["started_unix"])
    _checkpoint(metadata, summary_path, checkpoint_path)
    if out is not None:
        print(
            f"[complete] rows={metadata['completed_rows']} towers={metadata['positive_towers']} "
            f"terminal={metadata['terminal_hits']}",
            file=out,
            flush=True,
        )
    return metadata


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rows", nargs="+", type=parse_row, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    parser.add_argument("--checkpoint-every", type=int, default=100)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    parser.add_argument("--command", required=True)
    return parser


def main() -> None:
    args = _parser().parse_args()
    run_probe(
        rows=args.rows,
        output_prefix=args.output_prefix,
        heartbeat_seconds=args.heartbeat_seconds,
        checkpoint_every=args.checkpoint_every,
        session_name=args.session_name,
        log_path=args.log_path,
        command=args.command,
        out=sys.stdout,
    )


if __name__ == "__main__":
    main()
