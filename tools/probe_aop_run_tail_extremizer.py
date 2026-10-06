#!/usr/bin/env python3
"""Exhaustively probe the AOP-R9.1 run-tail profile optimization.

For each preregistered ``(x_min, u, r)`` triple, enumerate every finite
nonincreasing positive profile ``B`` with ``B_1=r`` and ``sum(B)=u``.  Scores
are compared as exact rational numbers after clearing the powers-of-three
weights in AOP-R9.1.  Decimal logarithms are emitted only as diagnostics.

The probe tests the deliberately simple front-loaded conjecture: the unique
maximizer is the conjugate of the balanced run-length multiset.  It also tests
the corresponding one-box leftward exchange rule wherever that exchange is
legal.  Either test is falsified by one exact comparison.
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
from fractions import Fraction
from pathlib import Path
from typing import Iterator, TextIO

DOMAIN_FIELDS = ["phase", "x_min", "u", "r"]
RECORD_FIELDS = [
    "record_type",
    "phase",
    "x_min",
    "u",
    "r",
    "profiles_seen",
    "profile",
    "comparison_profile",
    "score_relation",
    "score_log",
    "score_fingerprint",
]
SUMMARY_FIELDS = [
    "phase",
    "x_min",
    "u",
    "r",
    "profiles_seen",
    "maximizer_count",
    "maximizers",
    "front_loaded_profile",
    "front_loaded_is_unique_maximizer",
    "wrong_sign_exchange_count",
    "near_extremizer_count",
]


@dataclass(frozen=True)
class Domain:
    phase: str
    x_min: int
    u: int
    r: int


@dataclass
class Totals:
    triples_completed: int = 0
    profiles_seen: int = 0
    maxima_emitted: int = 0
    ties_emitted: int = 0
    near_extremizers: int = 0
    prediction_counterexamples: int = 0
    exchange_counterexamples: int = 0


def validate_domain(domain: Domain) -> None:
    if domain.phase not in {"discovery", "validation"}:
        raise ValueError("phase must be discovery or validation")
    if domain.x_min <= 0:
        raise ValueError("x_min must be positive")
    if domain.r <= 0:
        raise ValueError("r must be positive")
    if domain.u < domain.r:
        raise ValueError("u must be at least r")


def enumerate_profiles(u: int, r: int) -> Iterator[tuple[int, ...]]:
    """Yield all nonincreasing positive profiles with first term r and sum u."""
    if r <= 0 or u < r:
        raise ValueError("require u >= r > 0")
    tail: list[int] = []

    def visit(previous: int, remaining: int) -> Iterator[tuple[int, ...]]:
        if remaining == 0:
            yield (r, *tail)
            return
        for value in range(min(previous, remaining), 0, -1):
            tail.append(value)
            yield from visit(value, remaining - value)
            tail.pop()

    yield from visit(r, u - r)


def front_loaded_profile(u: int, r: int) -> tuple[int, ...]:
    """Return the profile conjugate to run lengths differing by at most one."""
    quotient, remainder = divmod(u, r)
    profile = (r,) * quotient
    return profile + ((remainder,) if remainder else ())


def frontload_exchange(profile: tuple[int, ...]) -> tuple[int, ...] | None:
    """Move one Ferrers box leftward toward the front-loaded profile."""
    padded = list(profile) + [0]
    destination = next(
        (index for index in range(1, len(profile)) if padded[index] < padded[index - 1]),
        None,
    )
    if destination is None:
        return None
    source = next(
        (index for index in range(len(profile) - 1, destination, -1) if padded[index] > padded[index + 1]),
        None,
    )
    if source is None:
        return None
    padded[destination] += 1
    padded[source] -= 1
    result = tuple(value for value in padded[:-1] if value)
    if any(left < right for left, right in zip(result, result[1:])):
        raise ArithmeticError("constructed exchange is not nonincreasing")
    return result


def cleared_score(profile: tuple[int, ...], x_min: int, depth: int) -> Fraction:
    """Return an exact monotone transform of the AOP-R9.1 profile term."""
    if depth < len(profile):
        raise ValueError("depth cannot be shorter than profile")
    score = Fraction(1)
    for index in range(depth):
        j = index + 1
        value = profile[index] if index < len(profile) else 0
        factor = Fraction(x_min + 3 * (1 << (j - 1)) * value, x_min)
        score *= factor ** (3 ** (depth - j))
    return score


def score_fingerprint(score: Fraction) -> str:
    digest = hashlib.sha256()
    for value in (score.numerator, score.denominator):
        payload = value.to_bytes(max(1, (value.bit_length() + 7) // 8), "big")
        digest.update(len(payload).to_bytes(8, "big"))
        digest.update(payload)
    return digest.hexdigest()[:20]


def diagnostic_log(profile: tuple[int, ...], x_min: int) -> float:
    return sum(
        math.log1p(3 * (1 << (j - 1)) * value / x_min) / (3 ** (j + 1)) for j, value in enumerate(profile, start=1)
    )


def load_domains(path: Path) -> list[Domain]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    domains = [
        Domain(
            phase=row["phase"].strip(),
            x_min=int(row["x_min"]),
            u=int(row["u"]),
            r=int(row["r"]),
        )
        for row in rows
    ]
    if not domains:
        raise ValueError("domain file is empty")
    for domain in domains:
        validate_domain(domain)
    if len(set(domains)) != len(domains):
        raise ValueError("domain file contains duplicate triples")
    return domains


def relation(left: Fraction, right: Fraction) -> str:
    return "gt" if left > right else "lt" if left < right else "eq"


def checkpoint_due(profiles_seen: int, interval: int, last_heartbeat: float, heartbeat_seconds: float) -> bool:
    return profiles_seen % interval == 0 or time.monotonic() - last_heartbeat >= heartbeat_seconds


def wrong_sign_exchange(
    profile: tuple[int, ...], x_min: int, depth: int, score: Fraction
) -> tuple[tuple[int, ...], Fraction] | None:
    exchanged = frontload_exchange(profile)
    if exchanged is None:
        return None
    exchanged_score = cleared_score(exchanged, x_min, depth)
    return (exchanged, exchanged_score) if exchanged_score <= score else None


def write_checkpoint(path: Path, *, status: str, totals: Totals, current: dict[str, object]) -> None:
    payload = {"status": status, "totals": vars(totals), "current": current, "updated_unix": time.time()}
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def emit_record(
    writer: csv.DictWriter,
    handle: TextIO,
    *,
    record_type: str,
    domain: Domain,
    profiles_seen: int,
    profile: tuple[int, ...],
    score: Fraction,
    comparison_profile: tuple[int, ...] | None = None,
    comparison_score: Fraction | None = None,
) -> None:
    writer.writerow(
        {
            "record_type": record_type,
            **vars(domain),
            "profiles_seen": profiles_seen,
            "profile": ";".join(map(str, profile)),
            "comparison_profile": "" if comparison_profile is None else ";".join(map(str, comparison_profile)),
            "score_relation": "" if comparison_score is None else relation(score, comparison_score),
            "score_log": f"{diagnostic_log(profile, domain.x_min):.17g}",
            "score_fingerprint": score_fingerprint(score),
        }
    )
    handle.flush()


def run_domain(
    domain: Domain,
    *,
    record_writer: csv.DictWriter,
    record_handle: TextIO,
    summary_writer: csv.DictWriter,
    summary_handle: TextIO,
    checkpoint_path: Path,
    totals: Totals,
    near_ratio: Fraction,
    checkpoint_interval: int,
    heartbeat_seconds: float,
    out: TextIO,
) -> None:
    depth = domain.u - domain.r + 1
    best: Fraction | None = None
    maximizers: list[tuple[int, ...]] = []
    scored: list[tuple[tuple[int, ...], Fraction]] = []
    wrong_sign_exchanges: list[tuple[tuple[int, ...], tuple[int, ...], Fraction, Fraction]] = []
    profiles_seen = 0
    last_heartbeat = time.monotonic()

    for profile in enumerate_profiles(domain.u, domain.r):
        profiles_seen += 1
        totals.profiles_seen += 1
        score = cleared_score(profile, domain.x_min, depth)
        scored.append((profile, score))
        if best is None or score > best:
            best = score
            maximizers = [profile]
            totals.maxima_emitted += 1
            emit_record(
                record_writer,
                record_handle,
                record_type="running_maximum",
                domain=domain,
                profiles_seen=profiles_seen,
                profile=profile,
                score=score,
            )
        elif score == best:
            maximizers.append(profile)
            totals.ties_emitted += 1
            emit_record(
                record_writer,
                record_handle,
                record_type="maximum_tie",
                domain=domain,
                profiles_seen=profiles_seen,
                profile=profile,
                score=score,
            )

        failed_exchange = wrong_sign_exchange(profile, domain.x_min, depth, score)
        if failed_exchange is not None:
            exchanged, exchanged_score = failed_exchange
            wrong_sign_exchanges.append((profile, exchanged, score, exchanged_score))

        if checkpoint_due(profiles_seen, checkpoint_interval, last_heartbeat, heartbeat_seconds):
            write_checkpoint(
                checkpoint_path,
                status="running",
                totals=totals,
                current={**vars(domain), "profiles_seen": profiles_seen},
            )
            print(
                f"[heartbeat] phase={domain.phase} x_min={domain.x_min} u={domain.u} "
                f"r={domain.r} profiles={profiles_seen}",
                file=out,
                flush=True,
            )
            last_heartbeat = time.monotonic()

    if best is None:
        raise ArithmeticError("no profiles enumerated")

    near = [(profile, score) for profile, score in scored if score < best and score >= near_ratio * best]
    for profile, score in near:
        totals.near_extremizers += 1
        emit_record(
            record_writer,
            record_handle,
            record_type="near_extremizer",
            domain=domain,
            profiles_seen=profiles_seen,
            profile=profile,
            score=score,
            comparison_profile=maximizers[0],
            comparison_score=best,
        )

    predicted = front_loaded_profile(domain.u, domain.r)
    prediction_ok = maximizers == [predicted]
    if not prediction_ok:
        totals.prediction_counterexamples += 1
        predicted_score = cleared_score(predicted, domain.x_min, depth)
        emit_record(
            record_writer,
            record_handle,
            record_type="prediction_counterexample",
            domain=domain,
            profiles_seen=profiles_seen,
            profile=maximizers[0],
            score=best,
            comparison_profile=predicted,
            comparison_score=predicted_score,
        )

    for profile, exchanged, score, exchanged_score in wrong_sign_exchanges:
        totals.exchange_counterexamples += 1
        emit_record(
            record_writer,
            record_handle,
            record_type="exchange_counterexample",
            domain=domain,
            profiles_seen=profiles_seen,
            profile=profile,
            score=score,
            comparison_profile=exchanged,
            comparison_score=exchanged_score,
        )

    totals.triples_completed += 1
    summary_writer.writerow(
        {
            **vars(domain),
            "profiles_seen": profiles_seen,
            "maximizer_count": len(maximizers),
            "maximizers": "|".join(";".join(map(str, profile)) for profile in maximizers),
            "front_loaded_profile": ";".join(map(str, predicted)),
            "front_loaded_is_unique_maximizer": str(prediction_ok).lower(),
            "wrong_sign_exchange_count": len(wrong_sign_exchanges),
            "near_extremizer_count": len(near),
        }
    )
    summary_handle.flush()
    print(
        f"[triple] phase={domain.phase} x_min={domain.x_min} u={domain.u} r={domain.r} "
        f"profiles={profiles_seen} maxima={len(maximizers)} prediction_ok={prediction_ok} "
        f"wrong_sign_exchanges={len(wrong_sign_exchanges)} near={len(near)}",
        file=out,
        flush=True,
    )


def write_manifest(path: Path, *, status: str, domain_path: Path, prefix: Path, totals: Totals) -> None:
    path.write_text(
        "\n".join(
            [
                "# AOP D1 Run-Tail Probe Operational Manifest",
                "",
                f"Status: {status}",
                "",
                f"Exact scope: every profile in each triple preregistered in `{domain_path}`.",
                "",
                "Falsification targets: unique front-loaded maximizer and strict one-box front-loading improvement.",
                "",
                f"- Domain: `{domain_path}`",
                f"- Stream records: `{prefix}_records.csv`",
                f"- Triple summaries: `{prefix}_triples.csv`",
                f"- Checkpoint: `{prefix}_checkpoint.json`",
                f"- Log: `{prefix}.log`",
                "- Exact comparison: rational products after clearing all "
                "powers-of-three weights; logs are diagnostic only.",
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
    triples_path = Path(f"{prefix}_triples.csv")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    manifest_path = Path(f"{prefix}_summary.md")
    totals = Totals()

    with (
        records_path.open("w", newline="", encoding="utf-8") as record_handle,
        triples_path.open("w", newline="", encoding="utf-8") as summary_handle,
    ):
        record_writer = csv.DictWriter(record_handle, fieldnames=RECORD_FIELDS)
        summary_writer = csv.DictWriter(summary_handle, fieldnames=SUMMARY_FIELDS)
        record_writer.writeheader()
        summary_writer.writeheader()
        record_handle.flush()
        summary_handle.flush()
        write_checkpoint(checkpoint_path, status="starting", totals=totals, current={})
        write_manifest(
            manifest_path,
            status="running",
            domain_path=args.domain,
            prefix=prefix,
            totals=totals,
        )
        for domain in domains:
            run_domain(
                domain,
                record_writer=record_writer,
                record_handle=record_handle,
                summary_writer=summary_writer,
                summary_handle=summary_handle,
                checkpoint_path=checkpoint_path,
                totals=totals,
                near_ratio=Fraction(args.near_numerator, args.near_denominator),
                checkpoint_interval=args.checkpoint_interval,
                heartbeat_seconds=args.heartbeat_seconds,
                out=out,
            )

    write_checkpoint(checkpoint_path, status="completed", totals=totals, current={})
    write_manifest(
        manifest_path,
        status="completed",
        domain_path=args.domain,
        prefix=prefix,
        totals=totals,
    )
    print(f"[completed] {json.dumps(vars(totals), sort_keys=True)}", file=out, flush=True)
    return totals


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--domain", type=Path, required=True, help="preregistered CSV with phase,x_min,u,r")
    parser.add_argument("--output-prefix", type=Path, required=True)
    parser.add_argument("--near-numerator", type=int, default=999)
    parser.add_argument("--near-denominator", type=int, default=1000)
    parser.add_argument("--checkpoint-interval", type=int, default=100)
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    args = parser.parse_args()
    if not 0 < args.near_numerator < args.near_denominator:
        parser.error("near band must lie strictly between zero and one")
    if args.checkpoint_interval <= 0 or args.heartbeat_seconds <= 0:
        parser.error("checkpoint interval and heartbeat must be positive")
    return args


def main() -> None:
    run_probe(parse_args())


if __name__ == "__main__":
    main()
