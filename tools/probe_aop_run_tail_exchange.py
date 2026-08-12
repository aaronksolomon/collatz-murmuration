#!/usr/bin/env python3
"""Probe the exact one-box exchange geometry of the AOP-R9.1 profiles.

Round 01 falsified unconditional front-loading.  This probe enumerates the
entire profile graph for each preregistered triple, orients every legal
one-box exchange by exact rational arithmetic, and tests whether the
exchange-local maxima are exactly the global maxima.  It also tests whether a
deterministic improving walk from the front-loaded profile reaches a global
maximum.  Decimal logs are not used for any decision.
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Iterator, TextIO

import gmpy2

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_aop_run_tail_extremizer import (
    Domain,
    cleared_score,
    enumerate_profiles,
    front_loaded_profile,
    load_domains,
    score_fingerprint,
)

PROFILE_FIELDS = ["phase", "x_min", "u", "r", "profile_index", "profile", "score_fingerprint"]
EDGE_FIELDS = [
    "phase",
    "x_min",
    "u",
    "r",
    "source_profile",
    "target_profile",
    "source_level",
    "target_level",
    "source_level_value",
    "target_level_value",
    "exchange_relation",
    "ratio_fingerprint",
    "ratio_numerator_bits",
    "ratio_denominator_bits",
    "identity_ok",
]
SUMMARY_FIELDS = [
    "phase",
    "x_min",
    "u",
    "r",
    "profiles_seen",
    "edges_seen",
    "global_maximizer_count",
    "global_maximizers",
    "local_maximizer_count",
    "local_maximizers",
    "local_equals_global",
    "front_loaded_profile",
    "greedy_endpoint",
    "greedy_steps",
    "greedy_reaches_global",
    "exchange_identity_failures",
]


@dataclass
class Totals:
    triples_completed: int = 0
    profiles_seen: int = 0
    edges_seen: int = 0
    improving_edges: int = 0
    worsening_edges: int = 0
    exchange_ties: int = 0
    local_global_counterexamples: int = 0
    greedy_counterexamples: int = 0
    exchange_identity_checks: int = 0
    exchange_identity_skips: int = 0
    exchange_identity_failures: int = 0


def profile_text(profile: tuple[int, ...]) -> str:
    return ";".join(map(str, profile))


def one_box_neighbors(profile: tuple[int, ...]) -> Iterator[tuple[int, int, tuple[int, ...]]]:
    """Yield all legal transfers of one unit between nonfixed profile levels."""
    padded = list(profile) + [0]
    emitted: set[tuple[int, ...]] = set()
    for source_index in range(1, len(profile)):
        for target_index in range(1, len(profile) + 1):
            if source_index == target_index:
                continue
            candidate = padded.copy()
            candidate[source_index] -= 1
            candidate[target_index] += 1
            while candidate and candidate[-1] == 0:
                candidate.pop()
            if any(value <= 0 for value in candidate):
                continue
            target = tuple(candidate)
            if target in emitted or target[0] != profile[0] or sum(target) != sum(profile):
                continue
            if any(left < right for left, right in zip(target, target[1:])):
                continue
            emitted.add(target)
            yield source_index + 1, target_index + 1, target


def right_exchange_ratio(profile: tuple[int, ...], level_j: int, x_min: int) -> Fraction:
    """Return target/source score ratio with the adjacent weights cleared."""
    index = level_j - 1
    if not 1 <= index < len(profile):
        raise ValueError("exchange level must be at least two and present in profile")
    b_j = profile[index]
    b_next = profile[index + 1] if index + 1 < len(profile) else 0
    if b_j - b_next < 2:
        raise ValueError("exchange is not legal")
    coefficient = 3 * (1 << (level_j - 1))
    current = x_min + coefficient * b_j
    reduced = x_min + coefficient * (b_j - 1)
    next_current = x_min + 2 * coefficient * b_next
    next_increased = x_min + 2 * coefficient * (b_next + 1)
    return Fraction(reduced, current) ** 3 * Fraction(next_increased, next_current)


def one_box_exchange_ratio(
    source: tuple[int, ...], target: tuple[int, ...], source_level: int, target_level: int, x_min: int
) -> gmpy2.mpq:
    """Return an exact cleared-weight target/source ratio for a one-box move."""
    depth = max(len(source), len(target))
    ratio = gmpy2.mpq(1)
    for level in (source_level, target_level):
        coefficient = 3 * (1 << (level - 1))
        source_value = source[level - 1] if level <= len(source) else 0
        target_value = target[level - 1] if level <= len(target) else 0
        ratio *= gmpy2.mpq(x_min + coefficient * target_value, x_min + coefficient * source_value) ** (
            3 ** (depth - level)
        )
    return ratio


def relation(left: Fraction, right: Fraction) -> str:
    return "gt" if left > right else "lt" if left < right else "eq"


def adjacent_graph(
    profiles: tuple[tuple[int, ...], ...], scores: dict[tuple[int, ...], Fraction] | None, x_min: int
) -> tuple[
    dict[tuple[int, ...], set[tuple[int, ...]]],
    list[tuple[tuple[int, ...], tuple[int, ...], int, int, Fraction, bool | None]],
]:
    neighbors = {profile: set() for profile in profiles}
    edges: list[tuple[tuple[int, ...], tuple[int, ...], int, int, Fraction, bool | None]] = []
    emitted: set[frozenset[tuple[int, ...]]] = set()
    for source in profiles:
        for source_level, target_level, target in one_box_neighbors(source):
            edge_key = frozenset((source, target))
            if edge_key in emitted:
                continue
            emitted.add(edge_key)
            neighbors[source].add(target)
            neighbors[target].add(source)
            ratio = one_box_exchange_ratio(source, target, source_level, target_level, x_min)
            identity_ok = (
                None if scores is None else relation(ratio, Fraction(1)) == relation(scores[target], scores[source])
            )
            edges.append((source, target, source_level, target_level, ratio, identity_ok))
    return neighbors, edges


def greedy_endpoint(
    start: tuple[int, ...],
    neighbors: dict[tuple[int, ...], set[tuple[int, ...]]],
    scores: dict[tuple[int, ...], Fraction],
) -> tuple[tuple[int, ...], int]:
    current = start
    steps = 0
    while improving := [neighbor for neighbor in neighbors[current] if scores[neighbor] > scores[current]]:
        current = max(improving, key=lambda profile: (scores[profile], profile))
        steps += 1
    return current, steps


def oriented_improvements(
    profiles: tuple[tuple[int, ...], ...],
    edges: list[tuple[tuple[int, ...], tuple[int, ...], int, int, Fraction, bool | None]],
) -> dict[tuple[int, ...], list[tuple[tuple[int, ...], Fraction]]]:
    improving = {profile: [] for profile in profiles}
    for source, target, _source_level, _target_level, ratio, _identity_ok in edges:
        if ratio > 1:
            improving[source].append((target, ratio))
        elif ratio < 1:
            improving[target].append((source, 1 / ratio))
    return improving


def greedy_endpoint_by_exchange(
    start: tuple[int, ...], improving: dict[tuple[int, ...], list[tuple[tuple[int, ...], Fraction]]]
) -> tuple[tuple[int, ...], int]:
    current = start
    steps = 0
    while improving[current]:
        current = max(improving[current], key=lambda item: (item[1], item[0]))[0]
        steps += 1
    return current, steps


def write_checkpoint(path: Path, *, status: str, totals: Totals, current: dict[str, object]) -> None:
    payload = {"status": status, "totals": vars(totals), "current": current, "updated_unix": time.time()}
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def write_manifest(path: Path, *, status: str, domain_path: Path, prefix: Path, totals: Totals) -> None:
    path.write_text(
        "\n".join(
            [
                "# AOP D1 One-Box Exchange Round 02 Operational Manifest",
                "",
                f"Status: {status}",
                "",
                f"Exact domain: every profile on every triple in `{domain_path}`.",
                "",
                "Falsification targets: exchange-local maxima differing from global maxima; "
                "improving-walk endpoint not globally maximal; exchange-ratio identity failure.",
                "",
                f"- Profile stream: `{prefix}_profiles.csv`",
                f"- Exchange stream: `{prefix}_edges.csv`",
                f"- Triple summaries: `{prefix}_triples.csv`",
                f"- Checkpoint: `{prefix}_checkpoint.json`",
                f"- Log: `{prefix}.log`",
                f"- Terminal counters: `{json.dumps(vars(totals), sort_keys=True)}`",
                "",
            ]
        ),
        encoding="utf-8",
    )


def run_domain(
    domain: Domain,
    *,
    profile_writer: csv.DictWriter,
    profile_handle: TextIO,
    edge_writer: csv.DictWriter,
    edge_handle: TextIO,
    summary_writer: csv.DictWriter,
    summary_handle: TextIO,
    checkpoint_path: Path,
    totals: Totals,
    checkpoint_interval: int,
    heartbeat_seconds: float,
    out: TextIO,
) -> None:
    depth = domain.u - domain.r + 1
    profiles = tuple(enumerate_profiles(domain.u, domain.r))
    materialize_full_scores = depth <= 11 and domain.x_min.bit_length() <= 32
    scores: dict[tuple[int, ...], Fraction] | None = {} if materialize_full_scores else None
    last_heartbeat = time.monotonic()
    for profile_index, profile in enumerate(profiles, start=1):
        score = cleared_score(profile, domain.x_min, depth) if materialize_full_scores else None
        if scores is not None and score is not None:
            scores[profile] = score
        profile_writer.writerow(
            {
                **vars(domain),
                "profile_index": profile_index,
                "profile": profile_text(profile),
                "score_fingerprint": "not_materialized_depth12" if score is None else score_fingerprint(score),
            }
        )
        profile_handle.flush()
        totals.profiles_seen += 1
        if profile_index % checkpoint_interval == 0 or time.monotonic() - last_heartbeat >= heartbeat_seconds:
            write_checkpoint(
                checkpoint_path,
                status="running",
                totals=totals,
                current={**vars(domain), "stage": "profiles", "profiles_seen": profile_index},
            )
            print(
                f"[heartbeat] phase={domain.phase} x_min={domain.x_min} u={domain.u} "
                f"r={domain.r} profiles={profile_index}/{len(profiles)}",
                file=out,
                flush=True,
            )
            last_heartbeat = time.monotonic()

    _neighbors, edges = adjacent_graph(profiles, scores, domain.x_min)
    for edge_index, (source, target, source_level, target_level, ratio, identity_ok) in enumerate(edges, start=1):
        edge_writer.writerow(
            {
                **vars(domain),
                "source_profile": profile_text(source),
                "target_profile": profile_text(target),
                "source_level": source_level,
                "target_level": target_level,
                "source_level_value": source[source_level - 1],
                "target_level_value": source[target_level - 1] if target_level <= len(source) else 0,
                "exchange_relation": relation(ratio, Fraction(1)),
                "ratio_fingerprint": score_fingerprint(ratio),
                "ratio_numerator_bits": ratio.numerator.bit_length(),
                "ratio_denominator_bits": ratio.denominator.bit_length(),
                "identity_ok": "not_run_depth12" if identity_ok is None else str(identity_ok).lower(),
            }
        )
        edge_handle.flush()
        totals.edges_seen += 1
        totals.improving_edges += ratio > 1
        totals.worsening_edges += ratio < 1
        totals.exchange_ties += ratio == 1
        totals.exchange_identity_checks += identity_ok is not None
        totals.exchange_identity_skips += identity_ok is None
        totals.exchange_identity_failures += identity_ok is False
        if edge_index % checkpoint_interval == 0:
            write_checkpoint(
                checkpoint_path,
                status="running",
                totals=totals,
                current={**vars(domain), "stage": "edges", "edges_seen": edge_index},
            )

    improving = oriented_improvements(profiles, edges)
    local_maxima = {profile for profile in profiles if not improving[profile]}
    if len(local_maxima) == 1:
        global_maxima = set(local_maxima)
    else:
        local_scores = (
            scores
            if scores is not None
            else {profile: cleared_score(profile, domain.x_min, depth) for profile in local_maxima}
        )
        best = max(local_scores[profile] for profile in local_maxima)
        global_maxima = {profile for profile in local_maxima if local_scores[profile] == best}
    local_equals_global = local_maxima == global_maxima
    totals.local_global_counterexamples += not local_equals_global
    start = front_loaded_profile(domain.u, domain.r)
    endpoint, steps = greedy_endpoint_by_exchange(start, improving)
    greedy_reaches_global = endpoint in global_maxima
    totals.greedy_counterexamples += not greedy_reaches_global
    totals.triples_completed += 1

    summary_writer.writerow(
        {
            **vars(domain),
            "profiles_seen": len(profiles),
            "edges_seen": len(edges),
            "global_maximizer_count": len(global_maxima),
            "global_maximizers": "|".join(sorted(map(profile_text, global_maxima))),
            "local_maximizer_count": len(local_maxima),
            "local_maximizers": "|".join(sorted(map(profile_text, local_maxima))),
            "local_equals_global": str(local_equals_global).lower(),
            "front_loaded_profile": profile_text(start),
            "greedy_endpoint": profile_text(endpoint),
            "greedy_steps": steps,
            "greedy_reaches_global": str(greedy_reaches_global).lower(),
            "exchange_identity_failures": sum(edge[5] is False for edge in edges),
        }
    )
    summary_handle.flush()
    print(
        f"[triple] phase={domain.phase} x_min={domain.x_min} u={domain.u} r={domain.r} "
        f"profiles={len(profiles)} edges={len(edges)} global={len(global_maxima)} local={len(local_maxima)} "
        f"local_ok={local_equals_global} greedy_ok={greedy_reaches_global}",
        file=out,
        flush=True,
    )


def run_probe(args: argparse.Namespace, *, out: TextIO | None = None) -> Totals:
    out = out or sys.stdout
    domains = load_domains(args.domain)
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    manifest_path = Path(f"{prefix}_summary.md")
    totals = Totals()
    with (
        Path(f"{prefix}_profiles.csv").open("w", newline="", encoding="utf-8") as profile_handle,
        Path(f"{prefix}_edges.csv").open("w", newline="", encoding="utf-8") as edge_handle,
        Path(f"{prefix}_triples.csv").open("w", newline="", encoding="utf-8") as summary_handle,
    ):
        profile_writer = csv.DictWriter(profile_handle, fieldnames=PROFILE_FIELDS)
        edge_writer = csv.DictWriter(edge_handle, fieldnames=EDGE_FIELDS)
        summary_writer = csv.DictWriter(summary_handle, fieldnames=SUMMARY_FIELDS)
        profile_writer.writeheader()
        edge_writer.writeheader()
        summary_writer.writeheader()
        profile_handle.flush()
        edge_handle.flush()
        summary_handle.flush()
        write_checkpoint(checkpoint_path, status="starting", totals=totals, current={})
        write_manifest(manifest_path, status="running", domain_path=args.domain, prefix=prefix, totals=totals)
        for domain in domains:
            run_domain(
                domain,
                profile_writer=profile_writer,
                profile_handle=profile_handle,
                edge_writer=edge_writer,
                edge_handle=edge_handle,
                summary_writer=summary_writer,
                summary_handle=summary_handle,
                checkpoint_path=checkpoint_path,
                totals=totals,
                checkpoint_interval=args.checkpoint_interval,
                heartbeat_seconds=args.heartbeat_seconds,
                out=out,
            )
    write_checkpoint(checkpoint_path, status="completed", totals=totals, current={})
    write_manifest(manifest_path, status="completed", domain_path=args.domain, prefix=prefix, totals=totals)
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


def main() -> None:
    run_probe(parse_args())


if __name__ == "__main__":
    main()
