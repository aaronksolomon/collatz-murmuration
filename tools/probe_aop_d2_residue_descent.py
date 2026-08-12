#!/usr/bin/env python3
"""Audit exact residue-deficit descent on D1 sparse-excess skeletons.

Discovery rows are exhaustively enumerated and their complete legal one-move
graphs are checked for nonglobal local minima. Validation rows use fixed-seed
multi-start beam descent with sampled legal moves. Every decision uses the
exact Knight-boundary obstruction ``Q(gamma) mod D`` and exact deficit
``D/gcd(D,Q(gamma))``. Only zero obstruction may enter the integral-orbit and
cylinder gate supplied by the preceding D2 audit.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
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

from tools.probe_aop_d2_plateau_cylinder import (  # noqa: E402
    affine_return_numerator,
    cylinder_capacity_holds,
    cylinder_identities,
    gap_word,
    odd_orbit,
    plateau_passes,
)
from tools.probe_central_bridge_falsification import boundary_polynomial  # noqa: E402
from tools.probe_constrained_rho_floor_loss import (  # noqa: E402
    bridge_from_rooted,
    rotate,
    walk_height_numerators,
)
from tools.probe_singleton_knight_census import knight_unit  # noqa: E402

RECORD_FIELDS = [
    "phase",
    "mode",
    "u",
    "r_def",
    "z",
    "n",
    "candidate_id",
    "parent_id",
    "seed_index",
    "depth",
    "move",
    "odd_lengths",
    "even_lengths",
    "bridge_height",
    "k_plateau",
    "plateau_pass",
    "zero_bridge",
    "obstruction_zero",
    "obstruction_gcd",
    "obstruction_gcd_bits",
    "deficit",
    "deficit_bits",
    "deficit_fingerprint",
    "best_so_far",
    "integer_completion",
    "cylinder_gate_ok",
]

ROW_FIELDS = [
    "phase",
    "mode",
    "u",
    "r_def",
    "z",
    "candidates_evaluated",
    "unique_candidates",
    "plateau_rejections",
    "zero_bridges",
    "obstruction_hits",
    "best_gcd_bits",
    "best_deficit_bits",
    "global_minimum_count",
    "local_minimum_count",
    "nonglobal_local_minima",
    "beam_terminal_count",
    "beam_best_improvements",
]


@dataclass(frozen=True)
class Domain:
    phase: str
    mode: str
    u: int
    r: int
    z: int
    seed: int
    seed_count: int
    beam_width: int
    max_depth: int
    neighbors_per_candidate: int


@dataclass(frozen=True)
class Candidate:
    odd: tuple[int, ...]
    even: tuple[int, ...]


@dataclass(frozen=True)
class Evaluation:
    candidate_id: str
    bridge_height: int
    k_plateau: int
    plateau_pass: bool
    zero_bridge: bool
    obstruction: int
    obstruction_gcd: int
    deficit: int
    integer_completion: bool
    cylinder_gate_ok: bool


@dataclass
class Totals:
    rows_completed: int = 0
    candidates_evaluated: int = 0
    unique_candidates: int = 0
    plateau_rejections: int = 0
    zero_bridges: int = 0
    obstruction_hits: int = 0
    integer_completions: int = 0
    cylinder_failures: int = 0
    discovery_local_minima: int = 0
    discovery_nonglobal_local_minima: int = 0
    validation_beam_improvements: int = 0


def load_domains(path: Path) -> list[Domain]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    domains = [
        Domain(
            phase=row["phase"],
            mode=row["mode"],
            u=int(row["u"]),
            r=int(row["r"]),
            z=int(row["z"]),
            seed=int(row["seed"]),
            seed_count=int(row["seed_count"]),
            beam_width=int(row["beam_width"]),
            max_depth=int(row["max_depth"]),
            neighbors_per_candidate=int(row["neighbors_per_candidate"]),
        )
        for row in rows
    ]
    if not domains:
        raise ValueError("domain CSV is empty")
    for domain in domains:
        if domain.phase not in {"discovery", "validation"}:
            raise ValueError("invalid phase")
        if domain.mode not in {"exhaustive", "beam"}:
            raise ValueError("invalid mode")
        if not 0 < domain.r <= domain.u < 2 * domain.r or not domain.r <= domain.z < domain.u:
            raise ValueError("domain is outside the sparse-excess positive row")
        if math.gcd(domain.u, domain.z) != 1:
            raise ValueError("domain row must be coprime")
        if (1 << (domain.u + domain.z)) <= 3**domain.u:
            raise ValueError("domain must have positive D")
    return domains


def least_rotation(values: tuple[tuple[int, int], ...]) -> tuple[tuple[int, int], ...]:
    """Return the lexicographically least cyclic rotation by Booth's algorithm."""
    size = len(values)
    doubled = values + values
    left, right, offset = 0, 1, 0
    while left < size and right < size and offset < size:
        a, b = doubled[left + offset], doubled[right + offset]
        if a == b:
            offset += 1
            continue
        if a > b:
            left += offset + 1
            if left == right:
                left += 1
        else:
            right += offset + 1
            if left == right:
                right += 1
        offset = 0
    start = min(left, right)
    return doubled[start : start + size]


def normalize(candidate: Candidate) -> Candidate:
    pairs = least_rotation(tuple(zip(candidate.odd, candidate.even, strict=True)))
    return Candidate(tuple(pair[0] for pair in pairs), tuple(pair[1] for pair in pairs))


def candidate_id(candidate: Candidate) -> str:
    payload = ";".join(f"{odd}:{even}" for odd, even in zip(candidate.odd, candidate.even, strict=True))
    return hashlib.sha256(payload.encode()).hexdigest()[:24]


def integer_fingerprint(value: int) -> str:
    payload = value.to_bytes(max(1, (value.bit_length() + 7) // 8), "big")
    return hashlib.sha256(payload).hexdigest()[:20]


def rooted_bridge(gaps: tuple[int, ...]) -> tuple[tuple[int, ...], tuple[int, ...]]:
    heights = walk_height_numerators(gaps)
    root = next(index for index, height in enumerate(heights) if height == max(heights))
    rooted = rotate(gaps, root)
    bridge = bridge_from_rooted(rooted)
    if any(height < 0 for height in bridge):
        raise ArithmeticError("maximum-walk root produced a negative bridge")
    return rooted, bridge


def sparse_evaluation(coefficients: tuple[int, ...], powers: tuple[int, ...], modulus: int) -> int:
    return sum(coefficient * powers[index] for index, coefficient in enumerate(coefficients) if coefficient) % modulus


def evaluate(candidate: Candidate, domain: Domain, powers: tuple[int, ...], denominator: int) -> Evaluation:
    candidate = normalize(candidate)
    gaps = gap_word(candidate.odd, candidate.even)
    rooted, bridge = rooted_bridge(gaps)
    boundary = boundary_polynomial(bridge, u=domain.u, z=domain.z)
    obstruction = sparse_evaluation(boundary.coefficients, powers, denominator)
    obstruction_gcd = math.gcd(denominator, obstruction)
    deficit = denominator // obstruction_gcd
    zero_bridge = boundary.max_height == 0
    plateau_ok = plateau_passes(domain.u, domain.z, boundary.plateau_count)
    rho = affine_return_numerator(rooted)
    affine_hit = rho % denominator == 0
    if affine_hit != (obstruction == 0):
        raise ArithmeticError("direct affine and boundary admissibility disagree")
    gate_eligible = affine_hit and plateau_ok and not zero_bridge
    states = odd_orbit(rooted, rho // denominator) if gate_eligible else None
    integer_completion = bool(states and len(set(states)) == len(states))
    cylinder_ok = True
    if integer_completion:
        cylinder_ok = bool(states and cylinder_identities(rooted, states) and cylinder_capacity_holds(rooted, states))
    return Evaluation(
        candidate_id=candidate_id(candidate),
        bridge_height=boundary.max_height,
        k_plateau=boundary.plateau_count,
        plateau_pass=plateau_ok,
        zero_bridge=zero_bridge,
        obstruction=obstruction,
        obstruction_gcd=obstruction_gcd,
        deficit=deficit,
        integer_completion=integer_completion,
        cylinder_gate_ok=cylinder_ok,
    )


def weak_extra_vectors(total: int, size: int) -> Iterator[tuple[int, ...]]:
    for positions in itertools.combinations_with_replacement(range(size), total):
        values = [0] * size
        for position in positions:
            values[position] += 1
        yield tuple(values)


def exhaustive_candidates(domain: Domain) -> tuple[Candidate, ...]:
    candidates: dict[str, Candidate] = {}
    for odd_positions in itertools.combinations(range(domain.r), domain.u - domain.r):
        odd = [1] * domain.r
        for position in odd_positions:
            odd[position] = 2
        for extras in weak_extra_vectors(domain.z - domain.r, domain.r):
            candidate = normalize(Candidate(tuple(odd), tuple(1 + value for value in extras)))
            candidates.setdefault(candidate_id(candidate), candidate)
    return tuple(candidates.values())


def all_neighbors(candidate: Candidate) -> Iterator[tuple[str, Candidate]]:
    size = len(candidate.odd)
    for left in range(size):
        for right in range(left + 1, size):
            if candidate.odd[left] == candidate.odd[right]:
                continue
            odd = list(candidate.odd)
            odd[left], odd[right] = odd[right], odd[left]
            yield f"odd_swap:{left}:{right}", normalize(Candidate(tuple(odd), candidate.even))
    for source in range(size):
        if candidate.even[source] <= 1:
            continue
        for target in range(size):
            if source == target:
                continue
            even = list(candidate.even)
            even[source] -= 1
            even[target] += 1
            yield f"even_move:{source}:{target}", normalize(Candidate(candidate.odd, tuple(even)))


def sampled_neighbors(candidate: Candidate, count: int, rng: random.Random) -> tuple[tuple[str, Candidate], ...]:
    moves: dict[str, tuple[str, Candidate]] = {}
    odd_one = [index for index, value in enumerate(candidate.odd) if value == 1]
    odd_two = [index for index, value in enumerate(candidate.odd) if value == 2]
    even_sources = [index for index, value in enumerate(candidate.even) if value > 1]
    attempts = 0
    while len(moves) < count and attempts < max(100, 20 * count):
        attempts += 1
        if odd_one and odd_two and (not even_sources or rng.random() < 0.7):
            left, right = rng.choice(odd_one), rng.choice(odd_two)
            odd = list(candidate.odd)
            odd[left], odd[right] = odd[right], odd[left]
            move = f"odd_swap:{left}:{right}"
            neighbor = normalize(Candidate(tuple(odd), candidate.even))
        elif even_sources:
            source = rng.choice(even_sources)
            target = rng.randrange(len(candidate.even) - 1)
            if target >= source:
                target += 1
            even = list(candidate.even)
            even[source] -= 1
            even[target] += 1
            move = f"even_move:{source}:{target}"
            neighbor = normalize(Candidate(candidate.odd, tuple(even)))
        else:
            break
        moves.setdefault(candidate_id(neighbor), (move, neighbor))
    return tuple(moves.values())


def random_candidate(domain: Domain, rng: random.Random) -> Candidate:
    odd = [1] * domain.r
    for position in rng.sample(range(domain.r), domain.u - domain.r):
        odd[position] = 2
    even = [1] * domain.r
    for _ in range(domain.z - domain.r):
        even[rng.randrange(domain.r)] += 1
    return normalize(Candidate(tuple(odd), tuple(even)))


def objective(evaluation: Evaluation) -> tuple[int, int]:
    return evaluation.deficit.bit_length(), evaluation.deficit


def score(evaluation: Evaluation) -> tuple[int, int, str]:
    return (
        *objective(evaluation),
        evaluation.candidate_id,
    )


def record(
    writer: csv.DictWriter,
    handle: TextIO,
    domain: Domain,
    candidate: Candidate,
    evaluation: Evaluation,
    *,
    parent_id: str,
    seed_index: int,
    depth: int,
    move: str,
    best_so_far: bool,
) -> None:
    writer.writerow(
        {
            "phase": domain.phase,
            "mode": domain.mode,
            "u": domain.u,
            "r_def": domain.r,
            "z": domain.z,
            "n": domain.u + domain.z,
            "candidate_id": evaluation.candidate_id,
            "parent_id": parent_id,
            "seed_index": seed_index,
            "depth": depth,
            "move": move,
            "odd_lengths": json.dumps(candidate.odd),
            "even_lengths": json.dumps(candidate.even),
            "bridge_height": evaluation.bridge_height,
            "k_plateau": evaluation.k_plateau,
            "plateau_pass": int(evaluation.plateau_pass),
            "zero_bridge": int(evaluation.zero_bridge),
            "obstruction_zero": int(evaluation.obstruction == 0),
            "obstruction_gcd": evaluation.obstruction_gcd,
            "obstruction_gcd_bits": evaluation.obstruction_gcd.bit_length(),
            "deficit": evaluation.deficit,
            "deficit_bits": evaluation.deficit.bit_length(),
            "deficit_fingerprint": integer_fingerprint(evaluation.deficit),
            "best_so_far": int(best_so_far),
            "integer_completion": int(evaluation.integer_completion),
            "cylinder_gate_ok": int(evaluation.cylinder_gate_ok),
        }
    )
    handle.flush()


def update_totals(totals: Totals, evaluation: Evaluation) -> None:
    totals.candidates_evaluated += 1
    totals.plateau_rejections += not evaluation.plateau_pass
    totals.zero_bridges += evaluation.zero_bridge
    totals.obstruction_hits += evaluation.obstruction == 0
    totals.integer_completions += evaluation.integer_completion
    totals.cylinder_failures += evaluation.integer_completion and not evaluation.cylinder_gate_ok


def row_context(domain: Domain) -> tuple[int, tuple[int, ...]]:
    denominator = (1 << (domain.u + domain.z)) - 3**domain.u
    _, _, gamma = knight_unit(domain.u + domain.z, domain.u, denominator)
    powers = tuple(pow(gamma, exponent, denominator) for exponent in range(domain.u))
    return denominator, powers


def run_exhaustive(domain: Domain, writer: csv.DictWriter, handle: TextIO, totals: Totals) -> dict[str, object]:
    denominator, powers = row_context(domain)
    candidates = exhaustive_candidates(domain)
    evaluations = {
        candidate_id(candidate): evaluate(candidate, domain, powers, denominator) for candidate in candidates
    }
    best = min(objective(value) for value in evaluations.values())
    local_minima = 0
    nonglobal = 0
    for candidate in candidates:
        evaluation = evaluations[candidate_id(candidate)]
        neighbor_objectives = [
            objective(evaluations[candidate_id(neighbor)]) for _move, neighbor in all_neighbors(candidate)
        ]
        is_local = not neighbor_objectives or all(
            objective(evaluation) <= neighbor_objective for neighbor_objective in neighbor_objectives
        )
        is_global = objective(evaluation) == best
        local_minima += is_local
        nonglobal += is_local and not is_global
        record(
            writer,
            handle,
            domain,
            candidate,
            evaluation,
            parent_id="",
            seed_index=-1,
            depth=0,
            move="exhaustive",
            best_so_far=is_global,
        )
        update_totals(totals, evaluation)
    totals.unique_candidates += len(candidates)
    totals.discovery_local_minima += local_minima
    totals.discovery_nonglobal_local_minima += nonglobal
    best_evaluation = min(evaluations.values(), key=score)
    return {
        "candidates_evaluated": len(candidates),
        "unique_candidates": len(candidates),
        "plateau_rejections": sum(not value.plateau_pass for value in evaluations.values()),
        "zero_bridges": sum(value.zero_bridge for value in evaluations.values()),
        "obstruction_hits": sum(value.obstruction == 0 for value in evaluations.values()),
        "best_gcd_bits": best_evaluation.obstruction_gcd.bit_length(),
        "best_deficit_bits": best_evaluation.deficit.bit_length(),
        "global_minimum_count": sum(objective(value) == best for value in evaluations.values()),
        "local_minimum_count": local_minima,
        "nonglobal_local_minima": nonglobal,
        "beam_terminal_count": 0,
        "beam_best_improvements": 0,
    }


def run_beam(  # noqa: C901
    domain: Domain,
    writer: csv.DictWriter,
    handle: TextIO,
    totals: Totals,
    out: TextIO,
) -> dict[str, object]:
    denominator, powers = row_context(domain)
    rng = random.Random(domain.seed)
    seeds: dict[str, Candidate] = {}
    while len(seeds) < domain.seed_count:
        candidate = random_candidate(domain, rng)
        seeds.setdefault(candidate_id(candidate), candidate)
    visited: dict[str, Evaluation] = {}
    beam = tuple(seeds.values())
    best_evaluation: Evaluation | None = None
    improvements = 0
    evaluated_count = 0
    for depth in range(domain.max_depth + 1):
        frontier: dict[str, tuple[Candidate, str, str, int]] = {}
        if depth == 0:
            for seed_index, candidate in enumerate(beam):
                frontier[candidate_id(candidate)] = (candidate, "", "seed", seed_index)
        else:
            for seed_index, parent in enumerate(beam):
                for move, neighbor in sampled_neighbors(parent, domain.neighbors_per_candidate, rng):
                    frontier.setdefault(candidate_id(neighbor), (neighbor, candidate_id(parent), move, seed_index))
        ranked: list[tuple[Evaluation, Candidate]] = []
        for identifier, (candidate, parent_id, move, seed_index) in frontier.items():
            if identifier in visited:
                continue
            evaluation = evaluate(candidate, domain, powers, denominator)
            visited[identifier] = evaluation
            evaluated_count += 1
            improved = best_evaluation is None or objective(evaluation) < objective(best_evaluation)
            if improved:
                best_evaluation = evaluation
                improvements += depth > 0
                totals.validation_beam_improvements += depth > 0
            record(
                writer,
                handle,
                domain,
                candidate,
                evaluation,
                parent_id=parent_id,
                seed_index=seed_index,
                depth=depth,
                move=move,
                best_so_far=improved,
            )
            update_totals(totals, evaluation)
            parent_improved = not parent_id or objective(evaluation) < objective(visited[parent_id])
            if evaluation.plateau_pass and not evaluation.zero_bridge and parent_improved:
                ranked.append((evaluation, candidate))
        print(
            f"[beam] u={domain.u} r={domain.r} z={domain.z} depth={depth} "
            f"frontier={len(frontier)} new={len(ranked)} visited={len(visited)} "
            f"best_deficit_bits={best_evaluation.deficit.bit_length() if best_evaluation else 'NA'}",
            file=out,
            flush=True,
        )
        if best_evaluation is not None and best_evaluation.obstruction == 0:
            break
        if not ranked:
            break
        ranked.sort(key=lambda item: score(item[0]))
        beam = tuple(candidate for _evaluation, candidate in ranked[: domain.beam_width])
    totals.unique_candidates += len(visited)
    if best_evaluation is None:
        raise ArithmeticError("beam evaluated no candidates")
    return {
        "candidates_evaluated": evaluated_count,
        "unique_candidates": len(visited),
        "plateau_rejections": sum(not value.plateau_pass for value in visited.values()),
        "zero_bridges": sum(value.zero_bridge for value in visited.values()),
        "obstruction_hits": sum(value.obstruction == 0 for value in visited.values()),
        "best_gcd_bits": best_evaluation.obstruction_gcd.bit_length(),
        "best_deficit_bits": best_evaluation.deficit.bit_length(),
        "global_minimum_count": "",
        "local_minimum_count": "",
        "nonglobal_local_minima": "",
        "beam_terminal_count": len(beam),
        "beam_best_improvements": improvements,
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
                "# AOP D2 Residue-Deficit Descent Audit 02 Operational Manifest",
                "",
                f"Status: {status}",
                "",
                f"- Domain: `{domain_path}`",
                f"- Evaluated-candidate stream: `{prefix}_records.csv`",
                f"- Row summaries: `{prefix}_rows.csv`",
                f"- Checkpoint: `{prefix}_checkpoint.json`",
                f"- Log: `{prefix}.log`",
                "- Exact score: D/gcd(D,Q(gamma)); centered residue is not used.",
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
    rows_path = Path(f"{prefix}_rows.csv")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    manifest_path = Path(f"{prefix}_summary.md")
    totals = Totals()
    with (
        records_path.open("w", newline="", encoding="utf-8") as record_handle,
        rows_path.open("w", newline="", encoding="utf-8") as row_handle,
    ):
        record_writer = csv.DictWriter(record_handle, fieldnames=RECORD_FIELDS)
        row_writer = csv.DictWriter(row_handle, fieldnames=ROW_FIELDS)
        record_writer.writeheader()
        row_writer.writeheader()
        record_handle.flush()
        row_handle.flush()
        write_checkpoint(checkpoint_path, "starting", totals, {})
        write_manifest(manifest_path, "running", args.domain, prefix, totals)
        for index, domain in enumerate(domains, start=1):
            before = totals.candidates_evaluated
            summary = (
                run_exhaustive(domain, record_writer, record_handle, totals)
                if domain.mode == "exhaustive"
                else run_beam(domain, record_writer, record_handle, totals, out)
            )
            row_writer.writerow(
                {"phase": domain.phase, "mode": domain.mode, "u": domain.u, "r_def": domain.r, "z": domain.z, **summary}
            )
            row_handle.flush()
            totals.rows_completed += 1
            write_checkpoint(checkpoint_path, "running", totals, {"row_index": index, "u": domain.u, "z": domain.z})
            print(
                f"[row] {index}/{len(domains)} phase={domain.phase} mode={domain.mode} u={domain.u} "
                f"r={domain.r} z={domain.z} evaluated={totals.candidates_evaluated - before} "
                f"best_deficit_bits={summary['best_deficit_bits']} hits={summary['obstruction_hits']} "
                f"nonglobal_local={summary['nonglobal_local_minima']}",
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
    return parser.parse_args()


if __name__ == "__main__":
    run_probe(parse_args())
