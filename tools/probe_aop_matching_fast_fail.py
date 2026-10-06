#!/usr/bin/env python3
"""Run the AOP-R16 counterfactual matching fast-fail audit.

For each preregistered row this probe enumerates or samples ordered excursion
skeletons, applies the exact AOP-R15 row envelope, constructs every adjacent
cylinder, and computes certified counterfactual matching bounds.  The
collision-free score is an upper bound.  Several explicit injective greedy
assignments provide feasible lower bounds.  Cases between the bounds are
preserved for a later exact-matching stage.

This is a finite falsification probe, not a cycle search or theorem.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import random
import sys
import time
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
from typing import Iterator, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aop_d2_plateau_cylinder import adjacent_cylinder, gap_word  # noqa: E402
from tools.probe_rll_exchange_convexity import all_compositions, is_primitive  # noqa: E402

PRECISION = 80
GUARD = Decimal("1e-60")

FIELDS = (
    "phase",
    "u",
    "z",
    "n",
    "x_min",
    "rank",
    "mode",
    "design",
    "sample_index",
    "odd_lengths",
    "even_lengths",
    "skeleton_sha256",
    "d1_margin",
    "demand_log",
    "upper_score",
    "greedy_score",
    "upper_margin",
    "greedy_margin",
    "classification",
    "distinct_cylinder_types",
    "collision_count_at_first",
    "homogeneous_excursions",
    "longest_homogeneous_block",
)


@dataclass(frozen=True)
class Domain:
    phase: str
    mode: str
    u: int
    z: int
    x_min: int
    rank: int
    sample_count: int
    seed: int


@dataclass(frozen=True)
class CylinderState:
    index: int
    odd_length: int
    residue: int
    modulus: int
    candidates: tuple[int, ...]


@dataclass
class Totals:
    domains_completed: int = 0
    skeletons_generated: int = 0
    primitive_skeletons: int = 0
    d1_excluded_domains: int = 0
    upper_exclusions: int = 0
    greedy_survivors: int = 0
    ambiguous: int = 0
    numerical_guard: int = 0
    min_upper_margin: str | None = None
    max_upper_margin: str | None = None
    min_greedy_margin: str | None = None
    max_greedy_margin: str | None = None


def load_domains(path: Path) -> list[Domain]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    domains = [
        Domain(
            phase=row["phase"],
            mode=row["mode"],
            u=int(row["u"]),
            z=int(row["z"]),
            x_min=int(row["x_min"]),
            rank=int(row["rank"]),
            sample_count=int(row["sample_count"]),
            seed=int(row["seed"]),
        )
        for row in rows
    ]
    if not domains:
        raise ValueError("domain CSV is empty")
    for domain in domains:
        validate_domain(domain)
    return domains


def validate_domain(domain: Domain) -> None:
    if domain.phase not in {"discovery", "validation"}:
        raise ValueError("phase must be discovery or validation")
    if domain.mode not in {
        "exhaustive_all_ranks",
        "exhaustive_rank",
        "sample_rank",
        "adversarial_rank",
    }:
        raise ValueError("unsupported mode")
    if domain.u <= 0 or domain.z <= 0 or math.gcd(domain.u, domain.z) != 1:
        raise ValueError("require a positive coprime row")
    if (1 << (domain.u + domain.z)) <= 3**domain.u:
        raise ValueError("require positive D")
    if domain.x_min < 6 * domain.u:
        raise ValueError("Stage B0 requires x_min >= 6u")
    if domain.mode == "exhaustive_all_ranks" and domain.rank != 0:
        raise ValueError("exhaustive_all_ranks requires rank=0")
    if domain.mode != "exhaustive_all_ranks" and not 1 <= domain.rank <= min(domain.u, domain.z):
        raise ValueError("rank is outside the feasible range")
    if domain.mode in {"sample_rank", "adversarial_rank"} and domain.sample_count <= 0:
        raise ValueError("sample modes require a positive sample_count")


def decimal_ln_ratio(numerator: int, denominator: int) -> Decimal:
    with localcontext() as context:
        context.prec = PRECISION
        return Decimal(numerator).ln() - Decimal(denominator).ln()


def demand_log(u: int, z: int) -> Decimal:
    with localcontext() as context:
        context.prec = PRECISION
        return Decimal(u + z) * Decimal(2).ln() - Decimal(u) * Decimal(3).ln()


def d1_envelope(u: int, z: int, x_min: int) -> Decimal:
    with localcontext() as context:
        context.prec = PRECISION
        x = Decimal(x_min)
        first = min(u, z)
        value = Decimal(2) / x + (Decimal(1) + Decimal(3 * first) / x).ln() / Decimal(9)
        if z < u:
            value += (Decimal(1) + Decimal(6 * (u - z)) / x).ln() / Decimal(27)
        return value


def positive_compositions(total: int, parts: int) -> Iterator[tuple[int, ...]]:
    for weak in all_compositions(total - parts, parts):
        yield tuple(value + 1 for value in weak)


def paired_rotation_key(odd: tuple[int, ...], even: tuple[int, ...]) -> tuple[tuple[int, int], ...]:
    pairs = tuple(zip(odd, even, strict=True))
    return min(pairs[index:] + pairs[:index] for index in range(len(pairs)))


def exhaustive_skeletons(u: int, z: int, ranks: Iterator[int]) -> Iterator[tuple[tuple[int, ...], tuple[int, ...]]]:
    for rank in ranks:
        seen: set[tuple[tuple[int, int], ...]] = set()
        for odd in positive_compositions(u, rank):
            for even in positive_compositions(z, rank):
                key = paired_rotation_key(odd, even)
                if key in seen:
                    continue
                seen.add(key)
                yield tuple(pair[0] for pair in key), tuple(pair[1] for pair in key)


def random_composition(total: int, parts: int, rng: random.Random) -> tuple[int, ...]:
    cuts = sorted(rng.sample(range(1, total), parts - 1)) if parts > 1 else []
    points = [0, *cuts, total]
    return tuple(points[index + 1] - points[index] for index in range(parts))


def spaced_positions(size: int, count: int, offset: int = 0) -> tuple[int, ...]:
    if not 0 <= count <= size:
        raise ValueError("count must lie between zero and size")
    if count == 0:
        return ()
    return tuple(sorted({(offset + (index * size) // count) % size for index in range(count)}))


def lengths_from_increments(parts: int, increments: tuple[tuple[int, int], ...]) -> tuple[int, ...]:
    values = [1] * parts
    for position, amount in increments:
        values[position] += amount
    return tuple(values)


def structured_compositions(total: int, parts: int) -> tuple[tuple[str, tuple[int, ...]], ...]:
    excess = total - parts
    if excess < 0:
        raise ValueError("total must be at least parts")
    designs: list[tuple[str, tuple[int, ...]]] = []

    designs.append(("single_lump", lengths_from_increments(parts, ((0, excess),))))
    if excess:
        if excess <= parts:
            designs.append(
                (
                    "unit_cluster",
                    lengths_from_increments(parts, tuple((position, 1) for position in range(excess))),
                )
            )
            designs.append(
                (
                    "unit_spaced",
                    lengths_from_increments(
                        parts,
                        tuple((position, 1) for position in spaced_positions(parts, excess)),
                    ),
                )
            )

        two_count = excess // 2
        remainder = excess % 2
        if two_count <= parts:
            increments = [(position, 2) for position in spaced_positions(parts, two_count)]
            if remainder:
                increments.append((parts - 1, 1))
            designs.append(("double_spaced", lengths_from_increments(parts, tuple(increments))))

        left = excess // 2
        designs.append(
            (
                "two_lumps",
                lengths_from_increments(parts, ((0, left), (parts // 2, excess - left))),
            )
        )

        quotient, remainder = divmod(excess, parts)
        balanced = [1 + quotient] * parts
        for position in spaced_positions(parts, remainder):
            balanced[position] += 1
        designs.append(("balanced", tuple(balanced)))

    unique: dict[tuple[int, ...], str] = {}
    for name, values in designs:
        if len(values) != parts or sum(values) != total:
            raise RuntimeError(f"invalid structured composition: {name}")
        canonical = min(values[index:] + values[:index] for index in range(parts))
        unique.setdefault(canonical, name)
    return tuple((name, values) for values, name in unique.items())


def domain_skeletons(
    domain: Domain,
) -> Iterator[tuple[str, int, tuple[int, ...], tuple[int, ...]]]:
    if domain.mode == "exhaustive_all_ranks":
        ranks = iter(range(1, min(domain.u, domain.z) + 1))
        for index, (odd, even) in enumerate(exhaustive_skeletons(domain.u, domain.z, ranks)):
            yield "exhaustive", index, odd, even
        return
    if domain.mode == "exhaustive_rank":
        for index, (odd, even) in enumerate(exhaustive_skeletons(domain.u, domain.z, iter((domain.rank,)))):
            yield "exhaustive", index, odd, even
        return

    yield from sampled_skeletons(domain)


def sampled_skeletons(
    domain: Domain,
) -> Iterator[tuple[str, int, tuple[int, ...], tuple[int, ...]]]:

    rng = random.Random(domain.seed)
    seen: set[tuple[tuple[int, int], ...]] = set()
    if domain.mode == "adversarial_rank":
        even = (1,) * domain.rank if domain.z == domain.rank else None
        if even is None:
            raise ValueError("adversarial_rank currently requires z=rank")
        for name, odd in structured_compositions(domain.u, domain.rank):
            key = paired_rotation_key(odd, even)
            if key in seen:
                continue
            seen.add(key)
            yield name, len(seen) - 1, tuple(pair[0] for pair in key), tuple(pair[1] for pair in key)

    accepted = 0
    attempts = 0
    while accepted < domain.sample_count:
        attempts += 1
        if attempts > 100 * domain.sample_count:
            raise RuntimeError("sampling exhausted before reaching the requested distinct skeleton count")
        odd = random_composition(domain.u, domain.rank, rng)
        even = random_composition(domain.z, domain.rank, rng)
        key = paired_rotation_key(odd, even)
        if key in seen:
            continue
        seen.add(key)
        yield "random_control", accepted, tuple(pair[0] for pair in key), tuple(pair[1] for pair in key)
        accepted += 1


def first_at_least(residue: int, modulus: int, floor: int) -> int:
    return residue + max(0, (floor - residue + modulus - 1) // modulus) * modulus


def cylinder_states(odd: tuple[int, ...], even: tuple[int, ...], x_min: int) -> tuple[CylinderState, ...]:
    rank = len(odd)
    states = []
    for index, odd_length in enumerate(odd):
        residue, modulus = adjacent_cylinder(odd[index - 1], even[index - 1], odd_length, even[index])
        first = first_at_least(residue, modulus, x_min)
        states.append(
            CylinderState(
                index=index,
                odd_length=odd_length,
                residue=residue,
                modulus=modulus,
                candidates=tuple(first + offset * modulus for offset in range(rank)),
            )
        )
    return tuple(states)


def state_multiplier(state: CylinderState, value: int) -> Fraction:
    return Fraction((3**state.odd_length - 2**state.odd_length), 3**state.odd_length * value) + 1


def state_weight(state: CylinderState, value: int) -> Decimal:
    with localcontext() as context:
        context.prec = PRECISION
        c = Decimal(1) - (Decimal(2) / Decimal(3)) ** state.odd_length
        return (Decimal(1) + c / Decimal(value)).ln()


def collision_free_upper(states: tuple[CylinderState, ...]) -> Decimal:
    return sum((state_weight(state, state.candidates[0]) for state in states), start=Decimal(0))


def assignment_product(states: tuple[CylinderState, ...], values: tuple[int, ...]) -> Fraction:
    product = Fraction(1)
    for state, value in zip(states, values, strict=True):
        product *= state_multiplier(state, value)
    return product


def greedy_assignment(states: tuple[CylinderState, ...], order: tuple[int, ...]) -> tuple[Decimal, tuple[int, ...]]:
    used: set[int] = set()
    score = Decimal(0)
    assigned = [0] * len(states)
    for index in order:
        state = states[index]
        value = next(candidate for candidate in state.candidates if candidate not in used)
        used.add(value)
        assigned[index] = value
        score += state_weight(state, value)
    return score, tuple(assigned)


def greedy_lower(states: tuple[CylinderState, ...]) -> tuple[Decimal, tuple[int, ...]]:
    indices = tuple(range(len(states)))
    orders = {
        indices,
        tuple(reversed(indices)),
        tuple(sorted(indices, key=lambda index: states[index].candidates[0])),
        tuple(sorted(indices, key=lambda index: states[index].candidates[0], reverse=True)),
        tuple(sorted(indices, key=lambda index: state_weight(states[index], states[index].candidates[0]))),
        tuple(
            sorted(
                indices,
                key=lambda index: state_weight(states[index], states[index].candidates[0]),
                reverse=True,
            )
        ),
    }
    assignments = (greedy_assignment(states, order) for order in orders)
    return max(assignments, key=lambda result: result[0])


def longest_cyclic_true(values: tuple[bool, ...]) -> int:
    if not values or not any(values):
        return 0
    if all(values):
        return len(values)
    doubled = values + values
    best = current = 0
    for value in doubled:
        current = current + 1 if value else 0
        best = max(best, current)
    return min(best, len(values))


def classify(upper_product: Fraction, greedy_product: Fraction, u: int, z: int) -> str:
    demand = Fraction(2 ** (u + z), 3**u)
    if upper_product < demand:
        return "upper_exclusion"
    if greedy_product >= demand:
        return "greedy_survivor"
    return "ambiguous"


def fingerprint(odd: tuple[int, ...], even: tuple[int, ...]) -> str:
    payload = json.dumps({"odd": odd, "even": even}, separators=(",", ":"))
    return hashlib.sha256(payload.encode()).hexdigest()


def format_decimal(value: Decimal) -> str:
    return f"{value:.40E}"


def record_skeleton(
    domain: Domain,
    design: str,
    sample_index: int,
    odd: tuple[int, ...],
    even: tuple[int, ...],
) -> dict[str, object]:
    states = cylinder_states(odd, even, domain.x_min)
    demand = demand_log(domain.u, domain.z)
    upper = collision_free_upper(states)
    greedy, greedy_values = greedy_lower(states)
    upper_values = tuple(state.candidates[0] for state in states)
    upper_product = assignment_product(states, upper_values)
    greedy_product = assignment_product(states, greedy_values)
    upper_margin = upper - demand
    greedy_margin = greedy - demand
    homogeneous = tuple(o == 1 and e == 1 for o, e in zip(odd, even, strict=True))
    types = tuple((odd[index - 1], even[index - 1], odd[index], even[index]) for index in range(len(odd)))
    first_values = tuple(state.candidates[0] for state in states)
    return {
        "phase": domain.phase,
        "u": domain.u,
        "z": domain.z,
        "n": domain.u + domain.z,
        "x_min": domain.x_min,
        "rank": len(odd),
        "mode": domain.mode,
        "design": design,
        "sample_index": sample_index,
        "odd_lengths": json.dumps(odd),
        "even_lengths": json.dumps(even),
        "skeleton_sha256": fingerprint(odd, even),
        "d1_margin": format_decimal(d1_envelope(domain.u, domain.z, domain.x_min) - demand),
        "demand_log": format_decimal(demand),
        "upper_score": format_decimal(upper),
        "greedy_score": format_decimal(greedy),
        "upper_margin": format_decimal(upper_margin),
        "greedy_margin": format_decimal(greedy_margin),
        "classification": classify(upper_product, greedy_product, domain.u, domain.z),
        "distinct_cylinder_types": len(set(types)),
        "collision_count_at_first": len(first_values) - len(set(first_values)),
        "homogeneous_excursions": sum(homogeneous),
        "longest_homogeneous_block": longest_cyclic_true(homogeneous),
    }


def update_extrema(totals: Totals, row: dict[str, object]) -> None:
    upper = Decimal(str(row["upper_margin"]))
    greedy = Decimal(str(row["greedy_margin"]))
    if totals.min_upper_margin is None or upper < Decimal(totals.min_upper_margin):
        totals.min_upper_margin = str(row["upper_margin"])
    if totals.max_upper_margin is None or upper > Decimal(totals.max_upper_margin):
        totals.max_upper_margin = str(row["upper_margin"])
    if totals.min_greedy_margin is None or greedy < Decimal(totals.min_greedy_margin):
        totals.min_greedy_margin = str(row["greedy_margin"])
    if totals.max_greedy_margin is None or greedy > Decimal(totals.max_greedy_margin):
        totals.max_greedy_margin = str(row["greedy_margin"])


def write_checkpoint(path: Path, status: str, totals: Totals, current: dict[str, object]) -> None:
    payload = {"status": status, "totals": vars(totals), "current": current, "updated_unix": time.time()}
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def write_manifest(path: Path, status: str, domain_path: Path, prefix: Path, totals: Totals) -> None:
    path.write_text(
        "\n".join(
            (
                "# AOP Direction-02 Matching Fast-Fail Operational Manifest",
                "",
                f"Status: {status}",
                "",
                f"- Domain: `{domain_path}`",
                f"- Streaming records: `{prefix}_records.csv`",
                f"- Checkpoint: `{prefix}_checkpoint.json`",
                "- Gate: exact AOP-R15 row envelope; AOP-R16 collision-free upper bound; "
                "explicit injective greedy lower bound.",
                "- Scope: finite counterfactual skeleton audit; no closure or cycle existence claim.",
                f"- Terminal counters: `{json.dumps(vars(totals), sort_keys=True)}`",
                "",
            )
        ),
        encoding="utf-8",
    )


def run_probe(args: argparse.Namespace, *, out: TextIO | None = None) -> Totals:
    out = out or sys.stdout
    domains = load_domains(args.domain)
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    records_path = Path(f"{prefix}_records.csv")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    manifest_path = Path(f"{prefix}_summary.md")
    totals = Totals()
    with records_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        handle.flush()
        write_checkpoint(checkpoint_path, "starting", totals, {})
        write_manifest(manifest_path, "running", args.domain, prefix, totals)
        last_heartbeat = time.monotonic()
        for domain_index, domain in enumerate(domains, start=1):
            demand = demand_log(domain.u, domain.z)
            d1_margin = d1_envelope(domain.u, domain.z, domain.x_min) - demand
            if d1_margin <= GUARD:
                totals.d1_excluded_domains += 1
                totals.domains_completed += 1
                print(
                    f"[domain] index={domain_index}/{len(domains)} u={domain.u} z={domain.z} d1_excluded=1",
                    file=out,
                    flush=True,
                )
                continue
            for design, sample_index, odd, even in domain_skeletons(domain):
                totals.skeletons_generated += 1
                gaps = gap_word(odd, even)
                if not is_primitive(gaps):
                    continue
                totals.primitive_skeletons += 1
                row = record_skeleton(domain, design, sample_index, odd, even)
                classification = str(row["classification"])
                if classification == "upper_exclusion":
                    totals.upper_exclusions += 1
                elif classification == "greedy_survivor":
                    totals.greedy_survivors += 1
                elif classification == "ambiguous":
                    totals.ambiguous += 1
                else:
                    totals.numerical_guard += 1
                update_extrema(totals, row)
                writer.writerow(row)
                handle.flush()
                now = time.monotonic()
                if (
                    totals.primitive_skeletons % args.checkpoint_interval == 0
                    or now - last_heartbeat >= args.heartbeat_seconds
                ):
                    current = {
                        "domain_index": domain_index,
                        "u": domain.u,
                        "z": domain.z,
                        "sample_index": sample_index,
                    }
                    write_checkpoint(checkpoint_path, "running", totals, current)
                    print(
                        f"[heartbeat] domain={domain_index}/{len(domains)} u={domain.u} z={domain.z} "
                        f"primitive={totals.primitive_skeletons} excluded={totals.upper_exclusions} "
                        f"survivors={totals.greedy_survivors} ambiguous={totals.ambiguous}",
                        file=out,
                        flush=True,
                    )
                    last_heartbeat = now
            totals.domains_completed += 1
            write_checkpoint(
                checkpoint_path,
                "running",
                totals,
                {"domain_index": domain_index, "u": domain.u, "z": domain.z},
            )
            print(
                f"[domain] index={domain_index}/{len(domains)} u={domain.u} z={domain.z} "
                f"primitive={totals.primitive_skeletons}",
                file=out,
                flush=True,
            )
    write_checkpoint(checkpoint_path, "completed", totals, {})
    write_manifest(manifest_path, "completed", args.domain, prefix, totals)
    print(f"[completed] {json.dumps(vars(totals), sort_keys=True)}", file=out, flush=True)
    return totals


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domain", type=Path, required=True)
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--checkpoint-interval", type=int, default=25)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    args = parser.parse_args()
    if args.checkpoint_interval <= 0 or args.heartbeat_seconds <= 0:
        parser.error("checkpoint interval and heartbeat must be positive")
    return args


if __name__ == "__main__":
    run_probe(parse_args())
