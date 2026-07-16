"""Exact finite contact-cut census for the pinned-suffix IA identities.

This is a structural diagnostic.  It evaluates the necessary tests at every
mechanical one-bit cut ``B = floor(k*n/u)`` satisfying ``3*B < n``.  It does
not test F8, whose proved statement is asymptotic and cycle-conditional.
"""

from __future__ import annotations

import argparse
import csv
import json
import multiprocessing
import sys
import time
from collections import Counter
from dataclasses import asdict, dataclass
from fractions import Fraction
from pathlib import Path
from typing import Any

from collatz.christoffel import mechanical_interval_weight_sum
from tools.probe_ia_width_band import VERIFIED_BASIN, parse_rows, positive_ab_rows

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


@dataclass(frozen=True)
class ContactCutRecord:
    n: int
    u: int
    z: int
    k: int
    cut_b: int
    suffix_length: int
    suffix_ones: int
    denominator: int
    prefix_a: int
    suffix_s: int
    suffix_residue: int
    pinned_root_h: int
    required_prefix_c: int
    pinned_loss_k: int
    loss_v2: int
    forced_phase: int
    forced_phase_eligible: bool
    support_cap: int
    rank_one_exact: bool
    passes_basin: bool
    passes_cap: bool
    passes_prefix_range: bool
    passes_valuation_phase: bool
    disposition: str


def v2(value: int) -> int:
    """Return the 2-adic valuation of a positive integer."""
    if value <= 0:
        raise ValueError("2-adic valuation requires a positive integer")
    return (value & -value).bit_length() - 1


def mechanical_word(n: int, u: int) -> tuple[int, ...]:
    """Return the lower-mechanical parity word for one row."""
    if not 0 < u < n:
        raise ValueError("row must satisfy n > u > 0")
    bits = [0] * n
    for t in range(u):
        bits[(t * n) // u] = 1
    return tuple(bits)


def rho_prefixes(word: tuple[int, ...]) -> tuple[int, ...]:
    """Return ``rho(word[:B])`` for every cut ``B``."""
    prefixes = [0]
    for bit in word:
        length = len(prefixes) - 1
        prefixes.append((3 if bit else 1) * prefixes[-1] + (2**length if bit else 0))
    return tuple(prefixes)


def rho_suffixes(word: tuple[int, ...]) -> tuple[int, ...]:
    """Return ``rho(word[B:])`` in suffix-relative coordinates."""
    suffixes = [0] * (len(word) + 1)
    ones_to_right = 0
    for index in range(len(word) - 1, -1, -1):
        bit = word[index]
        suffixes[index] = 2 * suffixes[index + 1] + (3**ones_to_right if bit else 0)
        ones_to_right += bit
    return tuple(suffixes)


def classify_disposition(
    *,
    passes_basin: bool,
    passes_cap: bool,
    passes_prefix_range: bool,
    passes_valuation_phase: bool,
    forced_phase_eligible: bool,
    support_cap: int,
    rank_one_exact: bool,
) -> str:
    """Return the first failed test, or the remaining support class."""
    ordered_failures = (
        (passes_basin, "below_verified_basin"),
        (passes_cap, "not_below_cut_cap"),
        (passes_prefix_range, "prefix_out_of_range"),
        (passes_valuation_phase, "no_first_defect_phase"),
        (forced_phase_eligible, "first_defect_phase_ineligible"),
        (support_cap >= 1, "support_bound_zero"),
        (support_cap != 1 or rank_one_exact, "rank_one_mismatch"),
    )
    for passed, failure in ordered_failures:
        if not passed:
            return failure
    if support_cap == 1:
        return "rank_one_exact"
    if support_cap == 2:
        return "rank_at_most_two_unresolved"
    return "higher_support_unresolved"


def contact_cut_record(n: int, u: int, k: int) -> ContactCutRecord:
    """Evaluate the exact pinned-suffix quantities at one mechanical cut."""
    if not 1 <= k < u:
        raise ValueError("cut phase must satisfy 1 <= k < u")
    z = n - u
    if z > u or 2**n <= 3**u:
        raise ValueError("row must be a positive-denominator IA AB row")

    cut_b = (k * n) // u
    suffix_length = n - cut_b
    suffix_ones = u - k
    prefix_a = mechanical_interval_weight_sum(u, z, 0, k) // 3**suffix_ones
    suffix_s = mechanical_interval_weight_sum(u, z, k, u) // 2**cut_b
    modulus = 2**suffix_length
    suffix_residue = (-suffix_s * pow(3, -suffix_ones, modulus)) % modulus
    pinned_root_h = (3**suffix_ones * suffix_residue + suffix_s) // modulus
    required_prefix_c = 2**cut_b * suffix_residue - 3**k * pinned_root_h
    pinned_loss_k = prefix_a - required_prefix_c
    denominator = 2**n - 3**u

    # R18's two formulas for K_B are checked independently on every record.
    rotated_mechanical = 3**k * suffix_s + 2**suffix_length * prefix_a
    residual_numerator = rotated_mechanical - denominator * suffix_residue
    if residual_numerator % modulus:
        raise ArithmeticError("pinned residual is not integral")
    if residual_numerator // modulus != pinned_loss_k:
        raise ArithmeticError("pinned residual identities disagree")

    passes_basin = pinned_root_h >= VERIFIED_BASIN
    passes_cap = pinned_root_h < 2**cut_b
    passes_prefix_range = 0 < required_prefix_c < prefix_a
    loss_v2 = v2(pinned_loss_k) if pinned_loss_k > 0 else -1

    phase_by_exponent = {(p * n) // u: p for p in range(1, k)}
    forced_phase = phase_by_exponent.get(loss_v2 + 1, -1)
    passes_valuation_phase = forced_phase >= 1
    forced_phase_eligible = passes_valuation_phase and ((forced_phase * z) // u - ((forced_phase - 1) * z) // u == 1)

    support_cap = (4 * pinned_loss_k - 1) // 3 ** (k - 1) if pinned_loss_k > 0 else -1
    rank_one_exact = False
    if forced_phase_eligible:
        omega = 2 ** (forced_phase + (forced_phase * z) // u) * 3 ** (k - 1 - forced_phase)
        rank_one_exact = 2 * pinned_loss_k == omega

    disposition = classify_disposition(
        passes_basin=passes_basin,
        passes_cap=passes_cap,
        passes_prefix_range=passes_prefix_range,
        passes_valuation_phase=passes_valuation_phase,
        forced_phase_eligible=forced_phase_eligible,
        support_cap=support_cap,
        rank_one_exact=rank_one_exact,
    )

    return ContactCutRecord(
        n=n,
        u=u,
        z=z,
        k=k,
        cut_b=cut_b,
        suffix_length=suffix_length,
        suffix_ones=suffix_ones,
        denominator=denominator,
        prefix_a=prefix_a,
        suffix_s=suffix_s,
        suffix_residue=suffix_residue,
        pinned_root_h=pinned_root_h,
        required_prefix_c=required_prefix_c,
        pinned_loss_k=pinned_loss_k,
        loss_v2=loss_v2,
        forced_phase=forced_phase,
        forced_phase_eligible=forced_phase_eligible,
        support_cap=support_cap,
        rank_one_exact=rank_one_exact,
        passes_basin=passes_basin,
        passes_cap=passes_cap,
        passes_prefix_range=passes_prefix_range,
        passes_valuation_phase=passes_valuation_phase,
        disposition=disposition,
    )


def contact_cut_record_with_heartbeat(
    n: int,
    u: int,
    k: int,
    *,
    interval_seconds: float,
    checkpoint: Path,
    rows_attempted: int,
    cuts_recorded: int,
    counts: Counter[str],
    started: float,
) -> ContactCutRecord:
    """Evaluate one cut while emitting periodic durable progress."""
    stopped = multiprocessing.Event()
    process = multiprocessing.Process(
        target=heartbeat_process,
        args=(
            stopped,
            interval_seconds,
            checkpoint,
            rows_attempted,
            cuts_recorded,
            (n, u),
            counts,
            started,
            k,
        ),
        daemon=True,
    )
    process.start()
    try:
        return contact_cut_record(n, u, k)
    finally:
        stopped.set()
        process.join()


def write_checkpoint(
    path: Path,
    *,
    status: str,
    rows_attempted: int,
    cuts_recorded: int,
    last_row: tuple[int, int] | None,
    counts: Counter[str],
    started: float,
) -> None:
    payload = {
        "status": status,
        "rows_attempted": rows_attempted,
        "cuts_recorded": cuts_recorded,
        "last_row": last_row,
        "dispositions": dict(sorted(counts.items())),
        "elapsed_seconds": time.monotonic() - started,
    }
    path.write_text(json.dumps(payload, indent=2) + "\n")


def heartbeat_process(
    stopped: Any,
    interval_seconds: float,
    checkpoint: Path,
    rows_attempted: int,
    cuts_recorded: int,
    last_row: tuple[int, int],
    counts: Counter[str],
    started: float,
    k: int,
) -> None:
    """Refresh progress from a process independent of big-integer arithmetic."""
    while not stopped.wait(interval_seconds):
        write_checkpoint(
            checkpoint,
            status="running",
            rows_attempted=rows_attempted,
            cuts_recorded=cuts_recorded,
            last_row=last_row,
            counts=counts,
            started=started,
        )
        print(
            f"[heartbeat] row={last_row} k={k} cuts={cuts_recorded} elapsed={time.monotonic() - started:.2f}s",
            flush=True,
        )


def evaluate_contact_cut(
    n: int,
    u: int,
    k: int,
    *,
    heartbeat_enabled: bool,
    interval_seconds: float,
    checkpoint: Path,
    rows_attempted: int,
    cuts_recorded: int,
    counts: Counter[str],
    started: float,
) -> ContactCutRecord:
    """Evaluate a cut directly or with a process heartbeat."""
    if not heartbeat_enabled:
        return contact_cut_record(n, u, k)
    return contact_cut_record_with_heartbeat(
        n,
        u,
        k,
        interval_seconds=interval_seconds,
        checkpoint=checkpoint,
        rows_attempted=rows_attempted,
        cuts_recorded=cuts_recorded,
        counts=counts,
        started=started,
    )


def write_summary(
    path: Path,
    *,
    status: str,
    domain_description: str,
    rows: int,
    cuts: int,
    counts: Counter[str],
    output_csv: Path,
    checkpoint: Path,
    log_path: Path,
) -> None:
    lines = [
        "# IA Contact-Cut Census",
        "",
        f"Status: {status}",
        "",
        "## Declared domain",
        "",
        f"- {domain_description}",
        f"- rows processed: `{rows}`",
        f"- cuts recorded: `{cuts}`",
        "",
        "## Exact dispositions",
        "",
    ]
    for key, value in sorted(counts.items()):
        lines.append(f"- `{key}`: `{value}`")
    lines.extend(
        (
            "",
            "## Artifacts",
            "",
            f"- raw cut records: [`{output_csv.name}`]({output_csv.name})",
            f"- durable checkpoint: [`{checkpoint.name}`]({checkpoint.name})",
            f"- run log: [`{log_path.name}`]({log_path.name})",
            "",
            "The tests are applied in the supplied order: verified basin, cut cap,",
            "prefix range, first-defect valuation/eligibility, and support/rank-one",
            "reduction. All recorded quantities are exact integers. This finite",
            "structural census neither tests F8 nor asserts that F8's unextracted",
            "asymptotic onset lies in the scanned range, and it makes no research",
            "recommendation.",
            "",
        )
    )
    path.write_text("\n".join(lines))


def probe_domain(args: argparse.Namespace) -> tuple[tuple[tuple[int, int], ...], Fraction | None, str]:
    """Resolve the requested row and contact-cut domain."""
    if args.rows:
        rows = parse_rows(args.rows)
        cap_fraction = Fraction(args.cap_fraction)
        if not 0 < cap_fraction < Fraction(1, 3):
            raise ValueError("aligned cap fraction must satisfy 0 < alpha < 1/3")
        description = (
            f"declared rows `{args.rows}` at the first mechanical one-bit cut at or above `ceil(({cap_fraction}) n)`"
        )
        return rows, cap_fraction, description

    rows = tuple(positive_ab_rows(args.max_n))
    description = (
        f"every positive-denominator IA AB row with `2 <= n <= {args.max_n}`, "
        "at every mechanical one-bit cut `B = floor(k n/u)` satisfying `3B < n`"
    )
    return rows, None, description


def run(args: argparse.Namespace) -> None:
    output_csv = Path(args.output_csv)
    checkpoint = Path(args.checkpoint)
    summary = Path(args.summary)
    log_path = Path(args.log_path)
    for path in (output_csv, checkpoint, summary, log_path):
        path.parent.mkdir(parents=True, exist_ok=True)

    rows, cap_fraction, domain_description = probe_domain(args)
    counts: Counter[str] = Counter()
    started = time.monotonic()
    rows_attempted = 0
    cuts_recorded = 0
    last_progress = started
    print(f"[contact-cut] rows={len(rows)} domain={domain_description} output={output_csv}", flush=True)

    with output_csv.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(ContactCutRecord.__dataclass_fields__))
        writer.writeheader()
        handle.flush()
        write_checkpoint(
            checkpoint,
            status="running",
            rows_attempted=0,
            cuts_recorded=0,
            last_row=None,
            counts=counts,
            started=started,
        )
        try:
            for n, u in rows:
                rows_attempted += 1
                if cap_fraction is None:
                    phases = range(1, u)
                else:
                    cut_target = -(-(cap_fraction.numerator * n) // cap_fraction.denominator)
                    aligned_phase = -(-(cut_target * u) // n)
                    phases = (aligned_phase,)
                for k in phases:
                    cut_b = (k * n) // u
                    if 3 * cut_b >= n:
                        break

                    record = evaluate_contact_cut(
                        n,
                        u,
                        k,
                        heartbeat_enabled=cap_fraction is not None,
                        interval_seconds=args.progress_seconds,
                        checkpoint=checkpoint,
                        rows_attempted=rows_attempted,
                        cuts_recorded=cuts_recorded,
                        counts=counts,
                        started=started,
                    )
                    writer.writerow(asdict(record))
                    cuts_recorded += 1
                    counts[record.disposition] += 1
                handle.flush()
                write_checkpoint(
                    checkpoint,
                    status="running",
                    rows_attempted=rows_attempted,
                    cuts_recorded=cuts_recorded,
                    last_row=(n, u),
                    counts=counts,
                    started=started,
                )
                now = time.monotonic()
                if now - last_progress >= args.progress_seconds or rows_attempted == len(rows):
                    print(
                        f"[contact-cut] rows={rows_attempted}/{len(rows)} cuts={cuts_recorded} "
                        f"row=({n},{u}) elapsed={now - started:.2f}s",
                        flush=True,
                    )
                    last_progress = now
        except BaseException:
            write_checkpoint(
                checkpoint,
                status="failed",
                rows_attempted=rows_attempted,
                cuts_recorded=cuts_recorded,
                last_row=rows[rows_attempted - 1] if rows_attempted else None,
                counts=counts,
                started=started,
            )
            write_summary(
                summary,
                status="failed partial computation",
                domain_description=domain_description,
                rows=rows_attempted,
                cuts=cuts_recorded,
                counts=counts,
                output_csv=output_csv,
                checkpoint=checkpoint,
                log_path=log_path,
            )
            raise

    write_checkpoint(
        checkpoint,
        status="complete",
        rows_attempted=rows_attempted,
        cuts_recorded=cuts_recorded,
        last_row=rows[-1] if rows else None,
        counts=counts,
        started=started,
    )
    write_summary(
        summary,
        status="complete exact computation",
        domain_description=domain_description,
        rows=rows_attempted,
        cuts=cuts_recorded,
        counts=counts,
        output_csv=output_csv,
        checkpoint=checkpoint,
        log_path=log_path,
    )
    print(f"[contact-cut] complete rows={rows_attempted} cuts={cuts_recorded} summary={summary}", flush=True)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    domain = parser.add_mutually_exclusive_group(required=True)
    domain.add_argument("--max-n", type=int)
    domain.add_argument("--rows")
    parser.add_argument("--cap-fraction", default="1/4")
    parser.add_argument("--output-csv", required=True)
    parser.add_argument("--checkpoint", required=True)
    parser.add_argument("--summary", required=True)
    parser.add_argument("--log-path", required=True)
    parser.add_argument("--progress-seconds", type=float, default=3.0)
    return parser


if __name__ == "__main__":
    run(build_parser().parse_args())
