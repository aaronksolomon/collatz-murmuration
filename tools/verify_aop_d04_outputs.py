#!/usr/bin/env python3
"""Independently verify the AOP Direction-04 cascade output artifacts."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
import time
from dataclasses import asdict, dataclass
from decimal import ROUND_CEILING, Decimal, localcontext
from fractions import Fraction
from pathlib import Path
from typing import Iterator

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.verify_aop_dir02 import (  # noqa: E402
    PRECISION,
    State,
    certified_assignment,
    demand,
    demand_log,
)


@dataclass
class Totals:
    first_hit_records: int = 0
    profile_records: int = 0
    near_window_records: int = 0
    full_window_records: int = 0
    failures: int = 0


class Progress:
    def __init__(self, checkpoint: Path, totals: Totals, heartbeat_seconds: float) -> None:
        self.checkpoint = checkpoint
        self.totals = totals
        self.heartbeat_seconds = heartbeat_seconds
        self.last = 0.0

    def update(self, phase: str, current: dict[str, object], *, force: bool = False) -> None:
        now = time.monotonic()
        if not force and now - self.last < self.heartbeat_seconds:
            return
        replace_json(
            self.checkpoint,
            {
                "status": "running",
                "phase": phase,
                "current": current,
                "totals": asdict(self.totals),
                "updated_unix": time.time(),
            },
        )
        print(f"[verify] phase={phase} current={json.dumps(current, sort_keys=True)}", flush=True)
        self.last = now


def replace_json(path: Path, payload: object) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def fraction_text(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def decimal_log(value: Fraction) -> Decimal:
    with localcontext() as context:
        context.prec = PRECISION
        return Decimal(value.numerator).ln() - Decimal(value.denominator).ln()


def assert_decimal(stored: str, expected: Decimal, tolerance: Decimal = Decimal("1e-45")) -> None:
    if abs(Decimal(stored) - expected) > tolerance:
        raise AssertionError(f"decimal mismatch: {stored} != {expected}")


def crt_pair(residue_a: int, modulus_a: int, residue_b: int, modulus_b: int) -> tuple[int, int]:
    multiplier = ((residue_b - residue_a) * pow(modulus_a, -1, modulus_b)) % modulus_b
    modulus = modulus_a * modulus_b
    return (residue_a + modulus_a * multiplier) % modulus, modulus


def adjacent_cylinder(previous_odd: int, odd: int) -> tuple[int, int]:
    modulus_three = 3**previous_odd
    residue_three = -pow(2, -1, modulus_three)
    modulus_two = 1 << (odd + 2)
    residue_two = (1 << odd) * pow(3**odd, -1, modulus_two) * 3 - 1
    return crt_pair(residue_three, modulus_three, residue_two, modulus_two)


def first_at_least(residue: int, modulus: int, floor: int) -> int:
    return residue + max(0, (floor - residue + modulus - 1) // modulus) * modulus


def excursion(value: int, odd_length: int) -> int:
    numerator = 3**odd_length * value + 3**odd_length - 2**odd_length
    denominator = 1 << (odd_length + 1)
    quotient, remainder = divmod(numerator, denominator)
    if remainder:
        raise AssertionError("nonintegral declared excursion")
    return quotient


def accepted(word: tuple[int, ...], index: int, value: int, radius: int, x_min: int = 174) -> bool:
    current = value
    rank = len(word)
    for step in range(1, radius):
        previous = (index + step - 1) % rank
        following = (index + step) % rank
        current = excursion(current, word[previous])
        residue, modulus = adjacent_cylinder(word[previous], word[following])
        if current < x_min or current % modulus != residue:
            return False
    return True


def window_states(
    word: tuple[int, ...], radius: int, scan_cap: int = 2_000_000
) -> tuple[tuple[State, ...], tuple[int, ...]]:
    rank = len(word)
    states = []
    scans_by_state = []
    for index, odd_length in enumerate(word):
        residue, modulus = adjacent_cylinder(word[index - 1], odd_length)
        value = first_at_least(residue, modulus, 174)
        candidates = []
        scans = 0
        while len(candidates) < rank and scans < scan_cap:
            if accepted(word, index, value, radius):
                candidates.append(value)
            value += modulus
            scans += 1
        if len(candidates) != rank:
            raise AssertionError(f"unexpected scan cap at state {index}")
        states.append(State(odd_length, tuple(candidates)))
        scans_by_state.append(scans)
    return tuple(states), tuple(scans_by_state)


def raw_factor(odd_length: int, x_min: int) -> Fraction:
    power_three = 3**odd_length
    return Fraction((x_min + 1) * power_three - 2**odd_length, x_min * power_three)


def balanced_profile(total: int, rank: int) -> tuple[tuple[int, int], ...]:
    lower, upper_count = divmod(total, rank)
    answer = []
    if rank - upper_count:
        answer.append((lower, rank - upper_count))
    if upper_count:
        answer.append((lower + 1, upper_count))
    return tuple(answer)


def same_face_profile(u: int, z: int) -> tuple[tuple[int, int], ...]:
    answer = [(1, 2 * z - u + 1)]
    if u - z - 2:
        answer.append((2, u - z - 2))
    answer.append((3, 1))
    return tuple(answer)


def profile_product(profile: tuple[tuple[int, int], ...], x_min: int) -> Fraction:
    answer = Fraction(1)
    for odd_length, count in profile:
        answer *= raw_factor(odd_length, x_min) ** count
    return answer


def decimal_ceiling(value: Decimal) -> int:
    return int(value.to_integral_value(rounding=ROUND_CEILING))


def scale_panel(u: int, z: int) -> tuple[int, ...]:
    with localcontext() as context:
        context.prec = PRECISION
        log_two = Decimal(2).ln()
        lambda_three = Decimal(3).ln() / log_two
        epsilon = Decimal(u + z) - Decimal(u) * lambda_three
        theta_return = Decimal(1) / (Decimal(6) * log_two * log_two)
        theta_pair = (lambda_three + 1) / (Decimal(9) * log_two)
        values = {
            1,
            6 * u,
            max(1, decimal_ceiling(theta_return * Decimal(u) / epsilon)),
            max(1, decimal_ceiling(theta_pair * Decimal(u) / epsilon)),
        }
    return tuple(sorted(values))


def expected_profile_domain(u_max: int = 250) -> Iterator[tuple[int, int, int]]:
    for u in range(8, u_max + 1):
        for z in range(1, u - 1):
            if math.gcd(u, z) == 1 and (1 << (u + z)) > 3**u:
                for x_min in scale_panel(u, z):
                    yield u, z, x_min


def verify_first_hit(source: Path, output: Path, totals: Totals, progress: Progress) -> None:
    with (
        source.open(newline="", encoding="utf-8") as source_handle,
        output.open(newline="", encoding="utf-8") as output_handle,
    ):
        source_rows = csv.DictReader(source_handle)
        output_rows = csv.DictReader(output_handle)
        for ordinal, (original, stored) in enumerate(zip(source_rows, output_rows, strict=True), start=1):
            prefix_length = int(original["N"])
            odd_count = int(original["K"])
            determinant = int(original["D_K"])
            lift = int(original["lift"])
            x_max = Fraction(int(original["rho"]) - (1 << prefix_length) * lift, determinant)
            q_x = (x_max - 1) // (1 << prefix_length)
            q_completion = (Fraction(original["completion_bound"]) - lift) // determinant
            two_epsilon = Fraction(1 << prefix_length, 3**odd_count)
            residual = (
                Fraction(original["mechanical_envelope"])
                - Fraction(original["mechanical_defect"])
                - (two_epsilon - 1) * x_max
                - two_epsilon * lift
            )
            assert int(stored["source_ordinal"]) == ordinal
            assert Fraction(int(stored["x_max_numerator"]), int(stored["x_max_denominator"])) == x_max
            assert int(stored["q_x"]) == q_x
            if original["branch"] == "strict_K_lt_u":
                assert int(stored["q_completion"]) == q_completion
                assert int(stored["q_max"]) == min(q_x, q_completion)
            assert Fraction(stored["budget_residual"]) == residual == 0
            totals.first_hit_records += 1
            progress.update("A", {"ordinal": ordinal})


def verify_profiles(output: Path, totals: Totals, progress: Progress) -> None:
    with output.open(newline="", encoding="utf-8") as handle:
        rows = csv.DictReader(handle)
        for ordinal, ((u, z, x_min), stored) in enumerate(zip(expected_profile_domain(), rows, strict=True), start=1):
            assert (int(stored["u"]), int(stored["z"]), int(stored["x_min"])) == (u, z, x_min)
            optimizer_profile = balanced_profile(u, z)
            runner_profile = same_face_profile(u, z)
            optimizer_product = profile_product(optimizer_profile, x_min)
            runner_product = profile_product(runner_profile, x_min)
            cross_rank, cross_profile, cross_product = max(
                (
                    (rank, balanced_profile(u, rank), profile_product(balanced_profile(u, rank), x_min))
                    for rank in range(1, z)
                ),
                key=lambda item: item[2],
            )
            assert tuple(tuple(value) for value in json.loads(stored["optimizer_profile"])) == optimizer_profile
            assert tuple(tuple(value) for value in json.loads(stored["same_face_profile"])) == runner_profile
            assert Fraction(stored["optimizer_product"]) == optimizer_product
            assert Fraction(stored["same_face_product"]) == runner_product
            assert int(stored["cross_face_rank"]) == cross_rank
            assert tuple(tuple(value) for value in json.loads(stored["cross_face_profile"])) == cross_profile
            assert Fraction(stored["cross_face_product"]) == cross_product
            assert runner_product >= cross_product
            same_gap = decimal_log(optimizer_product / runner_product)
            cross_gap = decimal_log(optimizer_product / cross_product)
            assert_decimal(stored["same_face_log_gap"], same_gap)
            assert_decimal(stored["cross_face_log_gap"], cross_gap)
            assert_decimal(stored["cross_to_same_gap_ratio"], cross_gap / same_gap)
            totals.profile_records += 1
            progress.update("B", {"ordinal": ordinal, "u": u, "z": z, "x_min": x_min})


def source_rows(path: Path) -> dict[int, dict[str, str]]:
    answer = {}
    with path.open(newline="", encoding="utf-8") as handle:
        for ordinal, row in enumerate(csv.DictReader(handle), start=1):
            if row["phase"] == "joint" and (row["u"], row["z"], row["x_min"]) == ("29", "17", "174"):
                answer[ordinal] = row
    return answer


def verify_windows(
    source: Path,
    output: Path,
    totals: Totals,
    progress: Progress,
    counter_name: str,
) -> None:
    originals = source_rows(source)
    required = demand(29, 17)
    required_log = demand_log(29, 17)
    seen = set()
    with output.open(newline="", encoding="utf-8") as handle:
        for position, stored in enumerate(csv.DictReader(handle), start=1):
            ordinal = int(stored["source_ordinal"])
            radius = int(stored["radius"])
            original = originals[ordinal]
            word = tuple(json.loads(original["odd_lengths"]))
            assert stored["odd_lengths"] == original["odd_lengths"]
            states, scans = window_states(word, radius)
            chosen, assignment, upper = certified_assignment(states)
            margin = decimal_log(chosen) - required_log
            upper_margin = upper - required_log
            classification = "certified_survivor" if chosen >= required else "certified_exclusion"
            if chosen < required and upper_margin >= 0:
                classification = "assignment_unresolved"
            assert stored["classification"] == classification
            assert int(stored["max_state_scans"]) == max(scans)
            assert int(stored["total_state_scans"]) == sum(scans)
            assert Fraction(stored["feasible_product"]) == chosen
            assert_decimal(stored["feasible_margin"], margin)
            assert_decimal(stored["certified_upper_margin"], upper_margin)
            fingerprint = hashlib.sha256(json.dumps(assignment, separators=(",", ":")).encode()).hexdigest()
            assert stored["assignment_sha256"] == fingerprint
            assert not json.loads(stored["exhausted_indices"])
            assert (ordinal, radius) not in seen
            seen.add((ordinal, radius))
            setattr(totals, counter_name, getattr(totals, counter_name) + 1)
            progress.update(counter_name, {"position": position, "source_ordinal": ordinal, "radius": radius})


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first-hit-source", type=Path, required=True)
    parser.add_argument("--transition-source", type=Path, required=True)
    parser.add_argument("--cascade-dir", type=Path, required=True)
    parser.add_argument("--full-dir", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--heartbeat-seconds", type=float, default=2.0)
    return parser.parse_args(argv)


def run(args: argparse.Namespace) -> Totals:
    args.output_dir.mkdir(parents=True, exist_ok=True)
    checkpoint = args.output_dir / "checkpoint.json"
    totals = Totals()
    progress = Progress(checkpoint, totals, args.heartbeat_seconds)
    progress.update("startup", {}, force=True)
    try:
        verify_first_hit(args.first_hit_source, args.cascade_dir / "first-hit-replay.csv", totals, progress)
        verify_profiles(args.cascade_dir / "profile-band.csv", totals, progress)
        verify_windows(
            args.transition_source,
            args.cascade_dir / "window-band.csv",
            totals,
            progress,
            "near_window_records",
        )
        verify_windows(
            args.transition_source,
            args.full_dir / "window-band.csv",
            totals,
            progress,
            "full_window_records",
        )
    except BaseException as error:
        totals.failures += 1
        replace_json(
            checkpoint,
            {"status": "failed", "error": repr(error), "totals": asdict(totals), "updated_unix": time.time()},
        )
        raise
    replace_json(
        checkpoint,
        {"status": "completed", "totals": asdict(totals), "updated_unix": time.time()},
    )
    print(f"[verified] totals={json.dumps(asdict(totals), sort_keys=True)}", flush=True)
    return totals


def main(argv: list[str] | None = None) -> int:
    run(parse_args(argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
