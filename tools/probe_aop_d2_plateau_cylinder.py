#!/usr/bin/env python3
"""Audit the AOP D2 plateau-to-cylinder pipeline on sparse-excess skeletons.

The probe starts from preregistered D1 survivor pairs ``(u, r)`` whose odd
run-tail maximizer is ``(r, u-r)``.  For each coprime row ``z`` and declared
design/sample, it constructs an ordered excursion skeleton, its canonical
bridge, Knight boundary and plateau data, and the exact finite IA-R3.36
plateau test.  Boundary admissibility is cross-checked against the direct
affine return numerator.  AOP cylinder checks are entered only by exactly
integral positive least-period completions.

This is a finite interface audit, not a cycle search or a D2 theorem.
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
from pathlib import Path
from typing import Iterator, TextIO

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_central_bridge_falsification import (  # noqa: E402
    boundary_polynomial,
    polynomial_evaluation_mod,
)
from tools.probe_constrained_rho_floor_loss import canonical_ab_bridge, is_primitive  # noqa: E402
from tools.probe_singleton_knight_census import knight_unit  # noqa: E402

FIELDS = [
    "phase",
    "u",
    "r_def",
    "z",
    "n",
    "denominator_bits",
    "design",
    "sample_index",
    "seed",
    "odd_lengths",
    "even_lengths",
    "gap_word_sha256",
    "primitive_gap_word",
    "bridge_height",
    "k_plateau",
    "k_minus_r_def",
    "boundary_support",
    "boundary_support_ok",
    "zero_source_gaps",
    "max_zero_source_gap",
    "plateau_pass",
    "affine_residue_zero",
    "boundary_residue_zero",
    "admissibility_agrees",
    "integer_admissible",
    "positive_least_period_completion",
    "cylinder_checks_run",
    "cylinder_identity_ok",
    "cylinder_capacity_ok",
]


@dataclass(frozen=True)
class Domain:
    phase: str
    u: int
    r: int
    max_even_excess: int
    random_samples: int
    seed: int


@dataclass
class Totals:
    domains_completed: int = 0
    rows_completed: int = 0
    skeletons: int = 0
    primitive_skeletons: int = 0
    plateau_passes: int = 0
    plateau_rejections: int = 0
    admissibility_mismatches: int = 0
    integer_admissible: int = 0
    positive_least_period_completions: int = 0
    cylinder_checks: int = 0
    cylinder_failures: int = 0
    min_k_plateau: int | None = None
    max_k_plateau: int = 0
    min_k_minus_r: int | None = None
    max_k_minus_r: int | None = None


def load_domains(path: Path) -> list[Domain]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    domains = [
        Domain(
            phase=row["phase"],
            u=int(row["u"]),
            r=int(row["r"]),
            max_even_excess=int(row["max_even_excess"]),
            random_samples=int(row["random_samples"]),
            seed=int(row["seed"]),
        )
        for row in rows
    ]
    if not domains:
        raise ValueError("domain CSV is empty")
    for domain in domains:
        if domain.phase not in {"discovery", "validation"}:
            raise ValueError("phase must be discovery or validation")
        if not 0 < domain.r <= domain.u < 2 * domain.r:
            raise ValueError("require 0 < r <= u < 2r")
        if domain.max_even_excess < 0 or domain.random_samples < 0:
            raise ValueError("excess and sample counts must be nonnegative")
    return domains


def spaced_positions(size: int, count: int, offset: int = 0) -> tuple[int, ...]:
    if not 0 <= count <= size:
        raise ValueError("count must lie between zero and size")
    return tuple(sorted({(offset + (index * size) // count) % size for index in range(count)})) if count else ()


def lengths_from_positions(size: int, positions: tuple[int, ...], base: int = 1) -> tuple[int, ...]:
    values = [base] * size
    for position in positions:
        values[position] += 1
    return tuple(values)


def deterministic_skeletons(u: int, r: int, even_excess: int) -> Iterator[tuple[str, tuple[int, ...], tuple[int, ...]]]:
    odd_excess = u - r
    odd_designs = {
        "clustered": tuple(range(odd_excess)),
        "spaced": spaced_positions(r, odd_excess),
        "offset_spaced": spaced_positions(r, odd_excess, r // 2),
    }
    even_designs = {
        "clustered": (0,) * even_excess,
        "spaced": spaced_positions(r, even_excess),
        "offset_spaced": spaced_positions(r, even_excess, r // 3),
    }
    for odd_name, odd_positions in odd_designs.items():
        odd_lengths = lengths_from_positions(r, odd_positions)
        for even_name, even_positions in even_designs.items():
            even_lengths = [1] * r
            for position in even_positions:
                even_lengths[position] += 1
            yield f"{odd_name}__{even_name}", odd_lengths, tuple(even_lengths)


def random_skeleton(u: int, r: int, even_excess: int, rng: random.Random) -> tuple[tuple[int, ...], tuple[int, ...]]:
    odd_positions = tuple(sorted(rng.sample(range(r), u - r)))
    odd_lengths = lengths_from_positions(r, odd_positions)
    even_lengths = [1] * r
    for _ in range(even_excess):
        even_lengths[rng.randrange(r)] += 1
    return odd_lengths, tuple(even_lengths)


def gap_word(odd_lengths: tuple[int, ...], even_lengths: tuple[int, ...]) -> tuple[int, ...]:
    if len(odd_lengths) != len(even_lengths) or not odd_lengths:
        raise ValueError("odd and even run vectors must have equal positive length")
    gaps: list[int] = []
    for odd_length, even_length in zip(odd_lengths, even_lengths, strict=True):
        if odd_length <= 0 or even_length <= 0:
            raise ValueError("run lengths must be positive")
        gaps.extend([0] * (odd_length - 1))
        gaps.append(even_length)
    return tuple(gaps)


def affine_return_numerator(gaps: tuple[int, ...]) -> int:
    """Return rho in ``(2^n-3^u)x_0=rho`` for the odd-phase recurrence."""
    numerator = 0
    binary_prefix = 0
    for gap in gaps:
        numerator = 3 * numerator + (1 << binary_prefix)
        binary_prefix += gap + 1
    return numerator


def plateau_passes(u: int, z: int, k_plateau: int) -> bool:
    """Evaluate the finite IA-R3.36 plateau inequality by exact integers."""
    n = u + z
    denominator = (1 << n) - 3**u
    lhs = 12 * denominator * 3 ** (math.ceil(u / k_plateau) - 1)
    envelope_times_four = (k_plateau + 1) * (1 << k_plateau) - 4 * k_plateau
    rhs = (1 << (n + 1)) * envelope_times_four
    return lhs < rhs


def boundary_zero_gaps(coefficients: tuple[int, ...]) -> tuple[int, ...]:
    positions = tuple(index for index, value in enumerate(coefficients) if value)
    if not positions:
        return ()
    return tuple(
        (positions[(index + 1) % len(positions)] - position - 1) % len(coefficients)
        for index, position in enumerate(positions)
    )


def odd_orbit(gaps: tuple[int, ...], root: int) -> tuple[int, ...] | None:
    states = [root]
    for gap in gaps[:-1]:
        numerator = 3 * states[-1] + 1
        divisor = 1 << (gap + 1)
        quotient, remainder = divmod(numerator, divisor)
        if remainder or quotient <= 0 or quotient % 2 == 0:
            return None
        states.append(quotient)
    final_numerator = 3 * states[-1] + 1
    final_divisor = 1 << (gaps[-1] + 1)
    return tuple(states) if final_numerator == final_divisor * root else None


def cylinder_identities(gaps: tuple[int, ...], states: tuple[int, ...]) -> bool:
    return all(
        (3 * state + 1) == (1 << (gap + 1)) * states[(index + 1) % len(states)]
        for index, (state, gap) in enumerate(zip(states, gaps, strict=True))
    )


def crt_pair(residue_a: int, modulus_a: int, residue_b: int, modulus_b: int) -> tuple[int, int]:
    if math.gcd(modulus_a, modulus_b) != 1:
        raise ValueError("CRT moduli must be coprime")
    modulus = modulus_a * modulus_b
    multiplier = ((residue_b - residue_a) * pow(modulus_a, -1, modulus_b)) % modulus_b
    return (residue_a + modulus_a * multiplier) % modulus, modulus


def excursion_data(gaps: tuple[int, ...]) -> tuple[tuple[int, int, int], ...]:
    positive = tuple(index for index, gap in enumerate(gaps) if gap > 0)
    data = []
    for index, final_odd in enumerate(positive):
        previous_final = positive[index - 1]
        minimum_index = (previous_final + 1) % len(gaps)
        odd_length = (final_odd - previous_final) % len(gaps) or len(gaps)
        data.append((minimum_index, odd_length, gaps[final_odd]))
    return tuple(data)


def adjacent_cylinder(prev_odd: int, prev_even: int, odd_length: int, even_length: int) -> tuple[int, int]:
    modulus_three = 3**prev_odd
    residue_three = -pow(1 << prev_even, -1, modulus_three)
    modulus_two = 1 << (odd_length + even_length + 1)
    residue_two = (1 << odd_length) * pow(3**odd_length, -1, modulus_two) * (1 + (1 << even_length)) - 1
    return crt_pair(residue_three, modulus_three, residue_two, modulus_two)


def cylinder_capacity_holds(gaps: tuple[int, ...], states: tuple[int, ...]) -> bool:
    excursions = excursion_data(gaps)
    minima = tuple(states[minimum_index] for minimum_index, _odd, _even in excursions)
    x_min = min(states)
    types: dict[tuple[int, int, int, int], list[int]] = {}
    cylinders: dict[tuple[int, int, int, int], tuple[int, int]] = {}
    for index, (minimum_index, odd_length, even_length) in enumerate(excursions):
        _previous_index, prev_odd, prev_even = excursions[index - 1]
        excursion_type = (prev_odd, prev_even, odd_length, even_length)
        types.setdefault(excursion_type, []).append(states[minimum_index])
        cylinders[excursion_type] = adjacent_cylinder(*excursion_type)
    for threshold in sorted(set(minima)):
        actual = sum(value <= threshold for value in minima)
        capacity = 0
        for excursion_type, values in types.items():
            residue, modulus = cylinders[excursion_type]
            first = residue + max(0, (x_min - residue + modulus - 1) // modulus) * modulus
            available = 0 if first > threshold else 1 + (threshold - first) // modulus
            capacity += min(len(values), available)
        if actual > capacity:
            return False
    return True


def fingerprint(values: tuple[int, ...]) -> str:
    return hashlib.sha256(",".join(map(str, values)).encode()).hexdigest()


def update_extrema(totals: Totals, k_plateau: int, r_def: int) -> None:
    delta = k_plateau - r_def
    totals.min_k_plateau = k_plateau if totals.min_k_plateau is None else min(totals.min_k_plateau, k_plateau)
    totals.max_k_plateau = max(totals.max_k_plateau, k_plateau)
    totals.min_k_minus_r = delta if totals.min_k_minus_r is None else min(totals.min_k_minus_r, delta)
    totals.max_k_minus_r = delta if totals.max_k_minus_r is None else max(totals.max_k_minus_r, delta)


def record_skeleton(
    domain: Domain,
    *,
    z: int,
    design: str,
    sample_index: int,
    odd_lengths: tuple[int, ...],
    even_lengths: tuple[int, ...],
    totals: Totals,
) -> dict[str, object]:
    gaps = gap_word(odd_lengths, even_lengths)
    canonical = canonical_ab_bridge(gaps)
    bridge = canonical.bridge
    boundary = boundary_polynomial(bridge, u=domain.u, z=z)
    support = sum(value != 0 for value in boundary.coefficients)
    zero_gaps = boundary_zero_gaps(boundary.coefficients)
    primitive = is_primitive(gaps)
    plateau_ok = plateau_passes(domain.u, z, boundary.plateau_count)
    n = domain.u + z
    denominator = (1 << n) - 3**domain.u
    _, _, gamma = knight_unit(n, domain.u, denominator)
    boundary_zero = polynomial_evaluation_mod(boundary.coefficients, gamma, denominator) == 0
    rho = affine_return_numerator(canonical.rooted_g)
    affine_zero = rho % denominator == 0
    agreement = boundary_zero == affine_zero
    root = rho // denominator if affine_zero else 0
    states = odd_orbit(canonical.rooted_g, root) if root else None
    positive_least = bool(states and primitive and len(set(states)) == len(states))
    cylinder_run = bool(affine_zero and plateau_ok and positive_least)
    cylinder_ok = bool(states and cylinder_identities(canonical.rooted_g, states)) if cylinder_run else True
    capacity_ok = bool(states and cylinder_capacity_holds(canonical.rooted_g, states)) if cylinder_run else True

    totals.skeletons += 1
    totals.primitive_skeletons += primitive
    totals.plateau_passes += plateau_ok
    totals.plateau_rejections += not plateau_ok
    totals.admissibility_mismatches += not agreement
    totals.integer_admissible += affine_zero
    totals.positive_least_period_completions += positive_least
    totals.cylinder_checks += cylinder_run
    totals.cylinder_failures += cylinder_run and not (cylinder_ok and capacity_ok)
    update_extrema(totals, boundary.plateau_count, domain.r)

    return {
        "phase": domain.phase,
        "u": domain.u,
        "r_def": domain.r,
        "z": z,
        "n": n,
        "denominator_bits": denominator.bit_length(),
        "design": design,
        "sample_index": sample_index,
        "seed": domain.seed,
        "odd_lengths": json.dumps(odd_lengths),
        "even_lengths": json.dumps(even_lengths),
        "gap_word_sha256": fingerprint(gaps),
        "primitive_gap_word": int(primitive),
        "bridge_height": boundary.max_height,
        "k_plateau": boundary.plateau_count,
        "k_minus_r_def": boundary.plateau_count - domain.r,
        "boundary_support": support,
        "boundary_support_ok": int(support == boundary.plateau_count),
        "zero_source_gaps": json.dumps(zero_gaps),
        "max_zero_source_gap": max(zero_gaps, default=0),
        "plateau_pass": int(plateau_ok),
        "affine_residue_zero": int(affine_zero),
        "boundary_residue_zero": int(boundary_zero),
        "admissibility_agrees": int(agreement),
        "integer_admissible": int(affine_zero),
        "positive_least_period_completion": int(positive_least),
        "cylinder_checks_run": int(cylinder_run),
        "cylinder_identity_ok": int(cylinder_ok),
        "cylinder_capacity_ok": int(capacity_ok),
    }


def write_checkpoint(path: Path, status: str, totals: Totals, current: dict[str, object]) -> None:
    payload = {"status": status, "totals": vars(totals), "current": current, "updated_unix": time.time()}
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def write_manifest(path: Path, status: str, domain_path: Path, prefix: Path, totals: Totals) -> None:
    path.write_text(
        "\n".join(
            [
                "# AOP D2 Plateau--Cylinder Audit Operational Manifest",
                "",
                f"Status: {status}",
                "",
                f"- Domain: `{domain_path}`",
                f"- Streaming records: `{prefix}_records.csv`",
                f"- Checkpoint: `{prefix}_checkpoint.json`",
                f"- Log: `{prefix}.log`",
                "- Gate: D1 sparse-excess skeleton; canonical bridge; exact plateau prefilter; "
                "direct/boundary admissibility agreement; cylinder identities only on integral "
                "positive least-period completions.",
                f"- Terminal counters: `{json.dumps(vars(totals), sort_keys=True)}`",
                "",
            ]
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
            rng = random.Random(domain.seed)
            for even_excess in range(min(domain.max_even_excess, domain.u - 1 - domain.r) + 1):
                z = domain.r + even_excess
                n = domain.u + z
                if math.gcd(n, domain.u) != 1 or (1 << n) <= 3**domain.u:
                    continue
                seen: set[tuple[tuple[int, ...], tuple[int, ...]]] = set()
                skeletons = list(deterministic_skeletons(domain.u, domain.r, even_excess))
                for sample_index in range(domain.random_samples):
                    odd_lengths, even_lengths = random_skeleton(domain.u, domain.r, even_excess, rng)
                    skeletons.append(("random", odd_lengths, even_lengths))
                for sample_index, (design, odd_lengths, even_lengths) in enumerate(skeletons):
                    key = (odd_lengths, even_lengths)
                    if key in seen:
                        continue
                    seen.add(key)
                    writer.writerow(
                        record_skeleton(
                            domain,
                            z=z,
                            design=design,
                            sample_index=sample_index,
                            odd_lengths=odd_lengths,
                            even_lengths=even_lengths,
                            totals=totals,
                        )
                    )
                    handle.flush()
                    now = time.monotonic()
                    if (
                        totals.skeletons % args.checkpoint_interval == 0
                        or now - last_heartbeat >= args.heartbeat_seconds
                    ):
                        current = {
                            "domain_index": domain_index,
                            "u": domain.u,
                            "r": domain.r,
                            "z": z,
                            "skeletons": totals.skeletons,
                        }
                        write_checkpoint(checkpoint_path, "running", totals, current)
                        print(
                            f"[heartbeat] domain={domain_index}/{len(domains)} u={domain.u} r={domain.r} z={z} "
                            f"skeletons={totals.skeletons} plateau_reject={totals.plateau_rejections} "
                            f"admissible={totals.integer_admissible} mismatches={totals.admissibility_mismatches}",
                            file=out,
                            flush=True,
                        )
                        last_heartbeat = now
                totals.rows_completed += 1
            totals.domains_completed += 1
            print(
                f"[domain] phase={domain.phase} u={domain.u} r={domain.r} completed={totals.domains_completed}",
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
