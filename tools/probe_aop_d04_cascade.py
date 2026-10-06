#!/usr/bin/env python3
"""Run the finite adversarial AOP Direction-04 compute cascade.

Gate A replays the frozen first-hit shell through the exact AOP-R28 lattice.
Gate B compares all fixed-rank balanced raw envelopes on a finite row panel.
Gate C applies adaptive exact excursion windows to a frozen near-margin band.

This is a finite relaxation audit, not a cycle search or theorem prover.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
import time
from dataclasses import asdict, dataclass, field
from decimal import ROUND_CEILING, Decimal, localcontext
from fractions import Fraction
from pathlib import Path
from typing import Callable, Iterable, Iterator

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.verify_aop_dir02 import (  # noqa: E402
    PRECISION,
    State,
    adjacent_cylinder,
    certified_assignment,
    demand,
    demand_log,
    first_at_least,
)

FIRST_HIT_FIELDS = (
    "source_ordinal",
    "phase",
    "row_mode",
    "n",
    "u",
    "K",
    "N",
    "branch",
    "shell",
    "x_max_numerator",
    "x_max_denominator",
    "x_max_integral",
    "x_max_positive",
    "x_max_above_verified_basin",
    "q_x",
    "q_completion",
    "q_max",
    "viable_completed_q",
    "budget_residual",
)

PROFILE_FIELDS = (
    "u",
    "z",
    "epsilon",
    "x_min",
    "scale_labels",
    "optimizer_profile",
    "optimizer_product",
    "same_face_profile",
    "same_face_product",
    "cross_face_rank",
    "cross_face_profile",
    "cross_face_product",
    "global_runner_up",
    "global_runner_up_product",
    "same_face_log_gap",
    "cross_face_log_gap",
    "cross_to_same_gap_ratio",
    "small_partition_audit",
)

WINDOW_FIELDS = (
    "source_ordinal",
    "odd_multiplicities",
    "odd_lengths",
    "source_feasible_margin",
    "source_certified_upper_margin",
    "radius",
    "classification",
    "candidate_union_size",
    "max_state_scans",
    "total_state_scans",
    "feasible_product",
    "feasible_margin",
    "certified_upper_margin",
    "assignment_sha256",
    "exhausted_indices",
)


@dataclass
class Totals:
    first_hit_records: int = 0
    first_hit_integrality_failures: int = 0
    first_hit_budget_failures: int = 0
    first_hit_x_positive: int = 0
    first_hit_x_above_verified_basin: int = 0
    first_hit_q_x_nonnegative: int = 0
    first_hit_q_completion_nonnegative: int = 0
    first_hit_viable_completed_q: int = 0
    profile_rows: int = 0
    profile_scales: int = 0
    profile_cross_face_counterexamples: int = 0
    profile_small_partition_audits: int = 0
    profile_min_gap_ratio: str | None = None
    profile_min_gap_witness: str | None = None
    window_source_records: int = 0
    window_selected_records: int = 0
    window_records: int = 0
    window_exclusions: int = 0
    window_survivors: int = 0
    window_unresolved: int = 0
    window_max_radius: int = 0
    gate_status: dict[str, str] = field(default_factory=dict)


@dataclass(frozen=True)
class FirstHitDiagnostic:
    x_max: Fraction
    q_x: int
    q_completion: int
    q_max: int | None
    budget_residual: Fraction


@dataclass(frozen=True)
class WindowBuild:
    states: tuple[State, ...] | None
    scans: tuple[int, ...]
    exhausted: tuple[int, ...]


class Reporter:
    """Emit frequent progress and durable replace-safe checkpoints."""

    def __init__(self, checkpoint: Path, totals: Totals, heartbeat_seconds: float) -> None:
        self.checkpoint = checkpoint
        self.totals = totals
        self.heartbeat_seconds = heartbeat_seconds
        self.last_heartbeat = 0.0

    def emit(self, gate: str, current: dict[str, object], *, force: bool = False) -> None:
        now = time.monotonic()
        if not force and now - self.last_heartbeat < self.heartbeat_seconds:
            return
        payload = {
            "status": "running",
            "gate": gate,
            "current": current,
            "totals": asdict(self.totals),
            "updated_unix": time.time(),
        }
        replace_json(self.checkpoint, payload)
        print(f"[heartbeat] gate={gate} current={json.dumps(current, sort_keys=True)}", flush=True)
        self.last_heartbeat = now


def fraction_text(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def parse_fraction(value: str) -> Fraction:
    return Fraction(value)


def decimal_log(value: Fraction) -> Decimal:
    if value <= 0:
        raise ValueError("logarithm requires a positive fraction")
    with localcontext() as context:
        context.prec = PRECISION
        return Decimal(value.numerator).ln() - Decimal(value.denominator).ln()


def decimal_text(value: Decimal) -> str:
    return f"{value:.50E}"


def decimal_ceiling(value: Decimal) -> int:
    return int(value.to_integral_value(rounding=ROUND_CEILING))


def replace_json(path: Path, payload: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def replace_text(path: Path, content: str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(content, encoding="utf-8")
    temporary.replace(path)


def first_hit_diagnostic(row: dict[str, str]) -> FirstHitDiagnostic:
    rho = int(row["rho"])
    determinant = int(row["D_K"])
    lift = int(row["lift"])
    prefix_length = int(row["N"])
    x_max = Fraction(rho - (1 << prefix_length) * lift, determinant)
    q_x = (x_max - 1) // (1 << prefix_length)
    completion = parse_fraction(row["completion_bound"])
    q_completion = (completion - lift) // determinant
    q_max = min(q_x, q_completion) if row["branch"] == "strict_K_lt_u" else None
    two_epsilon = Fraction(1 << prefix_length, 3 ** int(row["K"]))
    envelope = parse_fraction(row["mechanical_envelope"])
    defect = parse_fraction(row["mechanical_defect"])
    budget_residual = envelope - defect - (two_epsilon - 1) * x_max - two_epsilon * lift
    return FirstHitDiagnostic(x_max, q_x, q_completion, q_max, budget_residual)


def raw_factor(odd_length: int, x_min: int) -> Fraction:
    power_three = 3**odd_length
    return Fraction((x_min + 1) * power_three - 2**odd_length, x_min * power_three)


def balanced_profile(total: int, rank: int) -> tuple[tuple[int, int], ...]:
    lower, upper_count = divmod(total, rank)
    lower_count = rank - upper_count
    values = []
    if lower_count:
        values.append((lower, lower_count))
    if upper_count:
        values.append((lower + 1, upper_count))
    return tuple(values)


def same_face_runner_up(u: int, z: int) -> tuple[tuple[int, int], ...]:
    ones = 2 * z - u
    twos = u - z
    if ones < 0 or twos < 2:
        raise ValueError("same-face runner-up requires the AOP-R33 domain")
    values = []
    if ones + 1:
        values.append((1, ones + 1))
    if twos - 2:
        values.append((2, twos - 2))
    values.append((3, 1))
    return tuple(values)


def profile_product(profile: Iterable[tuple[int, int]], x_min: int) -> Fraction:
    product = Fraction(1)
    for odd_length, count in profile:
        product *= raw_factor(odd_length, x_min) ** count
    return product


def profile_json(profile: Iterable[tuple[int, int]]) -> str:
    return json.dumps(tuple(tuple(value) for value in profile), separators=(",", ":"))


def integer_partitions(total: int, rank: int, minimum: int = 1) -> Iterator[tuple[int, ...]]:
    """Yield nondecreasing partitions of ``total`` into ``rank`` positives."""
    if rank == 1:
        if total >= minimum:
            yield (total,)
        return
    maximum = total // rank
    for first in range(minimum, maximum + 1):
        for tail in integer_partitions(total - first, rank - 1, first):
            yield (first, *tail)


def lengths_product(lengths: Iterable[int], x_min: int) -> Fraction:
    product = Fraction(1)
    for odd_length in lengths:
        product *= raw_factor(odd_length, x_min)
    return product


def audit_small_profile_classifier(u: int, z: int, x_min: int, expected: Fraction) -> bool:
    optimizer = tuple(sorted((1,) * (2 * z - u) + (2,) * (u - z)))
    best: Fraction | None = None
    for rank in range(1, z + 1):
        for partition in integer_partitions(u, rank):
            if partition == optimizer:
                continue
            value = lengths_product(partition, x_min)
            if best is None or value > best:
                best = value
    return best == expected


def scale_panel(u: int, z: int) -> tuple[Decimal, tuple[tuple[int, tuple[str, ...]], ...]]:
    with localcontext() as context:
        context.prec = PRECISION
        log_two = Decimal(2).ln()
        lambda_three = Decimal(3).ln() / log_two
        epsilon = Decimal(u + z) - Decimal(u) * lambda_three
        if epsilon <= 0:
            raise ValueError("scale panel requires a positive determinant row")
        theta_return = Decimal(1) / (Decimal(6) * log_two * log_two)
        theta_pair = (lambda_three + 1) / (Decimal(9) * log_two)
        labelled = (
            (1, "unit"),
            (6 * u, "six_u"),
            (max(1, decimal_ceiling(theta_return * Decimal(u) / epsilon)), "return"),
            (max(1, decimal_ceiling(theta_pair * Decimal(u) / epsilon)), "pair"),
        )
    grouped: dict[int, list[str]] = {}
    for value, label in labelled:
        grouped.setdefault(value, []).append(label)
    return epsilon, tuple((value, tuple(labels)) for value, labels in sorted(grouped.items()))


def excursion(value: int, odd_length: int) -> int:
    numerator = 3**odd_length * value + 3**odd_length - 2**odd_length
    denominator = 1 << (odd_length + 1)
    quotient, remainder = divmod(numerator, denominator)
    if remainder:
        raise ValueError("candidate does not realize the declared unit-even excursion")
    return quotient


def window_accepts(word: tuple[int, ...], index: int, value: int, x_min: int, radius: int) -> bool:
    current = value
    rank = len(word)
    for step in range(1, radius):
        previous_index = (index + step - 1) % rank
        next_index = (index + step) % rank
        current = excursion(current, word[previous_index])
        residue, modulus = adjacent_cylinder(word[previous_index], 1, word[next_index], 1)
        if current < x_min or current % modulus != residue:
            return False
    return True


def build_window_states(
    word: tuple[int, ...],
    x_min: int,
    radius: int,
    scan_cap: int,
    progress: Callable[[dict[str, object]], None] | None = None,
) -> WindowBuild:
    rank = len(word)
    states: list[State] = []
    scan_counts: list[int] = []
    exhausted: list[int] = []
    for index, odd_length in enumerate(word):
        residue, modulus = adjacent_cylinder(word[index - 1], 1, odd_length, 1)
        value = first_at_least(residue, modulus, x_min)
        candidates: list[int] = []
        scans = 0
        while len(candidates) < rank and scans < scan_cap:
            if window_accepts(word, index, value, x_min, radius):
                candidates.append(value)
            value += modulus
            scans += 1
            if progress is not None and scans % 100_000 == 0:
                progress({"radius": radius, "state_index": index, "state_scans": scans})
        scan_counts.append(scans)
        if len(candidates) < rank:
            exhausted.append(index)
        else:
            states.append(State(odd_length, tuple(candidates)))
    return WindowBuild(tuple(states) if not exhausted else None, tuple(scan_counts), tuple(exhausted))


def assignment_sha256(values: tuple[int, ...]) -> str:
    payload = json.dumps(values, separators=(",", ":")).encode()
    return hashlib.sha256(payload).hexdigest()


def select_near_margin_rows(path: Path, near_margin: Decimal) -> tuple[int, list[tuple[int, dict[str, str]]]]:
    source: list[tuple[int, dict[str, str]]] = []
    with path.open(newline="", encoding="utf-8") as handle:
        for ordinal, row in enumerate(csv.DictReader(handle), start=1):
            if row["phase"] == "joint" and int(row["u"]) == 29 and int(row["z"]) == 17 and int(row["x_min"]) == 174:
                source.append((ordinal, row))
    if not source:
        raise ValueError("transition source has no declared joint rows")
    best = max(Decimal(row["feasible_margin"]) for _, row in source)
    threshold = best - near_margin
    selected = [(ordinal, row) for ordinal, row in source if Decimal(row["certified_upper_margin"]) >= threshold]
    selected.sort(key=lambda item: (-Decimal(item[1]["certified_upper_margin"]), item[0]))
    return len(source), selected


def run_gate_a(
    source: Path,
    output: Path,
    totals: Totals,
    reporter: Reporter,
) -> bool:
    with (
        source.open(newline="", encoding="utf-8") as input_handle,
        output.open("w", newline="", encoding="utf-8") as output_handle,
    ):
        writer = csv.DictWriter(output_handle, fieldnames=FIRST_HIT_FIELDS)
        writer.writeheader()
        for ordinal, row in enumerate(csv.DictReader(input_handle), start=1):
            diagnostic = first_hit_diagnostic(row)
            integral = diagnostic.x_max.denominator == 1
            budget_ok = diagnostic.budget_residual == 0
            viable = diagnostic.q_max is not None and diagnostic.q_max >= 0
            totals.first_hit_records += 1
            totals.first_hit_integrality_failures += not integral
            totals.first_hit_budget_failures += not budget_ok
            totals.first_hit_x_positive += diagnostic.x_max > 0
            totals.first_hit_x_above_verified_basin += diagnostic.x_max > 2**71
            totals.first_hit_q_x_nonnegative += diagnostic.q_x >= 0
            if row["branch"] == "strict_K_lt_u":
                totals.first_hit_q_completion_nonnegative += diagnostic.q_completion >= 0
                totals.first_hit_viable_completed_q += viable
            writer.writerow(
                {
                    "source_ordinal": ordinal,
                    "phase": row["phase"],
                    "row_mode": row["row_mode"],
                    "n": row["n"],
                    "u": row["u"],
                    "K": row["K"],
                    "N": row["N"],
                    "branch": row["branch"],
                    "shell": row["shell"],
                    "x_max_numerator": diagnostic.x_max.numerator,
                    "x_max_denominator": diagnostic.x_max.denominator,
                    "x_max_integral": int(integral),
                    "x_max_positive": int(diagnostic.x_max > 0),
                    "x_max_above_verified_basin": int(diagnostic.x_max > 2**71),
                    "q_x": diagnostic.q_x,
                    "q_completion": diagnostic.q_completion if row["branch"] == "strict_K_lt_u" else "",
                    "q_max": diagnostic.q_max if diagnostic.q_max is not None else "",
                    "viable_completed_q": int(viable),
                    "budget_residual": fraction_text(diagnostic.budget_residual),
                }
            )
            if ordinal % 100 == 0:
                output_handle.flush()
            reporter.emit("A", {"source_ordinal": ordinal})
    if totals.first_hit_integrality_failures or totals.first_hit_budget_failures:
        raise RuntimeError("Gate A exact lattice audit failed")
    failed_fast = totals.first_hit_viable_completed_q > 0
    totals.gate_status["A"] = "viable_q_witnesses" if failed_fast else "no_viable_q_in_frozen_shell"
    reporter.emit("A", {"source_ordinal": totals.first_hit_records, "complete": True}, force=True)
    return failed_fast


def run_gate_b(output: Path, totals: Totals, reporter: Reporter, u_max: int) -> bool:  # noqa: C901
    counterexample = False
    with output.open("w", newline="", encoding="utf-8") as output_handle:
        writer = csv.DictWriter(output_handle, fieldnames=PROFILE_FIELDS)
        writer.writeheader()
        for u in range(8, u_max + 1):
            for z in range(1, u - 1):
                if math.gcd(u, z) != 1 or (1 << (u + z)) <= 3**u:
                    continue
                totals.profile_rows += 1
                epsilon, scales = scale_panel(u, z)
                optimizer_profile = balanced_profile(u, z)
                same_profile = same_face_runner_up(u, z)
                for x_min, labels in scales:
                    totals.profile_scales += 1
                    optimizer_product = profile_product(optimizer_profile, x_min)
                    same_product = profile_product(same_profile, x_min)
                    cross_rank, cross_profile, cross_product = max(
                        (
                            (rank, balanced_profile(u, rank), profile_product(balanced_profile(u, rank), x_min))
                            for rank in range(1, z)
                        ),
                        key=lambda item: item[2],
                    )
                    if optimizer_product <= max(same_product, cross_product):
                        raise RuntimeError(f"raw optimizer failure at u={u}, z={z}, X={x_min}")
                    global_kind = "same_face" if same_product >= cross_product else "cross_face"
                    global_product = max(same_product, cross_product)
                    same_gap = decimal_log(optimizer_product / same_product)
                    cross_gap = decimal_log(optimizer_product / cross_product)
                    ratio = cross_gap / same_gap
                    expected = global_product
                    small_audit = "not_run"
                    if u <= 18:
                        if not audit_small_profile_classifier(u, z, x_min, expected):
                            raise RuntimeError(f"small partition audit failed at u={u}, z={z}, X={x_min}")
                        totals.profile_small_partition_audits += 1
                        small_audit = "passed"
                    witness = json.dumps({"u": u, "z": z, "x_min": x_min, "cross_rank": cross_rank}, sort_keys=True)
                    if totals.profile_min_gap_ratio is None or ratio < Decimal(totals.profile_min_gap_ratio):
                        totals.profile_min_gap_ratio = decimal_text(ratio)
                        totals.profile_min_gap_witness = witness
                    if global_kind == "cross_face":
                        totals.profile_cross_face_counterexamples += 1
                        counterexample = True
                    writer.writerow(
                        {
                            "u": u,
                            "z": z,
                            "epsilon": decimal_text(epsilon),
                            "x_min": x_min,
                            "scale_labels": "+".join(labels),
                            "optimizer_profile": profile_json(optimizer_profile),
                            "optimizer_product": fraction_text(optimizer_product),
                            "same_face_profile": profile_json(same_profile),
                            "same_face_product": fraction_text(same_product),
                            "cross_face_rank": cross_rank,
                            "cross_face_profile": profile_json(cross_profile),
                            "cross_face_product": fraction_text(cross_product),
                            "global_runner_up": global_kind,
                            "global_runner_up_product": fraction_text(global_product),
                            "same_face_log_gap": decimal_text(same_gap),
                            "cross_face_log_gap": decimal_text(cross_gap),
                            "cross_to_same_gap_ratio": decimal_text(ratio),
                            "small_partition_audit": small_audit,
                        }
                    )
                    if totals.profile_scales % 100 == 0:
                        output_handle.flush()
                    reporter.emit("B", {"u": u, "z": z, "x_min": x_min})
                    if counterexample:
                        break
                if counterexample:
                    break
            if counterexample:
                break
    totals.gate_status["B"] = "cross_face_counterexample" if counterexample else "same_face_runner_up_on_panel"
    reporter.emit("B", {"profile_scales": totals.profile_scales, "complete": True}, force=True)
    return counterexample


def run_gate_c(
    source: Path,
    output: Path,
    totals: Totals,
    reporter: Reporter,
    near_margin: Decimal,
    max_radius: int,
    scan_cap: int,
) -> None:
    totals.window_source_records, selected = select_near_margin_rows(source, near_margin)
    totals.window_selected_records = len(selected)
    active = selected
    required = demand(29, 17)
    required_log = demand_log(29, 17)
    with output.open("w", newline="", encoding="utf-8") as output_handle:
        writer = csv.DictWriter(output_handle, fieldnames=WINDOW_FIELDS)
        writer.writeheader()
        for radius in range(2, max_radius + 1):
            next_active: list[tuple[int, dict[str, str]]] = []
            for position, (ordinal, row) in enumerate(active, start=1):
                word = tuple(int(value) for value in json.loads(row["odd_lengths"]))

                def progress(current: dict[str, object]) -> None:
                    reporter.emit("C", {"source_ordinal": ordinal, **current})

                build = build_window_states(word, 174, radius, scan_cap, progress)
                classification: str
                feasible_product: Fraction | None = None
                feasible_margin: Decimal | None = None
                certified_margin: Decimal | None = None
                fingerprint = ""
                if build.states is None:
                    classification = "scan_cap_unresolved"
                    totals.window_unresolved += 1
                    next_active.append((ordinal, row))
                else:
                    chosen, assignment, certified_upper = certified_assignment(build.states)
                    feasible_product = chosen
                    feasible_margin = decimal_log(chosen) - required_log
                    certified_margin = certified_upper - required_log
                    fingerprint = assignment_sha256(assignment)
                    if chosen >= required:
                        classification = "certified_survivor"
                        totals.window_survivors += 1
                        next_active.append((ordinal, row))
                    elif certified_margin < 0:
                        classification = "certified_exclusion"
                        totals.window_exclusions += 1
                    else:
                        classification = "assignment_unresolved"
                        totals.window_unresolved += 1
                        next_active.append((ordinal, row))
                totals.window_records += 1
                totals.window_max_radius = max(totals.window_max_radius, radius)
                union_size = len({value for state in build.states or () for value in state.candidates})
                writer.writerow(
                    {
                        "source_ordinal": ordinal,
                        "odd_multiplicities": row["odd_multiplicities"],
                        "odd_lengths": row["odd_lengths"],
                        "source_feasible_margin": row["feasible_margin"],
                        "source_certified_upper_margin": row["certified_upper_margin"],
                        "radius": radius,
                        "classification": classification,
                        "candidate_union_size": union_size,
                        "max_state_scans": max(build.scans, default=0),
                        "total_state_scans": sum(build.scans),
                        "feasible_product": fraction_text(feasible_product) if feasible_product else "",
                        "feasible_margin": decimal_text(feasible_margin) if feasible_margin is not None else "",
                        "certified_upper_margin": (
                            decimal_text(certified_margin) if certified_margin is not None else ""
                        ),
                        "assignment_sha256": fingerprint,
                        "exhausted_indices": json.dumps(build.exhausted),
                    }
                )
                output_handle.flush()
                reporter.emit(
                    "C",
                    {
                        "radius": radius,
                        "position": position,
                        "active_records": len(active),
                        "classification": classification,
                    },
                    force=True,
                )
            active = next_active
            if not active:
                break
    if not active:
        totals.gate_status["C"] = f"all_near_margin_records_excluded_by_radius_{totals.window_max_radius}"
    else:
        totals.gate_status["C"] = f"hard_band_at_radius_{totals.window_max_radius}"


def manifest_text(
    status: str,
    output_dir: Path,
    first_hit_source: Path,
    transition_source: Path,
    totals: Totals,
    detail: str = "",
) -> str:
    lines = [
        "# AOP Direction-04 Cascade 01 Operational Manifest",
        "",
        f"Status: {status}",
        "",
        f"- Frozen first-hit source: `{first_hit_source}`",
        f"- Frozen transition source: `{transition_source}`",
        f"- Streaming first-hit records: `{output_dir / 'first-hit-replay.csv'}`",
        f"- Streaming profile records: `{output_dir / 'profile-band.csv'}`",
        f"- Streaming relational-window records: `{output_dir / 'window-band.csv'}`",
        f"- Checkpoint: `{output_dir / 'checkpoint.json'}`",
        f"- Combined stdout/stderr log: `{output_dir / 'cascade.log'}`",
        "- Detached launch: `screen -dmS aop_d04_cascade_01 /bin/zsh "
        "working_data/actual-orbit-packing/d04-cascade-01/run.zsh`",
        "- Status check: `screen -ls | rg aop_d04_cascade_01; tail -n 30 "
        "working_data/actual-orbit-packing/d04-cascade-01/cascade.log`",
        "- Stop/adaptation rules: Direction 04 §13 and `preregistration.md`.",
        "- Scope boundary: finite necessary-condition relaxations only; no cycle existence, "
        "global profile, or asymptotic inference.",
        f"- Current counters: `{json.dumps(asdict(totals), sort_keys=True)}`",
    ]
    if detail:
        lines.append(f"- Detail: {detail}")
    return "\n".join(lines) + "\n"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first-hit-source", type=Path, required=True)
    parser.add_argument("--transition-source", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--u-max", type=int, default=250)
    parser.add_argument("--near-margin", type=Decimal, default=Decimal("0.001"))
    parser.add_argument("--max-radius", type=int, default=4)
    parser.add_argument("--scan-cap", type=int, default=2_000_000)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    return parser.parse_args(argv)


def validate_args(args: argparse.Namespace) -> None:
    if args.u_max < 8:
        raise ValueError("u-max must be at least 8")
    if not 2 <= args.max_radius <= 4:
        raise ValueError("max-radius must lie in [2,4]")
    if args.scan_cap <= 0 or args.heartbeat_seconds <= 0 or args.near_margin < 0:
        raise ValueError("scan cap and heartbeat must be positive; near margin must be nonnegative")
    for source in (args.first_hit_source, args.transition_source):
        if not source.is_file():
            raise FileNotFoundError(source)


def run(args: argparse.Namespace) -> Totals:
    validate_args(args)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    manifest = args.output_dir / "probe-summary.md"
    checkpoint = args.output_dir / "checkpoint.json"
    totals = Totals()
    reporter = Reporter(checkpoint, totals, args.heartbeat_seconds)
    replace_text(
        manifest,
        manifest_text("running", args.output_dir, args.first_hit_source, args.transition_source, totals),
    )
    reporter.emit("startup", {"output_dir": str(args.output_dir)}, force=True)
    try:
        gate_a_failed = run_gate_a(args.first_hit_source, args.output_dir / "first-hit-replay.csv", totals, reporter)
        if gate_a_failed:
            totals.gate_status["B"] = "skipped_after_gate_A_witness"
            totals.gate_status["C"] = "skipped_after_gate_A_witness"
        else:
            run_gate_b(args.output_dir / "profile-band.csv", totals, reporter, args.u_max)
            run_gate_c(
                args.transition_source,
                args.output_dir / "window-band.csv",
                totals,
                reporter,
                args.near_margin,
                args.max_radius,
                args.scan_cap,
            )
    except BaseException as error:
        replace_json(
            checkpoint,
            {
                "status": "failed",
                "error": repr(error),
                "totals": asdict(totals),
                "updated_unix": time.time(),
            },
        )
        replace_text(
            manifest,
            manifest_text(
                "failed", args.output_dir, args.first_hit_source, args.transition_source, totals, repr(error)
            ),
        )
        raise
    replace_json(
        checkpoint,
        {"status": "completed", "totals": asdict(totals), "updated_unix": time.time()},
    )
    replace_text(
        manifest,
        manifest_text("completed", args.output_dir, args.first_hit_source, args.transition_source, totals),
    )
    print(f"[complete] totals={json.dumps(asdict(totals), sort_keys=True)}", flush=True)
    return totals


def main(argv: list[str] | None = None) -> int:
    run(parse_args(argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
