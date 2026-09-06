#!/usr/bin/env python3
"""Certify the OAC severity disposition of the first surviving record row."""

from __future__ import annotations

import argparse
import csv
import json
import os
import shlex
import sys
from pathlib import Path
from typing import TextIO

import gmpy2

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.verify_aop_dir04 import upper_approximation_error_interval

DEFAULT_N = 217_976_794_617
DEFAULT_U = 137_528_045_312
MECHANICAL_LOWER = 36_797_780_658_721_900_000_000
BASIN_LOWER = 1 << 71
SUPPORT_COUNT = 934
SCHEMA_VERSION = "oac-hg1-v1"
FIELDS = (
    "schema_version",
    "n",
    "u",
    "z",
    "precision_bits",
    "epsilon_lower",
    "epsilon_upper",
    "delta_lower",
    "delta_upper",
    "quotient_lower",
    "mechanical_lower",
    "window_margin_lower",
    "bottom_ratio_upper",
    "generator_margin_lower",
    "er_certified",
    "window_certified",
    "generator_nonfiring_certified",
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


def certify(n: int, u: int, *, precision: int) -> dict[str, object]:
    if not (0 < u < n < 2 * u) or precision < 256:
        raise ValueError("row or precision is outside the certified domain")
    z = n - u
    lower_context, upper_context = _contexts(precision)
    slope_error = upper_approximation_error_interval(n, u, precision)
    with gmpy2.context(lower_context):
        epsilon_lower = gmpy2.mpfr(u) * slope_error.lower
        lambda_lower = gmpy2.exp2(epsilon_lower)
        delta_lower = lambda_lower - 1
        quotient_mass_lower = gmpy2.mpfr(BASIN_LOWER + 3) * delta_lower
        window_margin_lower = gmpy2.mpfr(MECHANICAL_LOWER - (BASIN_LOWER + 3))
    with gmpy2.context(upper_context):
        epsilon_upper = gmpy2.mpfr(u) * slope_error.upper
        lambda_upper = gmpy2.exp2(epsilon_upper)
        delta_upper = lambda_upper - 1
        determinant_ratio_upper = lambda_upper / delta_lower
        bottom_ratio_upper = (gmpy2.mpfr(SUPPORT_COUNT) / 6) * determinant_ratio_upper
    with gmpy2.context(lower_context):
        generator_margin_lower = window_margin_lower - bottom_ratio_upper

    quotient_condition = quotient_mass_lower > 1
    window_certified = quotient_condition and window_margin_lower > 0
    er_certified = epsilon_upper < gmpy2.mpfr("4.750427853")
    generator_nonfiring = generator_margin_lower > 0
    if window_certified and er_certified and generator_nonfiring:
        disposition = "HG1-E"
    elif window_certified and er_certified and not generator_nonfiring:
        disposition = "HG1-U"
    else:
        disposition = "HG1-U"
    return {
        "schema_version": SCHEMA_VERSION,
        "n": n,
        "u": u,
        "z": z,
        "precision_bits": precision,
        "epsilon_lower": _text(epsilon_lower),
        "epsilon_upper": _text(epsilon_upper),
        "delta_lower": _text(delta_lower),
        "delta_upper": _text(delta_upper),
        "quotient_lower": BASIN_LOWER + 3,
        "quotient_mass_lower": _text(quotient_mass_lower),
        "mechanical_lower": MECHANICAL_LOWER,
        "window_margin_lower": _text(window_margin_lower),
        "bottom_ratio_upper": _text(bottom_ratio_upper),
        "generator_margin_lower": _text(generator_margin_lower),
        "er_certified": er_certified,
        "window_certified": window_certified,
        "generator_nonfiring_certified": generator_nonfiring,
        "disposition": disposition,
    }


def atomic_write(path: Path, payload: dict[str, object] | str) -> None:
    temporary = path.with_suffix(path.suffix + ".tmp")
    text = payload if isinstance(payload, str) else json.dumps(payload, indent=2, sort_keys=True) + "\n"
    temporary.write_text(text, encoding="utf-8")
    os.replace(temporary, path)


def manifest_text(
    record: dict[str, object], *, prefix: Path, command: str, session_name: str, log_path: Path
) -> str:
    return "\n".join(
        [
            "# OAC High-Row Severity Gate 01 — Operational Manifest",
            "",
            "Status: complete",
            "",
            f"Disposition: `{record['disposition']}`",
            "",
            f"Command: `{command}`",
            "",
            f"Detached session: `{session_name}`",
            "",
            f"Log: `{log_path}`",
            "",
            f"Row: `(n,u,z)=({record['n']},{record['u']},{record['z']})`.",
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
            "The certificate imports the published mechanical lower bound and",
            "uses only outward-rounded interval comparisons. It does not",
            "materialize the determinant or assert primality.",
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
    with events_path.open("w", encoding="utf-8") as events:
        events.write(json.dumps({"event": "start", "n": n, "u": u, "precision_bits": precision}) + "\n")
        events.flush()
        os.fsync(events.fileno())
        record = certify(n, u, precision=precision)
        events.write(json.dumps({"event": "certified", **record}, sort_keys=True) + "\n")
        events.flush()
        os.fsync(events.fileno())
    atomic_write(certificate_path, record)
    with row_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerow({field: record[field] for field in FIELDS})
        handle.flush()
        os.fsync(handle.fileno())
    atomic_write(checkpoint_path, {"status": "complete", **record})
    atomic_write(
        manifest_path,
        manifest_text(record, prefix=prefix, command=command, session_name=session_name, log_path=log_path),
    )
    print(
        f"[complete] disposition={record['disposition']} "
        f"generator_margin_lower={record['generator_margin_lower']}",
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
