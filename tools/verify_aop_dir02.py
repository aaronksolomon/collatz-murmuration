#!/usr/bin/env python3
"""Independently verify the complete AOP Direction-02 matching round.

The verifier recomputes every B0 row, every exact B1 disposition, and every
survivor witness from the durable CSVs. It also computes actual run-tail
profiles and exhausts the true front-loaded optimizer classes at the two
rank-fixed rows. Core cylinder, assignment, and arithmetic routines are
implemented locally rather than imported from the probes under audit.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import sys
import time
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import combinations
from pathlib import Path
from typing import Iterable, TextIO

PRECISION = 90
WEIGHT_SCALE = 70
# The source probes summed Decimal terms under Python's default 28-digit
# context before formatting them to 40 places. Exact classifications use
# Fraction arithmetic; this tolerance audits the stored diagnostic decimals at
# their actual source precision rather than their display width.
DECIMAL_TOLERANCE = Decimal("1e-27")

VERIFY_FIELDS = (
    "audit",
    "source_ordinal",
    "skeleton_sha256",
    "actual_profile",
    "optimizer_profile",
    "is_optimizer_profile",
    "source_classification",
    "verified_classification",
    "verified",
    "issues",
)

OPTIMIZER_FIELDS = (
    "u",
    "z",
    "x_min",
    "ordinal",
    "odd_lengths",
    "even_lengths",
    "skeleton_sha256",
    "actual_profile",
    "fast_classification",
    "certified_classification",
    "greedy_margin",
    "certified_upper_margin",
    "assignment_sha256",
)


@dataclass(frozen=True)
class State:
    odd_length: int
    candidates: tuple[int, ...]


@dataclass
class Totals:
    source_rows: int = 0
    verified_rows: int = 0
    failed_rows: int = 0
    b0_rows: int = 0
    b1_rows: int = 0
    witness_rows: int = 0
    source_optimizer_rows_u17: int = 0
    source_optimizer_rows_u29: int = 0
    source_optimizer_survivors_u17: int = 0
    source_optimizer_survivors_u29: int = 0
    corrected_optimizer_rows_u17: int = 0
    corrected_optimizer_rows_u29: int = 0
    corrected_optimizer_exclusions_u17: int = 0
    corrected_optimizer_exclusions_u29: int = 0
    corrected_optimizer_survivors_u17: int = 0
    corrected_optimizer_survivors_u29: int = 0
    corrected_optimizer_unresolved_u17: int = 0
    corrected_optimizer_unresolved_u29: int = 0


def crt_pair(residue_a: int, modulus_a: int, residue_b: int, modulus_b: int) -> tuple[int, int]:
    if math.gcd(modulus_a, modulus_b) != 1:
        raise ValueError("CRT moduli must be coprime")
    multiplier = ((residue_b - residue_a) * pow(modulus_a, -1, modulus_b)) % modulus_b
    modulus = modulus_a * modulus_b
    return (residue_a + modulus_a * multiplier) % modulus, modulus


def adjacent_cylinder(previous_odd: int, previous_even: int, odd: int, even: int) -> tuple[int, int]:
    modulus_three = 3**previous_odd
    residue_three = -pow(1 << previous_even, -1, modulus_three)
    modulus_two = 1 << (odd + even + 1)
    residue_two = (1 << odd) * pow(3**odd, -1, modulus_two) * (1 + (1 << even)) - 1
    return crt_pair(residue_three, modulus_three, residue_two, modulus_two)


def first_at_least(residue: int, modulus: int, floor: int) -> int:
    return residue + max(0, (floor - residue + modulus - 1) // modulus) * modulus


def build_states(odd: tuple[int, ...], even: tuple[int, ...], x_min: int) -> tuple[State, ...]:
    rank = len(odd)
    states = []
    for index, odd_length in enumerate(odd):
        residue, modulus = adjacent_cylinder(odd[index - 1], even[index - 1], odd_length, even[index])
        first = first_at_least(residue, modulus, x_min)
        states.append(State(odd_length, tuple(first + offset * modulus for offset in range(rank))))
    return tuple(states)


def multiplier(state: State, value: int) -> Fraction:
    power_three = 3**state.odd_length
    numerator = power_three - 2**state.odd_length
    return Fraction(power_three * value + numerator, power_three * value)


def product(states: tuple[State, ...], assignment: tuple[int, ...]) -> Fraction:
    result = Fraction(1)
    for state, value in zip(states, assignment, strict=True):
        result *= multiplier(state, value)
    return result


def decimal_log(value: Fraction) -> Decimal:
    with localcontext() as context:
        context.prec = PRECISION
        return Decimal(value.numerator).ln() - Decimal(value.denominator).ln()


def demand(u: int, z: int) -> Fraction:
    return Fraction(2 ** (u + z), 3**u)


def demand_log(u: int, z: int) -> Decimal:
    return decimal_log(demand(u, z))


def d1_envelope(u: int, z: int, x_min: int) -> Decimal:
    with localcontext() as context:
        context.prec = PRECISION
        x = Decimal(x_min)
        first = min(u, z)
        value = Decimal(2) / x + (Decimal(1) + Decimal(3 * first) / x).ln() / Decimal(9)
        if z < u:
            value += (Decimal(1) + Decimal(6 * (u - z)) / x).ln() / Decimal(27)
        return value


def greedy_assignment(states: tuple[State, ...], order: tuple[int, ...]) -> tuple[Fraction, tuple[int, ...]]:
    used: set[int] = set()
    assignment = [0] * len(states)
    for index in order:
        value = next(candidate for candidate in states[index].candidates if candidate not in used)
        used.add(value)
        assignment[index] = value
    frozen = tuple(assignment)
    return product(states, frozen), frozen


def greedy_best(states: tuple[State, ...]) -> tuple[Fraction, tuple[int, ...]]:
    indices = tuple(range(len(states)))
    first_products = tuple(multiplier(state, state.candidates[0]) for state in states)
    orders = {
        indices,
        tuple(reversed(indices)),
        tuple(sorted(indices, key=lambda index: states[index].candidates[0])),
        tuple(sorted(indices, key=lambda index: states[index].candidates[0], reverse=True)),
        tuple(sorted(indices, key=lambda index: first_products[index])),
        tuple(sorted(indices, key=lambda index: first_products[index], reverse=True)),
    }
    return max((greedy_assignment(states, order) for order in orders), key=lambda item: item[0])


def fast_disposition(states: tuple[State, ...], u: int, z: int) -> tuple[str, Fraction, tuple[int, ...], Fraction]:
    upper_assignment = tuple(state.candidates[0] for state in states)
    upper = product(states, upper_assignment)
    greedy, assignment = greedy_best(states)
    required = demand(u, z)
    if upper < required:
        classification = "upper_exclusion"
    elif greedy >= required:
        classification = "greedy_survivor"
    else:
        classification = "ambiguous"
    return classification, greedy, assignment, upper


def hungarian_min(cost: list[list[int]]) -> tuple[int, tuple[int, ...]]:  # noqa: C901
    rows = len(cost)
    columns = len(cost[0])
    if rows > columns:
        raise ValueError("Hungarian solver requires rows <= columns")
    u = [0] * (rows + 1)
    v = [0] * (columns + 1)
    p = [0] * (columns + 1)
    way = [0] * (columns + 1)
    for row in range(1, rows + 1):
        p[0] = row
        column_0 = 0
        minimum = [10**200] * (columns + 1)
        used = [False] * (columns + 1)
        while True:
            used[column_0] = True
            row_0 = p[column_0]
            delta = 10**200
            column_1 = 0
            for column in range(1, columns + 1):
                if used[column]:
                    continue
                current = cost[row_0 - 1][column - 1] - u[row_0] - v[column]
                if current < minimum[column]:
                    minimum[column] = current
                    way[column] = column_0
                if minimum[column] < delta:
                    delta = minimum[column]
                    column_1 = column
            for column in range(columns + 1):
                if used[column]:
                    u[p[column]] += delta
                    v[column] -= delta
                else:
                    minimum[column] -= delta
            column_0 = column_1
            if p[column_0] == 0:
                break
        while True:
            column_1 = way[column_0]
            p[column_0] = p[column_1]
            column_0 = column_1
            if column_0 == 0:
                break
    assignment = [-1] * rows
    for column in range(1, columns + 1):
        if p[column]:
            assignment[p[column] - 1] = column - 1
    return -v[0], tuple(assignment)


def certified_assignment(states: tuple[State, ...]) -> tuple[Fraction, tuple[int, ...], Decimal]:
    values = sorted({candidate for state in states for candidate in state.candidates})
    value_index = {value: index for index, value in enumerate(values)}
    scale = Decimal(10) ** WEIGHT_SCALE
    missing = 10**180
    weights: list[list[int | None]] = [[None] * len(values) for _ in states]
    maximum_weight = 0
    for row, state in enumerate(states):
        for value in state.candidates:
            weight = int(decimal_log(multiplier(state, value)) * scale)
            weights[row][value_index[value]] = weight
            maximum_weight = max(maximum_weight, weight)
    cost = [[missing if weight is None else maximum_weight - weight for weight in row] for row in weights]
    _minimum_cost, chosen_columns = hungarian_min(cost)
    assignment = tuple(values[column] for column in chosen_columns)
    if any(assignment[row] not in states[row].candidates for row in range(len(states))):
        raise RuntimeError("Hungarian assignment used a missing edge")
    chosen = product(states, assignment)
    chosen_weight = sum(weights[row][column] or 0 for row, column in enumerate(chosen_columns))
    # Each stored weight is the integer truncation of a 90-digit Decimal log
    # scaled by 10**70. Two units per chosen edge give a directed upper guard
    # even if the rounded Decimal value straddles an integer boundary.
    certified_upper_log = Decimal(chosen_weight + 2 * len(states)) / scale
    return chosen, assignment, certified_upper_log


def actual_profile(odd: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(sum(length >= level for length in odd) for level in range(1, max(odd) + 1))


def optimizer_profile(u: int, z: int) -> tuple[int, ...]:
    first = min(u, z)
    second = u - first
    return (first, second) if second else (first,)


def gap_word(odd: tuple[int, ...], even: tuple[int, ...]) -> tuple[int, ...]:
    gaps = []
    for odd_length, even_length in zip(odd, even, strict=True):
        gaps.extend([0] * (odd_length - 1))
        gaps.append(even_length)
    return tuple(gaps)


def is_primitive(values: tuple[int, ...]) -> bool:
    size = len(values)
    return all(
        size % period != 0 or any(values[index] != values[index % period] for index in range(size))
        for period in range(1, size)
    )


def skeleton_fingerprint(odd: tuple[int, ...], even: tuple[int, ...]) -> str:
    payload = json.dumps({"odd": odd, "even": even}, separators=(",", ":"))
    return hashlib.sha256(payload.encode()).hexdigest()


def assignment_fingerprint(values: tuple[int, ...]) -> str:
    return hashlib.sha256(",".join(map(str, values)).encode()).hexdigest()


def parse_vector(value: str) -> tuple[int, ...]:
    return tuple(json.loads(value))


def close_decimal(left: str, right: Decimal) -> bool:
    return abs(Decimal(left) - right) <= DECIMAL_TOLERANCE


def cyclic_longest(values: tuple[bool, ...]) -> int:
    if not any(values):
        return 0
    if all(values):
        return len(values)
    current = best = 0
    for value in values + values:
        current = current + 1 if value else 0
        best = max(best, current)
    return min(best, len(values))


def verify_b0_row(  # noqa: C901
    audit: str,
    ordinal: int,
    row: dict[str, str],
) -> tuple[dict[str, object], dict[str, object]]:
    issues = []
    odd = parse_vector(row["odd_lengths"])
    even = parse_vector(row["even_lengths"])
    u = int(row["u"])
    z = int(row["z"])
    x_min = int(row["x_min"])
    states = build_states(odd, even, x_min)
    classification, greedy, _assignment, upper = fast_disposition(states, u, z)
    profile = actual_profile(odd)
    expected_profile = optimizer_profile(u, z)
    if len(odd) != int(row["rank"]) or sum(odd) != u or sum(even) != z:
        issues.append("domain_totals")
    if not is_primitive(gap_word(odd, even)):
        issues.append("nonprimitive")
    if skeleton_fingerprint(odd, even) != row["skeleton_sha256"]:
        issues.append("skeleton_hash")
    if classification != row["classification"]:
        issues.append("classification")
    required_log = demand_log(u, z)
    if not close_decimal(row["demand_log"], required_log):
        issues.append("demand_log")
    if not close_decimal(row["upper_score"], decimal_log(upper)):
        issues.append("upper_score")
    if not close_decimal(row["greedy_score"], decimal_log(greedy)):
        issues.append("greedy_score")
    if not close_decimal(row["upper_margin"], decimal_log(upper) - required_log):
        issues.append("upper_margin")
    if not close_decimal(row["greedy_margin"], decimal_log(greedy) - required_log):
        issues.append("greedy_margin")
    if not close_decimal(row["d1_margin"], d1_envelope(u, z, x_min) - required_log):
        issues.append("d1_margin")
    types = {(odd[index - 1], even[index - 1], odd[index], even[index]) for index in range(len(odd))}
    if len(types) != int(row["distinct_cylinder_types"]):
        issues.append("cylinder_type_count")
    first_values = tuple(state.candidates[0] for state in states)
    if len(first_values) - len(set(first_values)) != int(row["collision_count_at_first"]):
        issues.append("first_collision_count")
    homogeneous = tuple(o == 1 and e == 1 for o, e in zip(odd, even, strict=True))
    if sum(homogeneous) != int(row["homogeneous_excursions"]):
        issues.append("homogeneous_count")
    if cyclic_longest(homogeneous) != int(row["longest_homogeneous_block"]):
        issues.append("homogeneous_block")
    disposition = {
        "audit": audit,
        "source_ordinal": ordinal,
        "skeleton_sha256": row["skeleton_sha256"],
        "actual_profile": json.dumps(profile),
        "optimizer_profile": json.dumps(expected_profile),
        "is_optimizer_profile": int(profile == expected_profile),
        "source_classification": row["classification"],
        "verified_classification": classification,
        "verified": int(not issues),
        "issues": ";".join(issues),
    }
    context = {"odd": odd, "even": even, "states": states, "row": row}
    return disposition, context


def component_sizes(states: tuple[State, ...]) -> tuple[int, ...]:
    sets = tuple(set(state.candidates) for state in states)
    adjacency = [set() for _ in states]
    for left in range(len(states)):
        for right in range(left):
            if sets[left] & sets[right]:
                adjacency[left].add(right)
                adjacency[right].add(left)
    seen: set[int] = set()
    sizes = []
    for start in range(len(states)):
        if start in seen:
            continue
        stack = [start]
        seen.add(start)
        size = 0
        while stack:
            index = stack.pop()
            size += 1
            for neighbor in adjacency[index]:
                if neighbor not in seen:
                    seen.add(neighbor)
                    stack.append(neighbor)
        sizes.append(size)
    return tuple(sorted(sizes, reverse=True))


def verify_b1_row(
    ordinal: int,
    row: dict[str, str],
    source_rows: list[dict[str, str]],
) -> dict[str, object]:
    issues = []
    source_ordinal = int(row["source_ordinal"])
    source = source_rows[source_ordinal - 1]
    odd = parse_vector(row["odd_lengths"])
    even = parse_vector(row["even_lengths"])
    states = build_states(odd, even, int(row["x_min"]))
    chosen, _assignment, certified_upper = certified_assignment(states)
    required_log = demand_log(int(row["u"]), int(row["z"]))
    verified_class = "exact_exclusion" if certified_upper < required_log else "unresolved"
    if source["classification"] != "ambiguous":
        issues.append("source_not_ambiguous")
    if source["skeleton_sha256"] != row["skeleton_sha256"]:
        issues.append("source_hash")
    if component_sizes(states) != parse_vector(row["component_sizes"]):
        issues.append("component_sizes")
    if row["classification"] != verified_class:
        issues.append("classification")
    if not close_decimal(row["exact_score"], decimal_log(chosen)):
        issues.append("exact_score")
    if not close_decimal(row["exact_margin"], decimal_log(chosen) - required_log):
        issues.append("exact_margin")
    if chosen.numerator.bit_length() != int(row["exact_product_numerator_bits"]):
        issues.append("numerator_bits")
    if chosen.denominator.bit_length() != int(row["exact_product_denominator_bits"]):
        issues.append("denominator_bits")
    profile = actual_profile(odd)
    expected = optimizer_profile(int(row["u"]), int(row["z"]))
    return {
        "audit": "03",
        "source_ordinal": ordinal,
        "skeleton_sha256": row["skeleton_sha256"],
        "actual_profile": json.dumps(profile),
        "optimizer_profile": json.dumps(expected),
        "is_optimizer_profile": int(profile == expected),
        "source_classification": row["classification"],
        "verified_classification": verified_class,
        "verified": int(not issues),
        "issues": ";".join(issues),
    }


def verify_witness_row(
    ordinal: int,
    row: dict[str, str],
    source_rows: list[dict[str, str]],
) -> dict[str, object]:
    issues = []
    source = source_rows[int(row["source_ordinal"]) - 1]
    odd = parse_vector(row["odd_lengths"])
    even = parse_vector(row["even_lengths"])
    assignment = parse_vector(row["assignment"])
    states = build_states(odd, even, int(row["x_min"]))
    value = product(states, assignment)
    required = demand(int(row["u"]), int(row["z"]))
    if source["classification"] != "greedy_survivor":
        issues.append("source_not_survivor")
    if source["skeleton_sha256"] != row["skeleton_sha256"]:
        issues.append("source_hash")
    if len(set(assignment)) != len(assignment) or row["assignment_distinct"] != "1":
        issues.append("assignment_distinct")
    if not all(value_i in state.candidates for state, value_i in zip(states, assignment, strict=True)):
        issues.append("candidate_membership")
    if assignment_fingerprint(assignment) != row["assignment_sha256"]:
        issues.append("assignment_hash")
    if value < required or row["product_meets_demand"] != "1":
        issues.append("demand")
    if not close_decimal(row["greedy_margin"], decimal_log(value) - decimal_log(required)):
        issues.append("greedy_margin")
    profile = actual_profile(odd)
    expected = optimizer_profile(int(row["u"]), int(row["z"]))
    return {
        "audit": "05",
        "source_ordinal": ordinal,
        "skeleton_sha256": row["skeleton_sha256"],
        "actual_profile": json.dumps(profile),
        "optimizer_profile": json.dumps(expected),
        "is_optimizer_profile": int(profile == expected),
        "source_classification": "greedy_survivor",
        "verified_classification": "greedy_survivor",
        "verified": int(not issues),
        "issues": ";".join(issues),
    }


def canonical_rotation(values: tuple[int, ...]) -> tuple[int, ...]:
    return min(values[index:] + values[:index] for index in range(len(values)))


def optimizer_words(u: int, z: int) -> tuple[tuple[int, ...], ...]:
    rank = min(u, z)
    excess = u - rank
    words = set()
    for positions in combinations(range(rank), excess):
        values = [1] * rank
        for position in positions:
            values[position] = 2
        words.add(canonical_rotation(tuple(values)))
    return tuple(sorted(words))


def verify_optimizer_row(
    u: int,
    z: int,
    x_min: int,
    ordinal: int,
    odd: tuple[int, ...],
) -> dict[str, object]:
    even = (1,) * z
    states = build_states(odd, even, x_min)
    fast_class, greedy, _greedy_assignment, _upper = fast_disposition(states, u, z)
    chosen, assignment, certified_upper = certified_assignment(states)
    required_log = demand_log(u, z)
    if chosen >= demand(u, z):
        certified_class = "survivor"
    elif certified_upper < required_log:
        certified_class = "exclusion"
    else:
        certified_class = "unresolved"
    return {
        "u": u,
        "z": z,
        "x_min": x_min,
        "ordinal": ordinal,
        "odd_lengths": json.dumps(odd),
        "even_lengths": json.dumps(even),
        "skeleton_sha256": skeleton_fingerprint(odd, even),
        "actual_profile": json.dumps(actual_profile(odd)),
        "fast_classification": fast_class,
        "certified_classification": certified_class,
        "greedy_margin": f"{decimal_log(greedy) - required_log:.40E}",
        "certified_upper_margin": f"{certified_upper - required_log:.40E}",
        "assignment_sha256": assignment_fingerprint(assignment),
    }


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def update_totals(totals: Totals, disposition: dict[str, object]) -> None:
    totals.source_rows += 1
    if int(disposition["verified"]):
        totals.verified_rows += 1
    else:
        totals.failed_rows += 1


def write_checkpoint(path: Path, status: str, totals: Totals, current: dict[str, object]) -> None:
    payload = {"status": status, "totals": vars(totals), "current": current, "updated_unix": time.time()}
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def write_summary(path: Path, status: str, root: Path, prefix: Path, totals: Totals) -> None:
    path.write_text(
        "\n".join(
            (
                "# AOP Direction-02 Full Verification",
                "",
                f"Status: {status}",
                "",
                f"- Source root: `{root}`",
                f"- Per-record dispositions: `{prefix}_records.csv`",
                f"- Corrected optimizer census: `{prefix}_optimizer.csv`",
                f"- Checkpoint: `{prefix}_checkpoint.json`",
                "- Arithmetic: independent exact rational reconstruction; scaled-log Hungarian certificate.",
                f"- Terminal counters: `{json.dumps(vars(totals), sort_keys=True)}`",
                "",
                "All raw exact-rational dispositions, hashes, structural counters, and witness",
                "assignments passed when the failure count is zero. The source probes' descriptive",
                "decimal margins were summed at Decimal's default 28-digit precision before deeper",
                "formatting; differences in the falsely displayed tail do not affect any exact",
                "classification. Optimizer-profile scope is reconstructed independently per row.",
                "",
                "Corrected optimizer bookkeeping:",
                "",
                f"- Source optimizer rows/survivors at $(17,10)$: "
                f"${totals.source_optimizer_rows_u17}/{totals.source_optimizer_survivors_u17}$.",
                f"- Source optimizer rows/survivors at $(29,17)$: "
                f"${totals.source_optimizer_rows_u29}/{totals.source_optimizer_survivors_u29}$.",
                f"- Exhaustive optimizer exclusions/survivors/unresolved at $(17,10)$: "
                f"${totals.corrected_optimizer_exclusions_u17}/"
                f"{totals.corrected_optimizer_survivors_u17}/"
                f"{totals.corrected_optimizer_unresolved_u17}$.",
                f"- Exhaustive optimizer exclusions/survivors/unresolved at $(29,17)$: "
                f"${totals.corrected_optimizer_exclusions_u29}/"
                f"{totals.corrected_optimizer_survivors_u29}/"
                f"{totals.corrected_optimizer_unresolved_u29}$.",
                "",
                "Reproduction:",
                "",
                "`screen -dmS aop_d02_verify /bin/zsh working_data/actual-orbit-packing/dir02-verify-01/run.zsh`",
                "",
            )
        ),
        encoding="utf-8",
    )


def write_disposition(writer: csv.DictWriter, disposition: dict[str, object], totals: Totals) -> None:
    writer.writerow(disposition)
    update_totals(totals, disposition)


def count_optimizer_source(dispositions: Iterable[dict[str, object]], u: int) -> tuple[int, int]:
    selected = [row for row in dispositions if int(row["is_optimizer_profile"])]
    survivors = sum(row["verified_classification"] == "greedy_survivor" for row in selected)
    return len(selected), survivors


def run_verification(  # noqa: C901
    args: argparse.Namespace,
    *,
    out: TextIO | None = None,
) -> Totals:
    out = out or sys.stdout
    root = args.source_root
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    records_path = Path(f"{prefix}_records.csv")
    optimizer_path = Path(f"{prefix}_optimizer.csv")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    summary_path = Path(f"{prefix}_summary.md")
    totals = Totals()
    sources = {
        "01": read_csv(root / "matching-lift-01/aop_matching_b0_01_records.csv"),
        "02": read_csv(root / "matching-lift-02/aop_matching_b0_02_records.csv"),
        "03": read_csv(root / "matching-lift-03/aop_matching_b1_03_records.csv"),
        "04": read_csv(root / "matching-lift-04/aop_matching_b0_04_records.csv"),
        "05": read_csv(root / "matching-lift-05/aop_matching_wit_05_records.csv"),
    }
    write_checkpoint(checkpoint_path, "starting", totals, {})
    write_summary(summary_path, "running", root, prefix, totals)
    b0_dispositions: dict[str, list[dict[str, object]]] = {"01": [], "02": [], "04": []}
    with records_path.open("w", newline="", encoding="utf-8") as records_handle:
        writer = csv.DictWriter(records_handle, fieldnames=VERIFY_FIELDS)
        writer.writeheader()
        records_handle.flush()
        last_heartbeat = time.monotonic()
        for audit in ("01", "02", "04"):
            for ordinal, row in enumerate(sources[audit], start=1):
                disposition, _context = verify_b0_row(audit, ordinal, row)
                b0_dispositions[audit].append(disposition)
                write_disposition(writer, disposition, totals)
                totals.b0_rows += 1
                records_handle.flush()
                now = time.monotonic()
                if totals.source_rows % args.checkpoint_interval == 0 or now - last_heartbeat >= args.heartbeat_seconds:
                    write_checkpoint(
                        checkpoint_path,
                        "running",
                        totals,
                        {"audit": audit, "source_ordinal": ordinal},
                    )
                    print(
                        f"[heartbeat] audit={audit} rows={totals.source_rows} failures={totals.failed_rows}",
                        file=out,
                        flush=True,
                    )
                    last_heartbeat = now
        for ordinal, row in enumerate(sources["03"], start=1):
            disposition = verify_b1_row(ordinal, row, sources["02"])
            write_disposition(writer, disposition, totals)
            totals.b1_rows += 1
            records_handle.flush()
        for ordinal, row in enumerate(sources["05"], start=1):
            disposition = verify_witness_row(ordinal, row, sources["04"])
            write_disposition(writer, disposition, totals)
            totals.witness_rows += 1
            records_handle.flush()
            now = time.monotonic()
            if totals.source_rows % args.checkpoint_interval == 0 or now - last_heartbeat >= args.heartbeat_seconds:
                write_checkpoint(
                    checkpoint_path,
                    "running",
                    totals,
                    {"audit": "05", "source_ordinal": ordinal},
                )
                print(
                    f"[heartbeat] audit=05 rows={totals.source_rows} failures={totals.failed_rows}",
                    file=out,
                    flush=True,
                )
                last_heartbeat = now

    totals.source_optimizer_rows_u17, totals.source_optimizer_survivors_u17 = count_optimizer_source(
        b0_dispositions["02"], 17
    )
    totals.source_optimizer_rows_u29, totals.source_optimizer_survivors_u29 = count_optimizer_source(
        b0_dispositions["04"], 29
    )
    with optimizer_path.open("w", newline="", encoding="utf-8") as optimizer_handle:
        writer = csv.DictWriter(optimizer_handle, fieldnames=OPTIMIZER_FIELDS)
        writer.writeheader()
        optimizer_handle.flush()
        for u, z, x_min in ((17, 10, 102), (29, 17, 174)):
            words = optimizer_words(u, z)
            if u == 17:
                totals.corrected_optimizer_rows_u17 = len(words)
            else:
                totals.corrected_optimizer_rows_u29 = len(words)
            for ordinal, odd in enumerate(words, start=1):
                row = verify_optimizer_row(u, z, x_min, ordinal, odd)
                writer.writerow(row)
                optimizer_handle.flush()
                suffix = "u17" if u == 17 else "u29"
                classification = row["certified_classification"]
                setattr(
                    totals,
                    f"corrected_optimizer_{classification}s_{suffix}",
                    getattr(totals, f"corrected_optimizer_{classification}s_{suffix}") + 1,
                )
                if ordinal % args.checkpoint_interval == 0:
                    write_checkpoint(
                        checkpoint_path,
                        "running",
                        totals,
                        {"audit": "optimizer", "u": u, "ordinal": ordinal},
                    )
                    print(
                        f"[heartbeat] optimizer_u={u} ordinal={ordinal}/{len(words)}",
                        file=out,
                        flush=True,
                    )
    write_checkpoint(checkpoint_path, "completed", totals, {})
    write_summary(summary_path, "completed", root, prefix, totals)
    print(f"[completed] {json.dumps(vars(totals), sort_keys=True)}", file=out, flush=True)
    return totals


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-root", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-interval", type=int, default=50)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    args = parser.parse_args()
    if args.checkpoint_interval <= 0 or args.heartbeat_seconds <= 0:
        parser.error("checkpoint interval and heartbeat must be positive")
    return args


if __name__ == "__main__":
    run_verification(parse_args())
