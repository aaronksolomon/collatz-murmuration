#!/usr/bin/env python3
"""Directed two-run TB-R8 frontier on the first surviving record row."""

from __future__ import annotations

import argparse
import csv
import json
import os
import shlex
import sys
from collections.abc import Callable
from pathlib import Path
from typing import TextIO

import gmpy2

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.probe_oac_highrow_gate import DEFAULT_N, DEFAULT_U
from tools.verify_aop_dir04 import log2_three_interval, upper_approximation_error_interval

SCHEMA_VERSION = "oac-rf1-v1"
FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "precision_bits",
    "half_ell",
    "half_margin_lower",
    "half_margin_upper",
    "last_positive_ell",
    "last_positive_margin_lower",
    "last_positive_margin_upper",
    "first_negative_ell",
    "first_negative_margin_lower",
    "first_negative_margin_upper",
    "bisection_steps",
    "disposition",
)


def _contexts(precision: int) -> tuple[gmpy2.context, gmpy2.context]:
    base = gmpy2.get_context().copy()
    base.precision = precision
    lower = base.copy()
    lower.round = gmpy2.RoundDown
    upper = base.copy()
    upper.round = gmpy2.RoundUp
    return lower, upper


def _text(value: gmpy2.mpfr) -> str:
    return str(value)


def log_denominator_interval(n: int, u: int, *, precision: int) -> tuple[gmpy2.mpfr, gmpy2.mpfr]:
    lambda_interval = log2_three_interval(precision)
    slope_error = upper_approximation_error_interval(n, u, precision)
    lower_context, upper_context = _contexts(precision)
    with gmpy2.context(lower_context):
        epsilon_lower = gmpy2.mpfr(u) * slope_error.lower
        delta_lower = gmpy2.exp2(epsilon_lower) - 1
        log_lower = gmpy2.mpfr(u) * lambda_interval.lower + gmpy2.log2(delta_lower)
    with gmpy2.context(upper_context):
        epsilon_upper = gmpy2.mpfr(u) * slope_error.upper
        delta_upper = gmpy2.exp2(epsilon_upper) - 1
        log_upper = gmpy2.mpfr(u) * lambda_interval.upper + gmpy2.log2(delta_upper)
    if not 0 < log_lower < log_upper:
        raise ArithmeticError("determinant logarithm interval is invalid")
    return log_lower, log_upper


def two_run_margin_interval(
    *, n: int, u: int, ell: int, precision: int, log_d: tuple[gmpy2.mpfr, gmpy2.mpfr]
) -> tuple[gmpy2.mpfr, gmpy2.mpfr]:
    z = n - u
    if not 3 <= ell <= z - 1:
        raise ValueError("two-run start is outside [3,z-1]")
    lower_context, upper_context = _contexts(precision)
    with gmpy2.context(lower_context):
        square_lower = (
            1
            + gmpy2.exp2(-gmpy2.mpfr(2) / u)
            + gmpy2.exp2(-gmpy2.mpfr(4) / u)
            + gmpy2.exp2(-gmpy2.mpfr(2 * ell) / u)
            + gmpy2.exp2(-gmpy2.mpfr(2 * z) / u)
        )
        log_r_lower = gmpy2.mpfr(z) + (gmpy2.mpfr(u) / 2) * gmpy2.log2(square_lower)
        margin_lower = log_r_lower - log_d[1]
    with gmpy2.context(upper_context):
        square_upper = (
            1
            + gmpy2.exp2(-gmpy2.mpfr(2) / u)
            + gmpy2.exp2(-gmpy2.mpfr(4) / u)
            + gmpy2.exp2(-gmpy2.mpfr(2 * ell) / u)
            + gmpy2.exp2(-gmpy2.mpfr(2 * z) / u)
        )
        log_r_upper = gmpy2.mpfr(z) + (gmpy2.mpfr(u) / 2) * gmpy2.log2(square_upper)
        margin_upper = log_r_upper - log_d[0]
    if margin_lower > margin_upper:
        raise ArithmeticError("resultant margin interval is reversed")
    return margin_lower, margin_upper


def _sign(interval: tuple[gmpy2.mpfr, gmpy2.mpfr]) -> int:
    if interval[0] > 0:
        return 1
    if interval[1] < 0:
        return -1
    return 0


def certify_frontier(
    n: int,
    u: int,
    *,
    precision: int,
    event_sink: Callable[[dict[str, object]], None] | None = None,
) -> tuple[dict[str, object], list[dict[str, object]]]:
    if not (0 < u < n < 2 * u) or precision < 256:
        raise ValueError("row or precision is outside the certified domain")
    z = n - u
    log_d = log_denominator_interval(n, u, precision=precision)
    half = z // 2
    half_interval = two_run_margin_interval(n=n, u=u, ell=half, precision=precision, log_d=log_d)
    events: list[dict[str, object]] = []

    def emit(event: dict[str, object]) -> None:
        events.append(event)
        if event_sink is not None:
            event_sink(event)

    emit(
        {
            "event": "half_test",
            "ell": half,
            "margin_lower": _text(half_interval[0]),
            "margin_upper": _text(half_interval[1]),
            "sign": _sign(half_interval),
        }
    )
    if _sign(half_interval) != 1:
        return (
            {
                "schema_version": SCHEMA_VERSION,
                "n": n,
                "u": u,
                "z": z,
                "precision_bits": precision,
                "half_ell": half,
                "half_margin_lower": _text(half_interval[0]),
                "half_margin_upper": _text(half_interval[1]),
                "last_positive_ell": "",
                "last_positive_margin_lower": "",
                "last_positive_margin_upper": "",
                "first_negative_ell": "",
                "first_negative_margin_lower": "",
                "first_negative_margin_upper": "",
                "bisection_steps": 0,
                "disposition": "RF1-U",
            },
            events,
        )

    low = 3
    high = z - 1
    low_interval = two_run_margin_interval(n=n, u=u, ell=low, precision=precision, log_d=log_d)
    high_interval = two_run_margin_interval(n=n, u=u, ell=high, precision=precision, log_d=log_d)
    if _sign(low_interval) != 1 or _sign(high_interval) != -1:
        disposition = "RF1-U"
    else:
        disposition = "RF1-X"
        while high - low > 1:
            midpoint = (low + high) // 2
            interval = two_run_margin_interval(
                n=n,
                u=u,
                ell=midpoint,
                precision=precision,
                log_d=log_d,
            )
            sign = _sign(interval)
            emit(
                {
                    "event": "bisection",
                    "ell": midpoint,
                    "margin_lower": _text(interval[0]),
                    "margin_upper": _text(interval[1]),
                    "sign": sign,
                }
            )
            if sign > 0:
                low, low_interval = midpoint, interval
            elif sign < 0:
                high, high_interval = midpoint, interval
            else:
                disposition = "RF1-U"
                break
    bisection_steps = sum(event["event"] == "bisection" for event in events)
    if bisection_steps > 37:
        raise ArithmeticError("bisection exceeded the preregistered evaluation ceiling")
    record = {
        "schema_version": SCHEMA_VERSION,
        "n": n,
        "u": u,
        "z": z,
        "precision_bits": precision,
        "half_ell": half,
        "half_margin_lower": _text(half_interval[0]),
        "half_margin_upper": _text(half_interval[1]),
        "last_positive_ell": low,
        "last_positive_margin_lower": _text(low_interval[0]),
        "last_positive_margin_upper": _text(low_interval[1]),
        "first_negative_ell": high,
        "first_negative_margin_lower": _text(high_interval[0]),
        "first_negative_margin_upper": _text(high_interval[1]),
        "bisection_steps": bisection_steps,
        "disposition": disposition,
    }
    return record, events


def atomic_write(path: Path, payload: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = payload if isinstance(payload, str) else json.dumps(payload, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    os.replace(temporary, path)


def manifest(record: dict[str, object], *, prefix: Path, command: str, session: str, log: Path) -> str:
    return "\n".join(
        [
            "# OAC Two-Run Resultant Frontier 01 — Operational Manifest",
            "",
            "Status: complete",
            "",
            f"Disposition: `{record['disposition']}`",
            "",
            f"Command: `{command}`",
            "",
            f"Detached session: `{session}`",
            "",
            f"Log: `{log}`",
            "",
            f"Row: `(n,u,z)=({record['n']},{record['u']},{record['z']})`.",
            "",
            "Family: `X_ell={1} union [ell,z-1]`, `3 <= ell <= z-1`.",
            "",
            f"Precision: `{record['precision_bits']}` directed MPFR bits.",
            "",
            f"Certificate: `{prefix.with_name(prefix.name + '-certificate.json')}`",
            "",
            f"Row CSV: `{prefix.with_name(prefix.name + '-row.csv')}`",
            "",
            f"Events: `{prefix.with_name(prefix.name + '-events.jsonl')}`",
            "",
            f"Checkpoint: `{prefix.with_name(prefix.name + '-checkpoint.json')}`",
            "",
            "A positive resultant margin is only non-firing of the TB-R8",
            "upper bound. It is not a zero-fiber witness.",
            "",
        ]
    )


def run_probe(
    *,
    n: int,
    u: int,
    precision: int,
    prefix: Path,
    session_name: str,
    log_path: Path,
    command: str,
    out: TextIO,
) -> dict[str, object]:
    certificate_path = prefix.with_name(prefix.name + "-certificate.json")
    row_path = prefix.with_name(prefix.name + "-row.csv")
    events_path = prefix.with_name(prefix.name + "-events.jsonl")
    checkpoint_path = prefix.with_name(prefix.name + "-checkpoint.json")
    manifest_path = prefix.with_name(prefix.name + "-manifest.md")
    paths = (certificate_path, row_path, events_path, checkpoint_path, manifest_path)
    existing = [path for path in paths if path.exists()]
    if existing:
        raise FileExistsError(f"refusing to overwrite outputs: {existing}")
    prefix.parent.mkdir(parents=True, exist_ok=True)
    atomic_write(checkpoint_path, {"status": "running", "n": n, "u": u, "precision_bits": precision})
    print(f"[start] n={n} u={u} precision={precision}", file=out, flush=True)
    with events_path.open("w", encoding="utf-8") as handle:

        def persist_event(event: dict[str, object]) -> None:
            handle.write(json.dumps(event, sort_keys=True) + "\n")
            handle.flush()
            os.fsync(handle.fileno())
            print(f"[progress] event={event['event']} ell={event['ell']}", file=out, flush=True)

        record, _events = certify_frontier(n, u, precision=precision, event_sink=persist_event)
    atomic_write(certificate_path, record)
    with row_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerow(record)
        handle.flush()
        os.fsync(handle.fileno())
    atomic_write(checkpoint_path, {"status": "complete", **record})
    atomic_write(manifest_path, manifest(record, prefix=prefix, command=command, session=session_name, log=log_path))
    print(
        f"[complete] disposition={record['disposition']} half_margin={record['half_margin_lower']} "
        f"transition={record['last_positive_ell']}->{record['first_negative_ell']}",
        file=out,
        flush=True,
    )
    return record


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, default=DEFAULT_N)
    parser.add_argument("--u", type=int, default=DEFAULT_U)
    parser.add_argument("--precision", type=int, default=512)
    parser.add_argument("--prefix", type=Path, required=True)
    parser.add_argument("--session-name", required=True)
    parser.add_argument("--log-path", type=Path, required=True)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    run_probe(
        n=args.n,
        u=args.u,
        precision=args.precision,
        prefix=args.prefix,
        session_name=args.session_name,
        log_path=args.log_path,
        command=shlex.join(sys.argv),
        out=sys.stdout,
    )


if __name__ == "__main__":
    main()
