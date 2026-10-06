#!/usr/bin/env python3
"""Probe plateau-realizable K choices in terminal-full all-active cases.

For each audited terminal-full all-active case from the near-failure collector,
this diagnostic enumerates the finite K-simplex from the orbit-minimal profile
through the observed K-sum.  Each candidate is checked against the original
zero-return plateau equalities and barriers, then re-audited to see whether it
preserves the same plateau geometry.

The probe streams every candidate to CSV as it is produced, so an interrupted
run still leaves usable data.
"""

from __future__ import annotations

import argparse
import csv
import json
import time
from dataclasses import dataclass
from datetime import date
from itertools import chain
from math import comb
from pathlib import Path
from typing import Iterable, TextIO

try:
    from tools._bootstrap import ensure_project_root_on_path
except ModuleNotFoundError:
    from _bootstrap import ensure_project_root_on_path

ensure_project_root_on_path()

from tools.probe_aperiodic_geo_near_failures import (  # noqa: E402
    _geo_value,
    _lambda_value,
    _orbit_indices,
    build_record,
    compositions,
    corridor_block_features,
    corridor_defect_paths,
    is_aperiodic_word,
    iter_exhaustive,
    iter_sampled,
)
from tools.probe_local_ladder_barrier_coords import audit_necklace  # noqa: E402
from tools.probe_local_ladder_chain_charging import centered_walk, compute_profile  # noqa: E402


@dataclass(frozen=True)
class CandidateAudit:
    case_id: int
    candidate_id: int
    source: str
    mode: str
    original_ordinal: int
    u: int
    original_z: int
    candidate_z: int
    q: int
    r: int
    tau: int
    tau_gcd: int
    original_g: tuple[int, ...]
    orbit_minimal_g: tuple[int, ...]
    original_k: tuple[int, ...]
    candidate_k: tuple[int, ...]
    candidate_g: tuple[int, ...]
    candidate_sum_k: int
    observed_sum_k: int
    theta: float
    g_theta: float
    nonnegative: bool
    plateau_equalities_ok: bool
    plateau_lower_barrier_ok: bool
    plateau_upper_barrier_ok: bool
    plateau_barriers_ok: bool
    plateau_legal: bool
    primitive: bool
    positive_multiplier: bool
    mixed: bool
    reaudited_q: int
    reaudited_r: int
    same_qr: bool
    same_zero_returns: bool
    same_active_set: bool
    same_terminal_full_all_active: bool
    same_audited_geometry: bool
    classification: str
    counterexample: bool


CSV_FIELDS = [
    "case_id",
    "candidate_id",
    "source",
    "mode",
    "original_ordinal",
    "u",
    "original_z",
    "candidate_z",
    "q",
    "r",
    "tau",
    "tau_gcd",
    "original_g",
    "orbit_minimal_g",
    "original_K",
    "candidate_K",
    "candidate_g",
    "candidate_sum_K",
    "observed_sum_K",
    "theta",
    "G_theta",
    "nonnegative",
    "plateau_equalities_ok",
    "plateau_lower_barrier_ok",
    "plateau_upper_barrier_ok",
    "plateau_barriers_ok",
    "plateau_legal",
    "primitive",
    "positive_multiplier",
    "mixed",
    "reaudited_q",
    "reaudited_r",
    "same_qr",
    "same_zero_returns",
    "same_active_set",
    "same_terminal_full_all_active",
    "same_audited_geometry",
    "classification",
    "counterexample",
]


def _zero_returns_from_delta(delta: list[int]) -> tuple[int, ...]:
    return tuple([0] + [t for t in range(1, len(delta) + 1) if delta[t - 1] == 0] + [len(delta) + 1])


def _terminal_full_all_active_for(
    *,
    delta: list[int],
    zero_returns: tuple[int, ...],
    theta: float,
) -> tuple[bool, tuple[int, ...], tuple[int, ...]]:
    _d_path, _c_skeleton, _e_defect, e_cumulative, _e_positive_set = corridor_defect_paths(delta, zero_returns)
    is_binary_e = max(e_cumulative, default=0) <= 1
    (
        _corridor_lengths,
        _corridor_occupancies,
        _corridor_b_coeffs,
        _corridor_weighted_b_terms,
        _active_corridor_lengths,
        _n_active_corridors,
        _n_terminal_full_active_corridors,
        _all_active_corridors_terminal_full,
        _n_nonempty_corridors,
        terminal_full_all_active,
        _short_corridor_deficit,
        _long_corridor_surplus,
    ) = corridor_block_features(
        e_cumulative=e_cumulative,
        zero_returns=zero_returns,
        theta=theta,
    )
    active_set = tuple(t for t in range(1, len(delta) + 1) if delta[t - 1] >= 2)
    zero_set = tuple(t for t in range(1, len(delta) + 1) if delta[t - 1] == 0)
    return terminal_full_all_active and is_binary_e, active_set, zero_set


def _plateau_constraints_ok(
    *,
    g: tuple[int, ...],
    q: int,
    r: int,
    zero_returns: tuple[int, ...],
) -> tuple[bool, bool, bool]:
    walk = centered_walk(g)
    s_q = walk[q]
    s_r = walk[r]
    equality_ok = all(
        walk[(q + a) % len(g)] == s_q and walk[(r + a) % len(g)] == s_r
        for a in zero_returns[1:-1]
    )
    lower_ok = all(value >= s_q for value in walk)
    upper_ok = all(value <= s_r for value in walk)
    return equality_ok, lower_ok, upper_ok


def _minimal_profile_and_k(
    *,
    g: tuple[int, ...],
    tau: int,
    tau_gcd: int,
) -> tuple[tuple[int, ...], tuple[int, ...], tuple[tuple[int, ...], ...]]:
    orbits = _orbit_indices(len(g), tau, tau_gcd)
    orbit_minimal_k = tuple(min(g[index] for index in orbit) for orbit in orbits)
    minimal = list(g)
    for orbit_index, orbit in enumerate(orbits):
        for index in orbit:
            minimal[index] -= orbit_minimal_k[orbit_index]
    return tuple(minimal), orbit_minimal_k, orbits


def classify_candidate(
    *,
    nonnegative: bool,
    equality_ok: bool,
    lower_ok: bool,
    upper_ok: bool,
    plateau_legal: bool,
    primitive: bool,
    mixed: bool,
    same_audited_geometry: bool,
) -> str:
    if not nonnegative:
        return "negative"
    if not equality_ok:
        return "fails_zero_return_equalities"
    if not lower_ok:
        return "fails_lower_barrier"
    if not upper_ok:
        return "fails_upper_barrier"
    if not plateau_legal:
        return "nonlegal"
    if not primitive:
        return "imprimitive"
    if not mixed:
        return "nonmixed"
    if not same_audited_geometry:
        return "changed_geometry"
    return "plateau_realizable_primitive_mixed"


def enumerate_case_candidates(
    *,
    case_id: int,
    source: str,
    mode: str,
    original_ordinal: int,
    original,
    max_simplex_size: int,
) -> Iterable[CandidateAudit]:
    minimal_g, original_k, orbits = _minimal_profile_and_k(
        g=original.g,
        tau=original.tau,
        tau_gcd=original.tau_gcd,
    )
    observed_sum_k = sum(original_k)
    simplex_size = comb(observed_sum_k + original.tau_gcd, original.tau_gcd)
    if simplex_size > max_simplex_size:
        raise RuntimeError(
            f"case {case_id} simplex too large: size={simplex_size}, max={max_simplex_size}"
        )
    candidate_id = 0
    for candidate_sum_k in range(observed_sum_k + 1):
        for candidate_k in compositions(candidate_sum_k, original.tau_gcd):
            candidate_id += 1
            candidate = list(minimal_g)
            for orbit_index, orbit in enumerate(orbits):
                for index in orbit:
                    candidate[index] += candidate_k[orbit_index]
            candidate_g = tuple(candidate)
            candidate_z = sum(candidate_g)
            lambda_value = _lambda_value(original.u, candidate_z)
            theta = lambda_value ** (1.0 / original.u)
            positive_multiplier = lambda_value > 1.0
            primitive = is_aperiodic_word(candidate_g)
            nonnegative = all(value >= 0 for value in candidate_g)
            equality_ok, lower_ok, upper_ok = _plateau_constraints_ok(
                g=candidate_g,
                q=original.q,
                r=original.r,
                zero_returns=original.zero_returns,
            )
            barrier_ok = lower_ok and upper_ok
            plateau_legal = equality_ok and barrier_ok

            reaudited = audit_necklace(candidate_g)
            delta, _weights, _pq, _pr = compute_profile(candidate_g, reaudited.q, reaudited.r)
            reaudited_zero_returns = _zero_returns_from_delta(delta)
            terminal_full_all_active, reaudited_active_set, reaudited_zero_set = _terminal_full_all_active_for(
                delta=delta,
                zero_returns=reaudited_zero_returns,
                theta=theta,
            )
            mixed = len(reaudited_zero_returns) > 2 and bool(reaudited_active_set)
            same_qr = reaudited.q == original.q and reaudited.r == original.r
            same_zero_returns = reaudited_zero_returns == original.zero_returns
            same_active_set = reaudited_active_set == original.active_set
            same_audited_geometry = (
                same_qr
                and same_zero_returns
                and same_active_set
                and terminal_full_all_active == original.terminal_full_all_active
            )
            classification = classify_candidate(
                nonnegative=nonnegative,
                equality_ok=equality_ok,
                lower_ok=lower_ok,
                upper_ok=upper_ok,
                plateau_legal=plateau_legal,
                primitive=primitive,
                mixed=mixed,
                same_audited_geometry=same_audited_geometry,
            )
            g_theta = _geo_value(theta, reaudited_active_set, reaudited_zero_set)
            counterexample = classification == "plateau_realizable_primitive_mixed" and g_theta <= 1e-10
            yield CandidateAudit(
                case_id=case_id,
                candidate_id=candidate_id,
                source=source,
                mode=mode,
                original_ordinal=original_ordinal,
                u=original.u,
                original_z=original.z,
                candidate_z=candidate_z,
                q=original.q,
                r=original.r,
                tau=original.tau,
                tau_gcd=original.tau_gcd,
                original_g=original.g,
                orbit_minimal_g=minimal_g,
                original_k=original_k,
                candidate_k=tuple(candidate_k),
                candidate_g=candidate_g,
                candidate_sum_k=candidate_sum_k,
                observed_sum_k=observed_sum_k,
                theta=theta,
                g_theta=g_theta,
                nonnegative=nonnegative,
                plateau_equalities_ok=equality_ok,
                plateau_lower_barrier_ok=lower_ok,
                plateau_upper_barrier_ok=upper_ok,
                plateau_barriers_ok=barrier_ok,
                plateau_legal=plateau_legal,
                primitive=primitive,
                positive_multiplier=positive_multiplier,
                mixed=mixed,
                reaudited_q=reaudited.q,
                reaudited_r=reaudited.r,
                same_qr=same_qr,
                same_zero_returns=same_zero_returns,
                same_active_set=same_active_set,
                same_terminal_full_all_active=terminal_full_all_active == original.terminal_full_all_active,
                same_audited_geometry=same_audited_geometry,
                classification=classification,
                counterexample=counterexample,
            )


def candidate_to_row(candidate: CandidateAudit) -> dict[str, object]:
    return {
        "case_id": candidate.case_id,
        "candidate_id": candidate.candidate_id,
        "source": candidate.source,
        "mode": candidate.mode,
        "original_ordinal": candidate.original_ordinal,
        "u": candidate.u,
        "original_z": candidate.original_z,
        "candidate_z": candidate.candidate_z,
        "q": candidate.q,
        "r": candidate.r,
        "tau": candidate.tau,
        "tau_gcd": candidate.tau_gcd,
        "original_g": json.dumps(candidate.original_g),
        "orbit_minimal_g": json.dumps(candidate.orbit_minimal_g),
        "original_K": json.dumps(candidate.original_k),
        "candidate_K": json.dumps(candidate.candidate_k),
        "candidate_g": json.dumps(candidate.candidate_g),
        "candidate_sum_K": candidate.candidate_sum_k,
        "observed_sum_K": candidate.observed_sum_k,
        "theta": f"{candidate.theta:.17g}",
        "G_theta": f"{candidate.g_theta:.17g}",
        "nonnegative": candidate.nonnegative,
        "plateau_equalities_ok": candidate.plateau_equalities_ok,
        "plateau_lower_barrier_ok": candidate.plateau_lower_barrier_ok,
        "plateau_upper_barrier_ok": candidate.plateau_upper_barrier_ok,
        "plateau_barriers_ok": candidate.plateau_barriers_ok,
        "plateau_legal": candidate.plateau_legal,
        "primitive": candidate.primitive,
        "positive_multiplier": candidate.positive_multiplier,
        "mixed": candidate.mixed,
        "reaudited_q": candidate.reaudited_q,
        "reaudited_r": candidate.reaudited_r,
        "same_qr": candidate.same_qr,
        "same_zero_returns": candidate.same_zero_returns,
        "same_active_set": candidate.same_active_set,
        "same_terminal_full_all_active": candidate.same_terminal_full_all_active,
        "same_audited_geometry": candidate.same_audited_geometry,
        "classification": candidate.classification,
        "counterexample": candidate.counterexample,
    }


def _iter_records(args: argparse.Namespace):
    if args.mode == "exhaustive":
        yield from (
            ("exhaustive", mode, g, ordinal, ordinal)
            for mode, g, ordinal in iter_exhaustive(args.max_uz)
        )
    else:
        yield from iter_sampled(
            samples=args.samples,
            seed=args.seed,
            min_u=args.min_u,
            max_u=args.max_u,
            max_z_ratio=args.max_z_ratio,
            max_attempts_factor=args.max_attempts_factor,
        )


def write_summary(
    *,
    path: Path,
    elapsed: float,
    args: argparse.Namespace,
    cases_seen: int,
    terminal_cases: int,
    skipped_large_simplex: int,
    candidates_seen: int,
    classification_counts: dict[str, int],
    counterexamples: list[CandidateAudit],
    best_legal: CandidateAudit | None,
) -> None:
    lines = [
        "# Plateau-Realizable K-Polytope Diagnostic",
        "",
        f"Generated: {date.today()}",
        "",
        f"- mode: `{args.mode}`",
        f"- max_uz: `{args.max_uz}`",
        f"- samples: `{args.samples}`",
        f"- seed: `{args.seed}`",
        f"- elapsed seconds: `{elapsed:.3f}`",
        f"- CSV: `{args.output_csv}`",
        "",
        "## Summary",
        "",
        f"- accepted mixed near-failure records scanned: `{cases_seen}`",
        f"- terminal-full all-active cases: `{terminal_cases}`",
        f"- terminal-full cases skipped for large simplex: `{skipped_large_simplex}`",
        f"- K candidates enumerated: `{candidates_seen}`",
        f"- classification counts: `{dict(sorted(classification_counts.items()))}`",
        f"- counterexamples: `{len(counterexamples)}`",
    ]
    if best_legal is not None:
        lines.extend(
            [
                "",
                "## Smallest Legal Preserved-Geometry Margin",
                "",
                f"- case: `{best_legal.case_id}`",
                f"- row: `({best_legal.u},{best_legal.candidate_z})`",
                f"- original row: `({best_legal.u},{best_legal.original_z})`",
                f"- K: `{list(best_legal.candidate_k)}`",
                f"- g: `{list(best_legal.candidate_g)}`",
                f"- theta: `{best_legal.theta:.17g}`",
                f"- G(theta): `{best_legal.g_theta:.17g}`",
            ]
        )
    if counterexamples:
        lines.extend(["", "## Counterexamples", ""])
        for item in counterexamples[:20]:
            lines.append(
                f"- case `{item.case_id}` K `{list(item.candidate_k)}` "
                f"row `({item.u},{item.candidate_z})` "
                f"G(theta)=`{item.g_theta:.17g}` g=`{list(item.candidate_g)}`"
            )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")


def run_probe(args: argparse.Namespace, output: TextIO | None) -> None:
    args.output_csv.parent.mkdir(parents=True, exist_ok=True)
    args.output_md.parent.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    cases_seen = 0
    terminal_cases = 0
    skipped_large_simplex = 0
    candidates_seen = 0
    classification_counts: dict[str, int] = {}
    counterexamples: list[CandidateAudit] = []
    best_legal: CandidateAudit | None = None
    last = start

    with args.output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_FIELDS)
        writer.writeheader()
        handle.flush()
        for source, mode, g, ordinal, attempt in _iter_records(args):
            record = build_record(source=source, mode=mode, ordinal=ordinal, attempts=attempt, g=g)
            if record is None:
                continue
            cases_seen += 1
            if not record.terminal_full_all_active:
                continue
            terminal_cases += 1
            try:
                candidate_iterator = enumerate_case_candidates(
                    case_id=terminal_cases,
                    source=source,
                    mode=mode,
                    original_ordinal=ordinal,
                    original=record,
                    max_simplex_size=args.max_simplex_size,
                )
                first_candidate = next(candidate_iterator)
            except RuntimeError as error:
                skipped_large_simplex += 1
                print(
                    f"SKIP terminal_case={terminal_cases} reason={error}",
                    file=output,
                    flush=True,
                )
                continue
            except StopIteration:
                continue
            for candidate in chain((first_candidate,), candidate_iterator):
                candidates_seen += 1
                classification_counts[candidate.classification] = (
                    classification_counts.get(candidate.classification, 0) + 1
                )
                if candidate.counterexample:
                    counterexamples.append(candidate)
                if candidate.classification == "plateau_realizable_primitive_mixed" and (
                    best_legal is None or candidate.g_theta < best_legal.g_theta
                ):
                    best_legal = candidate
                writer.writerow(candidate_to_row(candidate))
                handle.flush()
                now = time.monotonic()
                if candidates_seen % args.progress_interval == 0 or now - last >= args.heartbeat_seconds:
                    print(
                        f"PROGRESS mode={args.mode} scanned={cases_seen} terminal={terminal_cases} "
                        f"candidates={candidates_seen} counterexamples={len(counterexamples)} "
                        f"elapsed={now - start:.2f}s",
                        file=output,
                        flush=True,
                    )
                    last = now

    elapsed = time.monotonic() - start
    write_summary(
        path=args.output_md,
        elapsed=elapsed,
        args=args,
        cases_seen=cases_seen,
        terminal_cases=terminal_cases,
        skipped_large_simplex=skipped_large_simplex,
        candidates_seen=candidates_seen,
        classification_counts=classification_counts,
        counterexamples=counterexamples,
        best_legal=best_legal,
    )
    print("=" * 72, file=output, flush=True)
    print(f"Accepted records scanned: {cases_seen}", file=output, flush=True)
    print(f"Terminal-full cases:     {terminal_cases}", file=output, flush=True)
    print(f"K candidates:            {candidates_seen}", file=output, flush=True)
    print(f"Counterexamples:         {len(counterexamples)}", file=output, flush=True)
    print(f"Elapsed seconds:         {elapsed:.3f}", file=output, flush=True)
    print(f"Wrote CSV:               {args.output_csv}", file=output, flush=True)
    print(f"Wrote markdown:          {args.output_md}", file=output, flush=True)


def main() -> None:
    today = date.today().strftime("%Y%m%d")
    parser = argparse.ArgumentParser(description="Probe plateau-realizable K-polytope candidates")
    parser.add_argument("--mode", choices=["exhaustive", "sample"], default="exhaustive")
    parser.add_argument("--max-uz", type=int, default=18)
    parser.add_argument("--samples", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=20260710)
    parser.add_argument("--min-u", type=int, default=4)
    parser.add_argument("--max-u", type=int, default=160)
    parser.add_argument("--max-z-ratio", type=float, default=2.0)
    parser.add_argument("--max-attempts-factor", type=int, default=300)
    parser.add_argument("--max-simplex-size", type=int, default=200_000)
    parser.add_argument("--progress-interval", type=int, default=200)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    parser.add_argument(
        "--output-csv",
        type=Path,
        default=Path(f"working_data/plateau_realizable_k_polytope_{today}.csv"),
    )
    parser.add_argument(
        "--output-md",
        type=Path,
        default=Path(f"working_data/plateau_realizable_k_polytope_{today}.md"),
    )
    args = parser.parse_args()
    print(
        f"Plateau-realizable K probe: mode={args.mode} max_uz={args.max_uz} "
        f"samples={args.samples} seed={args.seed}",
        flush=True,
    )
    print(f"Outputs: {args.output_csv}, {args.output_md}", flush=True)
    run_probe(args, None)


if __name__ == "__main__":
    main()
