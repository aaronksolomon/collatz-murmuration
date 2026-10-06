#!/usr/bin/env python3
"""Probe adaptive bounded-delay shells around AOP coefficient first hits.

The finite row panel and adaptive rules are supplied by a frozen domain CSV.
Every generated prefix satisfies the exact coefficient-first-hit inequalities.
Small lifts remain necessary candidates only: complementary completion is not
inferred or reconstructed by this probe.
"""

from __future__ import annotations

import argparse
import csv
import itertools
import json
import math
import sys
import time
from dataclasses import dataclass
from decimal import Decimal, localcontext
from fractions import Fraction
from pathlib import Path
from typing import Iterator, TextIO

FIELDS = (
    "phase",
    "row_mode",
    "n",
    "u",
    "z",
    "two_epsilon",
    "K",
    "N",
    "branch",
    "shell",
    "positions",
    "delays",
    "delayed_bits",
    "total_delay",
    "rho",
    "D_K",
    "lift",
    "mechanical_envelope",
    "mechanical_defect",
    "completion_bound",
    "lift_bound_ratio",
    "lift_bound_ratio_decimal",
    "lift_filter_survivor",
    "terminal_r",
    "terminal_multiplier",
    "terminal_congruence_solvable",
    "terminal_x_residue",
    "terminal_x_modulus",
    "complementary_return_filter",
)


@dataclass(frozen=True)
class Domain:
    phase: str
    row_mode: str
    n: int
    u: int
    one_delay_max: int
    stage_two_trigger: Fraction
    stage_two_k_count: int
    stage_two_delay_max: int
    stage_three_trigger: Fraction
    stage_three_k_count: int


@dataclass
class Totals:
    rows_completed: int = 0
    full_return_rows: int = 0
    eligible_k: int = 0
    records: int = 0
    mechanical_records: int = 0
    one_delay_records: int = 0
    two_delay_records: int = 0
    three_delay_records: int = 0
    strict_branch_records: int = 0
    terminal_branch_records: int = 0
    strict_filter_survivors: int = 0
    terminal_filter_survivors: int = 0
    terminal_congruence_solvable: int = 0
    stage_two_rows: int = 0
    stage_three_rows: int = 0
    best_strict_ratio: str | None = None
    best_strict_witness: str | None = None


def parse_fraction(value: str) -> Fraction:
    return Fraction(value)


def load_domains(path: Path) -> list[Domain]:
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    domains = [
        Domain(
            phase=row["phase"],
            row_mode=row["row_mode"],
            n=int(row["n"]),
            u=int(row["u"]),
            one_delay_max=int(row["one_delay_max"]),
            stage_two_trigger=parse_fraction(row["stage_two_trigger"]),
            stage_two_k_count=int(row["stage_two_k_count"]),
            stage_two_delay_max=int(row["stage_two_delay_max"]),
            stage_three_trigger=parse_fraction(row["stage_three_trigger"]),
            stage_three_k_count=int(row["stage_three_k_count"]),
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
    if domain.row_mode not in {"proper", "full_return_route"}:
        raise ValueError("unsupported row mode")
    if domain.u <= 0 or domain.n <= domain.u:
        raise ValueError("require n > u > 0")
    if (1 << domain.n) <= 3**domain.u:
        raise ValueError("require positive determinant")
    if math.gcd(domain.u, domain.n - domain.u) != 1:
        raise ValueError("require a coprime row")
    if (
        min(
            domain.one_delay_max,
            domain.stage_two_k_count,
            domain.stage_two_delay_max,
            domain.stage_three_k_count,
        )
        <= 0
    ):
        raise ValueError("adaptive shell parameters must be positive")
    if domain.stage_two_trigger <= 0 or domain.stage_three_trigger <= 0:
        raise ValueError("adaptive triggers must be positive")


def power_text(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def decimal_text(value: Fraction) -> str:
    with localcontext() as context:
        context.prec = 70
        return f"{Decimal(value.numerator) / Decimal(value.denominator):.50E}"


def prefix_length(k: int) -> int:
    return (3**k).bit_length()


def mechanical_positions(k: int) -> tuple[int, ...]:
    return tuple((3**index).bit_length() - 1 for index in range(k))


def mechanical_envelope(k: int) -> Fraction:
    return sum(
        (Fraction(1 << ((3**index).bit_length() - 1), 3 ** (index + 1)) for index in range(k)),
        start=Fraction(),
    )


def affine_numerator(positions: tuple[int, ...]) -> int:
    k = len(positions)
    return sum(3 ** (k - 1 - index) * (1 << position) for index, position in enumerate(positions))


def first_hit_positions_valid(positions: tuple[int, ...]) -> bool:
    if not positions or positions[0] != 0:
        return False
    if any(right <= left for left, right in itertools.pairwise(positions)):
        return False
    return all(position <= (3**index).bit_length() - 1 for index, position in enumerate(positions))


def eligible_k_values(domain: Domain) -> tuple[int, ...]:
    row_power = Fraction(1 << domain.n, 3**domain.u)
    eligible = []
    for k in range(1, domain.u + 1):
        n_prefix = prefix_length(k)
        if n_prefix >= domain.n:
            continue
        if Fraction(1 << n_prefix, 3**k) < row_power:
            eligible.append(k)
    return tuple(eligible)


def delayed_positions(base: tuple[int, ...], changes: tuple[tuple[int, int], ...]) -> tuple[int, ...] | None:
    values = list(base)
    for index, delay in changes:
        values[index] -= delay
    frozen = tuple(values)
    return frozen if first_hit_positions_valid(frozen) else None


def shell_changes(k: int, delayed_bits: int, delay_max: int) -> Iterator[tuple[tuple[int, int], ...]]:
    for indices in itertools.combinations(range(1, k), delayed_bits):
        for delays in itertools.product(range(1, delay_max + 1), repeat=delayed_bits):
            yield tuple(zip(indices, delays, strict=True))


def terminal_congruence(lift: int, modulus: int, terminal_r: int) -> tuple[bool, int | None, int | None]:
    multiplier = (1 << terminal_r) - 1
    divisor = math.gcd(multiplier, modulus)
    if lift % divisor:
        return False, None, None
    reduced_multiplier = multiplier // divisor
    reduced_modulus = modulus // divisor
    residue = (lift // divisor) * pow(reduced_multiplier, -1, reduced_modulus) % reduced_modulus
    return True, residue, reduced_modulus


def evaluate_word(
    domain: Domain,
    k: int,
    shell: str,
    positions: tuple[int, ...],
    changes: tuple[tuple[int, int], ...],
) -> tuple[dict[str, object], Fraction]:
    n_prefix = prefix_length(k)
    denominator = (1 << n_prefix) - 3**k
    rho = affine_numerator(positions)
    lift = (pow(3**k, -1, denominator) * rho) % denominator or denominator
    envelope = mechanical_envelope(k)
    defect = envelope - Fraction(rho, 3**k)
    two_epsilon = Fraction(1 << domain.n, 3**domain.u)
    two_s = Fraction(1 << n_prefix, 3**k)
    bound = envelope * (two_epsilon / two_s - 1) / (two_epsilon - 1)
    ratio = Fraction(lift, 1) / bound
    branch = "strict_K_lt_u" if k < domain.u else "terminal_K_eq_u"
    survivor = ratio < 1 if k < domain.u else ratio <= 1
    terminal_r = domain.n - n_prefix if k == domain.u else 0
    solvable = False
    x_residue = x_modulus = None
    if k == domain.u:
        solvable, x_residue, x_modulus = terminal_congruence(lift, denominator, terminal_r)
    return (
        {
            "phase": domain.phase,
            "row_mode": domain.row_mode,
            "n": domain.n,
            "u": domain.u,
            "z": domain.n - domain.u,
            "two_epsilon": power_text(two_epsilon),
            "K": k,
            "N": n_prefix,
            "branch": branch,
            "shell": shell,
            "positions": json.dumps(positions),
            "delays": json.dumps(changes),
            "delayed_bits": len(changes),
            "total_delay": sum(delay for _index, delay in changes),
            "rho": rho,
            "D_K": denominator,
            "lift": lift,
            "mechanical_envelope": power_text(envelope),
            "mechanical_defect": power_text(defect),
            "completion_bound": power_text(bound),
            "lift_bound_ratio": power_text(ratio),
            "lift_bound_ratio_decimal": decimal_text(ratio),
            "lift_filter_survivor": int(survivor),
            "terminal_r": terminal_r if k == domain.u else "",
            "terminal_multiplier": (1 << terminal_r) - 1 if k == domain.u else "",
            "terminal_congruence_solvable": int(solvable) if k == domain.u else "",
            "terminal_x_residue": x_residue if x_residue is not None else "",
            "terminal_x_modulus": x_modulus if x_modulus is not None else "",
            "complementary_return_filter": "terminal_even_symbolic" if k == domain.u else "unresolved",
        },
        ratio,
    )


def update_totals(totals: Totals, row: dict[str, object], ratio: Fraction) -> None:
    totals.records += 1
    shell = str(row["shell"])
    setattr(totals, f"{shell}_records", getattr(totals, f"{shell}_records") + 1)
    if row["branch"] == "strict_K_lt_u":
        totals.strict_branch_records += 1
        if int(row["lift_filter_survivor"]):
            totals.strict_filter_survivors += 1
        if totals.best_strict_ratio is None or ratio < Fraction(totals.best_strict_ratio):
            totals.best_strict_ratio = power_text(ratio)
            totals.best_strict_witness = json.dumps(
                {
                    key: row[key]
                    for key in ("phase", "n", "u", "K", "shell", "positions", "delays", "lift_bound_ratio_decimal")
                },
                sort_keys=True,
            )
    else:
        totals.terminal_branch_records += 1
        if int(row["lift_filter_survivor"]):
            totals.terminal_filter_survivors += 1
        if int(row["terminal_congruence_solvable"]):
            totals.terminal_congruence_solvable += 1


def write_checkpoint(path: Path, status: str, totals: Totals, current: dict[str, object]) -> None:
    payload = {"status": status, "totals": vars(totals), "current": current, "updated_unix": time.time()}
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def write_manifest(path: Path, status: str, domain_path: Path, prefix: Path, totals: Totals) -> None:
    path.write_text(
        "\n".join(
            (
                "# AOP Direction-03 Adaptive First-Hit Shell Operational Manifest",
                "",
                f"Status: {status}",
                "",
                f"- Frozen row/adaptation domain: `{domain_path}`",
                f"- Streaming records: `{prefix}_records.csv`",
                f"- Checkpoint: `{prefix}_checkpoint.json`",
                f"- Combined stdout/stderr log: `{prefix.parent / 'probe.log'}`",
                "- Detached launch: `screen -dmS aop_fh_shell_01 /bin/zsh "
                "working_data/actual-orbit-packing/first-hit-shell-01/run.zsh`",
                "- Status check: `screen -ls | rg aop_fh_shell_01; tail -n 20 "
                "working_data/actual-orbit-packing/first-hit-shell-01/probe.log`",
                "- Generator: exact coefficient-first-hit mechanical positions plus preregistered "
                "bounded delay shells.",
                "- Complementary-return filter: unresolved on `K<u`; terminal-even congruence only on `K=u`.",
                "- Scope: finite necessary-lift audit; no cycle completion or existence inference.",
                f"- Terminal counters: `{json.dumps(vars(totals), sort_keys=True)}`",
                "",
            )
        ),
        encoding="utf-8",
    )


def write_record(
    writer: csv.DictWriter,
    handle: TextIO,
    totals: Totals,
    row: dict[str, object],
    ratio: Fraction,
) -> None:
    writer.writerow(row)
    handle.flush()
    update_totals(totals, row, ratio)


def run_probe(args: argparse.Namespace, *, out: TextIO | None = None) -> Totals:  # noqa: C901
    out = out or sys.stdout
    domains = load_domains(args.domain)
    prefix = args.output_prefix
    prefix.parent.mkdir(parents=True, exist_ok=True)
    records_path = Path(f"{prefix}_records.csv")
    checkpoint_path = Path(f"{prefix}_checkpoint.json")
    manifest_path = Path(f"{prefix}_summary.md")
    totals = Totals()
    write_checkpoint(checkpoint_path, "starting", totals, {})
    write_manifest(manifest_path, "running", args.domain, prefix, totals)
    with records_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        handle.flush()
        last_heartbeat = time.monotonic()
        for row_index, domain in enumerate(domains, start=1):
            eligible = eligible_k_values(domain)
            if domain.row_mode == "full_return_route":
                if eligible:
                    raise RuntimeError("full-return route unexpectedly has a proper first-hit K")
                totals.full_return_rows += 1
                totals.rows_completed += 1
                write_checkpoint(
                    checkpoint_path,
                    "running",
                    totals,
                    {"row_index": row_index, "n": domain.n, "u": domain.u, "full_return_route": True},
                )
                print(
                    f"[route] row={row_index}/{len(domains)} n={domain.n} u={domain.u} full_return=1",
                    file=out,
                    flush=True,
                )
                continue
            if not eligible:
                raise RuntimeError("proper row has no eligible first-hit K")
            totals.eligible_k += len(eligible)
            ratios_by_k: dict[int, Fraction] = {}
            for k in eligible:
                base = mechanical_positions(k)
                result, ratio = evaluate_word(domain, k, "mechanical", base, ())
                write_record(writer, handle, totals, result, ratio)
                ratios_by_k[k] = ratio
                for changes in shell_changes(k, 1, domain.one_delay_max):
                    positions = delayed_positions(base, changes)
                    if positions is None:
                        continue
                    result, ratio = evaluate_word(domain, k, "one_delay", positions, changes)
                    write_record(writer, handle, totals, result, ratio)
                    ratios_by_k[k] = min(ratios_by_k[k], ratio)
                    now = time.monotonic()
                    if now - last_heartbeat >= args.heartbeat_seconds:
                        write_checkpoint(
                            checkpoint_path,
                            "running",
                            totals,
                            {"row_index": row_index, "n": domain.n, "u": domain.u, "K": k, "shell": "one_delay"},
                        )
                        best_text = (
                            decimal_text(Fraction(totals.best_strict_ratio)) if totals.best_strict_ratio else "NA"
                        )
                        print(
                            f"[heartbeat] row={row_index}/{len(domains)} records={totals.records} best={best_text}",
                            file=out,
                            flush=True,
                        )
                        last_heartbeat = now

            strict_values = {k: ratio for k, ratio in ratios_by_k.items() if k < domain.u}
            row_best = min(strict_values.values(), default=None)
            ranked_k = tuple(sorted(strict_values, key=lambda k: (strict_values[k], k)))
            if row_best is not None and row_best <= domain.stage_two_trigger:
                totals.stage_two_rows += 1
                for k in ranked_k[: domain.stage_two_k_count]:
                    base = mechanical_positions(k)
                    for changes in shell_changes(k, 2, domain.stage_two_delay_max):
                        positions = delayed_positions(base, changes)
                        if positions is None:
                            continue
                        result, ratio = evaluate_word(domain, k, "two_delay", positions, changes)
                        write_record(writer, handle, totals, result, ratio)
                        ratios_by_k[k] = min(ratios_by_k[k], ratio)
                        now = time.monotonic()
                        if now - last_heartbeat >= args.heartbeat_seconds:
                            write_checkpoint(
                                checkpoint_path,
                                "running",
                                totals,
                                {
                                    "row_index": row_index,
                                    "n": domain.n,
                                    "u": domain.u,
                                    "K": k,
                                    "shell": "two_delay",
                                },
                            )
                            print(
                                f"[heartbeat] row={row_index}/{len(domains)} records={totals.records} shell=two_delay",
                                file=out,
                                flush=True,
                            )
                            last_heartbeat = now

            row_best = min((ratio for k, ratio in ratios_by_k.items() if k < domain.u), default=None)
            ranked_k = tuple(sorted((k for k in ratios_by_k if k < domain.u), key=lambda k: (ratios_by_k[k], k)))
            if row_best is not None and row_best <= domain.stage_three_trigger:
                totals.stage_three_rows += 1
                for k in ranked_k[: domain.stage_three_k_count]:
                    base = mechanical_positions(k)
                    for changes in shell_changes(k, 3, 1):
                        positions = delayed_positions(base, changes)
                        if positions is None:
                            continue
                        result, ratio = evaluate_word(domain, k, "three_delay", positions, changes)
                        write_record(writer, handle, totals, result, ratio)
                        now = time.monotonic()
                        if now - last_heartbeat >= args.heartbeat_seconds:
                            write_checkpoint(
                                checkpoint_path,
                                "running",
                                totals,
                                {
                                    "row_index": row_index,
                                    "n": domain.n,
                                    "u": domain.u,
                                    "K": k,
                                    "shell": "three_delay",
                                },
                            )
                            print(
                                f"[heartbeat] row={row_index}/{len(domains)} records={totals.records} "
                                "shell=three_delay",
                                file=out,
                                flush=True,
                            )
                            last_heartbeat = now
            totals.rows_completed += 1
            write_checkpoint(
                checkpoint_path,
                "running",
                totals,
                {"row_index": row_index, "n": domain.n, "u": domain.u, "row_complete": True},
            )
            write_manifest(manifest_path, "running", args.domain, prefix, totals)
            print(
                f"[row] index={row_index}/{len(domains)} n={domain.n} u={domain.u} eligible_k={len(eligible)} "
                f"stage2={int(row_best is not None and row_best <= domain.stage_two_trigger)} records={totals.records}",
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
    parser.add_argument("--heartbeat-seconds", type=float, default=3.0)
    return parser.parse_args()


if __name__ == "__main__":
    run_probe(parse_args())
